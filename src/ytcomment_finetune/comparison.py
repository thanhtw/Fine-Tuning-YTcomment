from __future__ import annotations

import csv
import json
import os
import statistics
from pathlib import Path


def metric_value(metrics: dict[str, float], primary: str, fallback: str) -> float:
    return float(metrics.get(primary, metrics.get(fallback, 0.0)))


def load_saved_result(output_dir: Path, display_name: str, method_type: str) -> dict[str, object]:
    metrics_path = output_dir / "metrics.json"
    payload = json.loads(metrics_path.read_text(encoding="utf-8"))
    dataset_summary = payload.get("dataset_summary", {})
    split_ratio = dataset_summary.get("split_ratio", {})
    train_ratio = float(split_ratio.get("train", 0.0))
    test_ratio = float(split_ratio.get("test", 0.0))
    base_display_name = payload.get("base_display_name")
    if not base_display_name:
        base_display_name = display_name.rsplit(" (", 1)[0] if method_type == "transformer" else display_name
    return {
        "display_name": display_name,
        "base_display_name": base_display_name,
        "method_type": method_type,
        "metrics": payload["metrics"],
        "output_dir": output_dir,
        "train_ratio": train_ratio,
        "test_ratio": test_ratio,
        "split_ratio_label": payload.get("split_ratio_label", f"{train_ratio:.2f}/{test_ratio:.2f}"),
    }


def save_model_comparison(output_dir: Path, results: list[dict[str, object]]) -> None:
    rows = []
    for result in results:
        metrics = result["metrics"]
        rows.append(
            {
                "method": _paper_name(str(result["display_name"])),
                "base_method": result.get("base_display_name", result["display_name"]),
                "type": result["method_type"],
                "split_ratio": result.get("split_ratio_label", ""),
                "train_ratio": round(float(result.get("train_ratio", 0.0)), 4),
                "test_ratio": round(float(result.get("test_ratio", 0.0)), 4),
                "accuracy": round(metric_value(metrics, "eval_accuracy", "accuracy"), 4),
                "macro_precision": round(metric_value(metrics, "eval_precision_macro", "precision_macro"), 4),
                "macro_recall": round(metric_value(metrics, "eval_recall_macro", "recall_macro"), 4),
                "macro_f1": round(metric_value(metrics, "eval_f1_macro", "f1_macro"), 4),
                "weighted_precision": round(
                    metric_value(metrics, "eval_precision_weighted", "precision_weighted"), 4
                ),
                "weighted_recall": round(metric_value(metrics, "eval_recall_weighted", "recall_weighted"), 4),
                "weighted_f1": round(metric_value(metrics, "eval_f1_weighted", "f1_weighted"), 4),
                "report_dir": str(result["output_dir"]),
            }
        )

    rows.sort(key=lambda item: (item["macro_f1"], item["accuracy"]), reverse=True)

    csv_path = output_dir / "model_comparison.csv"
    with csv_path.open("w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(
            csv_file,
            lineterminator="\n",
            fieldnames=[
                "method",
                "base_method",
                "type",
                "split_ratio",
                "train_ratio",
                "test_ratio",
                "accuracy",
                "macro_precision",
                "macro_recall",
                "macro_f1",
                "weighted_precision",
                "weighted_recall",
                "weighted_f1",
                "report_dir",
            ],
        )
        writer.writeheader()
        for row in rows:
            writer.writerow(row)

    best_macro = rows[0] if rows else None
    best_accuracy = max(rows, key=lambda item: item["accuracy"]) if rows else None

    markdown_lines = [
        "# Model Comparison",
        "",
        "## Summary",
        "",
    ]
    if best_macro:
        markdown_lines.append(
            f"- Best macro F1: `{best_macro['method']}` ({best_macro['macro_f1']})"
        )
    if best_accuracy:
        markdown_lines.append(
            f"- Best accuracy: `{best_accuracy['method']}` ({best_accuracy['accuracy']})"
        )
    markdown_lines.extend(
        [
            "",
            "## Comparison Table",
            "",
            "| Method | Type | Split Ratio | Accuracy | Macro Precision | Macro Recall | Macro F1 | Weighted Precision | Weighted Recall | Weighted F1 |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
    )
    for row in rows:
        markdown_lines.append(
            f"| {row['method']} | {row['type']} | {row['split_ratio']} | {row['accuracy']} | {row['macro_precision']} | "
            f"{row['macro_recall']} | {row['macro_f1']} | {row['weighted_precision']} | "
            f"{row['weighted_recall']} | {row['weighted_f1']} |"
        )

    markdown_lines.extend(
        [
            "",
            "## Report Folders",
            "",
        ]
    )
    for row in rows:
        markdown_lines.append(f"- `{row['method']}`: `{row['report_dir']}`")

    markdown_lines.extend([
        "", "## Normalized Confusion Matrices", "",
        "Rows are true labels and columns are predicted labels. Each row is normalized to sum to 1; a class with no examples is shown as zeros.",
    ])
    for result in results:
        directory = Path(result["output_dir"])
        if not (directory / "confusion_matrix.csv").exists():
            continue
        name = _paper_name(str(result["display_name"]))
        image_path = Path(os.path.relpath(directory / "figures" / "confusion_matrix.png", output_dir)).as_posix()
        markdown_lines.extend(["", f"### {name}", "", f"![Normalized confusion matrix for {name}](<{image_path}>)"])

    (output_dir / "model_comparison.md").write_text("\n".join(markdown_lines), encoding="utf-8")
    save_publication_details(output_dir, results)


def _paper_name(name: str) -> str:
    for raw, short in (("Corpus Lexicon Baseline", "Baseline"),
                       ("bert-base-chinese", "BERT"),
                       ("hfl/chinese-roberta-wwm-ext", "RoBERTa")):
        name = name.replace(raw, short)
    return name.replace(" (80/20)", "")


def save_publication_details(output_dir: Path, results: list[dict[str, object]]) -> None:
    """Describe saved evidence without mixing pooled F1 and mean split F1."""
    metrics = {
        "accuracy": "accuracy", "macro_precision": "precision_macro",
        "macro_recall": "recall_macro", "macro_f1": "f1_macro",
        "weighted_precision": "precision_weighted", "weighted_recall": "recall_weighted",
        "weighted_f1": "f1_weighted",
    }
    detailed, classes = [], []
    lines = ["", "## Metric definitions", "",
             "For class c, precision = TP/(TP+FP), recall = TP/(TP+FN), and F1 = 2PR/(P+R).",
             "Macro F1 is the unweighted mean of class F1 scores. Weighted F1 is sum(n_c/N * F1_c), where n_c is the true class support.",
             "Weighted F1 emphasizes frequent classes; macro F1 gives each sentiment equal weight. Accuracy is the fraction of correct predictions.",
             "", "## Repeated-split statistics", "",
             "The main comparison CSV reports metrics calculated from pooled predictions across transformer splits. Nonlinear pooled F1 can differ from the mean split F1 below.",
             "Standard deviations below are sample standard deviations (ddof=1) across saved splits. A single evaluation has no estimated standard deviation (N/A).",
             "Repeated stratified 80/20 splits overlap and are not disjoint 10-fold cross-validation. No independent-sample confidence intervals or significance claims are made.", "",
             "| Method | Runs | Accuracy (mean ± SD) | Macro F1 (mean ± SD) | Weighted F1 (mean ± SD) |",
             "| --- | ---: | ---: | ---: | ---: |"]
    settings = []
    for result in results:
        directory = Path(result["output_dir"])
        payload = json.loads((directory / "metrics.json").read_text(encoding="utf-8"))
        name = _paper_name(str(result["display_name"]))
        cv_path = directory / "cross_validation_metrics.csv"
        folds = []
        if cv_path.exists():
            with cv_path.open(encoding="utf-8-sig", newline="") as f:
                folds = list(csv.DictReader(f))
        record = {"method": name, "checkpoint_identifier": result.get("base_display_name", result["display_name"]),
                  "split_ratio": result.get("split_ratio_label", ""), "evaluation_runs": len(folds) or 1,
                  "usable_examples": payload.get("dataset_summary", {}).get("total_examples", ""),
                  "train_size_per_run": payload.get("train_size", ""), "test_size_per_run": payload.get("test_size", "")}
        for short, raw in metrics.items():
            pooled = metric_value(result["metrics"], "eval_" + raw, raw)
            values = [float(row["eval_" + raw]) for row in folds if row.get("eval_" + raw)]
            record[short + "_pooled"] = pooled
            record[short + "_mean"] = statistics.mean(values) if values else pooled
            record[short + "_sd"] = statistics.stdev(values) if len(values) > 1 else ""
        detailed.append(record)
        def formatted(key):
            sd = record[key + "_sd"]
            return f"{record[key + '_mean']:.4f} ± {sd:.4f}" if sd != "" else f"{record[key + '_mean']:.4f} (SD N/A)"
        lines.append(f"| {name} | {record['evaluation_runs']} | {formatted('accuracy')} | {formatted('macro_f1')} | {formatted('weighted_f1')} |")
        config = payload.get("config", {})
        fields = ["data_path", "max_length", "batch_size", "epochs", "learning_rate", "weight_decay", "seed", "save_model_artifacts", "corpus_positive_threshold", "corpus_negative_threshold"]
        settings.extend(["", f"### {name}", "", f"- Usable examples: {record['usable_examples']}; train/test per run: {record['train_size_per_run']}/{record['test_size_per_run']}.",
                         f"- Class distribution: {json.dumps(payload.get('dataset_summary', {}).get('label_distribution', {}).get('all', {}), sort_keys=True)}.",
                         f"- Saved split seeds: {', '.join(str(row.get('seed', 'not recorded')) for row in folds) or 'see saved configuration'}."])
        settings.extend(f"- {key}: `{config[key]}`" for key in fields if key in config)
        class_path = directory / "per_class_metrics.csv"
        if class_path.exists():
            with class_path.open(encoding="utf-8-sig", newline="") as f:
                for row in csv.DictReader(f):
                    classes.append({"method": name, **row})
    for filename, records in (("model_comparison_detailed.csv", detailed), ("model_comparison_per_class.csv", classes)):
        if records:
            with (output_dir / filename).open("w", encoding="utf-8-sig", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=list(records[0]), lineterminator="\n")
                writer.writeheader()
                writer.writerows(records)
    lines.extend(["", "## Per-class results", "",
                  "Transformer supports count evaluation appearances across repeated splits, not distinct comments.", "",
                  "| Method | Class | Precision | Recall | F1 | Evaluation appearances |",
                  "| --- | --- | ---: | ---: | ---: | ---: |"])
    for row in classes:
        lines.append(f"| {row['method']} | {row['label']} | {float(row['precision']):.4f} | {float(row['recall']):.4f} | {float(row['f1-score']):.4f} | {float(row['support']):g} |")
    lines.extend(["", "## Saved experimental settings", *settings,
                  "", "## Interpretation and publication limitations", "",
                  "The lexicon baseline has a single held-out evaluation, while transformers have repeated-split evaluations; their uncertainty estimates are not directly comparable. Evaluate the baseline on the same repeated splits before making paired statistical comparisons.",
                  "When saved model artifacts are enabled, the pipeline selects the best checkpoint by weighted F1 on the same split used for reported evaluation. These results therefore involve model selection on the evaluation set; an untouched test set or nested validation is needed for unbiased final testing.",
                  "The report records saved settings rather than the current .env. Report hardware, library versions, annotation procedure/agreement, sampling and deduplication, and potential video/channel leakage separately; these are not established by these files.",
                  "No statistical significance or publication readiness is implied by formatting. See each method's confusion matrix and misclassified examples for error analysis.",
                  "", "## Figure captions", "",
                  "Separate model_comparison_<metric>.pdf/png files show pooled evaluation metrics on the 80/20 setting (score range 0–1). No error bars are shown because split-level variability and pooled metrics are different summaries. Repeated-split means and SDs are given above."])
    report = output_dir / "model_comparison.md"
    with report.open("a", encoding="utf-8") as f:
        f.write("\n" + "\n".join(lines) + "\n")
