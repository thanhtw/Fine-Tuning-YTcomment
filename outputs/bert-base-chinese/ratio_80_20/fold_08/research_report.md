# Research Report: bert-base-chinese (80/20, fold 8/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 8/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8113`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 30.9638, 'median': 17}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 30.4495, 'median': 18.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8098 |
| Macro Precision | 0.8116 |
| Macro Recall | 0.8088 |
| Macro F1 | 0.81 |
| Weighted Precision | 0.8084 |
| Weighted Recall | 0.8098 |
| Weighted F1 | 0.8088 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8684 | 0.8684 | 0.8684 | 266 |
| neutral | 0.7402 | 0.7029 | 0.7211 | 377 |
| positive | 0.8262 | 0.855 | 0.8404 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 231 | 22 | 13 |
| neutral | 27 | 265 | 85 |
| positive | 8 | 71 | 466 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999955
   Text: 好愛畢業式哦!

2. True: `neutral`, Pred: `positive`, Confidence: 0.999955
   Text: @happyariel辛苦愛迪生了

3. True: `neutral`, Pred: `positive`, Confidence: 0.999954
   Text: 好愛看雙寶

4. True: `neutral`, Pred: `positive`, Confidence: 0.999952
   Text: 恭喜

5. True: `negative`, Pred: `positive`, Confidence: 0.999952
   Text: 今天廣告特別多

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
