# Research Report: bert-base-chinese (80/20, fold 6/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 6/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8019`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.2073, 'median': 17}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 31.7545, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8014 |
| Macro Precision | 0.8021 |
| Macro Recall | 0.7982 |
| Macro F1 | 0.7991 |
| Weighted Precision | 0.7991 |
| Weighted Recall | 0.8014 |
| Weighted F1 | 0.7991 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8449 | 0.8587 | 0.8518 | 184 |
| neutral | 0.749 | 0.6679 | 0.7061 | 268 |
| positive | 0.8123 | 0.8681 | 0.8393 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 158 | 16 | 10 |
| neutral | 23 | 179 | 66 |
| positive | 6 | 44 | 329 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999926
   Text: Haha nice to meet you South Korean boy!

2. True: `neutral`, Pred: `positive`, Confidence: 0.999924
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

3. True: `neutral`, Pred: `positive`, Confidence: 0.999921
   Text: 真的好辛苦 孕媽咪真的要好有耐心 而且要足夠的愛小孩

4. True: `neutral`, Pred: `positive`, Confidence: 0.99992
   Text: 把愛傳閱下去吧

5. True: `neutral`, Pred: `positive`, Confidence: 0.999919
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
