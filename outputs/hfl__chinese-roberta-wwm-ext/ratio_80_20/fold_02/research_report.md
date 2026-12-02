# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 2/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 2/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_80_20/fold_02/checkpoints/checkpoint-3328`
- Best selection metric: `0.7857`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.6151, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 30.9374, 'median': 17}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.787 |
| Macro Precision | 0.785 |
| Macro Recall | 0.791 |
| Macro F1 | 0.7877 |
| Weighted Precision | 0.7849 |
| Weighted Recall | 0.787 |
| Weighted F1 | 0.7857 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8351 | 0.8804 | 0.8571 | 184 |
| neutral | 0.698 | 0.6642 | 0.6807 | 268 |
| positive | 0.822 | 0.8285 | 0.8252 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 162 | 20 | 2 |
| neutral | 24 | 178 | 66 |
| positive | 8 | 57 | 314 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `neutral`, Confidence: 0.999909
   Text: @XuanLin等你再去澳門找答案,然後我想說當年立方的歌唱比賽,我也有看

2. True: `positive`, Pred: `neutral`, Confidence: 0.999908
   Text: 想請教rose spa那間是可以用什麼方式預約的

3. True: `negative`, Pred: `neutral`, Confidence: 0.999905
   Text: 到目前機台有什麼問題嗎

4. True: `negative`, Pred: `neutral`, Confidence: 0.999904
   Text: 台灣健保免費,你聽誰說的?

5. True: `negative`, Pred: `neutral`, Confidence: 0.999903
   Text: 我在台灣開公車一天15小時,月休四天

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
