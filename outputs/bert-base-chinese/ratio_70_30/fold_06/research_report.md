# Research Report: bert-base-chinese (70/30, fold 6/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (70/30, fold 6/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8167`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 29.7226, 'median': 17}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 33.5163, 'median': 18.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.812 |
| Macro Precision | 0.8082 |
| Macro Recall | 0.8041 |
| Macro F1 | 0.806 |
| Weighted Precision | 0.8111 |
| Weighted Recall | 0.812 |
| Weighted F1 | 0.8114 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8385 | 0.8216 | 0.8299 | 398 |
| neutral | 0.7373 | 0.7191 | 0.7281 | 566 |
| positive | 0.8488 | 0.8716 | 0.8601 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 327 | 57 | 14 |
| neutral | 46 | 407 | 113 |
| positive | 17 | 88 | 713 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999943
   Text: 想看玹的爸媽

2. True: `neutral`, Pred: `positive`, Confidence: 0.999942
   Text: 恭喜

3. True: `neutral`, Pred: `positive`, Confidence: 0.999942
   Text: 好朋友就是要瘋狂

4. True: `neutral`, Pred: `positive`, Confidence: 0.999942
   Text: 是尼加拉瀑布唷!沒有「瓜」 不過我也推尼加拉瀑布,去過兩次真的很美好壯觀,希望dodomen有機會去看看

5. True: `neutral`, Pred: `positive`, Confidence: 0.999941
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
