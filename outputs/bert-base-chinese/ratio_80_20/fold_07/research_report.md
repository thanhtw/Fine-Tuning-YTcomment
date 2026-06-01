# Research Report: bert-base-chinese (80/20, fold 7/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 7/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8042`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 31.1534, 'median': 18}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 29.6911, 'median': 17.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.798 |
| Macro Precision | 0.7932 |
| Macro Recall | 0.7952 |
| Macro F1 | 0.7934 |
| Weighted Precision | 0.7951 |
| Weighted Recall | 0.798 |
| Weighted F1 | 0.7958 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8244 | 0.8647 | 0.844 | 266 |
| neutral | 0.7281 | 0.6605 | 0.6926 | 377 |
| positive | 0.8272 | 0.8606 | 0.8435 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 230 | 29 | 7 |
| neutral | 37 | 249 | 91 |
| positive | 12 | 64 | 469 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.999941
   Text: 公廁最有感,台灣除了百貨公司的公廁算乾淨,其他公園、停車場、加油站的公廁只有噁爛可以形容,常常都有尿騷味還有一堆沒公德心的的人亂丟的垃圾,而且幾乎都沒人清理 還有美感,中華式美學,唉..., 還有短視近利的在地商家

2. True: `positive`, Pred: `negative`, Confidence: 0.999941
   Text: 講幹話的時間 總是過得特別快

3. True: `neutral`, Pred: `negative`, Confidence: 0.999941
   Text: 有不少人是被騙點擊,看不到一分鐘就暫停了

4. True: `positive`, Pred: `negative`, Confidence: 0.999939
   Text: 今天廣告特別多

5. True: `neutral`, Pred: `negative`, Confidence: 0.999939
   Text: 真沒水準的人,已檢舉

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
