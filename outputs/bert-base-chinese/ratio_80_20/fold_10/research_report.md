# Research Report: bert-base-chinese (80/20, fold 10/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 10/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8017`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 31.113, 'median': 17}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 29.8527, 'median': 17.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.7988 |
| Macro Precision | 0.7926 |
| Macro Recall | 0.7996 |
| Macro F1 | 0.7952 |
| Weighted Precision | 0.7972 |
| Weighted Recall | 0.7988 |
| Weighted F1 | 0.7973 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8028 | 0.8722 | 0.836 | 266 |
| neutral | 0.7435 | 0.6844 | 0.7127 | 377 |
| positive | 0.8315 | 0.8422 | 0.8368 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 232 | 23 | 11 |
| neutral | 37 | 258 | 82 |
| positive | 20 | 66 | 459 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999949
   Text: 一起做,會更好看~!!

2. True: `neutral`, Pred: `positive`, Confidence: 0.999949
   Text: 今天剛入手x5正打算跟白沙屯媽祖進香剛好看到妳的教學真的很即時又很好學 謝謝妳

3. True: `neutral`, Pred: `positive`, Confidence: 0.999948
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

4. True: `neutral`, Pred: `positive`, Confidence: 0.999947
   Text: 那個“嗯”的回應真的好可愛?

5. True: `neutral`, Pred: `positive`, Confidence: 0.999947
   Text: 刚从邦劳潜水回来几天而以,你又让我十分的想念大海了

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
