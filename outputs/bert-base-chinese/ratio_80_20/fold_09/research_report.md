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
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_80_20/fold_09/checkpoints/checkpoint-416`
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
| Accuracy | 0.787 |
| Macro Precision | 0.7759 |
| Macro Recall | 0.7939 |
| Macro F1 | 0.7803 |
| Weighted Precision | 0.7868 |
| Weighted Recall | 0.787 |
| Weighted F1 | 0.7834 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.7478 | 0.9185 | 0.8244 | 184 |
| neutral | 0.7434 | 0.6269 | 0.6802 | 268 |
| positive | 0.8364 | 0.8364 | 0.8364 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 169 | 10 | 5 |
| neutral | 43 | 168 | 57 |
| positive | 14 | 48 | 317 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.98967
   Text: @許陪 耶你喜歡太好了

2. True: `neutral`, Pred: `positive`, Confidence: 0.98964
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

3. True: `neutral`, Pred: `positive`, Confidence: 0.988233
   Text: 好期待有一天可以出現哆啦A夢版。 那就真的是美夢成真了

4. True: `neutral`, Pred: `positive`, Confidence: 0.987585
   Text: 辛苦了!上帝同在

5. True: `neutral`, Pred: `positive`, Confidence: 0.986253
   Text: +1 期待 我小時候就一直希望有天哆啦A夢能被製造出來!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
