# Research Report: hfl/chinese-roberta-wwm-ext (60/40, fold 9/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (60/40, fold 9/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8193`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.4679, 'median': 18}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.3375, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.819 |
| Macro Precision | 0.8207 |
| Macro Recall | 0.8155 |
| Macro F1 | 0.818 |
| Weighted Precision | 0.8189 |
| Weighted Recall | 0.819 |
| Weighted F1 | 0.8189 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8757 | 0.8493 | 0.8623 | 531 |
| neutral | 0.7416 | 0.7347 | 0.7382 | 754 |
| positive | 0.8447 | 0.8625 | 0.8535 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 451 | 58 | 22 |
| neutral | 49 | 554 | 151 |
| positive | 15 | 135 | 941 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.999898
   Text: 公廁最有感,台灣除了百貨公司的公廁算乾淨,其他公園、停車場、加油站的公廁只有噁爛可以形容,常常都有尿騷味還有一堆沒公德心的的人亂丟的垃圾,而且幾乎都沒人清理 還有美感,中華式美學,唉..., 還有短視近利的在地商家

2. True: `positive`, Pred: `negative`, Confidence: 0.999895
   Text: 今天廣告特別多

3. True: `positive`, Pred: `negative`, Confidence: 0.999894
   Text: 我個人覺得很棒很用心他們花很多的金錢跟心力從台灣跑到那麼遠的地方去拍攝還說無聊!

4. True: `neutral`, Pred: `negative`, Confidence: 0.999891
   Text: 這個業配內容太值得!! insta真是會找人!含金量超高

5. True: `positive`, Pred: `neutral`, Confidence: 0.999891
   Text: 想請教rose spa那間是可以用什麼方式預約的

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
