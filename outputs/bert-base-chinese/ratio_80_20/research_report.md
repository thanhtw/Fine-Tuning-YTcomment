# Research Report: bert-base-chinese (80/20)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20)`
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
- Best selection metric: `0.8324`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 47510, 'min': 3, 'max': 256, 'mean': 31.0263, 'median': 17.0}`
- Representation summary (test): `{'count': 11880, 'min': 3, 'max': 256, 'mean': 30.1996, 'median': 17.0}`
- Average train label distribution per fold: `{'negative': 1061.0, 'neutral': 1509.0, 'positive': 2181.0}`
- Average eval label distribution per fold: `{'negative': 266.0, 'neutral': 377.0, 'positive': 545.0}`
- Split ratio label: `80/20`
- Fold metric means: `{'eval_loss': 1.42429, 'eval_accuracy': 0.809933, 'eval_precision_macro': 0.808274, 'eval_recall_macro': 0.808832, 'eval_f1_macro': 0.807921, 'eval_precision_weighted': 0.808263, 'eval_recall_weighted': 0.809933, 'eval_f1_weighted': 0.808488}`
- Fold metric stds: `{'eval_loss': 0.107002, 'eval_accuracy': 0.01237, 'eval_precision_macro': 0.014749, 'eval_recall_macro': 0.013322, 'eval_f1_macro': 0.013919, 'eval_precision_weighted': 0.01227, 'eval_recall_weighted': 0.01237, 'eval_f1_weighted': 0.012258}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8099 |
| Macro Precision | 0.8079 |
| Macro Recall | 0.8088 |
| Macro F1 | 0.8079 |
| Weighted Precision | 0.808 |
| Weighted Recall | 0.8099 |
| Weighted F1 | 0.8085 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8434 | 0.8726 | 0.8577 | 2660 |
| neutral | 0.7489 | 0.6952 | 0.721 | 3770 |
| positive | 0.8316 | 0.8587 | 0.8449 | 5450 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 2321 | 239 | 100 |
| neutral | 301 | 2621 | 848 |
| positive | 130 | 640 | 4680 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999964
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

2. True: `neutral`, Pred: `positive`, Confidence: 0.999964
   Text: Haha nice to meet you South Korean boy!

3. True: `negative`, Pred: `positive`, Confidence: 0.999963
   Text: 剪輯片師還是很神! 可惜拍攝的味道差了一味道 剛開始時雙C的感覺! 我也不知道怎摸說. 不是美景不美~是當初雙C的雀躍愉快的拍攝心情! 讓我快樂的觀賞

4. True: `neutral`, Pred: `positive`, Confidence: 0.99996
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

5. True: `neutral`, Pred: `positive`, Confidence: 0.99996
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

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
