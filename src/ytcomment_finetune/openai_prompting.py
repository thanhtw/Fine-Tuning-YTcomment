from __future__ import annotations

import os
import time
from dataclasses import asdict
from pathlib import Path

from sklearn.metrics import accuracy_score, classification_report, precision_recall_fscore_support

from ytcomment_finetune.config import AppConfig
from ytcomment_finetune.reporting import save_report, slugify_model_name, summarize_numeric


SENTIMENT_LABELS = ("negative", "neutral", "positive")
FEW_SHOT_EXAMPLES = [
    {
        "text": "这个视频太棒了，我很喜欢！",
        "sentiment": "positive",
        "explanation": "Clearly expresses praise and enjoyment.",
    },
    {
        "text": "内容很差，浪费时间。",
        "sentiment": "negative",
        "explanation": "Clearly expresses dissatisfaction and criticism.",
    },
    {
        "text": "这是一个视频。",
        "sentiment": "neutral",
        "explanation": "Descriptive statement without a clear emotional tone.",
    },
]
ONE_SHOT_EXAMPLE = {
    "text": "非常感谢分享这个有用的内容",
    "sentiment": "positive",
    "explanation": "Expresses gratitude and a favorable opinion.",
}


def build_system_prompt() -> str:
    return """You are a sentiment analysis expert for Chinese YouTube comments.
Classify each comment as positive, negative, or neutral.

Guidelines:
- Positive: praise, appreciation, satisfaction, excitement, support
- Negative: criticism, disappointment, anger, disapproval
- Neutral: factual, descriptive, or no clear emotional tone

Respond with only the sentiment label and one brief explanation."""


def build_few_shot_prompt(text: str) -> str:
    examples_text = "\n".join(
        [
            f"Example {index + 1}:\n"
            f"Text: {example['text']}\n"
            f"Sentiment: {example['sentiment']}\n"
            f"Explanation: {example['explanation']}\n"
            for index, example in enumerate(FEW_SHOT_EXAMPLES)
        ]
    )
    return f"""Based on the following examples, classify the sentiment of the given comment.

{examples_text}

Now classify this comment:
Text: {text}

Respond with the sentiment label (positive, negative, or neutral) and a brief explanation."""


def build_one_shot_prompt(text: str) -> str:
    return f"""Here is one example of sentiment classification:

Example:
Text: {ONE_SHOT_EXAMPLE['text']}
Sentiment: {ONE_SHOT_EXAMPLE['sentiment']}
Explanation: {ONE_SHOT_EXAMPLE['explanation']}

Now classify this comment:
Text: {text}

Respond with the sentiment label (positive, negative, or neutral) and a brief explanation."""


def extract_sentiment_from_response(response_text: str) -> str:
    response_lower = response_text.lower().strip()
    for label in SENTIMENT_LABELS:
        if label in response_lower:
            return label
    return "neutral"


def _supports_request_fallback(error: Exception) -> bool:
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


def _create_chat_completion(client, model_name: str, messages: list[dict[str, str]], temperature: float, max_tokens: int):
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
        except Exception as error:  # Keep this broad to support multiple SDK versions.
            last_error = error
            if not _supports_request_fallback(error):
                raise

    if last_error is not None:
        raise last_error

    raise RuntimeError("Unable to create OpenAI chat completion.")


def _extract_message_text(message) -> str:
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


def _build_user_prompt(text: str, inference_mode: str) -> str:
    if inference_mode == "few-shot":
        return build_few_shot_prompt(text)
    return build_one_shot_prompt(text)


def _prediction_to_label_id(predicted_label: str, label_to_id: dict[str, int]) -> int:
    normalized_labels = {label.lower(): label_id for label, label_id in label_to_id.items()}
    if predicted_label in normalized_labels:
        return normalized_labels[predicted_label]
    if "neutral" in normalized_labels:
        return normalized_labels["neutral"]
    return next(iter(label_to_id.values()))


def _predict_labels(
    client,
    model_name: str,
    texts: list[str],
    inference_mode: str,
    temperature: float,
    max_tokens: int,
) -> list[str]:
    predictions: list[str] = []
    system_prompt = build_system_prompt()
    total = len(texts)
    started_at = time.monotonic()
    failures = 0

    for index, text in enumerate(texts, start=1):
        print(
            f"OpenAI {inference_mode}: requesting comment {index}/{total} "
            "(waiting for API response)...",
            flush=True,
        )
        try:
            message = _create_chat_completion(
                client=client,
                model_name=model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": _build_user_prompt(text, inference_mode)},
                ],
                temperature=temperature,
                max_tokens=max_tokens,
            )
            response_text = _extract_message_text(message)
            predictions.append(extract_sentiment_from_response(response_text))
        except Exception as error:
            failures += 1
            print(f"OpenAI {inference_mode} inference failed on sample {index}: {error}", flush=True)
            predictions.append("neutral")

        elapsed = time.monotonic() - started_at
        remaining = elapsed / index * (total - index)
        print(
            f"OpenAI {inference_mode}: completed {index}/{total} "
            f"({index / total:.1%}) | elapsed {elapsed:.0f}s | "
            f"ETA {remaining:.0f}s | failed {failures}",
            flush=True,
        )

    return predictions


def run_openai_prompting(
    dataset,
    label_encoder,
    dataset_summary: dict[str, object],
    config: AppConfig,
    inference_mode: str,
) -> dict[str, object]:
    try:
        from openai import OpenAI
    except ImportError as exc:
        raise ImportError(
            "The `openai` package is required for one-shot/few-shot evaluation. "
            "Install it with `pip install openai`."
        ) from exc

    api_key = os.getenv("OpenAI_API_KEY") or os.getenv("OPENAI_API_KEY")
    model_name = config.openai_model_name or os.getenv("OpenAI_MODEL_NAME") or os.getenv("OPENAI_MODEL_NAME")
    if not api_key:
        raise ValueError("OpenAI API key not found in .env file. Set OpenAI_API_KEY or OPENAI_API_KEY.")
    if not model_name:
        raise ValueError("OpenAI model name not found in .env file. Set OpenAI_MODEL_NAME or OPENAI_MODEL_NAME.")

    client = OpenAI(api_key=api_key)
    test_texts = dataset["test"]["text"]
    true_ids = dataset["test"]["labels"]

    print(f"\nStarting OpenAI prompt-based evaluation: {inference_mode} using {model_name}", flush=True)
    predicted_labels = _predict_labels(
        client=client,
        model_name=model_name,
        texts=test_texts,
        inference_mode=inference_mode,
        temperature=config.openai_temperature,
        max_tokens=config.openai_max_tokens,
    )

    pred_ids = [
        _prediction_to_label_id(predicted_label, label_encoder.label_to_id)
        for predicted_label in predicted_labels
    ]
    confidences = [0.0] * len(pred_ids)

    precision, recall, f1, _ = precision_recall_fscore_support(
        true_ids, pred_ids, average="weighted", zero_division=0
    )
    macro_precision, macro_recall, macro_f1, _ = precision_recall_fscore_support(
        true_ids, pred_ids, average="macro", zero_division=0
    )
    accuracy = accuracy_score(true_ids, pred_ids)
    report = classification_report(
        true_ids,
        pred_ids,
        labels=list(range(len(label_encoder.id_to_label))),
        target_names=[label_encoder.id_to_label[idx] for idx in sorted(label_encoder.id_to_label)],
        zero_division=0,
        output_dict=True,
    )
    metrics = {
        "accuracy": accuracy,
        "precision_weighted": precision,
        "recall_weighted": recall,
        "f1_weighted": f1,
        "precision_macro": macro_precision,
        "recall_macro": macro_recall,
        "f1_macro": macro_f1,
        "support_total": report["macro avg"]["support"],
    }

    output_dir = config.output_dir / slugify_model_name(f"openai-{inference_mode}")
    output_dir.mkdir(parents=True, exist_ok=True)

    prompt_example_count = len(FEW_SHOT_EXAMPLES) if inference_mode == "few-shot" else 1
    token_length_summary = {
        "train": {"count": len(dataset["train"]), "note": "No local fine-tuning stage for OpenAI prompt inference."},
        "test": {
            "characters": summarize_numeric([len(text) for text in test_texts]),
            "prompt_example_count": prompt_example_count,
        },
    }
    config_summary = {
        key: str(value) if isinstance(value, Path) else value
        for key, value in asdict(config).items()
    }

    save_report(
        output_dir=output_dir,
        model_name=f"OpenAI ({inference_mode})",
        test_texts=test_texts,
        true_ids=true_ids,
        pred_ids=pred_ids,
        confidences=confidences,
        id_to_label=label_encoder.id_to_label,
        metrics=metrics,
        dataset_summary=dataset_summary,
        config_summary=config_summary,
        token_length_summary=token_length_summary,
        training_history=[],
        best_checkpoint=None,
        best_metric=None,
    )
    return {
        "display_name": f"OpenAI ({inference_mode})",
        "method_type": "prompting",
        "metrics": metrics,
        "output_dir": output_dir,
    }
