# Research Report: bert-base-chinese (80/20, fold 4/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 4/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8287`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 30.9101, 'median': 17}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 30.6641, 'median': 17.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8157 |
| Macro Precision | 0.8149 |
| Macro Recall | 0.8133 |
| Macro F1 | 0.8131 |
| Weighted Precision | 0.8137 |
| Weighted Recall | 0.8157 |
| Weighted F1 | 0.8137 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8473 | 0.8759 | 0.8614 | 266 |
| neutral | 0.7699 | 0.6923 | 0.7291 | 377 |
| positive | 0.8275 | 0.8716 | 0.849 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 233 | 20 | 13 |
| neutral | 30 | 261 | 86 |
| positive | 12 | 58 | 475 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `negative`, Confidence: 0.999945
   Text: 你朝聖這個幹嘛啦

2. True: `positive`, Pred: `negative`, Confidence: 0.99994
   Text: 你們真的很勇敢,一般住在巴西的台灣人不會去嘉年華,台灣人較低調

3. True: `neutral`, Pred: `positive`, Confidence: 0.999934
   Text: 滿喜歡日本人的生活水準。雖然維持環境辛苦,但一切都值得

4. True: `neutral`, Pred: `negative`, Confidence: 0.999934
   Text: 小心野生猴群,被攻擊一點都不好玩。

5. True: `negative`, Pred: `positive`, Confidence: 0.999934
   Text: 被現在的荷蘭統治我覺得OK 祝荷蘭祖國永遠昌盛

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
