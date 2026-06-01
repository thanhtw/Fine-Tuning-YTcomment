# Research Report: bert-base-chinese (70/30, fold 1/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (70/30, fold 1/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8237`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 31.2701, 'median': 17}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 29.9063, 'median': 17.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8249 |
| Macro Precision | 0.8292 |
| Macro Recall | 0.8217 |
| Macro F1 | 0.8248 |
| Weighted Precision | 0.8238 |
| Weighted Recall | 0.8249 |
| Weighted F1 | 0.8237 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8852 | 0.8719 | 0.8785 | 398 |
| neutral | 0.7744 | 0.7155 | 0.7438 | 566 |
| positive | 0.8281 | 0.8778 | 0.8522 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 347 | 33 | 18 |
| neutral | 30 | 405 | 131 |
| positive | 15 | 85 | 718 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999955
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

2. True: `neutral`, Pred: `positive`, Confidence: 0.999955
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

3. True: `neutral`, Pred: `positive`, Confidence: 0.999953
   Text: 那個“嗯”的回應真的好可愛?

4. True: `neutral`, Pred: `positive`, Confidence: 0.999952
   Text: 好愛看雙寶

5. True: `neutral`, Pred: `positive`, Confidence: 0.999951
   Text: 不但喜欢你的影片,还喜欢你的穿搭。以后可以分享一下吗?眼镜和帽子都超好看。

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
