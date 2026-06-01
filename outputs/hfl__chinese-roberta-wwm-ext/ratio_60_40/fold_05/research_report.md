# Research Report: hfl/chinese-roberta-wwm-ext (60/40, fold 5/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (60/40, fold 5/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8016`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.0457, 'median': 18}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.9705, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8018 |
| Macro Precision | 0.7991 |
| Macro Recall | 0.795 |
| Macro F1 | 0.797 |
| Weighted Precision | 0.8015 |
| Weighted Recall | 0.8018 |
| Weighted F1 | 0.8016 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8375 | 0.8154 | 0.8263 | 531 |
| neutral | 0.7183 | 0.7135 | 0.7159 | 754 |
| positive | 0.8414 | 0.8561 | 0.8487 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 433 | 80 | 18 |
| neutral | 58 | 538 | 158 |
| positive | 26 | 131 | 934 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `neutral`, Confidence: 0.999932
   Text: 想請教rose spa那間是可以用什麼方式預約的

2. True: `positive`, Pred: `neutral`, Confidence: 0.99993
   Text: 看了會眼框紅

3. True: `positive`, Pred: `neutral`, Confidence: 0.999929
   Text: 看完想去買一瓶來做菜是正常的嗎

4. True: `positive`, Pred: `neutral`, Confidence: 0.999929
   Text: 因為ASML幾億的機子都賣來台灣

5. True: `negative`, Pred: `neutral`, Confidence: 0.999928
   Text: 看到洗馬桶幾次,快吐了,

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
