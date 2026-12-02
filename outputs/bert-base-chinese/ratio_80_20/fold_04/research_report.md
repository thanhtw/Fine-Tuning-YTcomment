# Research Report: bert-base-chinese (80/20, fold 4/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 4/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_80_20/fold_04/checkpoints/checkpoint-4160`
- Best selection metric: `0.8247`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.2711, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 31.4994, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8255 |
| Macro Precision | 0.8214 |
| Macro Recall | 0.8233 |
| Macro F1 | 0.8221 |
| Weighted Precision | 0.8244 |
| Weighted Recall | 0.8255 |
| Weighted F1 | 0.8247 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8368 | 0.8641 | 0.8503 | 184 |
| neutral | 0.7725 | 0.7351 | 0.7533 | 268 |
| positive | 0.8549 | 0.8707 | 0.8627 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 159 | 17 | 8 |
| neutral | 23 | 197 | 48 |
| positive | 8 | 41 | 330 |

## 6. Error Analysis Preview

1. True: `negative`, Pred: `positive`, Confidence: 0.999925
   Text: 謝謝妳總是帶我們看這個世界很多人不想去的奇幻角落,給妳一個respect I

2. True: `neutral`, Pred: `positive`, Confidence: 0.999924
   Text: 無時無刻都說好飽...哈 是我的生活寫照 笑死 然後繼續吃...吃貨在一起就是灰常開心

3. True: `neutral`, Pred: `positive`, Confidence: 0.999919
   Text: 敲碗小阿姨 一定很精彩

4. True: `neutral`, Pred: `positive`, Confidence: 0.999918
   Text: 踏穩腳步,持續前進~ 我相信有天會出現一個團聚的時刻,然後永不分離

5. True: `negative`, Pred: `positive`, Confidence: 0.999917
   Text: 畫面調整中真的要笑死 還以為進廣告了

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
