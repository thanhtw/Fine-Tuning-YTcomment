# Research Report: bert-base-chinese (80/20, fold 2/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 2/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_80_20/fold_02/checkpoints/checkpoint-2080`
- Best selection metric: `0.7814`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.4529, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 30.7726, 'median': 17}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.7858 |
| Macro Precision | 0.7895 |
| Macro Recall | 0.781 |
| Macro F1 | 0.7826 |
| Weighted Precision | 0.7826 |
| Weighted Recall | 0.7858 |
| Weighted F1 | 0.7814 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8541 | 0.8587 | 0.8564 | 184 |
| neutral | 0.7277 | 0.6082 | 0.6626 | 268 |
| positive | 0.7867 | 0.876 | 0.829 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 158 | 18 | 8 |
| neutral | 23 | 163 | 82 |
| positive | 4 | 43 | 332 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `neutral`, Confidence: 0.99979
   Text: Luke 同學怎麼有點貌似金宣虎

2. True: `positive`, Pred: `neutral`, Confidence: 0.999776
   Text: @XuanLin等你再去澳門找答案,然後我想說當年立方的歌唱比賽,我也有看

3. True: `positive`, Pred: `neutral`, Confidence: 0.999769
   Text: 想請教rose spa那間是可以用什麼方式預約的

4. True: `negative`, Pred: `neutral`, Confidence: 0.999762
   Text: 我在台灣開公車一天15小時,月休四天

5. True: `positive`, Pred: `neutral`, Confidence: 0.999761
   Text: 想要美萍美華VS舅舅小阿姨 還要美萍VS前夫

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
