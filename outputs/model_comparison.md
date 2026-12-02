# Model Comparison

## Summary

- Best macro F1: `RoBERTa` (0.7992)
- Best accuracy: `RoBERTa` (0.8005)

## Comparison Table

| Method | Type | Split Ratio | Accuracy | Macro Precision | Macro Recall | Macro F1 | Weighted Precision | Weighted Recall | Weighted F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RoBERTa | transformer | 80/20 | 0.8005 | 0.8002 | 0.7982 | 0.7992 | 0.8011 | 0.8005 | 0.8008 |
| BERT | transformer | 80/20 | 0.799 | 0.7958 | 0.7977 | 0.7966 | 0.7978 | 0.799 | 0.7983 |
| OpenAI (one-shot) | prompting | 80/20 | 0.7424 | 0.7363 | 0.7278 | 0.7281 | 0.7362 | 0.7424 | 0.735 |
| OpenAI (few-shot) | prompting | 80/20 | 0.7407 | 0.7383 | 0.7197 | 0.7222 | 0.735 | 0.7407 | 0.7305 |
| Baseline | corpus | 80/20 | 0.5584 | 0.5523 | 0.5164 | 0.5122 | 0.5481 | 0.5584 | 0.5296 |

## Report Folders

- `RoBERTa`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_80_20`
- `BERT`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_80_20`
- `OpenAI (one-shot)`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/openai-one-shot`
- `OpenAI (few-shot)`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/openai-few-shot`
- `Baseline`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/corpus-lexicon-baseline`

## Normalized Confusion Matrices

Rows are true labels and columns are predicted labels. Each row is normalized to sum to 1; a class with no examples is shown as zeros.

### Baseline

![Normalized confusion matrix for Baseline](<corpus-lexicon-baseline/figures/confusion_matrix.png>)

### OpenAI (few-shot)

![Normalized confusion matrix for OpenAI (few-shot)](<openai-few-shot/figures/confusion_matrix.png>)

### OpenAI (one-shot)

![Normalized confusion matrix for OpenAI (one-shot)](<openai-one-shot/figures/confusion_matrix.png>)

### BERT

![Normalized confusion matrix for BERT](<bert-base-chinese/ratio_80_20/figures/confusion_matrix.png>)

### RoBERTa

![Normalized confusion matrix for RoBERTa](<hfl__chinese-roberta-wwm-ext/ratio_80_20/figures/confusion_matrix.png>)

## Metric definitions

For class c, precision = TP/(TP+FP), recall = TP/(TP+FN), and F1 = 2PR/(P+R).
Macro F1 is the unweighted mean of class F1 scores. Weighted F1 is sum(n_c/N * F1_c), where n_c is the true class support.
Weighted F1 emphasizes frequent classes; macro F1 gives each sentiment equal weight. Accuracy is the fraction of correct predictions.

## Repeated-split statistics

The main comparison CSV reports metrics calculated from pooled predictions across transformer splits. Nonlinear pooled F1 can differ from the mean split F1 below.
Standard deviations below are sample standard deviations (ddof=1) across saved splits. A single evaluation has no estimated standard deviation (N/A).
Repeated stratified 80/20 splits overlap and are not disjoint 10-fold cross-validation. No independent-sample confidence intervals or significance claims are made.

| Method | Runs | Accuracy (mean ± SD) | Macro F1 (mean ± SD) | Weighted F1 (mean ± SD) |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 1 | 0.5584 (SD N/A) | 0.5122 (SD N/A) | 0.5296 (SD N/A) |
| OpenAI (few-shot) | 1 | 0.7407 (SD N/A) | 0.7222 (SD N/A) | 0.7305 (SD N/A) |
| OpenAI (one-shot) | 1 | 0.7424 (SD N/A) | 0.7281 (SD N/A) | 0.7350 (SD N/A) |
| BERT | 12 | 0.7333 ± 0.2279 | 0.7310 ± 0.2270 | 0.7326 ± 0.2274 |
| RoBERTa | 12 | 0.7345 ± 0.2288 | 0.7330 ± 0.2286 | 0.7345 ± 0.2289 |

## Per-class results

Transformer supports count evaluation appearances across repeated splits, not distinct comments.

| Method | Class | Precision | Recall | F1 | Evaluation appearances |
| --- | --- | ---: | ---: | ---: | ---: |
| Baseline | negative | 0.6081 | 0.4891 | 0.5422 | 184 |
| Baseline | neutral | 0.4855 | 0.2500 | 0.3300 | 268 |
| Baseline | positive | 0.5633 | 0.8100 | 0.6645 | 379 |
| OpenAI (few-shot) | negative | 0.7899 | 0.7632 | 0.7763 | 266 |
| OpenAI (few-shot) | neutral | 0.6763 | 0.4987 | 0.5740 | 377 |
| OpenAI (few-shot) | positive | 0.7489 | 0.8972 | 0.8164 | 545 |
| OpenAI (one-shot) | negative | 0.7770 | 0.7857 | 0.7813 | 266 |
| OpenAI (one-shot) | neutral | 0.6700 | 0.5279 | 0.5905 | 377 |
| OpenAI (one-shot) | positive | 0.7621 | 0.8697 | 0.8123 | 545 |
| BERT | negative | 0.8271 | 0.8473 | 0.8370 | 1840 |
| BERT | neutral | 0.7261 | 0.7004 | 0.7130 | 2680 |
| BERT | positive | 0.8344 | 0.8454 | 0.8398 | 3790 |
| RoBERTa | negative | 0.8434 | 0.8283 | 0.8358 | 1840 |
| RoBERTa | neutral | 0.7170 | 0.7287 | 0.7228 | 2680 |
| RoBERTa | positive | 0.8402 | 0.8377 | 0.8389 | 3790 |

## Saved experimental settings

### Baseline

- Usable examples: 4154; train/test per run: 3323/831.
- Class distribution: {"negative": 920, "neutral": 1338, "positive": 1896}.
- Saved split seeds: see saved configuration.
- data_path: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- max_length: `256`
- batch_size: `8`
- epochs: `10`
- learning_rate: `2e-05`
- weight_decay: `0.01`
- seed: `42`
- save_model_artifacts: `False`
- corpus_positive_threshold: `0.05`
- corpus_negative_threshold: `-0.05`

### OpenAI (few-shot)

- Usable examples: 5939; train/test per run: 4751/1188.
- Class distribution: {"negative": 1327, "neutral": 1886, "positive": 2726}.
- Saved split seeds: see saved configuration.
- data_path: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- max_length: `256`
- batch_size: `8`
- epochs: `10`
- learning_rate: `2e-05`
- weight_decay: `0.01`
- seed: `42`
- corpus_positive_threshold: `0.05`
- corpus_negative_threshold: `-0.05`

### OpenAI (one-shot)

- Usable examples: 5939; train/test per run: 4751/1188.
- Class distribution: {"negative": 1327, "neutral": 1886, "positive": 2726}.
- Saved split seeds: see saved configuration.
- data_path: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- max_length: `256`
- batch_size: `8`
- epochs: `10`
- learning_rate: `2e-05`
- weight_decay: `0.01`
- seed: `42`
- corpus_positive_threshold: `0.05`
- corpus_negative_threshold: `-0.05`

### BERT

- Usable examples: 4154; train/test per run: 3323/831.
- Class distribution: {"negative": 920, "neutral": 1338, "positive": 1896}.
- Saved split seeds: 1043, 1044, 1045, 1046, 1047, 1048, 1049, 1050, 1051, 1052, , .
- data_path: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- max_length: `256`
- batch_size: `8`
- epochs: `10`
- learning_rate: `2e-05`
- weight_decay: `0.01`
- seed: `42`
- save_model_artifacts: `True`
- corpus_positive_threshold: `0.05`
- corpus_negative_threshold: `-0.05`

### RoBERTa

- Usable examples: 4154; train/test per run: 3323/831.
- Class distribution: {"negative": 920, "neutral": 1338, "positive": 1896}.
- Saved split seeds: 1043, 1044, 1045, 1046, 1047, 1048, 1049, 1050, 1051, 1052, , .
- data_path: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- max_length: `256`
- batch_size: `8`
- epochs: `10`
- learning_rate: `2e-05`
- weight_decay: `0.01`
- seed: `42`
- save_model_artifacts: `True`
- corpus_positive_threshold: `0.05`
- corpus_negative_threshold: `-0.05`

## Interpretation and publication limitations

The lexicon baseline has a single held-out evaluation, while transformers have repeated-split evaluations; their uncertainty estimates are not directly comparable. Evaluate the baseline on the same repeated splits before making paired statistical comparisons.
When saved model artifacts are enabled, the pipeline selects the best checkpoint by weighted F1 on the same split used for reported evaluation. These results therefore involve model selection on the evaluation set; an untouched test set or nested validation is needed for unbiased final testing.
The report records saved settings rather than the current .env. Report hardware, library versions, annotation procedure/agreement, sampling and deduplication, and potential video/channel leakage separately; these are not established by these files.
No statistical significance or publication readiness is implied by formatting. See each method's confusion matrix and misclassified examples for error analysis.

## Figure captions

Separate model_comparison_<metric>.pdf/png files show pooled evaluation metrics on the 80/20 setting (score range 0–1). No error bars are shown because split-level variability and pooled metrics are different summaries. Repeated-split means and SDs are given above.
