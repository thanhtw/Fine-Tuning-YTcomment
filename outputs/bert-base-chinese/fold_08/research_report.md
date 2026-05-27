# Research Report: bert-base-chinese (fold 8/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (fold 8/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/fold_08/checkpoints/checkpoint-4014`
- Best selection metric: `0.827`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 30.8922, 'median': 17}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 30.5791, 'median': 16.0}`
- Train label distribution: `{'negative': 1194, 'neutral': 1697, 'positive': 2454}`
- Test label distribution: `{'negative': 133, 'neutral': 189, 'positive': 272}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8266 |
| Macro Precision | 0.8252 |
| Macro Recall | 0.8322 |
| Macro F1 | 0.8284 |
| Weighted Precision | 0.8279 |
| Weighted Recall | 0.8266 |
| Weighted F1 | 0.827 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8623 | 0.8947 | 0.8782 | 133 |
| neutral | 0.7436 | 0.7672 | 0.7552 | 189 |
| positive | 0.8697 | 0.8346 | 0.8518 | 272 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 119 | 12 | 2 |
| neutral | 12 | 145 | 32 |
| positive | 7 | 38 | 227 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.999898
   Text: 這次標題 沒騙人

2. True: `neutral`, Pred: `negative`, Confidence: 0.999874
   Text: 這同時是很嚴重的社會問題

3. True: `positive`, Pred: `negative`, Confidence: 0.999871
   Text: 頻道主旨是跳脫舒適圈 結果看起來大家都沒辦法跳脫本來兩人的舒適圈 也太激憤了吧 不喜歡就跳過這集阿奇怪

4. True: `neutral`, Pred: `negative`, Confidence: 0.999867
   Text: 小心野生猴群,被攻擊一點都不好玩。

5. True: `positive`, Pred: `negative`, Confidence: 0.999867
   Text: 我不會再讓你失望

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
