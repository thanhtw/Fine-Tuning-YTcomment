# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 2/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 2/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.796`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 31.1265, 'median': 17}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 30.5724, 'median': 18.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.7946 |
| Macro Precision | 0.7925 |
| Macro Recall | 0.7888 |
| Macro F1 | 0.7906 |
| Weighted Precision | 0.7942 |
| Weighted Recall | 0.7946 |
| Weighted F1 | 0.7944 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8346 | 0.8158 | 0.8251 | 266 |
| neutral | 0.7105 | 0.7029 | 0.7067 | 377 |
| positive | 0.8324 | 0.8477 | 0.84 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 217 | 39 | 10 |
| neutral | 29 | 265 | 83 |
| positive | 14 | 69 | 462 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999948
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

2. True: `neutral`, Pred: `positive`, Confidence: 0.999943
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

3. True: `neutral`, Pred: `positive`, Confidence: 0.999943
   Text: 踏穩腳步,持續前進~ 我相信有天會出現一個團聚的時刻,然後永不分離

4. True: `neutral`, Pred: `positive`, Confidence: 0.999943
   Text: 哇~~~恭喜畢業!導演好會拍攝和說故事~~~去年底和女友在日本生活2個月,影片中的每一條都好有感覺!看到最後也是默默流下眼淚~在疏離感的國度生活遇到溫暖的人們需要珍惜

5. True: `neutral`, Pred: `positive`, Confidence: 0.999941
   Text: 福屋如果能來臺北快閃多好

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
