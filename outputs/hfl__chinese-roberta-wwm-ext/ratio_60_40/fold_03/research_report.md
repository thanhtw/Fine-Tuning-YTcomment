# Research Report: hfl/chinese-roberta-wwm-ext (60/40, fold 3/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (60/40, fold 3/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8196`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.169, 'median': 18}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.7858, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8114 |
| Macro Precision | 0.8059 |
| Macro Recall | 0.809 |
| Macro F1 | 0.8072 |
| Weighted Precision | 0.8103 |
| Weighted Recall | 0.8114 |
| Weighted F1 | 0.8107 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8258 | 0.8569 | 0.841 | 531 |
| neutral | 0.7417 | 0.7122 | 0.7267 | 754 |
| positive | 0.8501 | 0.8579 | 0.854 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 455 | 51 | 25 |
| neutral | 77 | 537 | 140 |
| positive | 19 | 136 | 936 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.99993
   Text: 哇哈哈 我又看到最愛的台客了⋯⋯宇宙無敵的台客影片 就這樣吧⋯⋯拍心中分享心中 恣意隨性的想法都好

2. True: `neutral`, Pred: `positive`, Confidence: 0.999929
   Text: 看完好想去瑞典呀

3. True: `neutral`, Pred: `positive`, Confidence: 0.999928
   Text: 好愛看雙寶

4. True: `negative`, Pred: `positive`, Confidence: 0.999928
   Text: 今天廣告特別多

5. True: `neutral`, Pred: `positive`, Confidence: 0.999927
   Text: 謝謝你每次的可愛留言

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
