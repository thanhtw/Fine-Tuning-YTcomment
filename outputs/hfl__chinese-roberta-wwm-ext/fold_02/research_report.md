# Research Report: hfl/chinese-roberta-wwm-ext (fold 2/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (fold 2/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/fold_02/checkpoints/checkpoint-6021`
- Best selection metric: `0.8304`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 30.9699, 'median': 17}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 31.4276, 'median': 17.5}`
- Train label distribution: `{'negative': 1194, 'neutral': 1698, 'positive': 2453}`
- Test label distribution: `{'negative': 133, 'neutral': 188, 'positive': 273}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.83 |
| Macro Precision | 0.8335 |
| Macro Recall | 0.8241 |
| Macro F1 | 0.8284 |
| Weighted Precision | 0.8315 |
| Weighted Recall | 0.83 |
| Weighted F1 | 0.8304 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8952 | 0.8346 | 0.8638 | 133 |
| neutral | 0.7461 | 0.766 | 0.7559 | 188 |
| positive | 0.8592 | 0.8718 | 0.8655 | 273 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 111 | 17 | 5 |
| neutral | 10 | 144 | 34 |
| positive | 3 | 32 | 238 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `negative`, Confidence: 0.999907
   Text: 今天廣告特別多

2. True: `neutral`, Pred: `positive`, Confidence: 0.999907
   Text: 那個“嗯”的回應真的好可愛?

3. True: `neutral`, Pred: `positive`, Confidence: 0.999904
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

4. True: `neutral`, Pred: `positive`, Confidence: 0.999903
   Text: 小象黑发更好看!这边的香蕉饮食有趣哎,还包肉

5. True: `neutral`, Pred: `negative`, Confidence: 0.999899
   Text: 有啦 當然有髒亂的地方 隨地吐痰的也不罕見 最搞笑的是 狗大便有塑膠袋裝起來後 有些人還是亂丟 意義何在?

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
