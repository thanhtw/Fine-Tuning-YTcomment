# Research Report: bert-base-chinese (fold 6/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (fold 6/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/fold_06/checkpoints/checkpoint-4014`
- Best selection metric: `0.8435`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 30.7572, 'median': 17}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 31.7946, 'median': 18.0}`
- Train label distribution: `{'negative': 1195, 'neutral': 1697, 'positive': 2453}`
- Test label distribution: `{'negative': 132, 'neutral': 189, 'positive': 273}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8451 |
| Macro Precision | 0.8411 |
| Macro Recall | 0.8449 |
| Macro F1 | 0.8416 |
| Weighted Precision | 0.8442 |
| Weighted Recall | 0.8451 |
| Weighted F1 | 0.8435 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8392 | 0.9091 | 0.8727 | 132 |
| neutral | 0.8225 | 0.7354 | 0.7765 | 189 |
| positive | 0.8617 | 0.8901 | 0.8757 | 273 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 120 | 8 | 4 |
| neutral | 15 | 139 | 35 |
| positive | 8 | 22 | 243 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999866
   Text: 終於見到celine的素顔.

2. True: `neutral`, Pred: `positive`, Confidence: 0.999861
   Text: 我也期待多拉A夢被製作出來的一天!

3. True: `neutral`, Pred: `positive`, Confidence: 0.999855
   Text: 我看到你說的Barbie了!!!真的好漂亮喔喔喔喔!!!然後看到影片我又想到那塊甘草糖的味道了

4. True: `neutral`, Pred: `positive`, Confidence: 0.999853
   Text: 看完好想去瑞典呀

5. True: `neutral`, Pred: `positive`, Confidence: 0.999851
   Text: 福屋如果能來臺北快閃多好

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
