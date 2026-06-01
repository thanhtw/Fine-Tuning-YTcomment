# Research Report: bert-base-chinese (70/30, fold 5/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (70/30, fold 5/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8104`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 30.892, 'median': 17}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 30.7884, 'median': 18.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8086 |
| Macro Precision | 0.8066 |
| Macro Recall | 0.8087 |
| Macro F1 | 0.8072 |
| Weighted Precision | 0.8066 |
| Weighted Recall | 0.8086 |
| Weighted F1 | 0.8072 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8475 | 0.8794 | 0.8631 | 398 |
| neutral | 0.7391 | 0.6908 | 0.7142 | 566 |
| positive | 0.8333 | 0.8557 | 0.8444 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 350 | 37 | 11 |
| neutral | 46 | 391 | 129 |
| positive | 17 | 101 | 700 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999926
   Text: 葡吉羅宋真的超好吃,外面脆脆的,都平日去排隊等出爐,奶露也很讚。乳酪也很讚

2. True: `neutral`, Pred: `positive`, Confidence: 0.999925
   Text: 恭喜

3. True: `neutral`, Pred: `positive`, Confidence: 0.999924
   Text: 哇哈哈 我又看到最愛的台客了⋯⋯宇宙無敵的台客影片 就這樣吧⋯⋯拍心中分享心中 恣意隨性的想法都好

4. True: `neutral`, Pred: `positive`, Confidence: 0.999924
   Text: 導演你真的很棒!

5. True: `neutral`, Pred: `positive`, Confidence: 0.999923
   Text: 免簽國真的很棒!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
