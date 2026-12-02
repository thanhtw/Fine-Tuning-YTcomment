# Research Report: bert-base-chinese (80/20, fold 8/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 8/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.7969`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.2594, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 31.5463, 'median': 17}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.7906 |
| Macro Precision | 0.7882 |
| Macro Recall | 0.7835 |
| Macro F1 | 0.7849 |
| Weighted Precision | 0.7874 |
| Weighted Recall | 0.7906 |
| Weighted F1 | 0.788 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8315 | 0.8315 | 0.8315 | 184 |
| neutral | 0.7178 | 0.6455 | 0.6798 | 268 |
| positive | 0.8153 | 0.8734 | 0.8433 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 153 | 26 | 5 |
| neutral | 25 | 173 | 70 |
| positive | 6 | 42 | 331 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999937
   Text: Haha nice to meet you South Korean boy!

2. True: `neutral`, Pred: `positive`, Confidence: 0.999935
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

3. True: `neutral`, Pred: `positive`, Confidence: 0.999935
   Text: 好久不見!很懷念直播的時候!謝謝你還記得!超開心的跟大家一起打鬧

4. True: `neutral`, Pred: `positive`, Confidence: 0.999935
   Text: 讚!

5. True: `neutral`, Pred: `positive`, Confidence: 0.999933
   Text: 福屋如果能來臺北快閃多好

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
