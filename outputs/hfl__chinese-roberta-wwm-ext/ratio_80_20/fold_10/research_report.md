# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 10/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 10/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8147`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 31.2591, 'median': 18}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 30.0421, 'median': 17.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8056 |
| Macro Precision | 0.8047 |
| Macro Recall | 0.8004 |
| Macro F1 | 0.8021 |
| Weighted Precision | 0.8039 |
| Weighted Recall | 0.8056 |
| Weighted F1 | 0.8042 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8421 | 0.8421 | 0.8421 | 266 |
| neutral | 0.7486 | 0.695 | 0.7208 | 377 |
| positive | 0.8234 | 0.8642 | 0.8433 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 224 | 28 | 14 |
| neutral | 28 | 262 | 87 |
| positive | 14 | 60 | 471 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999932
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

2. True: `neutral`, Pred: `positive`, Confidence: 0.999931
   Text: 哇你好棒看了好多愛護動物的電影!真有愛心! 我推薦的: 微電影-分享愛 玉子 牛奶陰謀 茹素力量 狐狸與獵狗 黑鯨

3. True: `neutral`, Pred: `positive`, Confidence: 0.99993
   Text: 一起做,會更好看~!!

4. True: `neutral`, Pred: `positive`, Confidence: 0.999929
   Text: 經典賽在東蛋有看到你本人真的好瘦

5. True: `neutral`, Pred: `positive`, Confidence: 0.999929
   Text: 今天剛入手x5正打算跟白沙屯媽祖進香剛好看到妳的教學真的很即時又很好學 謝謝妳

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
