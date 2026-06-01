from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from ytcomment_finetune.comparison import load_saved_result
from ytcomment_finetune.visualization import generate_visualizations


def main() -> None:
    output_dir = PROJECT_ROOT / "outputs"
    results = []
    candidate_methods = [
        ("corpus-lexicon-baseline", "Corpus Lexicon Baseline", "corpus"),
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
        ratio_dirs = sorted(path for path in model_dir.glob("ratio_*") if path.is_dir())
        if ratio_dirs:
            for ratio_dir in ratio_dirs:
                metrics_path = ratio_dir / "metrics.json"
                if not metrics_path.exists():
                    continue
                ratio_label = ratio_dir.name.removeprefix("ratio_").replace("_", "/").replace("p", ".")
                results.append(
                    load_saved_result(
                        ratio_dir,
                        f"{display_name} ({ratio_label})",
                        "transformer",
                    )
                )
            continue

        metrics_path = model_dir / "metrics.json"
        if metrics_path.exists():
            results.append(load_saved_result(model_dir, display_name, "transformer"))

    generate_visualizations(output_dir, results)
    print(f"Saved figures under: {output_dir / 'figures'}")


if __name__ == "__main__":
    main()
