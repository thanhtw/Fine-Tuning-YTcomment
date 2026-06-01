# Research Report: bert-base-chinese (70/30, fold 7/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (70/30, fold 7/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8158`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 31.3666, 'median': 17}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 29.6813, 'median': 17.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8109 |
| Macro Precision | 0.8114 |
| Macro Recall | 0.8111 |
| Macro F1 | 0.8112 |
| Weighted Precision | 0.8105 |
| Weighted Recall | 0.8109 |
| Weighted F1 | 0.8107 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8596 | 0.8618 | 0.8607 | 398 |
| neutral | 0.737 | 0.7279 | 0.7324 | 566 |
| positive | 0.8374 | 0.8435 | 0.8404 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 343 | 37 | 18 |
| neutral | 38 | 412 | 116 |
| positive | 18 | 110 | 690 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999958
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

2. True: `neutral`, Pred: `positive`, Confidence: 0.999958
   Text: 這部片是白色的 ,眼睛亮整集 非常痛

3. True: `neutral`, Pred: `positive`, Confidence: 0.999957
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

4. True: `neutral`, Pred: `positive`, Confidence: 0.999956
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

5. True: `neutral`, Pred: `positive`, Confidence: 0.999955
   Text: 恭喜

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
