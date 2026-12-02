# Research Report: bert-base-chinese (80/20, fold 1/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 1/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.7984`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.3145, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 31.3261, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.793 |
| Macro Precision | 0.7961 |
| Macro Recall | 0.7883 |
| Macro F1 | 0.7918 |
| Weighted Precision | 0.7921 |
| Weighted Recall | 0.793 |
| Weighted F1 | 0.7922 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8588 | 0.8261 | 0.8421 | 184 |
| neutral | 0.716 | 0.6866 | 0.701 | 268 |
| positive | 0.8136 | 0.8522 | 0.8325 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 152 | 22 | 10 |
| neutral | 20 | 184 | 64 |
| positive | 5 | 51 | 323 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999936
   Text: Birdy 的毛披肩很溫暖 很對比 你穿好少

2. True: `neutral`, Pred: `positive`, Confidence: 0.999932
   Text: 耶!你喜歡風景太好了

3. True: `neutral`, Pred: `positive`, Confidence: 0.999931
   Text: 刚从邦劳潜水回来几天而以,你又让我十分的想念大海了

4. True: `neutral`, Pred: `positive`, Confidence: 0.999923
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

5. True: `neutral`, Pred: `positive`, Confidence: 0.999922
   Text: 讚!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
