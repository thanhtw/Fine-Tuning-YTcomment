# Research Report: bert-base-chinese (60/40, fold 2/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (60/40, fold 2/10)`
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
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.1434, 'median': 17}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.4373, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8005 |
| Macro Precision | 0.7942 |
| Macro Recall | 0.7967 |
| Macro F1 | 0.7953 |
| Weighted Precision | 0.7994 |
| Weighted Recall | 0.8005 |
| Weighted F1 | 0.7998 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8154 | 0.8399 | 0.8275 | 531 |
| neutral | 0.7225 | 0.6976 | 0.7099 | 754 |
| positive | 0.8447 | 0.8524 | 0.8485 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 446 | 67 | 18 |
| neutral | 75 | 526 | 153 |
| positive | 26 | 135 | 930 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999939
   Text: 哇哈哈 我又看到最愛的台客了⋯⋯宇宙無敵的台客影片 就這樣吧⋯⋯拍心中分享心中 恣意隨性的想法都好

2. True: `neutral`, Pred: `positive`, Confidence: 0.999936
   Text: 要吃好吃的東西喔

3. True: `neutral`, Pred: `positive`, Confidence: 0.999935
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

4. True: `neutral`, Pred: `positive`, Confidence: 0.999932
   Text: 笑到不行 美華真的太真實,沒有那個勢面 哈哈哈哈哈

5. True: `neutral`, Pred: `positive`, Confidence: 0.999931
   Text: 本來blue Monday,午休配飯看到笑屎,變成happy birthday

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
