# Research Report: hfl/chinese-roberta-wwm-ext (fold 8/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (fold 8/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/fold_08/checkpoints/checkpoint-4014`
- Best selection metric: `0.8096`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 31.0514, 'median': 18}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 30.6936, 'median': 16.0}`
- Train label distribution: `{'negative': 1194, 'neutral': 1697, 'positive': 2454}`
- Test label distribution: `{'negative': 133, 'neutral': 189, 'positive': 272}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8098 |
| Macro Precision | 0.8156 |
| Macro Recall | 0.8087 |
| Macro F1 | 0.812 |
| Weighted Precision | 0.8098 |
| Weighted Recall | 0.8098 |
| Weighted F1 | 0.8096 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8906 | 0.8571 | 0.8736 | 133 |
| neutral | 0.7312 | 0.7196 | 0.7253 | 189 |
| positive | 0.825 | 0.8493 | 0.837 | 272 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 114 | 15 | 4 |
| neutral | 8 | 136 | 45 |
| positive | 6 | 35 | 231 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.999809
   Text: 小心野生猴群,被攻擊一點都不好玩。

2. True: `negative`, Pred: `neutral`, Confidence: 0.999806
   Text: ​@LenaPatrickTaiwan 且份量非常少 一個主餐是螃蟹半隻沒有其他配菜 另一個是只有二小片魚,配吃不出來是什麼東西的豆子加脆片

3. True: `positive`, Pred: `negative`, Confidence: 0.999794
   Text: 你朝聖這個幹嘛啦

4. True: `neutral`, Pred: `negative`, Confidence: 0.999792
   Text: 去看看你小時候多無知,長大了也一樣XD

5. True: `neutral`, Pred: `positive`, Confidence: 0.999792
   Text: 2026年還能聽到SISTAR的Shake It 二代粉感動ᅲᅲ

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
