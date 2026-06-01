# Research Report: hfl/chinese-roberta-wwm-ext (70/30, fold 3/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (70/30, fold 3/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8247`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 30.8925, 'median': 17}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 31.303, 'median': 17.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8232 |
| Macro Precision | 0.8225 |
| Macro Recall | 0.82 |
| Macro F1 | 0.8206 |
| Weighted Precision | 0.8214 |
| Weighted Recall | 0.8232 |
| Weighted F1 | 0.8216 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8593 | 0.8744 | 0.8667 | 398 |
| neutral | 0.7692 | 0.7067 | 0.7366 | 566 |
| positive | 0.839 | 0.879 | 0.8585 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 348 | 39 | 11 |
| neutral | 39 | 400 | 127 |
| positive | 18 | 81 | 719 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `neutral`, Confidence: 0.999943
   Text: 敲碗美萍跟李爸啦~~~~

2. True: `negative`, Pred: `neutral`, Confidence: 0.999942
   Text: 拍謝有些地方收音沒收好

3. True: `positive`, Pred: `neutral`, Confidence: 0.99994
   Text: 請問互可可以跟你求炸雞的完整食譜ㄇ

4. True: `positive`, Pred: `neutral`, Confidence: 0.999939
   Text: 想請教rose spa那間是可以用什麼方式預約的

5. True: `neutral`, Pred: `positive`, Confidence: 0.999937
   Text: 紐約 看完影片來查從紐約飛貝里斯的機票了! 一直以來感謝celine用影片帶給我們的美好! 看到海牛那段直接落淚了!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
