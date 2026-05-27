# Research Report: hfl/chinese-roberta-wwm-ext (fold 6/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (fold 6/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/fold_06/checkpoints/checkpoint-4014`
- Best selection metric: `0.8363`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 30.9074, 'median': 17}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 31.9899, 'median': 19.0}`
- Train label distribution: `{'negative': 1195, 'neutral': 1697, 'positive': 2453}`
- Test label distribution: `{'negative': 132, 'neutral': 189, 'positive': 273}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8367 |
| Macro Precision | 0.8325 |
| Macro Recall | 0.8331 |
| Macro F1 | 0.8327 |
| Weighted Precision | 0.836 |
| Weighted Recall | 0.8367 |
| Weighted F1 | 0.8363 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8507 | 0.8636 | 0.8571 | 132 |
| neutral | 0.7772 | 0.7566 | 0.7668 | 189 |
| positive | 0.8696 | 0.8791 | 0.8743 | 273 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 114 | 16 | 2 |
| neutral | 12 | 143 | 34 |
| positive | 8 | 25 | 240 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999863
   Text: 我看到你說的Barbie了!!!真的好漂亮喔喔喔喔!!!然後看到影片我又想到那塊甘草糖的味道了

2. True: `neutral`, Pred: `positive`, Confidence: 0.999856
   Text: 林同學的眼神很嫵媚耶

3. True: `neutral`, Pred: `positive`, Confidence: 0.99984
   Text: 看完好想去瑞典呀

4. True: `positive`, Pred: `neutral`, Confidence: 0.999839
   Text: 因為ASML幾億的機子都賣來台灣

5. True: `neutral`, Pred: `positive`, Confidence: 0.999839
   Text: 福屋如果能來臺北快閃多好

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
