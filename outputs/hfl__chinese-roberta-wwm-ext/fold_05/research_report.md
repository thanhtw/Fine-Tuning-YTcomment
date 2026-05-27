# Research Report: hfl/chinese-roberta-wwm-ext (fold 5/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (fold 5/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/fold_05/checkpoints/checkpoint-2007`
- Best selection metric: `0.8359`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 31.1916, 'median': 18}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 29.4327, 'median': 17.0}`
- Train label distribution: `{'negative': 1195, 'neutral': 1697, 'positive': 2453}`
- Test label distribution: `{'negative': 132, 'neutral': 189, 'positive': 273}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.835 |
| Macro Precision | 0.8348 |
| Macro Recall | 0.8339 |
| Macro F1 | 0.8341 |
| Weighted Precision | 0.8372 |
| Weighted Recall | 0.835 |
| Weighted F1 | 0.8359 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.876 | 0.8561 | 0.8659 | 132 |
| neutral | 0.7487 | 0.7884 | 0.768 | 189 |
| positive | 0.8797 | 0.8571 | 0.8683 | 273 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 113 | 15 | 4 |
| neutral | 12 | 149 | 28 |
| positive | 4 | 35 | 234 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999006
   Text: 原來、了解!太好了!以前有碰到過,但都不知道該怎麼辦...

2. True: `neutral`, Pred: `negative`, Confidence: 0.998774
   Text: 重點是人沒文化吧

3. True: `neutral`, Pred: `positive`, Confidence: 0.998705
   Text: 哇哈哈 我又看到最愛的台客了⋯⋯宇宙無敵的台客影片 就這樣吧⋯⋯拍心中分享心中 恣意隨性的想法都好

4. True: `negative`, Pred: `neutral`, Confidence: 0.998448
   Text: 開熱水煮開水就不好⋯⋯

5. True: `positive`, Pred: `neutral`, Confidence: 0.998305
   Text: 之後該不會出一集歷史上的嬰兒食品

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
