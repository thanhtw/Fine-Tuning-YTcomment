# Fine-Tuning-YTcomment

This project compares three sentiment classification approaches on YouTube comments:

1. `bert-base-chinese`
2. `hfl/chinese-roberta-wwm-ext`
3. A corpus-based lexicon baseline using `Data/opinion_word_utf8.csv`

If you explicitly pass `--openai-inference-modes`, the training pipeline can also evaluate:

4. OpenAI `few-shot` prompting
5. OpenAI `one-shot` prompting

The dataset is loaded from `Data/YTcomment.xlsx`:

- input text: `text`
- ground-truth label: `label`

The pipeline includes:

- text preprocessing
- train/test split with ratio `8:2`
- corpus-based classification
- multi-ratio transformer evaluation with 10 stratified folds per ratio for BERT
- multi-ratio transformer evaluation with 10 stratified folds per ratio for RoBERTa
- detailed evaluation reports
- side-by-side comparison across methods

## Run the complete pipeline

Run all five methods (lexicon baseline, BERT, RoBERTa, GPT few-shot, and GPT one-shot),
then generate comparison reports and all supported figures:

```bash
conda activate ytcomment-hf
PYTHONNOUSERSITE=1 python -u scripts/run_pipeline.py
```

The command loads `.env` automatically and checks that the API key, model name,
and input files are configured before starting. GPT requests use your API account.
It uses the split ratios, fold count, epochs, and other training settings in `.env`.
Existing reports in the configured output directory are overwritten.

Training options can also be passed directly, for example:

```bash
PYTHONNOUSERSITE=1 python -u scripts/run_pipeline.py --test-sizes 0.2 --epochs 3
```

Outputs include `model_comparison.csv`, `model_comparison.md`, detailed and
per-class comparison CSVs, and PNG/PDF comparison charts in `outputs/figures/`.
Each method has predictions, metrics, error analysis, and a normalized confusion
matrix in its own report directory. Transformer reports also include training curves.
The comparison Markdown embeds every method's normalized confusion matrix.
Output paths follow `OUTPUT_DIR` or `--output-dir` when overridden.

To regenerate reports and figures from saved results in `outputs/` without training
or API calls:

```bash
PYTHONNOUSERSITE=1 python scripts/generate_figures.py
```

## Project Structure

```text
.
├── Data/
│   ├── YTcomment.xlsx
│   └── opinion_word_utf8.csv
├── outputs/
├── scripts/
│   └── train.py
├── src/
│   └── ytcomment_finetune/
│       ├── comparison.py
│       ├── config.py
│       ├── data.py
│       ├── lexicon.py
│       ├── main.py
│       ├── reporting.py
│       └── trainer.py
├── .env
├── .env.example
├── environment.yml
├── requirements.txt
├── setup_env.sh
└── train_hf_models.py
```

## Data Sources

### Main Dataset

- File: `Data/YTcomment.xlsx`
- Required columns:
  - `text`
  - `label`

### Opinion Corpus

- File: `Data/opinion_word_utf8.csv`
- Fields:
  - `score`: CopeOpi numerical sentiment score
  - `Pos`: number of positive annotations
  - `Neu`: number of neutral annotations
  - `Neg`: number of negative annotations
  - `Non`: number of non-opinionated annotations
  - `Not`: number of not-a-word annotations

The corpus baseline uses these fields to score matched opinion terms in each comment and predict `Positive`, `Neutral`, or `Negative`.

## Preprocessing

Before classification, text is cleaned by:

- Unicode normalization
- URL removal
- emoji and icon removal
- whitespace normalization

This preprocessing is shared by the corpus baseline and the transformer pipeline.

## Environment Setup

Create or update the Conda environment:

```bash
bash setup_env.sh
```

Activate it:

```bash
conda activate ytcomment-hf
```

Because this machine has user-level Python packages that may interfere with Conda, run Python with:

```bash
PYTHONNOUSERSITE=1
```

## How to Run

Run the full experiment from the project root:

```bash
conda activate ytcomment-hf
PYTHONNOUSERSITE=1 python train_hf_models.py
```

This will:

1. load the Excel dataset
2. split data into train/test with ratio `80/20`
3. run the corpus baseline on the test split
4. optionally run OpenAI few-shot and one-shot evaluation only when explicitly requested from the CLI
5. fine-tune BERT across every configured ratio with 10 stratified folds per ratio
6. fine-tune RoBERTa across every configured ratio with 10 stratified folds per ratio
7. save per-fold and per-ratio aggregated detailed reports for each method
8. generate a comparison report

By default, transformer checkpoints and saved model weights are not written to disk. This keeps multi-fold runs from exhausting storage.

## Configuration

Default configuration is stored in `.env`.

Example values:

```env
DATA_PATH=Data/YTcomment.xlsx
CORPUS_PATH=Data/opinion_word_utf8.csv
OUTPUT_DIR=outputs
MODELS=bert-base-chinese,hfl/chinese-roberta-wwm-ext
MAX_LENGTH=256
BATCH_SIZE=8
EPOCHS=3
LEARNING_RATE=2e-5
WEIGHT_DECAY=0.01
TEST_SIZE=0.2
TEST_SIZES=0.2
CROSS_VALIDATION_FOLDS=10
SEED=42
CORPUS_POSITIVE_THRESHOLD=0.05
CORPUS_NEGATIVE_THRESHOLD=-0.05
OpenAI_API_KEY=your_openai_api_key
OpenAI_MODEL_NAME=your_openai_model_name
OPENAI_INFERENCE_MODES=few-shot,one-shot
OPENAI_TEMPERATURE=0.3
OPENAI_MAX_TOKENS=100
SAVE_MODEL_ARTIFACTS=false
```

OpenAI settings are optional. `train_hf_models.py` now ignores OpenAI evaluation by default, even if `.env` contains OpenAI credentials or `OPENAI_INFERENCE_MODES`.

To include OpenAI prompting on a specific run, pass it explicitly:

```bash
conda activate ytcomment-hf
PYTHONNOUSERSITE=1 python train_hf_models.py --openai-inference-modes few-shot one-shot
```

`TEST_SIZES` controls the transformer train/test ratios. For example:

- `TEST_SIZES=0.2` runs BERT and RoBERTa with only the `80/20` split.
- `CROSS_VALIDATION_FOLDS=10` keeps 10 stratified evaluation folds for every configured ratio.
- When `TEST_SIZE` and `TEST_SIZES` are both present, `TEST_SIZES` takes precedence for transformers.

You can also override ratios from the command line. Example:

```bash
conda activate ytcomment-hf
PYTHONNOUSERSITE=1 python train_hf_models.py --test-sizes 0.2 0.3 0.4
```

If you want checkpoints and saved fold models, opt in explicitly:

```bash
conda activate ytcomment-hf
PYTHONNOUSERSITE=1 python train_hf_models.py --save-model-artifacts
```

### Corpus Thresholds

The corpus baseline sums the `score` values of matched opinion terms in a comment.

- If the total score is greater than `CORPUS_POSITIVE_THRESHOLD`, the comment is predicted as `Positive`.
- If the total score is lower than `CORPUS_NEGATIVE_THRESHOLD`, the comment is predicted as `Negative`.
- If the total score falls between the two thresholds, the classifier falls back to annotation vote counts from the corpus fields such as `Pos`, `Neg`, `Neu`, and `Non`.
- If the vote counts are still inconclusive, the final prediction is `Neutral`.

With the current defaults:

- `CORPUS_POSITIVE_THRESHOLD=0.05`
- `CORPUS_NEGATIVE_THRESHOLD=-0.05`

This means:

- scores above `0.05` are treated as clearly positive
- scores below `-0.05` are treated as clearly negative
- scores between `-0.05` and `0.05` are treated as ambiguous and resolved by corpus vote counts

You can tune these thresholds depending on how strict you want the lexicon baseline to be:

- smaller absolute thresholds make the classifier more sensitive
- larger absolute thresholds make it more conservative
- symmetric thresholds such as `0.1` and `-0.1` are usually easier to explain in a research paper

You can also override config from the command line. Example:

```bash
conda activate ytcomment-hf
PYTHONNOUSERSITE=1 python train_hf_models.py --epochs 5 --batch-size 16
```

Example for corpus thresholds:

```bash
conda activate ytcomment-hf
PYTHONNOUSERSITE=1 python train_hf_models.py \
  --corpus-positive-threshold 0.1 \
  --corpus-negative-threshold -0.1
```

## Outputs

### Shared Outputs

- `outputs/dataset_summary.json`
- `outputs/label_mapping.json`
- `outputs/model_comparison.csv`
- `outputs/model_comparison.md`

### Corpus Baseline Outputs

- `outputs/corpus-lexicon-baseline/research_report.md`
- `outputs/corpus-lexicon-baseline/metrics.json`
- `outputs/corpus-lexicon-baseline/per_class_metrics.csv`
- `outputs/corpus-lexicon-baseline/confusion_matrix.csv`
- `outputs/corpus-lexicon-baseline/corpus_match_analysis.csv`
- `outputs/corpus-lexicon-baseline/misclassified_examples.csv`
- `outputs/corpus-lexicon-baseline/test_predictions.csv`

### BERT Outputs

- `outputs/bert-base-chinese/ratio_80_20/`
- `outputs/bert-base-chinese/ratio_70_30/`
- `outputs/bert-base-chinese/ratio_60_40/`
- each ratio folder contains:
  - `research_report.md`
  - `metrics.json`
  - `cross_validation_metrics.csv`
  - `per_class_metrics.csv`
  - `confusion_matrix.csv`
  - `training_history.csv`
  - `misclassified_examples.csv`
  - `test_predictions.csv`
  - `fold_01/` ... `fold_10/`
  - optional `model/` and `checkpoints/` folders only when `SAVE_MODEL_ARTIFACTS=true` or `--save-model-artifacts` is used

### RoBERTa Outputs

- `outputs/hfl__chinese-roberta-wwm-ext/ratio_80_20/`
- `outputs/hfl__chinese-roberta-wwm-ext/ratio_70_30/`
- `outputs/hfl__chinese-roberta-wwm-ext/ratio_60_40/`
- each ratio folder contains:
  - `research_report.md`
  - `metrics.json`
  - `cross_validation_metrics.csv`
  - `per_class_metrics.csv`
  - `confusion_matrix.csv`
  - `training_history.csv`
  - `misclassified_examples.csv`
  - `test_predictions.csv`
  - `fold_01/` ... `fold_10/`
  - optional `model/` and `checkpoints/` folders only when `SAVE_MODEL_ARTIFACTS=true` or `--save-model-artifacts` is used

## Comparison

The final comparison is saved in:

- `outputs/model_comparison.csv`
- `outputs/model_comparison.md`

The comparison includes:

- split ratio
- accuracy
- macro precision
- macro recall
- macro F1
- weighted precision
- weighted recall
- weighted F1

This makes it easier to compare:

- transformer vs corpus methods
- overall performance
- minority-class sensitivity through macro F1
- class-imbalance effects through weighted F1

## Notes for Research Use

For a fair comparison:

- run all methods from the same command
- use the same preprocessing
- use the same train/test split
- regenerate reports after changing preprocessing or thresholds

The most useful files for research writing are:

- `research_report.md` for narrative summaries
- `metrics.json` for exact metric values
- `per_class_metrics.csv` for tables
- `confusion_matrix.csv` for error distribution
- `misclassified_examples.csv` for qualitative analysis
- `model_comparison.csv` for cross-method tables

## Main Entry Points

- `train_hf_models.py`: main runner
- `scripts/train.py`: alternative runner

Both launch the same pipeline.

## Paper Figures

Regenerate figures from saved experiment results without retraining:

```bash
conda activate ytcomment-hf
PYTHONNOUSERSITE=1 python scripts/generate_figures.py
```

Figures use the publication labels **BERT**, **RoBERTa**, and **Baseline**.
The default comparison includes only the 80/20 train/test setting.
Comparison and dataset figures are saved in `outputs/figures/`; confusion
matrices and training curves are saved in each method/ratio's `figures/` directory.
Each figure is exported as a 300 dpi PNG and a vector PDF with embedded TrueType
fonts. Use PDF for manuscript submission where supported. Figures reflect the
saved results; changing the configured dataset requires rerunning training to
produce results for that dataset.

The default experiment and standalone figure generator use only the 80/20
train/test split. Existing 70/30 and 60/40 results are retained on disk but
excluded from regenerated comparison figures and tables.

Each comparison metric now has its own `model_comparison_<metric>.png` and
`.pdf` figure. `outputs/model_comparison.md` includes metric definitions,
per-class results, saved settings, repeated-split mean and sample SD, and
evaluation limitations. `model_comparison_detailed.csv` separates pooled
metrics from split means and SDs; `model_comparison_per_class.csv` contains
class precision, recall, F1, and evaluation support.
