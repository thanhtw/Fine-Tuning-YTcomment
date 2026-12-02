# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 7/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 7/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_80_20/fold_07/checkpoints/checkpoint-832`
- Best selection metric: `0.7891`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.7015, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 30.5921, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.787 |
| Macro Precision | 0.7889 |
| Macro Recall | 0.7891 |
| Macro F1 | 0.7876 |
| Weighted Precision | 0.7944 |
| Weighted Recall | 0.787 |
| Weighted F1 | 0.7891 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8278 | 0.8098 | 0.8187 | 184 |
| neutral | 0.6799 | 0.7687 | 0.7215 | 268 |
| positive | 0.8592 | 0.7889 | 0.8226 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 149 | 27 | 8 |
| neutral | 21 | 206 | 41 |
| positive | 10 | 70 | 299 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `negative`, Confidence: 0.995144
   Text: 那個花車也太誇張

2. True: `neutral`, Pred: `negative`, Confidence: 0.99482
   Text: 廁所裡的擺假人真的可怕~

3. True: `neutral`, Pred: `negative`, Confidence: 0.994795
   Text: 有懶人包嗎

4. True: `neutral`, Pred: `negative`, Confidence: 0.994572
   Text: 那椅子不夠舒服的!

5. True: `neutral`, Pred: `positive`, Confidence: 0.993478
   Text: 謝謝你感動

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
