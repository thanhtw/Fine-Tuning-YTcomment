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
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_80_20/fold_07/checkpoints/checkpoint-3744`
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
| Accuracy | 0.8002 |
| Macro Precision | 0.7991 |
| Macro Recall | 0.8007 |
| Macro F1 | 0.7999 |
| Weighted Precision | 0.8012 |
| Weighted Recall | 0.8002 |
| Weighted F1 | 0.8006 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8378 | 0.8424 | 0.8401 | 184 |
| neutral | 0.7153 | 0.7313 | 0.7232 | 268 |
| positive | 0.8441 | 0.8285 | 0.8362 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 155 | 20 | 9 |
| neutral | 23 | 196 | 49 |
| positive | 7 | 58 | 314 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.999928
   Text: 這次標題 沒騙人

2. True: `positive`, Pred: `neutral`, Confidence: 0.999928
   Text: @XuanLin等你再去澳門找答案,然後我想說當年立方的歌唱比賽,我也有看

3. True: `neutral`, Pred: `negative`, Confidence: 0.999925
   Text: 廁所裡的擺假人真的可怕~

4. True: `neutral`, Pred: `negative`, Confidence: 0.999923
   Text: 上次去吃小滿西點覺得很普通...

5. True: `neutral`, Pred: `negative`, Confidence: 0.999923
   Text: 要翹課 我頂多看課堂 像這種不看課堂翹的 要嘛學霸 要嘛學渣

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
