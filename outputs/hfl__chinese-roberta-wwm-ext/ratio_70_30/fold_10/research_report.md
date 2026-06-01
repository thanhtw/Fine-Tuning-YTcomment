# Research Report: hfl/chinese-roberta-wwm-ext (70/30, fold 10/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (70/30, fold 10/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8267`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 30.9935, 'median': 17}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 31.0673, 'median': 18.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8227 |
| Macro Precision | 0.8166 |
| Macro Recall | 0.8222 |
| Macro F1 | 0.8189 |
| Weighted Precision | 0.8212 |
| Weighted Recall | 0.8227 |
| Weighted F1 | 0.8215 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8302 | 0.8844 | 0.8564 | 398 |
| neutral | 0.7613 | 0.7155 | 0.7377 | 566 |
| positive | 0.8584 | 0.8667 | 0.8625 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 352 | 37 | 9 |
| neutral | 53 | 405 | 108 |
| positive | 19 | 90 | 709 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999941
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

2. True: `neutral`, Pred: `positive`, Confidence: 0.99994
   Text: 哇哈哈 我又看到最愛的台客了⋯⋯宇宙無敵的台客影片 就這樣吧⋯⋯拍心中分享心中 恣意隨性的想法都好

3. True: `neutral`, Pred: `positive`, Confidence: 0.999938
   Text: Haha nice to meet you South Korean boy!

4. True: `neutral`, Pred: `positive`, Confidence: 0.999938
   Text: 好久不見!很懷念直播的時候!謝謝你還記得!超開心的跟大家一起打鬧

5. True: `neutral`, Pred: `positive`, Confidence: 0.999936
   Text: 今天剛入手x5正打算跟白沙屯媽祖進香剛好看到妳的教學真的很即時又很好學 謝謝妳

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
