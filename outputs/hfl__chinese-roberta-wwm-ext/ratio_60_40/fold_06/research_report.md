# Research Report: hfl/chinese-roberta-wwm-ext (60/40, fold 6/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (60/40, fold 6/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8074`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.0631, 'median': 18}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.9444, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8068 |
| Macro Precision | 0.8056 |
| Macro Recall | 0.798 |
| Macro F1 | 0.8014 |
| Weighted Precision | 0.8055 |
| Weighted Recall | 0.8068 |
| Weighted F1 | 0.8058 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8496 | 0.8192 | 0.8341 | 531 |
| neutral | 0.7333 | 0.7003 | 0.7164 | 754 |
| positive | 0.8339 | 0.8744 | 0.8537 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 435 | 66 | 30 |
| neutral | 66 | 528 | 160 |
| positive | 11 | 126 | 954 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999916
   Text: @許陪 你超黏的啦!謝謝

2. True: `neutral`, Pred: `positive`, Confidence: 0.999915
   Text: 大马铁粉 第一名

3. True: `neutral`, Pred: `positive`, Confidence: 0.999912
   Text: 原來、了解!太好了!以前有碰到過,但都不知道該怎麼辦...

4. True: `neutral`, Pred: `positive`, Confidence: 0.999911
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

5. True: `neutral`, Pred: `positive`, Confidence: 0.999911
   Text: 最後一句太爽了吧

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
