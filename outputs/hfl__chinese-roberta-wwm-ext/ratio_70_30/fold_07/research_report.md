# Research Report: hfl/chinese-roberta-wwm-ext (70/30, fold 7/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (70/30, fold 7/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8133`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 31.5302, 'median': 18}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 29.8154, 'median': 17.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8114 |
| Macro Precision | 0.8114 |
| Macro Recall | 0.8119 |
| Macro F1 | 0.8116 |
| Weighted Precision | 0.8106 |
| Weighted Recall | 0.8114 |
| Weighted F1 | 0.8109 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8586 | 0.8693 | 0.8639 | 398 |
| neutral | 0.7387 | 0.7191 | 0.7287 | 566 |
| positive | 0.837 | 0.8472 | 0.842 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 346 | 35 | 17 |
| neutral | 41 | 407 | 118 |
| positive | 16 | 109 | 693 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999956
   Text: 我買了 期待收到

2. True: `neutral`, Pred: `positive`, Confidence: 0.999956
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

3. True: `neutral`, Pred: `positive`, Confidence: 0.999956
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

4. True: `neutral`, Pred: `positive`, Confidence: 0.999954
   Text: 結了~YT有發影片喔

5. True: `neutral`, Pred: `positive`, Confidence: 0.999954
   Text: 2:44 我一直都想要買這組刨絲器~

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
