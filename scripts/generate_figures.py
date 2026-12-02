from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from ytcomment_finetune.comparison import load_saved_result, save_model_comparison
from ytcomment_finetune.visualization import generate_visualizations


def main() -> None:
    output_dir = PROJECT_ROOT / "outputs"
    results = []
    candidate_methods = [
        ("corpus-lexicon-baseline", "Corpus Lexicon Baseline", "corpus"),
        ("openai-few-shot", "OpenAI (few-shot)", "prompting"),
        ("openai-one-shot", "OpenAI (one-shot)", "prompting"),
    ]
    transformer_dirs = [
        ("bert-base-chinese", "bert-base-chinese"),
        ("hfl__chinese-roberta-wwm-ext", "hfl/chinese-roberta-wwm-ext"),
    ]

    for folder_name, display_name, method_type in candidate_methods:
        model_dir = output_dir / folder_name
        metrics_path = model_dir / "metrics.json"
        if metrics_path.exists():
            results.append(load_saved_result(model_dir, display_name, method_type))

    for folder_name, display_name in transformer_dirs:
        model_dir = output_dir / folder_name
        ratio_dir = model_dir / "ratio_80_20"
        if (ratio_dir / "metrics.json").exists():
            results.append(load_saved_result(ratio_dir, display_name, "transformer"))
        elif (model_dir / "metrics.json").exists():
            result = load_saved_result(model_dir, display_name, "transformer")
            if abs(result["test_ratio"] - 0.2) < 1e-9:
                results.append(result)

    save_model_comparison(output_dir, results)

    generate_visualizations(output_dir, results)
    print(f"Saved figures under: {output_dir / 'figures'}")


if __name__ == "__main__":
    main()
