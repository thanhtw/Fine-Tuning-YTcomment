# Research Report: bert-base-chinese (70/30)

## 1. Experimental Setup

- Model: `bert-base-chinese (70/30)`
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
- Best selection metric: `0.8329`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 41570, 'min': 3, 'max': 256, 'mean': 30.826, 'median': 17.0}`
- Representation summary (test): `{'count': 17820, 'min': 3, 'max': 256, 'mean': 30.9425, 'median': 17.0}`
- Average train label distribution per fold: `{'negative': 929.0, 'neutral': 1320.0, 'positive': 1908.0}`
- Average eval label distribution per fold: `{'negative': 398.0, 'neutral': 566.0, 'positive': 818.0}`
- Split ratio label: `70/30`
- Fold metric means: `{'eval_loss': 1.382691, 'eval_accuracy': 0.814927, 'eval_precision_macro': 0.813198, 'eval_recall_macro': 0.812788, 'eval_f1_macro': 0.812606, 'eval_precision_weighted': 0.813676, 'eval_recall_weighted': 0.814927, 'eval_f1_weighted': 0.813945}`
- Fold metric stds: `{'eval_loss': 0.06946, 'eval_accuracy': 0.008883, 'eval_precision_macro': 0.011136, 'eval_recall_macro': 0.009122, 'eval_f1_macro': 0.009862, 'eval_precision_weighted': 0.009287, 'eval_recall_weighted': 0.008883, 'eval_f1_weighted': 0.009068}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8149 |
| Macro Precision | 0.8129 |
| Macro Recall | 0.8128 |
| Macro F1 | 0.8127 |
| Weighted Precision | 0.8135 |
| Weighted Recall | 0.8149 |
| Weighted F1 | 0.814 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8496 | 0.8641 | 0.8568 | 3980 |
| neutral | 0.7481 | 0.7122 | 0.7297 | 5660 |
| positive | 0.8411 | 0.8621 | 0.8515 | 8180 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 3439 | 409 | 132 |
| neutral | 429 | 4031 | 1200 |
| positive | 180 | 948 | 7052 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999958
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

2. True: `neutral`, Pred: `positive`, Confidence: 0.999958
   Text: 這部片是白色的 ,眼睛亮整集 非常痛

3. True: `neutral`, Pred: `positive`, Confidence: 0.999957
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

4. True: `neutral`, Pred: `positive`, Confidence: 0.999956
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

5. True: `neutral`, Pred: `positive`, Confidence: 0.999955
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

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
