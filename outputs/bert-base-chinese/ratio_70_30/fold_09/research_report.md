# Research Report: bert-base-chinese (70/30, fold 9/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (70/30, fold 9/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8264`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 30.8116, 'median': 18}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 30.9759, 'median': 17.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8266 |
| Macro Precision | 0.8282 |
| Macro Recall | 0.8185 |
| Macro F1 | 0.823 |
| Weighted Precision | 0.8267 |
| Weighted Recall | 0.8266 |
| Weighted F1 | 0.8264 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8797 | 0.8266 | 0.8523 | 398 |
| neutral | 0.7527 | 0.7473 | 0.75 | 566 |
| positive | 0.8522 | 0.8814 | 0.8666 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 329 | 56 | 13 |
| neutral | 31 | 423 | 112 |
| positive | 14 | 83 | 721 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999935
   Text: 我也期待多拉A夢被製作出來的一天!

2. True: `neutral`, Pred: `positive`, Confidence: 0.999934
   Text: 是啊 好希望讓更多人知道這件事

3. True: `neutral`, Pred: `positive`, Confidence: 0.999934
   Text: 恭喜

4. True: `neutral`, Pred: `positive`, Confidence: 0.999934
   Text: 請繼續更新,看完我都想約姐妹出遊了

5. True: `neutral`, Pred: `positive`, Confidence: 0.999934
   Text: 我看到你說的Barbie了!!!真的好漂亮喔喔喔喔!!!然後看到影片我又想到那塊甘草糖的味道了

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
