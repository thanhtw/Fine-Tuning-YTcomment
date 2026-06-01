# Research Report: bert-base-chinese (70/30, fold 8/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (70/30, fold 8/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8329`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 30.6495, 'median': 17}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 31.3541, 'median': 17.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8283 |
| Macro Precision | 0.8265 |
| Macro Recall | 0.8286 |
| Macro F1 | 0.8275 |
| Weighted Precision | 0.8275 |
| Weighted Recall | 0.8283 |
| Weighted F1 | 0.8279 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8624 | 0.8819 | 0.872 | 398 |
| neutral | 0.7595 | 0.742 | 0.7507 | 566 |
| positive | 0.8577 | 0.8619 | 0.8598 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 351 | 38 | 9 |
| neutral | 38 | 420 | 108 |
| positive | 18 | 95 | 705 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999951
   Text: 那個“嗯”的回應真的好可愛?

2. True: `neutral`, Pred: `positive`, Confidence: 0.999949
   Text: 有酒精加持的互鼻 精神狀態更上一層樓了

3. True: `neutral`, Pred: `positive`, Confidence: 0.999949
   Text: 太好笑了吧 四部曲

4. True: `neutral`, Pred: `positive`, Confidence: 0.999949
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

5. True: `neutral`, Pred: `positive`, Confidence: 0.999948
   Text: 哇你好棒看了好多愛護動物的電影!真有愛心! 我推薦的: 微電影-分享愛 玉子 牛奶陰謀 茹素力量 狐狸與獵狗 黑鯨

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
