from __future__ import annotations

import csv
import json
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
os.environ.setdefault("MPLCONFIGDIR", str(PROJECT_ROOT / ".matplotlib"))

import matplotlib

matplotlib.use("Agg")
from matplotlib.colors import LinearSegmentedColormap
import matplotlib.pyplot as plt
import numpy as np


FIGURE_FORMATS = ("png", "pdf")
# Publication labels are separate from checkpoint identifiers and report paths.
MODEL_LABELS = {
    "Corpus Lexicon Baseline": "Baseline",
    "corpus-lexicon-baseline": "Baseline",
    "bert-base-chinese": "BERT",
    "hfl/chinese-roberta-wwm-ext": "RoBERTa",
    "hfl__chinese-roberta-wwm-ext": "RoBERTa",
}
# Shared, muted palette keeps method identities consistent across all figures.
PALETTE = {
    "navy": "#355C7D",
    "teal": "#3C817B",
    "slate": "#7B8794",
    "purple": "#806A8A",
    "bronze": "#B08A57",
}
METHOD_COLORS = {
    "Baseline": PALETTE["slate"],
    "BERT": PALETTE["navy"],
    "RoBERTa": PALETTE["teal"],
    "OpenAI (few-shot)": PALETTE["purple"],
    "OpenAI (one-shot)": PALETTE["bronze"],
}
SCORE_CMAP = LinearSegmentedColormap.from_list(
    "professional_navy", ["#F4F7FA", "#A8BDCE", "#355C7D", "#203B53"]
)
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["DejaVu Serif"],
    "font.size": 10, "axes.titlesize": 12, "axes.labelsize": 11,
    "legend.fontsize": 9, "axes.linewidth": 0.7,
    "pdf.fonttype": 42, "ps.fonttype": 42,
    "figure.constrained_layout.use": True, "savefig.facecolor": "white",
    "axes.axisbelow": True,
})


def _display_name(value: str) -> str:
    for identifier, label in MODEL_LABELS.items():
        if value == identifier or value.startswith(identifier + " ("):
            return label + value[len(identifier):].replace(" (80/20)", "")
    return value


def _directory_label(path: Path) -> str:
    if path.name.startswith("ratio_"):
        ratio = path.name.removeprefix("ratio_").replace("_", "/").replace("p", ".")
        return f"{_display_name(path.parent.name)} ({ratio})"
    return _display_name(path.name)


def _read_csv_rows(csv_path: Path) -> list[dict[str, str]]:
    with csv_path.open("r", encoding="utf-8-sig", newline="") as csv_file:
        return list(csv.DictReader(csv_file))


def _save_figure(fig: plt.Figure, output_stem: Path) -> None:
    output_stem.parent.mkdir(parents=True, exist_ok=True)
    for extension in FIGURE_FORMATS:
        fig.savefig(output_stem.with_suffix(f".{extension}"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def _style_axes(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", linestyle=":", alpha=0.35)


def plot_dataset_distribution(output_dir: Path) -> None:
    summary_path = output_dir / "dataset_summary.json"
    if not summary_path.exists():
        return

    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    label_distribution = summary["label_distribution"]
    labels = list(label_distribution["all"].keys())
    x = np.arange(len(labels))
    width = 0.25

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(x - width, [label_distribution["all"][label] for label in labels], width, label="All", color=PALETTE["navy"])
    ax.bar(x, [label_distribution["train"][label] for label in labels], width, label="Train", color=PALETTE["teal"])
    ax.bar(x + width, [label_distribution["test"][label] for label in labels], width, label="Test", color=PALETTE["bronze"])
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel("Number of Samples")
    ax.set_title("Dataset Label Distribution")
    ax.legend(frameon=False)
    _style_axes(ax)
    _save_figure(fig, output_dir / "figures" / "dataset_label_distribution")

    length_summary = summary["text_length_characters"]
    splits = ["all", "train", "test"]
    fig, ax = plt.subplots(figsize=(8, 5))
    means = [length_summary[split]["mean"] for split in splits]
    medians = [length_summary[split]["median"] for split in splits]
    x = np.arange(len(splits))
    ax.bar(x - 0.18, means, 0.36, label="Mean", color=PALETTE["navy"])
    ax.bar(x + 0.18, medians, 0.36, label="Median", color=PALETTE["slate"])
    ax.set_xticks(x)
    ax.set_xticklabels([split.capitalize() for split in splits])
    ax.set_ylabel("Characters per Comment")
    ax.set_title("Comment Length Summary")
    ax.legend(frameon=False)
    _style_axes(ax)
    _save_figure(fig, output_dir / "figures" / "comment_length_summary")


def plot_model_comparison(output_dir: Path) -> None:
    comparison_path = output_dir / "model_comparison.csv"
    if not comparison_path.exists():
        return

    rows = _read_csv_rows(comparison_path)
    if not rows:
        return
    # Keep split ratios visible: distinct experiments must not share identical labels.
    rows.sort(key=lambda row: (_display_name(row.get("base_method", row["method"])), row.get("split_ratio", "")))
    methods = [_display_name(row["method"]) for row in rows]
    colors = [METHOD_COLORS.get(_display_name(row.get("base_method", row["method"])), PALETTE["navy"]) for row in rows]
    metrics = [("accuracy", "Accuracy"), ("macro_precision", "Macro precision"),
               ("macro_recall", "Macro recall"), ("macro_f1", "Macro F1"),
               ("weighted_precision", "Weighted precision"), ("weighted_recall", "Weighted recall"),
               ("weighted_f1", "Weighted F1")]
    y = np.arange(len(rows))
    for key, title in metrics:
        fig, ax = plt.subplots(figsize=(5.5, max(2.8, len(rows) * 0.6)))
        values = [float(row[key]) for row in rows]
        ax.barh(y, values, color=colors, height=0.55)
        for position, value in enumerate(values):
            ax.text(value + 0.015, position, f"{value:.3f}", va="center", fontsize=10)
        ax.set_xlim(0, 1.08)
        ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
        ax.set_xlabel("Score")
        ax.set_title(title)
        ax.set_yticks(y, methods)
        ax.invert_yaxis()
        _style_axes(ax)
        ax.grid(False, axis="y")
        ax.grid(axis="x", linestyle=":", alpha=0.35)
        _save_figure(fig, output_dir / "figures" / f"model_comparison_{key}")
    # Retire the superseded combined panel to avoid using an outdated figure.
    for extension in FIGURE_FORMATS:
        (output_dir / "figures" / f"model_comparison_overall.{extension}").unlink(missing_ok=True)

    keys = ["accuracy", "macro_precision", "macro_recall", "macro_f1", "weighted_f1"]
    labels = ["Accuracy", "Macro\nprecision", "Macro\nrecall", "Macro F1", "Weighted F1"]
    values = np.array([[float(row[key]) for key in keys] for row in rows])
    fig, ax = plt.subplots(figsize=(8, max(3.8, len(rows) * 0.48)))
    im = ax.imshow(values, cmap=SCORE_CMAP, vmin=0, vmax=1, aspect="auto")
    ax.set_xticks(np.arange(len(keys)), labels)
    ax.set_yticks(y, methods)
    ax.tick_params(length=0)
    for i in range(len(rows)):
        for j in range(len(keys)):
            ax.text(j, i, f"{values[i, j]:.3f}", ha="center", va="center",
                    color="white" if values[i, j] > 0.6 else "black", fontsize=9)
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.colorbar(im, ax=ax, label="Score", fraction=0.035, pad=0.04)
    _save_figure(fig, output_dir / "figures" / "model_metric_profile")


def plot_per_class_comparison(output_dir: Path, results: list[dict[str, object]]) -> None:
    if not results:
        return

    method_tables = []
    all_labels: list[str] = []
    for result in results:
        metrics_path = Path(result["output_dir"]) / "per_class_metrics.csv"
        if not metrics_path.exists():
            continue
        rows = _read_csv_rows(metrics_path)
        label_to_f1 = {row["label"]: float(row["f1-score"]) for row in rows}
        all_labels = [row["label"] for row in rows]
        method_tables.append(
            (
                _display_name(result["display_name"]),
                _display_name(result.get("base_display_name", result["display_name"])),
                label_to_f1,
            )
        )

    if not method_tables or not all_labels:
        return

    x = np.arange(len(all_labels))
    width = 0.8 / len(method_tables)
    fig, ax = plt.subplots(figsize=(10, 5.5))
    for index, (method, base_method, label_to_f1) in enumerate(method_tables):
        offset = (index - (len(method_tables) - 1) / 2) * width
        values = [label_to_f1[label] for label in all_labels]
        ax.bar(
            x + offset,
            values,
            width,
            label=method,
            hatch="//" if "60/40" in method else ".." if "70/30" in method else "",
            edgecolor="white", linewidth=0.5,
            color=METHOD_COLORS.get(base_method, PALETTE["navy"]),
            alpha=0.9,
        )
    ax.set_xticks(x)
    ax.set_xticklabels([label.capitalize() for label in all_labels])
    ax.set_ylim(0, 1.0)
    ax.set_ylabel("F1 Score")
    ax.set_title("Per-Class F1 Comparison")
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=3)
    _style_axes(ax)
    _save_figure(fig, output_dir / "figures" / "per_class_f1_comparison")


def plot_confusion_matrix_figure(model_output_dir: Path) -> None:
    matrix_path = model_output_dir / "confusion_matrix.csv"
    if not matrix_path.exists():
        return

    rows = _read_csv_rows(matrix_path)
    labels = [key for key in rows[0].keys() if key != "true/pred"]
    matrix = np.array([[float(row[label]) for label in labels] for row in rows], dtype=float)
    row_sums = matrix.sum(axis=1, keepdims=True)
    normalized = np.divide(matrix, row_sums, out=np.zeros_like(matrix), where=row_sums != 0)

    fig, ax = plt.subplots(figsize=(6, 5.5))
    image = ax.imshow(normalized, cmap=SCORE_CMAP, vmin=0, vmax=1)
    ax.set_xticks(np.arange(len(labels)))
    ax.set_yticks(np.arange(len(labels)))
    ax.set_xticklabels([label.lower() for label in labels], rotation=25, ha="right")
    ax.set_yticklabels([label.lower() for label in labels])
    ax.set_xlabel("Predicted Label")
    ax.set_ylabel("True Label")
    ax.set_title(f"Normalized Confusion Matrix\n{_directory_label(model_output_dir)}")
    for i in range(len(labels)):
        for j in range(len(labels)):
            ax.text(j, i, f"{normalized[i, j]:.2f}", ha="center", va="center", fontsize=11,
                    color="white" if normalized[i, j] > 0.6 else "black")
    fig.colorbar(image, ax=ax, fraction=0.046, pad=0.04, label="Proportion within true class")
    _save_figure(fig, model_output_dir / "figures" / "confusion_matrix")


def plot_training_curves(model_output_dir: Path) -> None:
    history_path = model_output_dir / "training_history.csv"
    if not history_path.exists() or not history_path.read_text(encoding="utf-8").strip():
        return

    rows = _read_csv_rows(history_path)
    has_cross_validation_folds = any(row.get("fold") for row in rows)
    if has_cross_validation_folds:
        fold_train_loss: dict[str, list[tuple[float, float]]] = {}
        fold_eval_loss: dict[str, list[tuple[float, float]]] = {}
        fold_eval_f1: dict[str, list[tuple[float, float]]] = {}
        for row in rows:
            fold = row.get("fold")
            epoch = row.get("epoch")
            if not fold or not epoch:
                continue
            epoch_value = float(epoch)
            if row.get("loss"):
                fold_train_loss.setdefault(fold, []).append((epoch_value, float(row["loss"])))
            if row.get("eval_loss"):
                fold_eval_loss.setdefault(fold, []).append((epoch_value, float(row["eval_loss"])))
            if row.get("eval_f1_weighted"):
                fold_eval_f1.setdefault(fold, []).append((epoch_value, float(row["eval_f1_weighted"])))

        if not fold_train_loss and not fold_eval_loss:
            return

        fig, axes = plt.subplots(1, 2, figsize=(10, 4))
        fig.suptitle(_directory_label(model_output_dir))
        epoch_train_means: dict[float, list[float]] = {}
        epoch_eval_loss_means: dict[float, list[float]] = {}
        epoch_eval_f1_means: dict[float, list[float]] = {}
        for points in fold_train_loss.values():
            points.sort()
            axes[0].plot(
                [epoch for epoch, _ in points],
                [value for _, value in points],
                color=PALETTE["navy"],
                alpha=0.15,
            )
            for epoch, value in points:
                epoch_train_means.setdefault(epoch, []).append(value)
        for points in fold_eval_loss.values():
            points.sort()
            axes[0].plot(
                [epoch for epoch, _ in points],
                [value for _, value in points],
                color=PALETTE["bronze"],
                alpha=0.15,
            )
            for epoch, value in points:
                epoch_eval_loss_means.setdefault(epoch, []).append(value)
        for points in fold_eval_f1.values():
            points.sort()
            axes[1].plot(
                [epoch for epoch, _ in points],
                [value for _, value in points],
                color=PALETTE["teal"],
                alpha=0.15,
            )
            for epoch, value in points:
                epoch_eval_f1_means.setdefault(epoch, []).append(value)

        if epoch_train_means:
            ordered_epochs = sorted(epoch_train_means)
            axes[0].plot(
                ordered_epochs,
                [np.mean(epoch_train_means[epoch]) for epoch in ordered_epochs],
                marker="o",
                color=PALETTE["navy"],
                linewidth=2.5,
                label="Train loss (mean)",
            )
        if epoch_eval_loss_means:
            ordered_epochs = sorted(epoch_eval_loss_means)
            axes[0].plot(
                ordered_epochs,
                [np.mean(epoch_eval_loss_means[epoch]) for epoch in ordered_epochs],
                marker="s",
                color=PALETTE["bronze"],
                linewidth=2.5,
                label="Eval loss (mean)",
            )
        axes[0].set_xlabel("Epoch")
        axes[0].set_ylabel("Loss")
        axes[0].set_title("Cross-Validation Loss by Epoch")
        axes[0].legend(frameon=False)
        axes[0].grid(axis="y", linestyle=":", alpha=0.35)
        axes[0].spines["top"].set_visible(False)
        axes[0].spines["right"].set_visible(False)

        if epoch_eval_f1_means:
            ordered_epochs = sorted(epoch_eval_f1_means)
            axes[1].plot(
                ordered_epochs,
                [np.mean(epoch_eval_f1_means[epoch]) for epoch in ordered_epochs],
                marker="o",
                color=PALETTE["teal"],
                linewidth=2.5,
                label="Eval weighted F1 (mean)",
            )
        axes[1].set_xlabel("Epoch")
        axes[1].set_ylabel("Score")
        axes[1].set_ylim(0, 1.0)
        axes[1].set_title("Cross-Validation F1 by Epoch")
        axes[1].legend(frameon=False)
        axes[1].grid(axis="y", linestyle=":", alpha=0.35)
        axes[1].spines["top"].set_visible(False)
        axes[1].spines["right"].set_visible(False)
        _save_figure(fig, model_output_dir / "figures" / "training_curves")
        return

    epochs_train = []
    train_loss = []
    epochs_eval = []
    eval_loss = []
    eval_f1 = []
    for row in rows:
        epoch = row.get("epoch")
        if not epoch:
            continue
        epoch_value = float(epoch)
        if row.get("loss"):
            epochs_train.append(epoch_value)
            train_loss.append(float(row["loss"]))
        if row.get("eval_loss"):
            epochs_eval.append(epoch_value)
            eval_loss.append(float(row["eval_loss"]))
        if row.get("eval_f1_weighted"):
            eval_f1.append(float(row["eval_f1_weighted"]))

    if not epochs_train and not epochs_eval:
        return

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    fig.suptitle(_directory_label(model_output_dir))
    if epochs_train:
        axes[0].plot(epochs_train, train_loss, marker="o", color=PALETTE["navy"], label="Train loss")
    if epochs_eval:
        axes[0].plot(epochs_eval, eval_loss, marker="s", color=PALETTE["bronze"], label="Eval loss")
    axes[0].set_xlabel("Epoch")
    axes[0].set_ylabel("Loss")
    axes[0].set_title("Training and Evaluation Loss")
    axes[0].legend(frameon=False)
    axes[0].grid(axis="y", linestyle=":", alpha=0.35)
    axes[0].spines["top"].set_visible(False)
    axes[0].spines["right"].set_visible(False)

    if epochs_eval and eval_f1:
        usable_epochs = epochs_eval[: len(eval_f1)]
        axes[1].plot(usable_epochs, eval_f1, marker="o", color=PALETTE["teal"], label="Eval weighted F1")
    axes[1].set_xlabel("Epoch")
    axes[1].set_ylabel("Score")
    axes[1].set_ylim(0, 1.0)
    axes[1].set_title("Evaluation F1 by Epoch")
    axes[1].legend(frameon=False)
    axes[1].grid(axis="y", linestyle=":", alpha=0.35)
    axes[1].spines["top"].set_visible(False)
    axes[1].spines["right"].set_visible(False)
    _save_figure(fig, model_output_dir / "figures" / "training_curves")


def generate_visualizations(output_dir: Path, results: list[dict[str, object]]) -> None:
    plot_dataset_distribution(output_dir)
    plot_model_comparison(output_dir)
    plot_per_class_comparison(output_dir, results)
    for result in results:
        model_output_dir = Path(result["output_dir"])
        plot_confusion_matrix_figure(model_output_dir)
        if result["method_type"] == "transformer":
            plot_training_curves(model_output_dir)
