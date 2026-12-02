# Research Report: bert-base-chinese (80/20, fold 3/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 3/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.801`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.4496, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 30.7858, 'median': 17}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.799 |
| Macro Precision | 0.7965 |
| Macro Recall | 0.7926 |
| Macro F1 | 0.7931 |
| Weighted Precision | 0.7963 |
| Weighted Recall | 0.799 |
| Weighted F1 | 0.7962 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8245 | 0.8424 | 0.8333 | 184 |
| neutral | 0.7489 | 0.6567 | 0.6998 | 268 |
| positive | 0.8162 | 0.8786 | 0.8463 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 155 | 20 | 9 |
| neutral | 26 | 176 | 66 |
| positive | 7 | 39 | 333 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999911
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

2. True: `negative`, Pred: `neutral`, Confidence: 0.999906
   Text: 我在台灣開公車一天15小時,月休四天

3. True: `neutral`, Pred: `positive`, Confidence: 0.999906
   Text: 真的好辛苦 孕媽咪真的要好有耐心 而且要足夠的愛小孩

4. True: `neutral`, Pred: `positive`, Confidence: 0.999904
   Text: 太好笑了吧 四部曲

5. True: `neutral`, Pred: `positive`, Confidence: 0.999903
   Text: 刚从邦劳潜水回来几天而以,你又让我十分的想念大海了

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
