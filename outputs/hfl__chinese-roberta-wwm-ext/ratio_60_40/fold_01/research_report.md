# Research Report: hfl/chinese-roberta-wwm-ext (60/40, fold 1/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (60/40, fold 1/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8145`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.6991, 'median': 18}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 29.9907, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8148 |
| Macro Precision | 0.8184 |
| Macro Recall | 0.8103 |
| Macro F1 | 0.8138 |
| Weighted Precision | 0.8137 |
| Weighted Recall | 0.8148 |
| Weighted F1 | 0.8137 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8781 | 0.855 | 0.8664 | 531 |
| neutral | 0.7521 | 0.7042 | 0.7274 | 754 |
| positive | 0.8248 | 0.8717 | 0.8476 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 454 | 57 | 20 |
| neutral | 41 | 531 | 182 |
| positive | 22 | 118 | 951 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999939
   Text: Awww thank u!

2. True: `neutral`, Pred: `positive`, Confidence: 0.999939
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

3. True: `neutral`, Pred: `positive`, Confidence: 0.999938
   Text: 好愛看雙寶

4. True: `neutral`, Pred: `positive`, Confidence: 0.999938
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

5. True: `neutral`, Pred: `positive`, Confidence: 0.999937
   Text: 辛苦了!上帝同在

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
