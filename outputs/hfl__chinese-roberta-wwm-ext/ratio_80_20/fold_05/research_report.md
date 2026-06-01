# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 5/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 5/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8208`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 30.8032, 'median': 17}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 31.8653, 'median': 17.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8232 |
| Macro Precision | 0.8227 |
| Macro Recall | 0.8153 |
| Macro F1 | 0.8175 |
| Weighted Precision | 0.8214 |
| Weighted Recall | 0.8232 |
| Weighted F1 | 0.8207 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8507 | 0.8571 | 0.8539 | 266 |
| neutral | 0.7855 | 0.6897 | 0.7345 | 377 |
| positive | 0.8319 | 0.8991 | 0.8642 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 228 | 25 | 13 |
| neutral | 31 | 260 | 86 |
| positive | 9 | 46 | 490 |

## 6. Error Analysis Preview

1. True: `negative`, Pred: `positive`, Confidence: 0.999915
   Text: 啊你怎麼不算一下妳可憐的人生,黛要堅強要加油喔,我們挺你

2. True: `negative`, Pred: `positive`, Confidence: 0.999915
   Text: 啊你怎麼不算一下妳可憐的人生,黛要堅強要加油喔,我們挺你

3. True: `neutral`, Pred: `positive`, Confidence: 0.999915
   Text: 我看到你說的Barbie了!!!真的好漂亮喔喔喔喔!!!然後看到影片我又想到那塊甘草糖的味道了

4. True: `neutral`, Pred: `positive`, Confidence: 0.999914
   Text: 我也期待多拉A夢被製作出來的一天!

5. True: `neutral`, Pred: `positive`, Confidence: 0.999913
   Text: 不但喜欢你的影片,还喜欢你的穿搭。以后可以分享一下吗?眼镜和帽子都超好看。

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
