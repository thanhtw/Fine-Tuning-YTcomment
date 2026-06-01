# Research Report: hfl/chinese-roberta-wwm-ext (60/40)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (60/40)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Validation strategy: `10 repeated stratified train/test splits`
- Train/test ratio per split: `60/40`
- Average fold train/eval size: `3563` / `2376`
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
- Representation summary (train): `{'count': 35630, 'min': 3, 'max': 256, 'mean': 31.2455, 'median': 18.0}`
- Representation summary (test): `{'count': 23760, 'min': 3, 'max': 256, 'mean': 30.671, 'median': 17.0}`
- Average train label distribution per fold: `{'negative': 796.0, 'neutral': 1132.0, 'positive': 1635.0}`
- Average eval label distribution per fold: `{'negative': 531.0, 'neutral': 754.0, 'positive': 1091.0}`
- Split ratio label: `60/40`
- Fold metric means: `{'eval_loss': 1.378035, 'eval_accuracy': 0.809007, 'eval_precision_macro': 0.807653, 'eval_recall_macro': 0.804886, 'eval_f1_macro': 0.80591, 'eval_precision_weighted': 0.807922, 'eval_recall_weighted': 0.809007, 'eval_f1_weighted': 0.808098}`
- Fold metric stds: `{'eval_loss': 0.066112, 'eval_accuracy': 0.004835, 'eval_precision_macro': 0.006696, 'eval_recall_macro': 0.005937, 'eval_f1_macro': 0.00599, 'eval_precision_weighted': 0.004911, 'eval_recall_weighted': 0.004835, 'eval_f1_weighted': 0.004832}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.809 |
| Macro Precision | 0.8073 |
| Macro Recall | 0.8049 |
| Macro F1 | 0.8059 |
| Weighted Precision | 0.8076 |
| Weighted Recall | 0.809 |
| Weighted F1 | 0.8081 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8486 | 0.8476 | 0.8481 | 5310 |
| neutral | 0.7367 | 0.7048 | 0.7204 | 7540 |
| positive | 0.8367 | 0.8622 | 0.8493 | 10910 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 4501 | 605 | 204 |
| neutral | 594 | 5314 | 1632 |
| positive | 209 | 1294 | 9407 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999949
   Text: my god! 完全是日本的移居介紹

2. True: `neutral`, Pred: `positive`, Confidence: 0.999949
   Text: 笑到不行 美華真的太真實,沒有那個勢面 哈哈哈哈哈

3. True: `neutral`, Pred: `positive`, Confidence: 0.999947
   Text: 哇哈哈 我又看到最愛的台客了⋯⋯宇宙無敵的台客影片 就這樣吧⋯⋯拍心中分享心中 恣意隨性的想法都好

4. True: `neutral`, Pred: `positive`, Confidence: 0.999947
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

5. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: I still refuse to believe she’s partially Chihuahua.. she’s beagle!!!!!!!!!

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
