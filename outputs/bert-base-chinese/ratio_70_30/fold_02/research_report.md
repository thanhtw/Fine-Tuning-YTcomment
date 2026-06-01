# Research Report: bert-base-chinese (70/30, fold 2/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (70/30, fold 2/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8023`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 31.1472, 'median': 17}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 30.193, 'median': 17.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.7997 |
| Macro Precision | 0.7945 |
| Macro Recall | 0.796 |
| Macro F1 | 0.7951 |
| Weighted Precision | 0.7983 |
| Weighted Recall | 0.7997 |
| Weighted F1 | 0.7988 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8211 | 0.8417 | 0.8313 | 398 |
| neutral | 0.7238 | 0.6943 | 0.7087 | 566 |
| positive | 0.8387 | 0.8521 | 0.8454 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 335 | 49 | 14 |
| neutral | 53 | 393 | 120 |
| positive | 20 | 101 | 697 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `negative`, Confidence: 0.999909
   Text: 你朝聖這個幹嘛啦

2. True: `positive`, Pred: `negative`, Confidence: 0.999908
   Text: 你們真的很勇敢,一般住在巴西的台灣人不會去嘉年華,台灣人較低調

3. True: `positive`, Pred: `neutral`, Confidence: 0.999906
   Text: 美萍在煮的時候,就覺得過程好順都知道菜要怎麼下,就算沒煮過也沒問題,憑感覺

4. True: `positive`, Pred: `neutral`, Confidence: 0.999906
   Text: Patrick 是大豬哥,看到賣糖女孩,目不轉睛,店在那? 我也要去...

5. True: `positive`, Pred: `neutral`, Confidence: 0.999906
   Text: 別忘了吃 小男孩kaviar配白煮蛋 超市小姐說他從小到大阿嬤都教他都這樣吃 BTW,超市小姐也是很可愛 我是女生但他說什麼我都買了

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
