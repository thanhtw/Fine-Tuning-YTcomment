from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

from dotenv import load_dotenv
import os


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ENV_PATH = PROJECT_ROOT / ".env"
DEFAULT_MODELS = [
    "bert-base-chinese",
    "hfl/chinese-roberta-wwm-ext",
]
DEFAULT_TEST_SIZES = [0.2, 0.3, 0.4]


@dataclass
class AppConfig:
    data_path: Path
    corpus_path: Path
    output_dir: Path
    models: list[str]
    max_length: int
    batch_size: int
    epochs: int
    learning_rate: float
    weight_decay: float
    test_size: float
    test_sizes: list[float]
    cross_validation_folds: int
    seed: int
    corpus_positive_threshold: float
    corpus_negative_threshold: float
    openai_inference_modes: list[str]
    openai_model_name: str | None
    openai_temperature: float
    openai_max_tokens: int
    save_model_artifacts: bool


def _split_models(raw_value: str) -> list[str]:
    return [model.strip() for model in raw_value.split(",") if model.strip()]


def _resolve_path(raw_value: str) -> Path:
    path = Path(raw_value)
    if path.is_absolute():
        return path
    return PROJECT_ROOT / path


def _env_value(name: str, default: str) -> str:
    return os.getenv(name, default)


def _env_first(names: Sequence[str]) -> str | None:
    for name in names:
        value = os.getenv(name)
        if value:
            return value
    return None


def _pick(override, fallback):
    return override if override is not None else fallback


def _split_items(raw_value: str) -> list[str]:
    return [item.strip() for item in raw_value.split(",") if item.strip()]


def _env_flag(name: str, default: bool = False) -> bool:
    raw_value = os.getenv(name)
    if raw_value is None:
        return default
    return raw_value.strip().lower() in {"1", "true", "yes", "on"}


def _split_floats(raw_value: str) -> list[float]:
    return [float(item.strip()) for item in raw_value.split(",") if item.strip()]


def _validate_test_sizes(test_sizes: list[float]) -> list[float]:
    if not test_sizes:
        raise ValueError("At least one test split ratio must be provided.")

    validated: list[float] = []
    for value in test_sizes:
        if not 0 < value < 1:
            raise ValueError(f"Invalid test split ratio '{value}'. Ratios must be between 0 and 1.")
        validated.append(value)
    return validated


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Fine-tune BERT and RoBERTa models on the YT comment dataset."
    )
    parser.add_argument("--env-file", default=str(DEFAULT_ENV_PATH), help="Path to a .env config file.")
    parser.add_argument("--data-path", help="Override the Excel file path.")
    parser.add_argument("--corpus-path", help="Override the opinion corpus CSV path.")
    parser.add_argument("--output-dir", help="Override the output directory.")
    parser.add_argument("--models", nargs="+", help="Override one or more Hugging Face model names.")
    parser.add_argument("--max-length", type=int, help="Override max token length.")
    parser.add_argument("--batch-size", type=int, help="Override per-device batch size.")
    parser.add_argument("--epochs", type=int, help="Override number of training epochs.")
    parser.add_argument("--learning-rate", type=float, help="Override learning rate.")
    parser.add_argument("--weight-decay", type=float, help="Override weight decay.")
    parser.add_argument("--test-size", type=float, help="Override test split ratio.")
    parser.add_argument(
        "--test-sizes",
        nargs="+",
        type=float,
        help="Override one or more test split ratios for transformer repeated cross-validation.",
    )
    parser.add_argument(
        "--cross-validation-folds",
        type=int,
        help="Override the number of folds for transformer cross-validation.",
    )
    parser.add_argument("--seed", type=int, help="Override random seed.")
    parser.add_argument(
        "--corpus-positive-threshold",
        type=float,
        help="Override the positive decision threshold for the opinion corpus baseline.",
    )
    parser.add_argument(
        "--corpus-negative-threshold",
        type=float,
        help="Override the negative decision threshold for the opinion corpus baseline.",
    )
    parser.add_argument(
        "--openai-inference-modes",
        nargs="+",
        choices=["few-shot", "one-shot"],
        help="Optional OpenAI prompt-based evaluation modes to add explicitly to the training comparison.",
    )
    parser.add_argument(
        "--openai-temperature",
        type=float,
        help="Temperature for OpenAI prompt-based inference.",
    )
    parser.add_argument(
        "--openai-max-tokens",
        type=int,
        help="Max completion tokens for OpenAI prompt-based inference.",
    )
    parser.add_argument(
        "--skip-openai",
        action="store_true",
        help="Disable OpenAI few-shot/one-shot evaluation when it is explicitly requested.",
    )
    parser.add_argument(
        "--save-model-artifacts",
        action="store_true",
        help="Persist transformer checkpoints and saved model weights for each fold.",
    )
    return parser.parse_args(argv)


def load_config(argv: Sequence[str] | None = None) -> AppConfig:
    args = parse_args(argv)
    env_file = Path(args.env_file)
    load_dotenv(env_file if env_file.is_absolute() else PROJECT_ROOT / env_file)

    openai_api_key = _env_first(["OpenAI_API_KEY", "OPENAI_API_KEY"])
    openai_model_name = _env_first(["OpenAI_MODEL_NAME", "OPENAI_MODEL_NAME"])
    openai_inference_modes = [] if args.skip_openai else (args.openai_inference_modes or [])
    configured_test_sizes = args.test_sizes
    if configured_test_sizes is None:
        raw_test_sizes = os.getenv("TEST_SIZES")
        if raw_test_sizes:
            configured_test_sizes = _split_floats(raw_test_sizes)
        elif args.test_size is not None:
            configured_test_sizes = [args.test_size]
        else:
            configured_test_sizes = list(DEFAULT_TEST_SIZES)
    test_sizes = _validate_test_sizes(configured_test_sizes)

    models = args.models or _split_models(_env_value("MODELS", ",".join(DEFAULT_MODELS)))
    return AppConfig(
        data_path=_resolve_path(_pick(args.data_path, _env_value("DATA_PATH", "Data/YTcomment.xlsx"))),
        corpus_path=_resolve_path(
            _pick(args.corpus_path, _env_value("CORPUS_PATH", "Data/opinion_word_utf8.csv"))
        ),
        output_dir=_resolve_path(_pick(args.output_dir, _env_value("OUTPUT_DIR", "outputs"))),
        models=models,
        max_length=_pick(args.max_length, int(_env_value("MAX_LENGTH", "256"))),
        batch_size=_pick(args.batch_size, int(_env_value("BATCH_SIZE", "8"))),
        epochs=_pick(args.epochs, int(_env_value("EPOCHS", "3"))),
        learning_rate=_pick(args.learning_rate, float(_env_value("LEARNING_RATE", "2e-5"))),
        weight_decay=_pick(args.weight_decay, float(_env_value("WEIGHT_DECAY", "0.01"))),
        test_size=test_sizes[0],
        test_sizes=test_sizes,
        cross_validation_folds=_pick(
            args.cross_validation_folds,
            int(_env_value("CROSS_VALIDATION_FOLDS", "10")),
        ),
        seed=_pick(args.seed, int(_env_value("SEED", "42"))),
        corpus_positive_threshold=_pick(
            args.corpus_positive_threshold,
            float(_env_value("CORPUS_POSITIVE_THRESHOLD", "0.05")),
        ),
        corpus_negative_threshold=_pick(
            args.corpus_negative_threshold,
            float(_env_value("CORPUS_NEGATIVE_THRESHOLD", "-0.05")),
        ),
        openai_inference_modes=openai_inference_modes,
        openai_model_name=openai_model_name,
        openai_temperature=_pick(args.openai_temperature, float(_env_value("OPENAI_TEMPERATURE", "0.3"))),
        openai_max_tokens=_pick(args.openai_max_tokens, int(_env_value("OPENAI_MAX_TOKENS", "100"))),
        save_model_artifacts=args.save_model_artifacts or _env_flag("SAVE_MODEL_ARTIFACTS", False),
    )
