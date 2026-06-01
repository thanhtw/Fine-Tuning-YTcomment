# Research Report: bert-base-chinese (60/40, fold 3/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (60/40, fold 3/10)`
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
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.0314, 'median': 18}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.6052, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8123 |
| Macro Precision | 0.8098 |
| Macro Recall | 0.8077 |
| Macro F1 | 0.8087 |
| Weighted Precision | 0.8119 |
| Weighted Recall | 0.8123 |
| Weighted F1 | 0.8121 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8457 | 0.8362 | 0.8409 | 531 |
| neutral | 0.7349 | 0.7281 | 0.7315 | 754 |
| positive | 0.8487 | 0.8588 | 0.8538 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 444 | 61 | 26 |
| neutral | 64 | 549 | 141 |
| positive | 17 | 137 | 937 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999919
   Text: 2026年還能聽到SISTAR的Shake It 二代粉感動ᅲᅲ

2. True: `neutral`, Pred: `positive`, Confidence: 0.999918
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

3. True: `neutral`, Pred: `positive`, Confidence: 0.999917
   Text: Hook也是宥真粉

4. True: `neutral`, Pred: `positive`, Confidence: 0.999916
   Text: @elephantgogo 世界卡刷到的嗎 好厲害啊

5. True: `neutral`, Pred: `positive`, Confidence: 0.999915
   Text: 哈哈哈哈哈整個很吉祥

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
