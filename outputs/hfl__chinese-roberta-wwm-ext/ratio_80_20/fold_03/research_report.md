# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 3/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 3/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_80_20/fold_03/checkpoints/checkpoint-3744`
- Best selection metric: `0.8019`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.6202, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 30.917, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8026 |
| Macro Precision | 0.7978 |
| Macro Recall | 0.799 |
| Macro F1 | 0.7983 |
| Weighted Precision | 0.8014 |
| Weighted Recall | 0.8026 |
| Weighted F1 | 0.8019 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8191 | 0.837 | 0.828 | 184 |
| neutral | 0.7326 | 0.7052 | 0.7186 | 268 |
| positive | 0.8416 | 0.8549 | 0.8482 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 154 | 21 | 9 |
| neutral | 27 | 189 | 52 |
| positive | 7 | 48 | 324 |

## 6. Error Analysis Preview

1. True: `negative`, Pred: `neutral`, Confidence: 0.999908
   Text: ​@LenaPatrickTaiwan 且份量非常少 一個主餐是螃蟹半隻沒有其他配菜 另一個是只有二小片魚,配吃不出來是什麼東西的豆子加脆片

2. True: `neutral`, Pred: `positive`, Confidence: 0.999906
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

3. True: `positive`, Pred: `neutral`, Confidence: 0.999904
   Text: 想看你斷食 直播

4. True: `neutral`, Pred: `positive`, Confidence: 0.9999
   Text: 刚从邦劳潜水回来几天而以,你又让我十分的想念大海了

5. True: `neutral`, Pred: `positive`, Confidence: 0.999899
   Text: 好期待有一天可以出現哆啦A夢版。 那就真的是美夢成真了

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
