# Research Report: hfl/chinese-roberta-wwm-ext (70/30, fold 1/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (70/30, fold 1/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8163`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 31.4277, 'median': 18}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 30.0544, 'median': 17.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8165 |
| Macro Precision | 0.8176 |
| Macro Recall | 0.812 |
| Macro F1 | 0.8147 |
| Weighted Precision | 0.8163 |
| Weighted Recall | 0.8165 |
| Weighted F1 | 0.8163 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8675 | 0.8392 | 0.8531 | 398 |
| neutral | 0.7429 | 0.735 | 0.7389 | 566 |
| positive | 0.8423 | 0.8619 | 0.852 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 334 | 47 | 17 |
| neutral | 35 | 416 | 115 |
| positive | 16 | 97 | 705 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.99994
   Text: 自己找~~好好笑 阿北好可愛

2. True: `neutral`, Pred: `positive`, Confidence: 0.99994
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

3. True: `neutral`, Pred: `positive`, Confidence: 0.999938
   Text: 恭喜

4. True: `neutral`, Pred: `positive`, Confidence: 0.999937
   Text: 好愛看雙寶

5. True: `neutral`, Pred: `positive`, Confidence: 0.999937
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
