# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 4/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 4/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8239`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 31.0642, 'median': 17}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 30.8215, 'median': 17.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8232 |
| Macro Precision | 0.8234 |
| Macro Recall | 0.8222 |
| Macro F1 | 0.8224 |
| Weighted Precision | 0.8215 |
| Weighted Recall | 0.8232 |
| Weighted F1 | 0.822 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8672 | 0.8835 | 0.8752 | 266 |
| neutral | 0.7642 | 0.7135 | 0.738 | 377 |
| positive | 0.8389 | 0.8697 | 0.8541 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 235 | 22 | 9 |
| neutral | 26 | 269 | 82 |
| positive | 10 | 61 | 474 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.999935
   Text: 這個幹嘛通知?

2. True: `neutral`, Pred: `negative`, Confidence: 0.999931
   Text: 這次標題 沒騙人

3. True: `positive`, Pred: `negative`, Confidence: 0.99993
   Text: 你朝聖這個幹嘛啦

4. True: `neutral`, Pred: `negative`, Confidence: 0.99993
   Text: 最近拍業配都在大吼大叫 已經成為老痰王

5. True: `positive`, Pred: `negative`, Confidence: 0.99993
   Text: 為什麼沒有退訂台客?因為台客出的影片還是有「溫度」。

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
