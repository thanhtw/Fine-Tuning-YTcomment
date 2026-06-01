# Research Report: bert-base-chinese (80/20, fold 3/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 3/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8161`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 31.3317, 'median': 18}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 28.9781, 'median': 17.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8131 |
| Macro Precision | 0.8101 |
| Macro Recall | 0.8115 |
| Macro F1 | 0.8107 |
| Weighted Precision | 0.8124 |
| Weighted Recall | 0.8131 |
| Weighted F1 | 0.8127 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8413 | 0.8571 | 0.8492 | 266 |
| neutral | 0.7418 | 0.7241 | 0.7329 | 377 |
| positive | 0.847 | 0.8532 | 0.8501 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 228 | 27 | 11 |
| neutral | 31 | 273 | 73 |
| positive | 12 | 68 | 465 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999948
   Text: 本來blue Monday,午休配飯看到笑屎,變成happy birthday

2. True: `neutral`, Pred: `positive`, Confidence: 0.999948
   Text: 恭喜

3. True: `neutral`, Pred: `positive`, Confidence: 0.999947
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

4. True: `neutral`, Pred: `positive`, Confidence: 0.999946
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

5. True: `neutral`, Pred: `positive`, Confidence: 0.999946
   Text: Haha nice to meet you South Korean boy!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
