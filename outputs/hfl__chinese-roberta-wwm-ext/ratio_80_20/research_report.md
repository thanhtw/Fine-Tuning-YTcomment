# Research Report: hfl/chinese-roberta-wwm-ext (80/20)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20)`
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
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_80_20/fold_04/checkpoints/checkpoint-1248`
- Best selection metric: `0.8129`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 33230, 'min': 3, 'max': 256, 'mean': 31.5622, 'median': 18.0}`
- Representation summary (test): `{'count': 8310, 'min': 3, 'max': 256, 'mean': 31.1491, 'median': 18.0}`
- Average train label distribution per fold: `{'negative': 736.0, 'neutral': 1070.0, 'positive': 1517.0}`
- Average eval label distribution per fold: `{'negative': 184.0, 'neutral': 268.0, 'positive': 379.0}`
- Split ratio label: `80/20`
- Fold metric means: `{'eval_loss': 1.116946, 'eval_accuracy': 0.800481, 'eval_precision_macro': 0.800862, 'eval_recall_macro': 0.798241, 'eval_f1_macro': 0.798948, 'eval_precision_weighted': 0.801843, 'eval_recall_weighted': 0.800481, 'eval_f1_weighted': 0.800589}`
- Fold metric stds: `{'eval_loss': 0.347556, 'eval_accuracy': 0.008281, 'eval_precision_macro': 0.007973, 'eval_recall_macro': 0.007822, 'eval_f1_macro': 0.007317, 'eval_precision_weighted': 0.008284, 'eval_recall_weighted': 0.008281, 'eval_f1_weighted': 0.008099}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8005 |
| Macro Precision | 0.8002 |
| Macro Recall | 0.7982 |
| Macro F1 | 0.7992 |
| Weighted Precision | 0.8011 |
| Weighted Recall | 0.8005 |
| Weighted F1 | 0.8008 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8434 | 0.8283 | 0.8358 | 1840 |
| neutral | 0.717 | 0.7287 | 0.7228 | 2680 |
| positive | 0.8402 | 0.8377 | 0.8389 | 3790 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 1524 | 237 | 79 |
| neutral | 202 | 1953 | 525 |
| positive | 81 | 534 | 3175 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999933
   Text: 好久不見!很懷念直播的時候!謝謝你還記得!超開心的跟大家一起打鬧

2. True: `neutral`, Pred: `positive`, Confidence: 0.999929
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

3. True: `neutral`, Pred: `positive`, Confidence: 0.999927
   Text: 好期待有一天可以出現哆啦A夢版。 那就真的是美夢成真了

4. True: `neutral`, Pred: `positive`, Confidence: 0.999925
   Text: Haha nice to meet you South Korean boy!

5. True: `neutral`, Pred: `positive`, Confidence: 0.999924
   Text: 今天剛入手x5正打算跟白沙屯媽祖進香剛好看到妳的教學真的很即時又很好學 謝謝妳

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
