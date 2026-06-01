# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 3/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 3/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8181`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 31.4793, 'median': 18}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 29.1616, 'median': 17.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8148 |
| Macro Precision | 0.8151 |
| Macro Recall | 0.8135 |
| Macro F1 | 0.8143 |
| Weighted Precision | 0.8143 |
| Weighted Recall | 0.8148 |
| Weighted F1 | 0.8145 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8604 | 0.8571 | 0.8588 | 266 |
| neutral | 0.7459 | 0.7321 | 0.739 | 377 |
| positive | 0.8391 | 0.8514 | 0.8452 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 228 | 25 | 13 |
| neutral | 25 | 276 | 76 |
| positive | 12 | 69 | 464 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999937
   Text: Haha nice to meet you South Korean boy!

2. True: `neutral`, Pred: `positive`, Confidence: 0.999936
   Text: 謝謝你每次的可愛留言

3. True: `neutral`, Pred: `positive`, Confidence: 0.999936
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

4. True: `negative`, Pred: `positive`, Confidence: 0.999935
   Text: 3:08 這個無障礙廁所也太舒服了!

5. True: `neutral`, Pred: `positive`, Confidence: 0.999933
   Text: 恭喜

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
