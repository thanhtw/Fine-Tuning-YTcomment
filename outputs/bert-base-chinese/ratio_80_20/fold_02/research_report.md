# Research Report: bert-base-chinese (80/20, fold 2/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 2/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.7961`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 30.9783, 'median': 17}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 30.3914, 'median': 18.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.7887 |
| Macro Precision | 0.7855 |
| Macro Recall | 0.7873 |
| Macro F1 | 0.7864 |
| Weighted Precision | 0.7884 |
| Weighted Recall | 0.7887 |
| Weighted F1 | 0.7885 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8259 | 0.8383 | 0.8321 | 266 |
| neutral | 0.6979 | 0.6923 | 0.6951 | 377 |
| positive | 0.8327 | 0.8312 | 0.832 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 223 | 38 | 5 |
| neutral | 30 | 261 | 86 |
| positive | 17 | 75 | 453 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999954
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

2. True: `neutral`, Pred: `positive`, Confidence: 0.999953
   Text: 哇~~~恭喜畢業!導演好會拍攝和說故事~~~去年底和女友在日本生活2個月,影片中的每一條都好有感覺!看到最後也是默默流下眼淚~在疏離感的國度生活遇到溫暖的人們需要珍惜

3. True: `neutral`, Pred: `positive`, Confidence: 0.999951
   Text: 國仁歸九! 空喜

4. True: `neutral`, Pred: `positive`, Confidence: 0.999946
   Text: 真的 希望他快點找到家

5. True: `neutral`, Pred: `positive`, Confidence: 0.999942
   Text: hahahaha i'm back!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
