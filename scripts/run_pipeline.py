"""Run every sentiment method, comparison reports, and figures in one command."""

from pathlib import Path
import os
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from ytcomment_finetune.config import load_config


def main(argv=None) -> None:
    arguments = list(sys.argv[1:] if argv is None else argv)
    if "--skip-openai" in arguments:
        raise SystemExit("This pipeline includes GPT. Use scripts/train.py to run without GPT.")
    if not any(arg.split("=", 1)[0] == "--models" for arg in arguments):
        arguments.extend(["--models", "bert-base-chinese", "hfl/chinese-roberta-wwm-ext"])
    if not any(arg.split("=", 1)[0] == "--openai-inference-modes" for arg in arguments):
        arguments.extend(["--openai-inference-modes", "few-shot", "one-shot"])
    config = load_config(arguments)
    if not (os.getenv("OpenAI_API_KEY") or os.getenv("OPENAI_API_KEY")):
        raise SystemExit("Set OpenAI_API_KEY or OPENAI_API_KEY in your .env file before running.")
    if not config.openai_model_name:
        raise SystemExit("Set OpenAI_MODEL_NAME or OPENAI_MODEL_NAME in your .env file before running.")
    for path in (config.data_path, config.corpus_path):
        if not path.is_file():
            raise SystemExit(f"Required input file not found: {path}")

    from ytcomment_finetune.trainer import run_training

    print("Running baseline, GPT prompting, transformer training, comparisons, and figures.", flush=True)
    run_training(config)
    print(f"Pipeline complete. Comparison: {config.output_dir / 'model_comparison.md'}", flush=True)
    print(f"Comparison figures: {config.output_dir / 'figures'}", flush=True)
    print("Each model's figures directory contains its normalized confusion matrix.", flush=True)


if __name__ == "__main__":
    main()
