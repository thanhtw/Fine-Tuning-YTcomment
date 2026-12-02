from __future__ import annotations

import json
import random
from dataclasses import asdict
from pathlib import Path
from statistics import mean, pstdev

import numpy as np
from sklearn.metrics import accuracy_score, classification_report, precision_recall_fscore_support
from transformers import (
    AutoModelForSequenceClassification,
    AutoTokenizer,
    DataCollatorWithPadding,
    Trainer,
    TrainingArguments,
    set_seed,
)

from ytcomment_finetune.comparison import save_model_comparison
from ytcomment_finetune.config import AppConfig
from ytcomment_finetune.data import build_cross_validation_splits, build_dataset, build_label_encoder, load_examples
from ytcomment_finetune.lexicon import run_corpus_baseline
from ytcomment_finetune.openai_prompting import run_openai_prompting
from ytcomment_finetune.reporting import (
    build_dataset_summary,
    count_label_ids,
    format_split_ratio_label,
    save_report,
    slugify_split_ratio,
    slugify_model_name,
    summarize_numeric,
)
from ytcomment_finetune.visualization import generate_visualizations


CORE_CV_METRIC_KEYS = [
    "eval_loss",
    "eval_accuracy",
    "eval_precision_macro",
    "eval_recall_macro",
    "eval_f1_macro",
    "eval_precision_weighted",
    "eval_recall_weighted",
    "eval_f1_weighted",
]


def tokenize_dataset(dataset, tokenizer, max_length: int):
    def tokenize_batch(batch):
        return tokenizer(batch["text"], truncation=True, max_length=max_length)

    tokenized = dataset.map(tokenize_batch, batched=True, desc="Tokenizing text")
    return tokenized.remove_columns(["text"])


def compute_metrics_factory(id_to_label: dict[int, str]):
    def compute_metrics(eval_pred):
        logits, labels = eval_pred
        predictions = np.argmax(logits, axis=-1)
        return compute_prediction_metrics(labels.tolist(), predictions.tolist(), id_to_label)

    return compute_metrics


def softmax(logits: np.ndarray) -> np.ndarray:
    shifted = logits - np.max(logits, axis=1, keepdims=True)
    exp_values = np.exp(shifted)
    return exp_values / np.sum(exp_values, axis=1, keepdims=True)


def compute_prediction_metrics(
    true_ids: list[int],
    pred_ids: list[int],
    id_to_label: dict[int, str],
) -> dict[str, float]:
    ordered_labels = [id_to_label[idx] for idx in sorted(id_to_label)]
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
        labels=list(range(len(ordered_labels))),
        target_names=ordered_labels,
        zero_division=0,
        output_dict=True,
    )
    return {
        "accuracy": accuracy,
        "precision_weighted": precision,
        "recall_weighted": recall,
        "f1_weighted": f1,
        "precision_macro": macro_precision,
        "recall_macro": macro_recall,
        "f1_macro": macro_f1,
        "support_total": report["macro avg"]["support"],
    }


def serialize_numeric_values(payload: dict[str, object]) -> dict[str, object]:
    serialized: dict[str, object] = {}
    for key, value in payload.items():
        if isinstance(value, (np.floating, np.integer)):
            serialized[key] = float(value)
        else:
            serialized[key] = value
    return serialized


def average_label_distribution(label_groups: list[list[int]], id_to_label: dict[int, str]) -> dict[str, float]:
    if not label_groups:
        return {label: 0.0 for label in id_to_label.values()}

    totals = {label: 0 for label in id_to_label.values()}
    for label_ids in label_groups:
        for label_id in label_ids:
            totals[id_to_label[label_id]] += 1
    return {
        label: round(count / len(label_groups), 4)
        for label, count in totals.items()
    }


def summarize_fold_metrics(fold_metrics: list[dict[str, object]]) -> tuple[dict[str, float], dict[str, float]]:
    metric_means: dict[str, float] = {}
    metric_stds: dict[str, float] = {}
    for key in CORE_CV_METRIC_KEYS:
        values = [float(row[key]) for row in fold_metrics if row.get(key) is not None]
        if not values:
            continue
        metric_means[key] = round(mean(values), 6)
        metric_stds[key] = round(pstdev(values), 6) if len(values) > 1 else 0.0
    return metric_means, metric_stds


def best_eval_metric_from_history(training_history: list[dict[str, object]], metric_key: str) -> float | None:
    metric_values = [float(row[metric_key]) for row in training_history if row.get(metric_key) is not None]
    if not metric_values:
        return None
    return max(metric_values)


def build_cross_validation_dataset_summary(examples, label_encoder, folds):
    all_texts = [example["text"] for example in examples]
    all_label_ids = [label_encoder.label_to_id[example["label"]] for example in examples]
    train_sizes = [len(fold["train"]) for fold in folds]
    eval_sizes = [len(fold["test"]) for fold in folds]
    train_texts = [text for fold in folds for text in fold["train"]["text"]]
    eval_texts = [text for fold in folds for text in fold["test"]["text"]]
    train_label_groups = [list(fold["train"]["labels"]) for fold in folds]
    eval_label_groups = [list(fold["test"]["labels"]) for fold in folds]
    return {
        "total_examples": len(all_texts),
        "train_size": round(mean(train_sizes), 4),
        "test_size": round(mean(eval_sizes), 4),
        "split_ratio": {
            "train": round(mean(train_sizes) / len(all_texts), 4) if all_texts else 0.0,
            "test": round(mean(eval_sizes) / len(all_texts), 4) if all_texts else 0.0,
        },
        "label_distribution": {
            "all": count_label_ids(all_label_ids, label_encoder.id_to_label),
            "train": average_label_distribution(train_label_groups, label_encoder.id_to_label),
            "test": average_label_distribution(eval_label_groups, label_encoder.id_to_label),
        },
        "text_length_characters": {
            "all": summarize_numeric([len(text) for text in all_texts]),
            "train": summarize_numeric([len(text) for text in train_texts]),
            "test": summarize_numeric([len(text) for text in eval_texts]),
        },
    }


def build_result_row(
    display_name: str,
    method_type: str,
    metrics: dict[str, float],
    output_dir: Path,
    test_size: float,
    base_display_name: str | None = None,
) -> dict[str, object]:
    return {
        "display_name": display_name,
        "base_display_name": base_display_name or display_name,
        "method_type": method_type,
        "metrics": metrics,
        "output_dir": output_dir,
        "train_ratio": round(1 - test_size, 4),
        "test_ratio": round(test_size, 4),
        "split_ratio_label": format_split_ratio_label(test_size),
    }


def prepare_training_run(config: AppConfig):
    random.seed(config.seed)
    np.random.seed(config.seed)
    set_seed(config.seed)

    examples = load_examples(str(config.data_path))
    label_encoder = build_label_encoder(examples)
    dataset = build_dataset(examples, label_encoder, config.test_size, config.seed)
    dataset_summary = build_dataset_summary(
        all_texts=[example["text"] for example in examples],
        train_texts=dataset["train"]["text"],
        test_texts=dataset["test"]["text"],
        all_label_ids=[label_encoder.label_to_id[example["label"]] for example in examples],
        train_label_ids=dataset["train"]["labels"],
        test_label_ids=dataset["test"]["labels"],
        id_to_label=label_encoder.id_to_label,
    )

    config.output_dir.mkdir(parents=True, exist_ok=True)
    (config.output_dir / "label_mapping.json").write_text(
        json.dumps(label_encoder.label_to_id, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (config.output_dir / "dataset_summary.json").write_text(
        json.dumps(dataset_summary, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"Loaded {len(examples)} usable rows from {config.data_path}")
    print(f"Train size: {len(dataset['train'])}, Test size: {len(dataset['test'])}")
    print(f"Labels: {label_encoder.label_to_id}")
    return examples, dataset, label_encoder, dataset_summary


def fine_tune_model(model_name: str, examples, label_encoder, config: AppConfig) -> list[dict[str, object]]:
    print(f"\nStarting transformer evaluation for: {model_name}")
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model_output_dir = config.output_dir / slugify_model_name(model_name)
    model_output_dir.mkdir(parents=True, exist_ok=True)
    config_summary = {
        key: str(value) if isinstance(value, Path) else value
        for key, value in asdict(config).items()
    }
    ratio_results: list[dict[str, object]] = []

    for ratio_index, test_size in enumerate(config.test_sizes, start=1):
        split_ratio_label = format_split_ratio_label(test_size)
        validation_description = (
            f"{config.cross_validation_folds}-fold stratified cross-validation"
            if abs(test_size - (1 / config.cross_validation_folds)) < 1e-9
            else f"{config.cross_validation_folds} repeated stratified train/test splits"
        )
        print(
            f"  Ratio {ratio_index}/{len(config.test_sizes)}: {split_ratio_label} "
            f"using {validation_description}"
        )
        folds = build_cross_validation_splits(
            examples=examples,
            label_encoder=label_encoder,
            num_folds=config.cross_validation_folds,
            seed=config.seed,
            test_size=test_size,
        )
        ratio_output_dir = model_output_dir / slugify_split_ratio(test_size)
        ratio_output_dir.mkdir(parents=True, exist_ok=True)
        combined_history: list[dict[str, object]] = []
        all_test_texts: list[str] = []
        all_true_ids: list[int] = []
        all_pred_ids: list[int] = []
        all_confidences: list[float] = []
        all_fold_ids: list[int] = []
        train_token_lengths: list[int] = []
        eval_token_lengths: list[int] = []
        fold_metrics: list[dict[str, object]] = []
        train_label_groups: list[list[int]] = []
        eval_label_groups: list[list[int]] = []

        for fold_index, dataset in enumerate(folds, start=1):
            print(
                f"    Fold {fold_index}/{config.cross_validation_folds}: "
                f"train={len(dataset['train'])}, eval={len(dataset['test'])}"
            )
            fold_seed = config.seed + ratio_index * 1000 + fold_index
            set_seed(fold_seed)
            tokenized_dataset = tokenize_dataset(dataset, tokenizer, config.max_length)
            train_token_lengths.extend(len(ids) for ids in tokenized_dataset["train"]["input_ids"])
            eval_token_lengths.extend(len(ids) for ids in tokenized_dataset["test"]["input_ids"])
            train_label_groups.append(list(dataset["train"]["labels"]))
            eval_label_groups.append(list(dataset["test"]["labels"]))

            model = AutoModelForSequenceClassification.from_pretrained(
                model_name,
                num_labels=len(label_encoder.label_to_id),
                id2label=label_encoder.id_to_label,
                label2id=label_encoder.label_to_id,
            )

            fold_output_dir = ratio_output_dir / f"fold_{fold_index:02d}"
            fold_output_dir.mkdir(parents=True, exist_ok=True)
            training_args = TrainingArguments(
                output_dir=str(fold_output_dir / "checkpoints"),
                overwrite_output_dir=True,
                num_train_epochs=config.epochs,
                per_device_train_batch_size=config.batch_size,
                per_device_eval_batch_size=config.batch_size,
                learning_rate=config.learning_rate,
                weight_decay=config.weight_decay,
                evaluation_strategy="epoch",
                save_strategy="epoch" if config.save_model_artifacts else "no",
                logging_strategy="epoch",
                load_best_model_at_end=config.save_model_artifacts,
                metric_for_best_model="f1_weighted",
                greater_is_better=True,
                report_to="none",
                save_total_limit=2,
                seed=fold_seed,
            )

            trainer = Trainer(
                model=model,
                args=training_args,
                train_dataset=tokenized_dataset["train"],
                eval_dataset=tokenized_dataset["test"],
                tokenizer=tokenizer,
                data_collator=DataCollatorWithPadding(tokenizer=tokenizer),
                compute_metrics=compute_metrics_factory(label_encoder.id_to_label),
            )

            trainer.train()
            metrics = serialize_numeric_values(trainer.evaluate())
            predictions = trainer.predict(tokenized_dataset["test"])
            probabilities = softmax(predictions.predictions)
            pred_ids = np.argmax(predictions.predictions, axis=-1).tolist()
            confidences = np.max(probabilities, axis=-1).tolist()
            true_ids = predictions.label_ids.tolist()
            test_texts = dataset["test"]["text"]
            fold_history = []
            for row in trainer.state.log_history:
                fold_row = serialize_numeric_values(dict(row))
                fold_row["fold"] = fold_index
                fold_row["split_ratio"] = split_ratio_label
                fold_history.append(fold_row)
            combined_history.extend(fold_history)

            if config.save_model_artifacts:
                trainer.save_model(str(fold_output_dir / "model"))
                tokenizer.save_pretrained(str(fold_output_dir / "model"))

            best_checkpoint = trainer.state.best_model_checkpoint if config.save_model_artifacts else None
            best_metric = (
                trainer.state.best_metric
                if config.save_model_artifacts
                else best_eval_metric_from_history(fold_history, "eval_f1_weighted")
            )

            fold_dataset_summary = build_dataset_summary(
                all_texts=[example["text"] for example in examples],
                train_texts=dataset["train"]["text"],
                test_texts=test_texts,
                all_label_ids=[label_encoder.label_to_id[example["label"]] for example in examples],
                train_label_ids=dataset["train"]["labels"],
                test_label_ids=true_ids,
                id_to_label=label_encoder.id_to_label,
            )
            fold_token_length_summary = {
                "train": summarize_numeric([len(ids) for ids in tokenized_dataset["train"]["input_ids"]]),
                "test": summarize_numeric([len(ids) for ids in tokenized_dataset["test"]["input_ids"]]),
            }
            save_report(
                output_dir=fold_output_dir,
                model_name=(
                    f"{model_name} ({split_ratio_label}, "
                    f"fold {fold_index}/{config.cross_validation_folds})"
                ),
                test_texts=test_texts,
                true_ids=true_ids,
                pred_ids=pred_ids,
                confidences=confidences,
                id_to_label=label_encoder.id_to_label,
                metrics=metrics,
                dataset_summary=fold_dataset_summary,
                config_summary=config_summary,
                token_length_summary=fold_token_length_summary,
                training_history=fold_history,
                best_checkpoint=best_checkpoint,
                best_metric=best_metric,
            )

            fold_metric_row = {
                "fold": fold_index,
                "split_ratio": split_ratio_label,
                "seed": fold_seed,
                "train_size": len(dataset["train"]),
                "eval_size": len(dataset["test"]),
                "best_checkpoint": best_checkpoint,
                "best_metric": best_metric,
            }
            fold_metric_row.update(metrics)
            fold_metrics.append(serialize_numeric_values(fold_metric_row))

            all_test_texts.extend(test_texts)
            all_true_ids.extend(true_ids)
            all_pred_ids.extend(pred_ids)
            all_confidences.extend(confidences)
            all_fold_ids.extend([fold_index] * len(test_texts))

        aggregate_metrics = {
            f"eval_{key}": value
            for key, value in compute_prediction_metrics(
                all_true_ids,
                all_pred_ids,
                label_encoder.id_to_label,
            ).items()
        }
        metric_means, metric_stds = summarize_fold_metrics(fold_metrics)
        cross_validation_summary = {
            "num_folds": config.cross_validation_folds,
            "validation_description": validation_description,
            "split_ratio_label": split_ratio_label,
            "average_train_size": round(mean(len(fold["train"]) for fold in folds), 4),
            "average_eval_size": round(mean(len(fold["test"]) for fold in folds), 4),
            "average_train_label_distribution": average_label_distribution(
                train_label_groups,
                label_encoder.id_to_label,
            ),
            "average_eval_label_distribution": average_label_distribution(
                eval_label_groups,
                label_encoder.id_to_label,
            ),
            "metric_means": metric_means,
            "metric_stds": metric_stds,
            "folds": fold_metrics,
        }
        token_length_summary = {
            "train": summarize_numeric(train_token_lengths),
            "test": summarize_numeric(eval_token_lengths),
        }
        aggregate_dataset_summary = build_cross_validation_dataset_summary(examples, label_encoder, folds)
        best_fold = max(
            fold_metrics,
            key=lambda row: float(row.get("best_metric") if row.get("best_metric") is not None else -1.0),
            default=None,
        )
        save_report(
            output_dir=ratio_output_dir,
            model_name=f"{model_name} ({split_ratio_label})",
            test_texts=all_test_texts,
            true_ids=all_true_ids,
            pred_ids=all_pred_ids,
            confidences=all_confidences,
            id_to_label=label_encoder.id_to_label,
            metrics=aggregate_metrics,
            dataset_summary=aggregate_dataset_summary,
            config_summary=config_summary,
            token_length_summary=token_length_summary,
            training_history=combined_history,
            best_checkpoint=best_fold.get("best_checkpoint") if best_fold else None,
            best_metric=best_fold.get("best_metric") if best_fold else None,
            fold_ids=all_fold_ids,
            cross_validation_summary=cross_validation_summary,
        )
        ratio_results.append(
            build_result_row(
                display_name=f"{model_name} ({split_ratio_label})",
                base_display_name=model_name,
                method_type="transformer",
                metrics=aggregate_metrics,
                output_dir=ratio_output_dir,
                test_size=test_size,
            )
        )

    return ratio_results


def run_training(config: AppConfig) -> None:
    examples, dataset, label_encoder, dataset_summary = prepare_training_run(config)
    baseline_result = run_corpus_baseline(dataset, label_encoder, dataset_summary, config)
    experiment_results = [
        build_result_row(
            display_name=baseline_result["display_name"],
            method_type=baseline_result["method_type"],
            metrics=baseline_result["metrics"],
            output_dir=baseline_result["output_dir"],
            test_size=config.test_size,
        )
    ]
    for inference_mode in config.openai_inference_modes:
        prompting_result = run_openai_prompting(
            dataset=dataset,
            label_encoder=label_encoder,
            dataset_summary=dataset_summary,
            config=config,
            inference_mode=inference_mode,
        )
        experiment_results.append(
            build_result_row(
                display_name=prompting_result["display_name"],
                method_type=prompting_result["method_type"],
                metrics=prompting_result["metrics"],
                output_dir=prompting_result["output_dir"],
                test_size=config.test_size,
            )
        )
    for model_name in config.models:
        experiment_results.extend(fine_tune_model(model_name, examples, label_encoder, config))
    print("Generating comparison reports for all completed methods...", flush=True)
    save_model_comparison(config.output_dir, experiment_results)
    print("Generating comparison charts, confusion matrices, and training figures...", flush=True)
    generate_visualizations(config.output_dir, experiment_results)
