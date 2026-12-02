# Research Report: bert-base-chinese (80/20, fold 9/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 9/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.7834`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.5706, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 30.302, 'median': 17}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.781 |
| Macro Precision | 0.7771 |
| Macro Recall | 0.7827 |
| Macro F1 | 0.7764 |
| Weighted Precision | 0.7777 |
| Weighted Recall | 0.781 |
| Weighted F1 | 0.7761 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.7961 | 0.8913 | 0.841 | 184 |
| neutral | 0.7397 | 0.6045 | 0.6653 | 268 |
| positive | 0.7956 | 0.8522 | 0.8229 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 164 | 13 | 7 |
| neutral | 30 | 162 | 76 |
| positive | 12 | 44 | 323 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.99992
   Text: 好期待有一天可以出現哆啦A夢版。 那就真的是美夢成真了

2. True: `neutral`, Pred: `positive`, Confidence: 0.999917
   Text: Haha nice to meet you South Korean boy!

3. True: `neutral`, Pred: `positive`, Confidence: 0.999917
   Text: 好久不見!很懷念直播的時候!謝謝你還記得!超開心的跟大家一起打鬧

4. True: `neutral`, Pred: `positive`, Confidence: 0.999916
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

5. True: `neutral`, Pred: `positive`, Confidence: 0.999915
   Text: 我看到你說的Barbie了!!!真的好漂亮喔喔喔喔!!!然後看到影片我又想到那塊甘草糖的味道了

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
