# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 1/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 1/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8274`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 31.3496, 'median': 18}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 29.6801, 'median': 17.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8182 |
| Macro Precision | 0.8201 |
| Macro Recall | 0.8166 |
| Macro F1 | 0.8178 |
| Weighted Precision | 0.8164 |
| Weighted Recall | 0.8182 |
| Weighted F1 | 0.8167 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8731 | 0.8797 | 0.8764 | 266 |
| neutral | 0.7586 | 0.7003 | 0.7283 | 377 |
| positive | 0.8287 | 0.8697 | 0.8487 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 234 | 22 | 10 |
| neutral | 25 | 264 | 88 |
| positive | 9 | 62 | 474 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999949
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

2. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

3. True: `neutral`, Pred: `positive`, Confidence: 0.999944
   Text: Haha nice to meet you South Korean boy!

4. True: `neutral`, Pred: `positive`, Confidence: 0.999942
   Text: 小象黑发更好看!这边的香蕉饮食有趣哎,还包肉

5. True: `neutral`, Pred: `positive`, Confidence: 0.999941
   Text: 恭喜

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
