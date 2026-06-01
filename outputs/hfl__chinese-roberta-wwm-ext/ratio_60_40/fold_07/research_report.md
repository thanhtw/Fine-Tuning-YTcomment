# Research Report: hfl/chinese-roberta-wwm-ext (60/40, fold 7/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (60/40, fold 7/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8123`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.0794, 'median': 18}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.92, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8064 |
| Macro Precision | 0.8015 |
| Macro Recall | 0.8057 |
| Macro F1 | 0.8034 |
| Weighted Precision | 0.8055 |
| Weighted Recall | 0.8064 |
| Weighted F1 | 0.8058 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8264 | 0.8606 | 0.8432 | 531 |
| neutral | 0.7319 | 0.7095 | 0.7205 | 754 |
| positive | 0.8462 | 0.8469 | 0.8465 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 457 | 58 | 16 |
| neutral | 67 | 535 | 152 |
| positive | 29 | 138 | 924 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.999917
   Text: 11:11 是在告白嗎?蠻過期的情操的

2. True: `neutral`, Pred: `negative`, Confidence: 0.999916
   Text: 有不少人是被騙點擊,看不到一分鐘就暫停了

3. True: `neutral`, Pred: `negative`, Confidence: 0.999915
   Text: 有啦 當然有髒亂的地方 隨地吐痰的也不罕見 最搞笑的是 狗大便有塑膠袋裝起來後 有些人還是亂丟 意義何在?

4. True: `neutral`, Pred: `positive`, Confidence: 0.999913
   Text: 看來又要來一架了 小阿姨加油

5. True: `positive`, Pred: `negative`, Confidence: 0.999913
   Text: 你朝聖這個幹嘛啦

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
