# Research Report: bert-base-chinese (60/40, fold 5/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (60/40, fold 5/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8113`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 30.9026, 'median': 17}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.7984, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8098 |
| Macro Precision | 0.807 |
| Macro Recall | 0.8044 |
| Macro F1 | 0.8056 |
| Weighted Precision | 0.8091 |
| Weighted Recall | 0.8098 |
| Weighted F1 | 0.8094 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8419 | 0.8324 | 0.8371 | 531 |
| neutral | 0.7338 | 0.7202 | 0.7269 | 754 |
| positive | 0.8452 | 0.8607 | 0.8529 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 442 | 71 | 18 |
| neutral | 57 | 543 | 154 |
| positive | 26 | 126 | 939 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `neutral`, Confidence: 0.999937
   Text: 在香港的台灣人~

2. True: `positive`, Pred: `neutral`, Confidence: 0.999935
   Text: 關島比夏威夷便宜了,沒有一定給小費,這比美國本土省很大

3. True: `positive`, Pred: `neutral`, Confidence: 0.999933
   Text: 听声音,还以为是舒淇在直播。中美洲这些国家好像都差不多 。

4. True: `negative`, Pred: `neutral`, Confidence: 0.999931
   Text: 9:28 沒有一個澳門人會接受你這個吃法!!!!!!!!!!!!!! 另外, 安德魯的老婆離婚後分家後開了瑪嘉烈, 然而瑪嘉烈把配方賣給KFC, 而附帶條件是澳門的KFC不能賣葡撻

5. True: `negative`, Pred: `neutral`, Confidence: 0.999931
   Text: 9:28 沒有一個澳門人會接受你這個吃法!!!!!!!!!!!!!! 另外, 安德魯的老婆離婚後分家後開了瑪嘉烈, 然而瑪嘉烈把配方賣給KFC, 而附帶條件是澳門的KFC不能賣葡撻

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
