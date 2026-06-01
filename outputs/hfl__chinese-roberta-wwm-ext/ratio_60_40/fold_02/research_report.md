# Research Report: hfl/chinese-roberta-wwm-ext (60/40, fold 2/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (60/40, fold 2/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8053`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.295, 'median': 17}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.5968, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8056 |
| Macro Precision | 0.8025 |
| Macro Recall | 0.7998 |
| Macro F1 | 0.8007 |
| Weighted Precision | 0.8036 |
| Weighted Recall | 0.8056 |
| Weighted F1 | 0.804 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.834 | 0.8418 | 0.8379 | 531 |
| neutral | 0.7429 | 0.6897 | 0.7153 | 754 |
| positive | 0.8307 | 0.868 | 0.8489 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 447 | 63 | 21 |
| neutral | 62 | 520 | 172 |
| positive | 27 | 117 | 947 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999949
   Text: my god! 完全是日本的移居介紹

2. True: `neutral`, Pred: `positive`, Confidence: 0.999949
   Text: 笑到不行 美華真的太真實,沒有那個勢面 哈哈哈哈哈

3. True: `neutral`, Pred: `positive`, Confidence: 0.999947
   Text: 哇哈哈 我又看到最愛的台客了⋯⋯宇宙無敵的台客影片 就這樣吧⋯⋯拍心中分享心中 恣意隨性的想法都好

4. True: `neutral`, Pred: `positive`, Confidence: 0.999947
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

5. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: I still refuse to believe she’s partially Chihuahua.. she’s beagle!!!!!!!!!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
