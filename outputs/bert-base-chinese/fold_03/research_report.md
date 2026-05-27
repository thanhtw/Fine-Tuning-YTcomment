# Research Report: bert-base-chinese (fold 3/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (fold 3/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/fold_03/checkpoints/checkpoint-2007`
- Best selection metric: `0.814`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 30.9091, 'median': 17}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 30.4276, 'median': 18.0}`
- Train label distribution: `{'negative': 1194, 'neutral': 1698, 'positive': 2453}`
- Test label distribution: `{'negative': 133, 'neutral': 188, 'positive': 273}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8131 |
| Macro Precision | 0.8192 |
| Macro Recall | 0.8136 |
| Macro F1 | 0.8161 |
| Weighted Precision | 0.8152 |
| Weighted Recall | 0.8131 |
| Weighted F1 | 0.814 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8976 | 0.8571 | 0.8769 | 133 |
| neutral | 0.7179 | 0.7447 | 0.7311 | 188 |
| positive | 0.8419 | 0.8388 | 0.8404 | 273 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 114 | 12 | 7 |
| neutral | 12 | 140 | 36 |
| positive | 1 | 43 | 229 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.998683
   Text: 有不少人是被騙點擊,看不到一分鐘就暫停了

2. True: `positive`, Pred: `neutral`, Confidence: 0.998633
   Text: 謝謝你啦

3. True: `positive`, Pred: `neutral`, Confidence: 0.998579
   Text: Nice 鍾乳石

4. True: `neutral`, Pred: `negative`, Confidence: 0.998504
   Text: 這個業配內容太值得!! insta真是會找人!含金量超高

5. True: `neutral`, Pred: `positive`, Confidence: 0.998485
   Text: 請繼續更新,看完我都想約姐妹出遊了

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
