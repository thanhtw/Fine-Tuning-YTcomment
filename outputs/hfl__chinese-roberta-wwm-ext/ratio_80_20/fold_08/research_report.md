# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 8/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 8/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_80_20/fold_08/checkpoints/checkpoint-4160`
- Best selection metric: `0.8102`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.4144, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 31.7401, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8123 |
| Macro Precision | 0.8102 |
| Macro Recall | 0.8095 |
| Macro F1 | 0.8091 |
| Weighted Precision | 0.8098 |
| Weighted Recall | 0.8123 |
| Weighted F1 | 0.8102 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8466 | 0.8696 | 0.8579 | 184 |
| neutral | 0.75 | 0.6828 | 0.7148 | 268 |
| positive | 0.8342 | 0.876 | 0.8546 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 160 | 18 | 6 |
| neutral | 25 | 183 | 60 |
| positive | 4 | 43 | 332 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999915
   Text: 要吃好吃的東西喔

2. True: `neutral`, Pred: `positive`, Confidence: 0.999912
   Text: 福屋如果能來臺北快閃多好

3. True: `neutral`, Pred: `positive`, Confidence: 0.999912
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

4. True: `neutral`, Pred: `positive`, Confidence: 0.999911
   Text: 謝謝你每次的可愛留言

5. True: `neutral`, Pred: `positive`, Confidence: 0.999911
   Text: Haha nice to meet you South Korean boy!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
