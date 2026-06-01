# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 8/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 8/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8178`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 31.1212, 'median': 17}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 30.5934, 'median': 18.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8148 |
| Macro Precision | 0.8135 |
| Macro Recall | 0.8121 |
| Macro F1 | 0.8125 |
| Weighted Precision | 0.8132 |
| Weighted Recall | 0.8148 |
| Weighted F1 | 0.8137 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.855 | 0.8647 | 0.8598 | 266 |
| neutral | 0.7472 | 0.7056 | 0.7258 | 377 |
| positive | 0.8384 | 0.8661 | 0.852 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 230 | 28 | 8 |
| neutral | 28 | 266 | 83 |
| positive | 11 | 62 | 472 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.999944
   Text: 小心野生猴群,被攻擊一點都不好玩。

2. True: `positive`, Pred: `negative`, Confidence: 0.999939
   Text: 你朝聖這個幹嘛啦

3. True: `positive`, Pred: `neutral`, Confidence: 0.999936
   Text: 真的被燒到欸......乾爹可以再加碼讓Hook追加一集嗎?

4. True: `positive`, Pred: `neutral`, Confidence: 0.999936
   Text: Luke 同學怎麼有點貌似金宣虎

5. True: `negative`, Pred: `neutral`, Confidence: 0.99993
   Text: 看到洗馬桶幾次,快吐了,

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
