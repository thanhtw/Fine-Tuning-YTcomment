# Research Report: hfl/chinese-roberta-wwm-ext (80/20)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Validation strategy: `10 repeated stratified train/test splits`
- Train/test ratio per split: `80/20`
- Average fold train/eval size: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8348`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 47510, 'min': 3, 'max': 256, 'mean': 31.178, 'median': 18.0}`
- Representation summary (test): `{'count': 11880, 'min': 3, 'max': 256, 'mean': 30.3664, 'median': 17.0}`
- Average train label distribution per fold: `{'negative': 1061.0, 'neutral': 1509.0, 'positive': 2181.0}`
- Average eval label distribution per fold: `{'negative': 266.0, 'neutral': 377.0, 'positive': 545.0}`
- Split ratio label: `80/20`
- Fold metric means: `{'eval_loss': 1.354111, 'eval_accuracy': 0.816077, 'eval_precision_macro': 0.815765, 'eval_recall_macro': 0.813488, 'eval_f1_macro': 0.814182, 'eval_precision_weighted': 0.814627, 'eval_recall_weighted': 0.816077, 'eval_f1_weighted': 0.814888}`
- Fold metric stds: `{'eval_loss': 0.102659, 'eval_accuracy': 0.010345, 'eval_precision_macro': 0.011764, 'eval_recall_macro': 0.011964, 'eval_f1_macro': 0.011736, 'eval_precision_weighted': 0.010158, 'eval_recall_weighted': 0.010345, 'eval_f1_weighted': 0.010144}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8161 |
| Macro Precision | 0.8156 |
| Macro Recall | 0.8135 |
| Macro F1 | 0.8142 |
| Weighted Precision | 0.8145 |
| Weighted Recall | 0.8161 |
| Weighted F1 | 0.8149 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8581 | 0.8662 | 0.8621 | 2660 |
| neutral | 0.753 | 0.7077 | 0.7297 | 3770 |
| positive | 0.8356 | 0.8666 | 0.8508 | 5450 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 2304 | 254 | 102 |
| neutral | 275 | 2668 | 827 |
| positive | 106 | 621 | 4723 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999949
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

2. True: `neutral`, Pred: `positive`, Confidence: 0.999948
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

3. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

4. True: `neutral`, Pred: `positive`, Confidence: 0.999944
   Text: Haha nice to meet you South Korean boy!

5. True: `neutral`, Pred: `negative`, Confidence: 0.999944
   Text: 小心野生猴群,被攻擊一點都不好玩。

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
