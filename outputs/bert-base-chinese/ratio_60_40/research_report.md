# Research Report: bert-base-chinese (60/40)

## 1. Experimental Setup

- Model: `bert-base-chinese (60/40)`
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
- Best selection metric: `0.8233`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 35630, 'min': 3, 'max': 256, 'mean': 31.0926, 'median': 18.0}`
- Representation summary (test): `{'count': 23760, 'min': 3, 'max': 256, 'mean': 30.5134, 'median': 17.0}`
- Average train label distribution per fold: `{'negative': 796.0, 'neutral': 1132.0, 'positive': 1635.0}`
- Average eval label distribution per fold: `{'negative': 531.0, 'neutral': 754.0, 'positive': 1091.0}`
- Split ratio label: `60/40`
- Fold metric means: `{'eval_loss': 1.423286, 'eval_accuracy': 0.808838, 'eval_precision_macro': 0.806778, 'eval_recall_macro': 0.805504, 'eval_f1_macro': 0.805676, 'eval_precision_weighted': 0.807595, 'eval_recall_weighted': 0.808838, 'eval_f1_weighted': 0.80776}`
- Fold metric stds: `{'eval_loss': 0.03993, 'eval_accuracy': 0.008009, 'eval_precision_macro': 0.008847, 'eval_recall_macro': 0.008931, 'eval_f1_macro': 0.00836, 'eval_precision_weighted': 0.007745, 'eval_recall_weighted': 0.008009, 'eval_f1_weighted': 0.007547}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8088 |
| Macro Precision | 0.8064 |
| Macro Recall | 0.8055 |
| Macro F1 | 0.8057 |
| Weighted Precision | 0.8072 |
| Weighted Recall | 0.8088 |
| Weighted F1 | 0.8078 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8423 | 0.854 | 0.8481 | 5310 |
| neutral | 0.7407 | 0.7013 | 0.7205 | 7540 |
| positive | 0.8361 | 0.8611 | 0.8484 | 10910 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 4535 | 568 | 207 |
| neutral | 617 | 5288 | 1635 |
| positive | 232 | 1283 | 9395 |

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
- `cross_validation_metrics.csv`
- `fold_01/ ... fold_10/`
