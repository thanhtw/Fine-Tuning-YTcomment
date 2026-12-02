# Research Report: bert-base-chinese (80/20, fold 10/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 10/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_80_20/fold_10/checkpoints/checkpoint-1248`
- Best selection metric: `0.8003`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.5967, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 30.1974, 'median': 17}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8026 |
| Macro Precision | 0.7992 |
| Macro Recall | 0.7952 |
| Macro F1 | 0.7959 |
| Weighted Precision | 0.8006 |
| Weighted Recall | 0.8026 |
| Weighted F1 | 0.8003 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8138 | 0.8315 | 0.8226 | 184 |
| neutral | 0.7637 | 0.6754 | 0.7168 | 268 |
| positive | 0.8202 | 0.8786 | 0.8484 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 153 | 21 | 10 |
| neutral | 24 | 181 | 63 |
| positive | 11 | 35 | 333 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999375
   Text: 好期待有一天可以出現哆啦A夢版。 那就真的是美夢成真了

2. True: `neutral`, Pred: `positive`, Confidence: 0.99937
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

3. True: `neutral`, Pred: `positive`, Confidence: 0.999349
   Text: 我也期待多拉A夢被製作出來的一天!

4. True: `neutral`, Pred: `positive`, Confidence: 0.999341
   Text: 真的好辛苦 孕媽咪真的要好有耐心 而且要足夠的愛小孩

5. True: `neutral`, Pred: `positive`, Confidence: 0.999336
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
