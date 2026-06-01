# Research Report: bert-base-chinese (70/30, fold 3/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (70/30, fold 3/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8203`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 30.7472, 'median': 17}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 31.1263, 'median': 17.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8171 |
| Macro Precision | 0.8164 |
| Macro Recall | 0.8177 |
| Macro F1 | 0.8165 |
| Weighted Precision | 0.8152 |
| Weighted Recall | 0.8171 |
| Weighted F1 | 0.8157 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8547 | 0.8869 | 0.8705 | 398 |
| neutral | 0.7605 | 0.7067 | 0.7326 | 566 |
| positive | 0.8339 | 0.8594 | 0.8465 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 353 | 34 | 11 |
| neutral | 37 | 400 | 129 |
| positive | 23 | 92 | 703 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `neutral`, Confidence: 0.999934
   Text: 真的被燒到欸......乾爹可以再加碼讓Hook追加一集嗎?

2. True: `neutral`, Pred: `positive`, Confidence: 0.999933
   Text: 敲碗小阿姨 一定很精彩

3. True: `positive`, Pred: `neutral`, Confidence: 0.999933
   Text: 我沒有很常看影片,也感受長輩到對黑糖真的比較疼 就是重男輕女拉,對阿勳和阿庭也是

4. True: `neutral`, Pred: `positive`, Confidence: 0.99993
   Text: 這部片是白色的 ,眼睛亮整集 非常痛

5. True: `neutral`, Pred: `positive`, Confidence: 0.999929
   Text: 真的 每次 “欸”的影片 我都在外面又哭又笑 尤其是有一次吃飯 看恩妃被求婚 我真的被別人一直關注禮

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
