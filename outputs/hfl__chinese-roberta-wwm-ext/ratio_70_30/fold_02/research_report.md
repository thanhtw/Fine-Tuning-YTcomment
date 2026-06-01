# Research Report: hfl/chinese-roberta-wwm-ext (70/30, fold 2/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (70/30, fold 2/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8035`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 31.3029, 'median': 18}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 30.3457, 'median': 17.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.7912 |
| Macro Precision | 0.7855 |
| Macro Recall | 0.7868 |
| Macro F1 | 0.7858 |
| Weighted Precision | 0.7891 |
| Weighted Recall | 0.7912 |
| Weighted F1 | 0.7899 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8166 | 0.8392 | 0.8278 | 398 |
| neutral | 0.7079 | 0.6678 | 0.6873 | 566 |
| positive | 0.8319 | 0.8533 | 0.8425 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 334 | 55 | 9 |
| neutral | 56 | 378 | 132 |
| positive | 19 | 101 | 698 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.99993
   Text: 好期待有一天可以出現哆啦A夢版。 那就真的是美夢成真了

2. True: `neutral`, Pred: `positive`, Confidence: 0.999929
   Text: 耶!你喜歡風景太好了

3. True: `neutral`, Pred: `positive`, Confidence: 0.999928
   Text: 真的 希望他快點找到家

4. True: `neutral`, Pred: `positive`, Confidence: 0.999924
   Text: my god! 完全是日本的移居介紹

5. True: `neutral`, Pred: `positive`, Confidence: 0.999924
   Text: 我覺得主菜單元要定期更新欸!真的好好看!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
