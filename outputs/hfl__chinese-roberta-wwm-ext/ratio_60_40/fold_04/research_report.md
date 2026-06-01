# Research Report: hfl/chinese-roberta-wwm-ext (60/40, fold 4/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (60/40, fold 4/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8126`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.1889, 'median': 18}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.7559, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8106 |
| Macro Precision | 0.8098 |
| Macro Recall | 0.8068 |
| Macro F1 | 0.8068 |
| Weighted Precision | 0.8081 |
| Weighted Recall | 0.8106 |
| Weighted F1 | 0.8078 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8455 | 0.8757 | 0.8603 | 531 |
| neutral | 0.7629 | 0.6658 | 0.711 | 754 |
| positive | 0.8211 | 0.879 | 0.849 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 465 | 43 | 23 |
| neutral | 66 | 502 | 186 |
| positive | 19 | 113 | 959 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999924
   Text: 要吃好吃的東西喔

2. True: `neutral`, Pred: `positive`, Confidence: 0.999923
   Text: 好想跟弦來一場大胃王馬拉松

3. True: `neutral`, Pred: `positive`, Confidence: 0.999923
   Text: 耶!你喜歡風景太好了

4. True: `neutral`, Pred: `positive`, Confidence: 0.999923
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

5. True: `neutral`, Pred: `positive`, Confidence: 0.999923
   Text: 真的好辛苦 孕媽咪真的要好有耐心 而且要足夠的愛小孩

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
