# Research Report: bert-base-chinese (80/20, fold 7/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 7/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8006`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.5324, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 30.4549, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.7954 |
| Macro Precision | 0.7962 |
| Macro Recall | 0.7939 |
| Macro F1 | 0.7948 |
| Weighted Precision | 0.7974 |
| Weighted Recall | 0.7954 |
| Weighted F1 | 0.7962 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8436 | 0.8207 | 0.832 | 184 |
| neutral | 0.7036 | 0.7351 | 0.719 | 268 |
| positive | 0.8414 | 0.8259 | 0.8336 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 151 | 24 | 9 |
| neutral | 21 | 197 | 50 |
| positive | 7 | 59 | 313 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.999932
   Text: 這次標題 沒騙人

2. True: `positive`, Pred: `neutral`, Confidence: 0.999932
   Text: @XuanLin等你再去澳門找答案,然後我想說當年立方的歌唱比賽,我也有看

3. True: `neutral`, Pred: `negative`, Confidence: 0.999931
   Text: 廁所裡的擺假人真的可怕~

4. True: `neutral`, Pred: `negative`, Confidence: 0.99993
   Text: 上次去吃小滿西點覺得很普通...

5. True: `positive`, Pred: `negative`, Confidence: 0.999925
   Text: 我個人覺得很棒很用心他們花很多的金錢跟心力從台灣跑到那麼遠的地方去拍攝還說無聊!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
