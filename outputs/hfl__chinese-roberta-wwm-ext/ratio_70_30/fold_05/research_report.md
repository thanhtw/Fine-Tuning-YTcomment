# Research Report: hfl/chinese-roberta-wwm-ext (70/30, fold 5/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (70/30, fold 5/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8243`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 31.0476, 'median': 17}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 30.9411, 'median': 18.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8187 |
| Macro Precision | 0.8172 |
| Macro Recall | 0.8195 |
| Macro F1 | 0.8171 |
| Weighted Precision | 0.8165 |
| Weighted Recall | 0.8187 |
| Weighted F1 | 0.8164 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8467 | 0.902 | 0.8735 | 398 |
| neutral | 0.7734 | 0.6873 | 0.7278 | 566 |
| positive | 0.8316 | 0.8692 | 0.85 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 359 | 24 | 15 |
| neutral | 48 | 389 | 129 |
| positive | 17 | 90 | 711 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999947
   Text: 耶!你喜歡風景太好了

2. True: `neutral`, Pred: `positive`, Confidence: 0.999946
   Text: 2026 想要減肥成功

3. True: `neutral`, Pred: `positive`, Confidence: 0.999946
   Text: 好愛看雙寶

4. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: @happyariel辛苦愛迪生了

5. True: `neutral`, Pred: `positive`, Confidence: 0.999944
   Text: 看得出来少喭很喜欢小孩耶

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
