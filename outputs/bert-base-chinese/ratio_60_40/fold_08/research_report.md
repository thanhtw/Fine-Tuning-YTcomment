# Research Report: bert-base-chinese (60/40, fold 8/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (60/40, fold 8/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8033`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 30.9051, 'median': 17}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.7946, 'median': 18.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8043 |
| Macro Precision | 0.8065 |
| Macro Recall | 0.7981 |
| Macro F1 | 0.8018 |
| Weighted Precision | 0.803 |
| Weighted Recall | 0.8043 |
| Weighted F1 | 0.8031 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8674 | 0.838 | 0.8525 | 531 |
| neutral | 0.73 | 0.6883 | 0.7085 | 754 |
| positive | 0.822 | 0.868 | 0.8444 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 445 | 67 | 19 |
| neutral | 49 | 519 | 186 |
| positive | 19 | 125 | 947 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999929
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

2. True: `neutral`, Pred: `positive`, Confidence: 0.999927
   Text: 好久不見!很懷念直播的時候!謝謝你還記得!超開心的跟大家一起打鬧

3. True: `neutral`, Pred: `positive`, Confidence: 0.999925
   Text: 葡吉的奶露真的讚,羅宋大推加熊賀

4. True: `neutral`, Pred: `positive`, Confidence: 0.999924
   Text: 好想看用肉桂料理的一天

5. True: `neutral`, Pred: `positive`, Confidence: 0.999923
   Text: 我也期待多拉A夢被製作出來的一天!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
