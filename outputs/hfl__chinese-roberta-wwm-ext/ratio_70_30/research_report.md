# Research Report: hfl/chinese-roberta-wwm-ext (70/30)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (70/30)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Validation strategy: `10 repeated stratified train/test splits`
- Train/test ratio per split: `70/30`
- Average fold train/eval size: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8267`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 41570, 'min': 3, 'max': 256, 'mean': 30.9811, 'median': 17.0}`
- Representation summary (test): `{'count': 17820, 'min': 3, 'max': 256, 'mean': 31.0962, 'median': 17.0}`
- Average train label distribution per fold: `{'negative': 929.0, 'neutral': 1320.0, 'positive': 1908.0}`
- Average eval label distribution per fold: `{'negative': 398.0, 'neutral': 566.0, 'positive': 818.0}`
- Split ratio label: `70/30`
- Fold metric means: `{'eval_loss': 1.336526, 'eval_accuracy': 0.816723, 'eval_precision_macro': 0.815527, 'eval_recall_macro': 0.814387, 'eval_f1_macro': 0.814441, 'eval_precision_weighted': 0.815158, 'eval_recall_weighted': 0.816723, 'eval_f1_weighted': 0.815431}`
- Fold metric stds: `{'eval_loss': 0.082783, 'eval_accuracy': 0.009474, 'eval_precision_macro': 0.010774, 'eval_recall_macro': 0.010268, 'eval_f1_macro': 0.010243, 'eval_precision_weighted': 0.009464, 'eval_recall_weighted': 0.009474, 'eval_f1_weighted': 0.009317}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8167 |
| Macro Precision | 0.8152 |
| Macro Recall | 0.8144 |
| Macro F1 | 0.8145 |
| Weighted Precision | 0.8149 |
| Weighted Recall | 0.8167 |
| Weighted F1 | 0.8154 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8547 | 0.8704 | 0.8624 | 3980 |
| neutral | 0.7519 | 0.7046 | 0.7275 | 5660 |
| positive | 0.8392 | 0.8682 | 0.8535 | 8180 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 3464 | 398 | 118 |
| neutral | 429 | 3988 | 1243 |
| positive | 160 | 918 | 7102 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999956
   Text: 我買了 期待收到

2. True: `neutral`, Pred: `positive`, Confidence: 0.999956
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

3. True: `neutral`, Pred: `positive`, Confidence: 0.999956
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

4. True: `neutral`, Pred: `positive`, Confidence: 0.999954
   Text: 結了~YT有發影片喔

5. True: `neutral`, Pred: `positive`, Confidence: 0.999954
   Text: 2:44 我一直都想要買這組刨絲器~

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
