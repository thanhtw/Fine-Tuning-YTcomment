# Research Report: bert-base-chinese (60/40, fold 6/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (60/40, fold 6/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8008`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 30.9093, 'median': 18}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.7883, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.795 |
| Macro Precision | 0.7938 |
| Macro Recall | 0.7899 |
| Macro F1 | 0.7918 |
| Weighted Precision | 0.7945 |
| Weighted Recall | 0.795 |
| Weighted F1 | 0.7947 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8459 | 0.8267 | 0.8362 | 531 |
| neutral | 0.7026 | 0.6923 | 0.6974 | 754 |
| positive | 0.833 | 0.8506 | 0.8417 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 439 | 75 | 17 |
| neutral | 63 | 522 | 169 |
| positive | 17 | 146 | 928 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `neutral`, Confidence: 0.999938
   Text: 18:40 的地方,背後的身材雕像 完全蓋過林宣了

2. True: `negative`, Pred: `neutral`, Confidence: 0.999935
   Text: 沒接吻,不夠跳脫舒適圈⋯

3. True: `positive`, Pred: `neutral`, Confidence: 0.999934
   Text: 哈哈哈你竟然記得 一定是骨灰級觀眾

4. True: `positive`, Pred: `neutral`, Confidence: 0.99993
   Text: 兩個媽真的很像啦

5. True: `positive`, Pred: `negative`, Confidence: 0.999929
   Text: 不知道為什麼覺得二刷互鼻都不會覺得無聊

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
