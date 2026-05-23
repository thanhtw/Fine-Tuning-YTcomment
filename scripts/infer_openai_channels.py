from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path
from typing import Iterable

import dotenv
from openpyxl import load_workbook
from openai import BadRequestError
from openai import OpenAI
from sklearn.metrics import (
    confusion_matrix,
    classification_report,
)
from sklearn.model_selection import train_test_split
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

# Load environment variables
dotenv.load_dotenv(PROJECT_ROOT / ".env")

DEFAULT_INPUT_PATH = PROJECT_ROOT / "Data" / "raw_all_channels.csv"
DEFAULT_OUTPUT_PATH = PROJECT_ROOT / "outputs" / "openai_raw_all_channels_predictions.csv"
DEFAULT_COMPARE_PATH = PROJECT_ROOT / "outputs" / "openai_channel_sentiment_comparison.csv"
DEFAULT_REPORT_DIR = PROJECT_ROOT / "outputs" / "openai_inference_report"
DEFAULT_EVAL_DATA_PATH = PROJECT_ROOT / os.getenv("DATA_PATH", "Data/FinalYTcomment.xlsx")
DEFAULT_EVAL_TEST_SIZE = float(os.getenv("TEST_SIZE", "0.2"))
DEFAULT_EVAL_SEED = int(os.getenv("SEED", "42"))
DEFAULT_BATCH_SIZE = 32
PROGRESS_EVERY = 5000

# Sentiment labels
SENTIMENT_LABELS = ["negative", "neutral", "positive"]

# Few-shot examples for the prompt
FEW_SHOT_EXAMPLES = [
    {
        "text": "这个视频太棒了，我很喜欢！",
        "sentiment": "positive",
        "explanation": "表达明确的喜爱和积极情感",
    },
    {
        "text": "内容很差，浪费时间。",
        "sentiment": "negative",
        "explanation": "表达明确的不满和消极评价",
    },
    {
        "text": "这是一个视频。",
        "sentiment": "neutral",
        "explanation": "中立的描述性语句，没有明显的情感",
    },
]

# One-shot example for prompt
ONE_SHOT_EXAMPLE = {
    "text": "非常感谢分享这个有用的内容",
    "sentiment": "positive",
    "explanation": "表达感谢和积极评价",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run OpenAI inference on raw YouTube comments using few-shot and one-shot learning."
    )
    parser.add_argument(
        "--input-path",
        default=str(DEFAULT_INPUT_PATH),
        help="Path to the raw comments CSV file.",
    )
    parser.add_argument(
        "--output-path",
        default=str(DEFAULT_OUTPUT_PATH),
        help="Path for the row-level predictions CSV.",
    )
    parser.add_argument(
        "--compare-path",
        default=str(DEFAULT_COMPARE_PATH),
        help="Path for the per-channel sentiment comparison CSV.",
    )
    parser.add_argument(
        "--report-dir",
        default=str(DEFAULT_REPORT_DIR),
        help="Directory to save detailed inference reports.",
    )
    parser.add_argument(
        "--true-labels-path",
        default=None,
        help="Optional path to CSV with true labels for evaluation (columns: text, true_label).",
    )
    parser.add_argument(
        "--eval-data-path",
        default=str(DEFAULT_EVAL_DATA_PATH),
        help="Excel dataset used to build the default evaluation test split.",
    )
    parser.add_argument(
        "--eval-test-size",
        type=float,
        default=DEFAULT_EVAL_TEST_SIZE,
        help="Test split ratio used for evaluation dataset construction.",
    )
    parser.add_argument(
        "--eval-seed",
        type=int,
        default=DEFAULT_EVAL_SEED,
        help="Random seed used for the evaluation test split.",
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=DEFAULT_BATCH_SIZE,
        help="Number of comments to score per batch.",
    )
    parser.add_argument(
        "--empty-label",
        default="neutral",
        help="Fallback label for rows whose text becomes empty after preprocessing.",
    )
    parser.add_argument(
        "--inference-mode",
        choices=["few-shot", "one-shot"],
        default="few-shot",
        help="Inference mode: 'few-shot' uses multiple examples, 'one-shot' uses a single example.",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.3,
        help="Temperature for OpenAI model (lower for more deterministic results).",
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=100,
        help="Maximum tokens in OpenAI response.",
    )
    return parser.parse_args()


def _is_icon_char(char: str) -> bool:
    codepoint = ord(char)
    if codepoint in {0x200D, 0xFE0E, 0xFE0F}:
        return True

    emoji_blocks = (
        (0x1F1E6, 0x1F1FF),
        (0x1F300, 0x1F5FF),
        (0x1F600, 0x1F64F),
        (0x1F680, 0x1F6FF),
        (0x1F700, 0x1F77F),
        (0x1F780, 0x1F7FF),
        (0x1F800, 0x1F8FF),
        (0x1F900, 0x1F9FF),
        (0x1FA70, 0x1FAFF),
        (0x2600, 0x26FF),
        (0x2700, 0x27BF),
    )
    if any(start <= codepoint <= end for start, end in emoji_blocks):
        return True

    return unicodedata.category(char) in {"So", "Sk"}


def remove_icons(text: str) -> str:
    return "".join(char for char in text if not _is_icon_char(char))


def preprocess_text(text: str) -> str:
    normalized = unicodedata.normalize("NFKC", str(text))
    without_urls = re.sub(r"https?://\S+|www\.\S+", " ", normalized)
    without_icons = remove_icons(without_urls)
    return re.sub(r"\s+", " ", without_icons).strip()


def build_system_prompt() -> str:
    """Build the system prompt for sentiment classification."""
    return """You are a sentiment analysis expert for Chinese YouTube comments. 
Your task is to classify comments into one of three sentiment categories: positive, negative, or neutral.

Guidelines:
- Positive: Comments expressing appreciation, praise, joy, satisfaction, or support
- Negative: Comments expressing criticism, dissatisfaction, anger, or disapproval
- Neutral: Comments that are factual, descriptive, or contain no clear emotional tone

Respond with ONLY the sentiment label (positive, negative, or neutral) followed by a brief explanation."""


def build_few_shot_prompt(text: str) -> str:
    """Build a few-shot learning prompt."""
    examples_text = "\n".join(
        [
            f"Example {i+1}:\nText: {ex['text']}\nSentiment: {ex['sentiment']}\nExplanation: {ex['explanation']}\n"
            for i, ex in enumerate(FEW_SHOT_EXAMPLES)
        ]
    )

    return f"""Based on the following examples, classify the sentiment of the given comment:

{examples_text}

Now classify this comment:
Text: {text}

Respond with the sentiment label (positive, negative, or neutral) and a brief explanation."""


def build_one_shot_prompt(text: str) -> str:
    """Build a one-shot learning prompt."""
    example = ONE_SHOT_EXAMPLE
    return f"""Here is one example of sentiment classification:

Example:
Text: {example['text']}
Sentiment: {example['sentiment']}
Explanation: {example['explanation']}

Now classify this comment:
Text: {text}

Respond with the sentiment label (positive, negative, or neutral) and a brief explanation."""


def extract_sentiment_from_response(response_text: str) -> str:
    """Extract sentiment label from the model response."""
    response_lower = response_text.lower().strip()

    for label in SENTIMENT_LABELS:
        if label in response_lower:
            return label

    return "neutral"


def _supports_request_fallback(error: Exception) -> bool:
    """Return True when the request should be retried with a simpler payload."""
    error_text = str(error).lower()
    compatibility_markers = (
        "unsupported parameter",
        "unknown parameter",
        "max_completion_tokens",
        "max_tokens",
        "temperature",
        "reasoning",
        "not supported",
        "does not support",
    )
    return any(marker in error_text for marker in compatibility_markers)


def _create_chat_completion(
    client: OpenAI,
    model_name: str,
    messages: list[dict[str, str]],
    temperature: float,
    max_tokens: int,
):
    """Create a chat completion with fallbacks for model-specific parameter support."""
    request_variants = [
        {"temperature": temperature, "max_completion_tokens": max_tokens},
        {"temperature": temperature, "max_tokens": max_tokens},
        {"max_completion_tokens": max_tokens},
        {"max_tokens": max_tokens},
        {},
    ]
    attempted_variants: set[tuple[tuple[str, object], ...]] = set()
    last_error: Exception | None = None

    for variant in request_variants:
        variant_key = tuple(sorted(variant.items()))
        if variant_key in attempted_variants:
            continue
        attempted_variants.add(variant_key)

        try:
            return client.chat.completions.create(
                model=model_name,
                messages=messages,
                **variant,
            )
        except BadRequestError as error:
            last_error = error
            if not _supports_request_fallback(error):
                raise
        except TypeError as error:
            last_error = error
            if not _supports_request_fallback(error):
                raise

    if last_error is not None:
        raise last_error

    raise RuntimeError("Unable to create OpenAI chat completion.")


def _extract_message_text(message) -> str:
    """Extract plain text from a chat completion response."""
    content = message.choices[0].message.content
    if isinstance(content, str):
        return content
    if content is None:
        return ""

    text_parts: list[str] = []
    for item in content:
        if isinstance(item, str):
            text_parts.append(item)
            continue

        text_value = getattr(item, "text", None)
        if text_value:
            text_parts.append(text_value)
            continue

        if isinstance(item, dict):
            nested_text = item.get("text")
            if nested_text:
                text_parts.append(str(nested_text))

    return "\n".join(text_parts)


def predict_batch(
    client: OpenAI,
    texts: list[str],
    model_name: str,
    inference_mode: str,
    temperature: float,
    max_tokens: int,
) -> list[str]:
    """Run inference on a batch of texts using OpenAI."""
    predictions = []
    system_prompt = build_system_prompt()

    for text in texts:
        try:
            if inference_mode == "few-shot":
                user_prompt = build_few_shot_prompt(text)
            else:  # one-shot
                user_prompt = build_one_shot_prompt(text)

            message = _create_chat_completion(
                client=client,
                model_name=model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=temperature,
                max_tokens=max_tokens,
            )

            response_text = _extract_message_text(message)
            sentiment = extract_sentiment_from_response(response_text)
            predictions.append(sentiment)

        except Exception as e:
            print(f"Error processing text with model={model_name}: {str(e)}")
            predictions.append("neutral")

    return predictions


def load_true_labels_map(true_labels_path: Path) -> dict[str, str]:
    """Load true labels from a CSV file keyed by original text."""
    true_labels_map: dict[str, str] = {}
    with true_labels_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            text = row.get("text", "").strip()
            true_label = row.get("true_label", "").strip().lower()
            if text and true_label:
                true_labels_map[text] = true_label
    return true_labels_map


def load_labeled_examples(data_path: Path) -> list[dict[str, str]]:
    """Load cleaned labeled examples from the Excel dataset."""
    workbook = load_workbook(data_path, read_only=True, data_only=True)
    worksheet = workbook[workbook.sheetnames[0]]
    rows = worksheet.iter_rows(values_only=True)
    header = next(rows)

    try:
        text_index = header.index("text")
        label_index = header.index("label")
    except ValueError as exc:
        raise ValueError("The Excel file must contain 'text' and 'label' columns.") from exc

    examples: list[dict[str, str]] = []
    for row in rows:
        text = row[text_index]
        label = row[label_index]
        if text is None or label is None:
            continue

        cleaned_text = preprocess_text(text)
        cleaned_label = str(label).strip().lower()
        if cleaned_text and cleaned_label:
            examples.append({"text": cleaned_text, "label": cleaned_label})

    workbook.close()

    if not examples:
        raise ValueError(f"No usable labeled rows were found in {data_path}.")

    return examples


def build_test_examples(data_path: Path, test_size: float, seed: int) -> list[dict[str, str]]:
    """Rebuild the canonical labeled test split used across the project."""
    examples = load_labeled_examples(data_path)
    texts = [example["text"] for example in examples]
    labels = [example["label"] for example in examples]

    _, test_texts, _, test_labels = train_test_split(
        texts,
        labels,
        test_size=test_size,
        random_state=seed,
        stratify=labels,
    )

    return [
        {"text": text, "label": label}
        for text, label in zip(test_texts, test_labels)
    ]


def evaluate_test_split(
    client: OpenAI,
    model_name: str,
    inference_mode: str,
    temperature: float,
    max_tokens: int,
    batch_size: int,
    eval_data_path: Path,
    eval_test_size: float,
    eval_seed: int,
) -> tuple[list[dict[str, str | float]], list[str], dict[str, object]]:
    """Run evaluation on the 20% test split derived from the labeled Excel dataset."""
    test_examples = build_test_examples(eval_data_path, eval_test_size, eval_seed)
    predictions: list[dict[str, str | float]] = []
    true_labels: list[str] = []

    print(
        f"Evaluating on test split from {eval_data_path} "
        f"(test_size={eval_test_size}, seed={eval_seed}, examples={len(test_examples)})"
    )

    for start in range(0, len(test_examples), batch_size):
        batch_examples = test_examples[start:start + batch_size]
        batch_texts = [example["text"] for example in batch_examples]
        predicted_labels = predict_batch(
            client=client,
            texts=batch_texts,
            model_name=model_name,
            inference_mode=inference_mode,
            temperature=temperature,
            max_tokens=max_tokens,
        )

        for example, predicted_label in zip(batch_examples, predicted_labels):
            predictions.append(
                {
                    "text": example["text"],
                    "predicted": predicted_label,
                    "confidence": 0.0,
                }
            )
            true_labels.append(example["label"])

        if (start + len(batch_examples)) % PROGRESS_EVERY == 0:
            print(f"Evaluated {start + len(batch_examples)} test comments...")

    evaluation_context = {
        "source": str(eval_data_path),
        "method": "train_test_split",
        "test_size": eval_test_size,
        "seed": eval_seed,
        "split_description": f"{int(round(eval_test_size * 100))}% test split from FinalYTcomment.xlsx",
    }
    return predictions, true_labels, evaluation_context


def write_compare_file(
    compare_path: Path,
    label_order: Iterable[str],
    channel_counts: dict[str, dict[str, int]],
) -> None:
    """Write channel sentiment comparison file."""
    compare_path.parent.mkdir(parents=True, exist_ok=True)
    ordered_labels = list(label_order)

    with compare_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["channel_name", *ordered_labels, "total_comments"],
        )
        writer.writeheader()

        for channel_name in sorted(channel_counts):
            counts = channel_counts[channel_name]
            row = {"channel_name": channel_name, "total_comments": sum(counts.values())}
            for label in ordered_labels:
                row[label] = counts.get(label, 0)
            writer.writerow(row)


def generate_evaluation_report(
    report_dir: Path,
    predictions: list[dict],
    true_labels: list[str] | None = None,
    inference_mode: str = "few-shot",
    temperature: float = 0.3,
    evaluation_context: dict[str, object] | None = None,
) -> None:
    """Generate comprehensive evaluation report with metrics."""
    report_dir.mkdir(parents=True, exist_ok=True)

    if not true_labels:
        print("No true labels provided. Skipping detailed evaluation metrics.")
        return

    predicted_labels = [p["predicted"] for p in predictions]
    texts = [p["text"] for p in predictions]

    # Write test predictions CSV
    predictions_path = report_dir / "test_predictions.csv"
    with predictions_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["text", "true_label", "predicted_label", "confidence"])
        writer.writeheader()
        for pred, true_label in zip(predictions, true_labels):
            writer.writerow({
                "text": pred["text"],
                "true_label": true_label,
                "predicted_label": pred["predicted"],
                "confidence": pred.get("confidence", 0.0),
            })

    # Calculate metrics
    label_to_id = {label: i for i, label in enumerate(SENTIMENT_LABELS)}
    pred_ids = [label_to_id.get(label, 1) for label in predicted_labels]
    true_ids = [label_to_id.get(label, 1) for label in true_labels]

    # Classification report
    report_dict = classification_report(
        true_ids, pred_ids, 
        labels=list(range(len(SENTIMENT_LABELS))),
        target_names=SENTIMENT_LABELS,
        output_dict=True,
        zero_division=0
    )

    # Write per-class metrics CSV
    per_class_path = report_dir / "per_class_metrics.csv"
    with per_class_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["label", "precision", "recall", "f1-score", "support"])
        writer.writeheader()
        for label in SENTIMENT_LABELS:
            metrics = report_dict.get(label, {})
            writer.writerow({
                "label": label,
                "precision": metrics.get("precision", 0),
                "recall": metrics.get("recall", 0),
                "f1-score": metrics.get("f1-score", 0),
                "support": metrics.get("support", 0),
            })

    # Confusion matrix
    cm = confusion_matrix(true_ids, pred_ids, labels=list(range(len(SENTIMENT_LABELS))))
    cm_path = report_dir / "confusion_matrix.csv"
    with cm_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["True / Pred"] + SENTIMENT_LABELS)
        for i, label in enumerate(SENTIMENT_LABELS):
            writer.writerow([label] + cm[i].tolist())

    # Find misclassified examples
    misclassified = []
    for pred, true_label in zip(predictions, true_labels):
        if pred["predicted"] != true_label:
            misclassified.append({
                "text": pred["text"],
                "true_label": true_label,
                "predicted_label": pred["predicted"],
                "confidence": pred.get("confidence", 0.0),
            })

    # Sort by confidence descending
    misclassified.sort(key=lambda x: x["confidence"], reverse=True)

    misclass_path = report_dir / "misclassified_examples.csv"
    if misclassified:
        with misclass_path.open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["text", "true_label", "predicted_label", "confidence"])
            writer.writeheader()
            writer.writerows(misclassified)

    # Save metrics to JSON
    metrics_json = {
        "model_name": "openai_inference",
        "total_examples": len(predictions),
        "inference_mode": inference_mode,
        "temperature": temperature,
        "accuracy": report_dict.get("accuracy", 0),
        "macro_f1": report_dict.get("macro avg", {}).get("f1-score", 0),
        "weighted_f1": report_dict.get("weighted avg", {}).get("f1-score", 0),
        "misclassified_count": len(misclassified),
        "evaluation_context": evaluation_context or {},
        "classification_report": report_dict,
    }

    metrics_path = report_dir / "metrics.json"
    with metrics_path.open("w", encoding="utf-8") as f:
        json.dump(metrics_json, f, indent=2, ensure_ascii=False)

    # Generate research report markdown
    research_report = generate_research_report_markdown(
        report_dict, cm, len(predictions), len(misclassified),
        inference_mode, temperature, evaluation_context
    )

    report_md_path = report_dir / "research_report.md"
    with report_md_path.open("w", encoding="utf-8") as f:
        f.write(research_report)

    print(f"\n✓ Evaluation reports saved to: {report_dir}")
    print(f"  - test_predictions.csv")
    print(f"  - per_class_metrics.csv")
    print(f"  - confusion_matrix.csv")
    print(f"  - misclassified_examples.csv ({len(misclassified)} examples)")
    print(f"  - metrics.json")
    print(f"  - research_report.md")


def generate_research_report_markdown(
    report_dict: dict,
    cm: np.ndarray,
    total_examples: int,
    misclassified_count: int,
    inference_mode: str,
    temperature: float,
    evaluation_context: dict[str, object] | None = None,
) -> str:
    """Generate markdown research report."""
    accuracy = report_dict.get("accuracy", 0)
    macro_precision = report_dict.get("macro avg", {}).get("precision", 0)
    macro_recall = report_dict.get("macro avg", {}).get("recall", 0)
    macro_f1 = report_dict.get("macro avg", {}).get("f1-score", 0)
    weighted_precision = report_dict.get("weighted avg", {}).get("precision", 0)
    weighted_recall = report_dict.get("weighted avg", {}).get("recall", 0)
    weighted_f1 = report_dict.get("weighted avg", {}).get("f1-score", 0)

    # Per-class metrics table
    per_class_rows = []
    for label in SENTIMENT_LABELS:
        metrics = report_dict.get(label, {})
        per_class_rows.append(
            f"| {label} | {metrics.get('precision', 0):.4f} | {metrics.get('recall', 0):.4f} | {metrics.get('f1-score', 0):.4f} | {int(metrics.get('support', 0))} |"
        )

    # Confusion matrix table
    cm_rows = ["| True / Pred | " + " | ".join(SENTIMENT_LABELS) + " |"]
    cm_rows.append("|" + "|".join(["---"] * (len(SENTIMENT_LABELS) + 1)) + "|")
    for i, label in enumerate(SENTIMENT_LABELS):
        cm_rows.append(f"| {label} | " + " | ".join(str(x) for x in cm[i]) + " |")

    evaluation_lines = ["- Evaluation Dataset: `Not specified`"]
    if evaluation_context:
        evaluation_lines = [
            f"- Evaluation Dataset: `{evaluation_context.get('source', 'unknown')}`",
            f"- Split Method: `{evaluation_context.get('method', 'unknown')}`",
            f"- Test Split: `{evaluation_context.get('test_size', 'unknown')}`",
            f"- Random Seed: `{evaluation_context.get('seed', 'unknown')}`",
        ]

    report = f"""# Research Report: OpenAI Inference Model

## 1. Experimental Setup

- Model: `OpenAI`
- Inference Mode: `{inference_mode}`
- Temperature: `{temperature}`
- Total Examples: `{total_examples}`
- Misclassified: `{misclassified_count}`
- Error Rate: `{(misclassified_count / total_examples * 100):.2f}%`
{chr(10).join(evaluation_lines)}

## 2. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | {accuracy:.4f} |
| Macro Precision | {macro_precision:.4f} |
| Macro Recall | {macro_recall:.4f} |
| Macro F1 | {macro_f1:.4f} |
| Weighted Precision | {weighted_precision:.4f} |
| Weighted Recall | {weighted_recall:.4f} |
| Weighted F1 | {weighted_f1:.4f} |

## 3. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
{chr(10).join(per_class_rows)}

## 4. Confusion Matrix

{chr(10).join(cm_rows)}

## 5. Error Analysis

- Total Misclassified: {misclassified_count}
- Error Rate: {(misclassified_count / total_examples * 100):.2f}%
- See `misclassified_examples.csv` for detailed error analysis

## 6. Saved Artifacts

- `test_predictions.csv` - All predictions with true labels and confidence
- `per_class_metrics.csv` - Per-class precision, recall, F1-score
- `confusion_matrix.csv` - Confusion matrix for error analysis
- `misclassified_examples.csv` - Examples that were incorrectly classified
- `metrics.json` - Complete metrics in JSON format
- `research_report.md` - This report
"""
    return report


def main() -> None:
    args = parse_args()
    input_path = Path(args.input_path)
    output_path = Path(args.output_path)
    compare_path = Path(args.compare_path)
    report_dir = Path(args.report_dir)
    eval_data_path = Path(args.eval_data_path)

    if not input_path.exists():
        raise FileNotFoundError(f"Input CSV not found: {input_path}")

    # Load true labels if provided for ad hoc evaluation against the raw inference input.
    true_labels_map = {}
    if args.true_labels_path:
        true_labels_path = Path(args.true_labels_path)
        if not true_labels_path.exists():
            raise FileNotFoundError(f"True labels file not found: {true_labels_path}")

        true_labels_map = load_true_labels_map(true_labels_path)
        print(f"Loaded {len(true_labels_map)} true labels from {true_labels_path}")
    elif not eval_data_path.exists():
        raise FileNotFoundError(
            f"Evaluation dataset not found: {eval_data_path}. "
            "Provide --eval-data-path or use --true-labels-path."
        )

    # Initialize OpenAI client
    api_key = os.getenv("OpenAI_API_KEY") or os.getenv("OPENAI_API_KEY")
    model_name = os.getenv("OpenAI_MODEL_NAME") or os.getenv("OPENAI_MODEL_NAME")

    if not api_key:
        raise ValueError("OpenAI API key not found in .env file. Set OpenAI_API_KEY or OPENAI_API_KEY.")
    if not model_name:
        raise ValueError("OpenAI model name not found in .env file. Set OpenAI_MODEL_NAME or OPENAI_MODEL_NAME.")

    client = OpenAI(api_key=api_key)

    csv.field_size_limit(32767)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    channel_counts: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))

    pending_rows: list[dict[str, str]] = []
    pending_texts: list[str] = []
    processed_rows = 0
    raw_predictions = []

    print(
        f"Running OpenAI inference on {input_path} with model={model_name}, "
        f"inference_mode={args.inference_mode}, batch_size={args.batch_size}"
    )

    with input_path.open("r", encoding="utf-8-sig", newline="") as input_handle:
        reader = csv.DictReader(input_handle)
        required_columns = {"channel_name", "text"}
        missing = required_columns.difference(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Input CSV is missing required columns: {sorted(missing)}")

        with output_path.open("w", encoding="utf-8-sig", newline="") as output_handle:
            writer = csv.DictWriter(
                output_handle,
                fieldnames=["channel_name", "text", "predicted"],
            )
            writer.writeheader()

            def flush_pending() -> None:
                nonlocal processed_rows
                if not pending_rows:
                    return

                predicted_labels = predict_batch(
                    client=client,
                    texts=pending_texts,
                    model_name=model_name,
                    inference_mode=args.inference_mode,
                    temperature=args.temperature,
                    max_tokens=args.max_tokens,
                )
                for row_data, predicted_label in zip(pending_rows, predicted_labels):
                    writer.writerow(
                        {
                            "channel_name": row_data["channel_name"],
                            "text": row_data["text"],
                            "predicted": predicted_label,
                        }
                    )
                    channel_counts[row_data["channel_name"]][predicted_label] += 1
                    
                    raw_predictions.append({
                        "text": row_data["text"],
                        "predicted": predicted_label,
                        "confidence": 0.0,
                    })
                    processed_rows += 1

                pending_rows.clear()
                pending_texts.clear()

                if processed_rows % PROGRESS_EVERY == 0:
                    print(f"Processed {processed_rows} comments...")

            for row in reader:
                channel_name = (row.get("channel_name") or "").strip()
                original_text = row.get("text") or ""
                cleaned_text = preprocess_text(original_text)

                if not channel_name:
                    channel_name = "Unknown"

                if not cleaned_text:
                    writer.writerow(
                        {
                            "channel_name": channel_name,
                            "text": original_text,
                            "predicted": args.empty_label,
                        }
                    )
                    channel_counts[channel_name][args.empty_label] += 1
                    raw_predictions.append({
                        "text": original_text,
                        "predicted": args.empty_label,
                        "confidence": 0.0,
                    })
                    processed_rows += 1
                    if processed_rows % PROGRESS_EVERY == 0:
                        print(f"Processed {processed_rows} comments...")
                    continue

                pending_rows.append(
                    {
                        "channel_name": channel_name,
                        "text": original_text,
                    }
                )
                pending_texts.append(cleaned_text)

                if len(pending_rows) >= args.batch_size:
                    flush_pending()

            flush_pending()

    write_compare_file(compare_path, SENTIMENT_LABELS, channel_counts)

    evaluation_predictions = None
    true_labels_list = None
    evaluation_context = None

    if true_labels_map:
        evaluation_predictions = raw_predictions
        true_labels_list = []
        for pred in raw_predictions:
            original_text = pred["text"]
            true_label = true_labels_map.get(original_text, "unknown")
            true_labels_list.append(true_label)
        evaluation_context = {
            "source": str(Path(args.true_labels_path)),
            "method": "provided_csv",
            "test_size": "custom",
            "seed": "custom",
            "split_description": "Custom true labels CSV provided by user",
        }
    else:
        evaluation_predictions, true_labels_list, evaluation_context = evaluate_test_split(
            client=client,
            model_name=model_name,
            inference_mode=args.inference_mode,
            temperature=args.temperature,
            max_tokens=args.max_tokens,
            batch_size=args.batch_size,
            eval_data_path=eval_data_path,
            eval_test_size=args.eval_test_size,
            eval_seed=args.eval_seed,
        )

    if evaluation_predictions and true_labels_list:
        generate_evaluation_report(
            report_dir,
            evaluation_predictions,
            true_labels_list,
            args.inference_mode,
            args.temperature,
            evaluation_context,
        )
    else:
        report_dir.mkdir(parents=True, exist_ok=True)
        print(f"\nReport directory created: {report_dir}")
        print("(No true labels provided - detailed metrics skipped)")

    print(f"\nProcessed {processed_rows} comments in total.")
    print(f"Saved predictions to: {output_path}")
    print(f"Saved channel comparison to: {compare_path}")


if __name__ == "__main__":
    main()
