# Research Report: hfl/chinese-roberta-wwm-ext (fold 9/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (fold 9/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/fold_09/checkpoints/checkpoint-4014`
- Best selection metric: `0.8278`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 30.8051, 'median': 17}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 32.9108, 'median': 17.0}`
- Train label distribution: `{'negative': 1194, 'neutral': 1697, 'positive': 2454}`
- Test label distribution: `{'negative': 133, 'neutral': 189, 'positive': 272}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8283 |
| Macro Precision | 0.8311 |
| Macro Recall | 0.832 |
| Macro F1 | 0.8315 |
| Weighted Precision | 0.8274 |
| Weighted Recall | 0.8283 |
| Weighted F1 | 0.8278 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8889 | 0.9023 | 0.8955 | 133 |
| neutral | 0.7609 | 0.7407 | 0.7507 | 189 |
| positive | 0.8436 | 0.8529 | 0.8483 | 272 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 120 | 10 | 3 |
| neutral | 9 | 140 | 40 |
| positive | 6 | 34 | 232 |

## 6. Error Analysis Preview

1. True: `negative`, Pred: `neutral`, Confidence: 0.99988
   Text: 整理的部分好像寫錯字了~

2. True: `positive`, Pred: `neutral`, Confidence: 0.999876
   Text: 想請教rose spa那間是可以用什麼方式預約的

3. True: `neutral`, Pred: `positive`, Confidence: 0.999861
   Text: 恭喜

4. True: `neutral`, Pred: `positive`, Confidence: 0.999851
   Text: 刚从邦劳潜水回来几天而以,你又让我十分的想念大海了

5. True: `positive`, Pred: `neutral`, Confidence: 0.999849
   Text: 總匯很好笑

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
