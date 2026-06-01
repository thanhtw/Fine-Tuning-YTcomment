# Research Report: bert-base-chinese (60/40, fold 9/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (60/40, fold 9/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8146`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.3115, 'median': 18}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.1852, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8152 |
| Macro Precision | 0.8137 |
| Macro Recall | 0.8123 |
| Macro F1 | 0.8128 |
| Weighted Precision | 0.8138 |
| Weighted Recall | 0.8152 |
| Weighted F1 | 0.8143 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8492 | 0.8588 | 0.8539 | 531 |
| neutral | 0.7538 | 0.7149 | 0.7338 | 754 |
| positive | 0.8381 | 0.8634 | 0.8506 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 456 | 48 | 27 |
| neutral | 60 | 539 | 155 |
| positive | 21 | 128 | 942 |

## 6. Error Analysis Preview

1. True: `negative`, Pred: `positive`, Confidence: 0.999929
   Text: 小象帶我去一趟我都不會去外的地方,真的很勇敢

2. True: `neutral`, Pred: `positive`, Confidence: 0.999928
   Text: 哇~~~恭喜畢業!導演好會拍攝和說故事~~~去年底和女友在日本生活2個月,影片中的每一條都好有感覺!看到最後也是默默流下眼淚~在疏離感的國度生活遇到溫暖的人們需要珍惜

3. True: `neutral`, Pred: `positive`, Confidence: 0.999928
   Text: 真的好辛苦 孕媽咪真的要好有耐心 而且要足夠的愛小孩

4. True: `neutral`, Pred: `positive`, Confidence: 0.999925
   Text: 好期待有一天可以出現哆啦A夢版。 那就真的是美夢成真了

5. True: `neutral`, Pred: `positive`, Confidence: 0.999925
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
