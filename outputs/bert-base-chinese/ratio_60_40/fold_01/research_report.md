# Research Report: bert-base-chinese (60/40, fold 1/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (60/40, fold 1/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8154`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.5363, 'median': 18}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 29.8481, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8152 |
| Macro Precision | 0.8156 |
| Macro Recall | 0.8126 |
| Macro F1 | 0.813 |
| Weighted Precision | 0.8131 |
| Weighted Recall | 0.8152 |
| Weighted F1 | 0.8131 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.855 | 0.8776 | 0.8662 | 531 |
| neutral | 0.7671 | 0.6857 | 0.7241 | 754 |
| positive | 0.8245 | 0.8744 | 0.8488 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 466 | 43 | 22 |
| neutral | 56 | 517 | 181 |
| positive | 23 | 114 | 954 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.99996
   Text: 自己找~~好好笑 阿北好可愛

2. True: `neutral`, Pred: `positive`, Confidence: 0.99996
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

3. True: `neutral`, Pred: `positive`, Confidence: 0.99996
   Text: 看來又要來一架了 小阿姨加油

4. True: `neutral`, Pred: `positive`, Confidence: 0.99996
   Text: Haha nice to meet you South Korean boy!

5. True: `neutral`, Pred: `positive`, Confidence: 0.999959
   Text: 真的好辛苦 孕媽咪真的要好有耐心 而且要足夠的愛小孩

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
