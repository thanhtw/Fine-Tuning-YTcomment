# Research Report: hfl/chinese-roberta-wwm-ext (60/40, fold 8/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (60/40, fold 8/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8078`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.0592, 'median': 17}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.9503, 'median': 18.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8085 |
| Macro Precision | 0.8089 |
| Macro Recall | 0.8072 |
| Macro F1 | 0.808 |
| Weighted Precision | 0.8073 |
| Weighted Recall | 0.8085 |
| Weighted F1 | 0.8078 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8663 | 0.8663 | 0.8663 | 531 |
| neutral | 0.7253 | 0.7003 | 0.7126 | 754 |
| positive | 0.8353 | 0.8552 | 0.8451 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 460 | 58 | 13 |
| neutral | 55 | 528 | 171 |
| positive | 16 | 142 | 933 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999927
   Text: 好久不見!很懷念直播的時候!謝謝你還記得!超開心的跟大家一起打鬧

2. True: `neutral`, Pred: `positive`, Confidence: 0.999926
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

3. True: `neutral`, Pred: `positive`, Confidence: 0.999923
   Text: 哇哈哈 我又看到最愛的台客了⋯⋯宇宙無敵的台客影片 就這樣吧⋯⋯拍心中分享心中 恣意隨性的想法都好

4. True: `neutral`, Pred: `positive`, Confidence: 0.999923
   Text: 好期待有一天可以出現哆啦A夢版。 那就真的是美夢成真了

5. True: `neutral`, Pred: `positive`, Confidence: 0.999923
   Text: 好愛看雙寶

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
