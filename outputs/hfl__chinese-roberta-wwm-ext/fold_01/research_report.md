# Research Report: hfl/chinese-roberta-wwm-ext (fold 1/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (fold 1/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/fold_01/checkpoints/checkpoint-6021`
- Best selection metric: `0.8255`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 31.2073, 'median': 18}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 29.2912, 'median': 17.0}`
- Train label distribution: `{'negative': 1194, 'neutral': 1698, 'positive': 2453}`
- Test label distribution: `{'negative': 133, 'neutral': 188, 'positive': 273}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8266 |
| Macro Precision | 0.8223 |
| Macro Recall | 0.8239 |
| Macro F1 | 0.8228 |
| Weighted Precision | 0.8248 |
| Weighted Recall | 0.8266 |
| Weighted F1 | 0.8255 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.854 | 0.8797 | 0.8667 | 133 |
| neutral | 0.7528 | 0.7128 | 0.7322 | 188 |
| positive | 0.8602 | 0.8791 | 0.8696 | 273 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 117 | 15 | 1 |
| neutral | 16 | 134 | 38 |
| positive | 4 | 29 | 240 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999938
   Text: Haha nice to meet you South Korean boy!

2. True: `neutral`, Pred: `positive`, Confidence: 0.999936
   Text: 想看李好哩賀爸媽

3. True: `neutral`, Pred: `positive`, Confidence: 0.999935
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

4. True: `neutral`, Pred: `positive`, Confidence: 0.999931
   Text: 哇~~~恭喜畢業!導演好會拍攝和說故事~~~去年底和女友在日本生活2個月,影片中的每一條都好有感覺!看到最後也是默默流下眼淚~在疏離感的國度生活遇到溫暖的人們需要珍惜

5. True: `neutral`, Pred: `positive`, Confidence: 0.999929
   Text: 敲碗胡志明第二集!!!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
