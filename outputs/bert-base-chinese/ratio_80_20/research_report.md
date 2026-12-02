# Research Report: bert-base-chinese (80/20)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Validation strategy: `10 repeated stratified train/test splits`
- Train/test ratio per split: `80/20`
- Average fold train/eval size: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_80_20/fold_04/checkpoints/checkpoint-4160`
- Best selection metric: `0.8247`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 33230, 'min': 3, 'max': 256, 'mean': 31.4019, 'median': 18.0}`
- Representation summary (test): `{'count': 8310, 'min': 3, 'max': 256, 'mean': 30.9767, 'median': 18.0}`
- Average train label distribution per fold: `{'negative': 736.0, 'neutral': 1070.0, 'positive': 1517.0}`
- Average eval label distribution per fold: `{'negative': 184.0, 'neutral': 268.0, 'positive': 379.0}`
- Split ratio label: `80/20`
- Fold metric means: `{'eval_loss': 1.163906, 'eval_accuracy': 0.799037, 'eval_precision_macro': 0.797294, 'eval_recall_macro': 0.797679, 'eval_f1_macro': 0.796475, 'eval_precision_weighted': 0.799113, 'eval_recall_weighted': 0.799037, 'eval_f1_weighted': 0.798144}`
- Fold metric stds: `{'eval_loss': 0.277326, 'eval_accuracy': 0.01038, 'eval_precision_macro': 0.011296, 'eval_recall_macro': 0.010078, 'eval_f1_macro': 0.01094, 'eval_precision_weighted': 0.010747, 'eval_recall_weighted': 0.01038, 'eval_f1_weighted': 0.011249}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.799 |
| Macro Precision | 0.7958 |
| Macro Recall | 0.7977 |
| Macro F1 | 0.7966 |
| Weighted Precision | 0.7978 |
| Weighted Recall | 0.799 |
| Weighted F1 | 0.7983 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8271 | 0.8473 | 0.837 | 1840 |
| neutral | 0.7261 | 0.7004 | 0.713 | 2680 |
| positive | 0.8344 | 0.8454 | 0.8398 | 3790 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 1559 | 203 | 78 |
| neutral | 245 | 1877 | 558 |
| positive | 81 | 505 | 3204 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.999928
   Text: 這次標題 沒騙人

2. True: `positive`, Pred: `neutral`, Confidence: 0.999928
   Text: @XuanLin等你再去澳門找答案,然後我想說當年立方的歌唱比賽,我也有看

3. True: `negative`, Pred: `positive`, Confidence: 0.999925
   Text: 謝謝妳總是帶我們看這個世界很多人不想去的奇幻角落,給妳一個respect I

4. True: `neutral`, Pred: `negative`, Confidence: 0.999925
   Text: 廁所裡的擺假人真的可怕~

5. True: `neutral`, Pred: `positive`, Confidence: 0.999924
   Text: 無時無刻都說好飽...哈 是我的生活寫照 笑死 然後繼續吃...吃貨在一起就是灰常開心

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
- `cross_validation_metrics.csv`
- `fold_01/ ... fold_10/`
