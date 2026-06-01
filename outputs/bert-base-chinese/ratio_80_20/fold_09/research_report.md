# Research Report: bert-base-chinese (80/20, fold 9/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 9/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8205`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 30.9874, 'median': 18}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 30.3552, 'median': 17.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8123 |
| Macro Precision | 0.809 |
| Macro Recall | 0.8147 |
| Macro F1 | 0.811 |
| Weighted Precision | 0.8102 |
| Weighted Recall | 0.8123 |
| Weighted F1 | 0.8105 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8357 | 0.8985 | 0.8659 | 266 |
| neutral | 0.7565 | 0.6923 | 0.723 | 377 |
| positive | 0.8348 | 0.8532 | 0.8439 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 239 | 20 | 7 |
| neutral | 31 | 261 | 85 |
| positive | 16 | 64 | 465 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999947
   Text: 葡吉的奶露真的讚,羅宋大推加熊賀

2. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: 林同學的眼神很嫵媚耶

3. True: `neutral`, Pred: `positive`, Confidence: 0.999943
   Text: 一定要好好打扮的哈哈哈

4. True: `neutral`, Pred: `positive`, Confidence: 0.999942
   Text: 哇~~~恭喜畢業!導演好會拍攝和說故事~~~去年底和女友在日本生活2個月,影片中的每一條都好有感覺!看到最後也是默默流下眼淚~在疏離感的國度生活遇到溫暖的人們需要珍惜

5. True: `neutral`, Pred: `positive`, Confidence: 0.999942
   Text: 葡吉羅宋真的超好吃,外面脆脆的,都平日去排隊等出爐,奶露也很讚。乳酪也很讚

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
