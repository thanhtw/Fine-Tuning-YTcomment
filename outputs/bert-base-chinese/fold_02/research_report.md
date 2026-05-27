# Research Report: bert-base-chinese (fold 2/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (fold 2/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/fold_02/checkpoints/checkpoint-2007`
- Best selection metric: `0.8305`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 30.8123, 'median': 17}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 31.298, 'median': 17.5}`
- Train label distribution: `{'negative': 1194, 'neutral': 1698, 'positive': 2453}`
- Test label distribution: `{'negative': 133, 'neutral': 188, 'positive': 273}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8333 |
| Macro Precision | 0.8308 |
| Macro Recall | 0.8304 |
| Macro F1 | 0.8286 |
| Weighted Precision | 0.8315 |
| Weighted Recall | 0.8333 |
| Weighted F1 | 0.8305 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8451 | 0.9023 | 0.8727 | 133 |
| neutral | 0.8025 | 0.6915 | 0.7429 | 188 |
| positive | 0.8448 | 0.8974 | 0.8703 | 273 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 120 | 9 | 4 |
| neutral | 17 | 130 | 41 |
| positive | 5 | 23 | 245 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.99847
   Text: 最近拍業配都在大吼大叫 已經成為老痰王

2. True: `neutral`, Pred: `positive`, Confidence: 0.998381
   Text: 一起做,會更好看~!!

3. True: `positive`, Pred: `negative`, Confidence: 0.998339
   Text: 今天廣告特別多

4. True: `positive`, Pred: `neutral`, Confidence: 0.997945
   Text: 頭香

5. True: `neutral`, Pred: `negative`, Confidence: 0.997766
   Text: 有啦 當然有髒亂的地方 隨地吐痰的也不罕見 最搞笑的是 狗大便有塑膠袋裝起來後 有些人還是亂丟 意義何在?

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
