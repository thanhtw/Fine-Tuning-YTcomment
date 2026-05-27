# Research Report: bert-base-chinese (fold 10/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (fold 10/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5346` / `593`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/fold_10/checkpoints/checkpoint-4683`
- Best selection metric: `0.8088`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5346, 'min': 3, 'max': 256, 'mean': 30.7768, 'median': 17.0}`
- Representation summary (test): `{'count': 593, 'min': 4, 'max': 256, 'mean': 31.6189, 'median': 18}`
- Train label distribution: `{'negative': 1194, 'neutral': 1698, 'positive': 2454}`
- Test label distribution: `{'negative': 133, 'neutral': 188, 'positive': 272}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8111 |
| Macro Precision | 0.8084 |
| Macro Recall | 0.8101 |
| Macro F1 | 0.8083 |
| Weighted Precision | 0.8084 |
| Weighted Recall | 0.8111 |
| Weighted F1 | 0.8088 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8429 | 0.8872 | 0.8645 | 133 |
| neutral | 0.7515 | 0.6755 | 0.7115 | 188 |
| positive | 0.831 | 0.8676 | 0.8489 | 272 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 118 | 11 | 4 |
| neutral | 17 | 127 | 44 |
| positive | 5 | 31 | 236 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999931
   Text: 葡吉羅宋真的超好吃,外面脆脆的,都平日去排隊等出爐,奶露也很讚。乳酪也很讚

2. True: `neutral`, Pred: `positive`, Confidence: 0.999928
   Text: 謝謝你每次的可愛留言

3. True: `neutral`, Pred: `positive`, Confidence: 0.999926
   Text: 真的 每次 “欸”的影片 我都在外面又哭又笑 尤其是有一次吃飯 看恩妃被求婚 我真的被別人一直關注禮

4. True: `neutral`, Pred: `positive`, Confidence: 0.999926
   Text: 市場好乾淨 那火鍋看了也好想吃喔 肚子都餓起來了

5. True: `neutral`, Pred: `positive`, Confidence: 0.999924
   Text: 自己找~~好好笑 阿北好可愛

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
