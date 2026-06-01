# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 7/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 7/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8081`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 31.3052, 'median': 18}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 29.8577, 'median': 17.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8098 |
| Macro Precision | 0.8055 |
| Macro Recall | 0.8081 |
| Macro F1 | 0.8062 |
| Weighted Precision | 0.8076 |
| Weighted Recall | 0.8098 |
| Weighted F1 | 0.8081 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8315 | 0.8722 | 0.8514 | 266 |
| neutral | 0.7471 | 0.6897 | 0.7172 | 377 |
| positive | 0.8378 | 0.8624 | 0.8499 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 232 | 28 | 6 |
| neutral | 32 | 260 | 85 |
| positive | 15 | 60 | 470 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.999927
   Text: 有啦 當然有髒亂的地方 隨地吐痰的也不罕見 最搞笑的是 狗大便有塑膠袋裝起來後 有些人還是亂丟 意義何在?

2. True: `neutral`, Pred: `negative`, Confidence: 0.999923
   Text: 甘草糖不就是德國那個噁心的糖果嗎??

3. True: `neutral`, Pred: `negative`, Confidence: 0.999922
   Text: 公廁最有感,台灣除了百貨公司的公廁算乾淨,其他公園、停車場、加油站的公廁只有噁爛可以形容,常常都有尿騷味還有一堆沒公德心的的人亂丟的垃圾,而且幾乎都沒人清理 還有美感,中華式美學,唉..., 還有短視近利的在地商家

4. True: `positive`, Pred: `negative`, Confidence: 0.999918
   Text: 今天廣告特別多

5. True: `positive`, Pred: `negative`, Confidence: 0.999917
   Text: 不知道為什麼覺得二刷互鼻都不會覺得無聊

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
