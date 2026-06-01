# Research Report: bert-base-chinese (80/20, fold 5/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 5/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8083`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 30.662, 'median': 17}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 31.6566, 'median': 17.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8047 |
| Macro Precision | 0.8026 |
| Macro Recall | 0.7986 |
| Macro F1 | 0.7994 |
| Weighted Precision | 0.8026 |
| Weighted Recall | 0.8047 |
| Weighted F1 | 0.8025 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8272 | 0.8459 | 0.8364 | 266 |
| neutral | 0.7612 | 0.6764 | 0.7163 | 377 |
| positive | 0.8193 | 0.8734 | 0.8455 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 225 | 24 | 17 |
| neutral | 34 | 255 | 88 |
| positive | 13 | 56 | 476 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `negative`, Confidence: 0.999919
   Text: 瑞典每個地方都是冰封 的世界、每個地方都雪不管城市或郊區,還有各種滑冰工具,覺得好無聊的冰冷國家,不過還是謝謝兩位的介紹

2. True: `neutral`, Pred: `positive`, Confidence: 0.999917
   Text: 我也期待多拉A夢被製作出來的一天!

3. True: `neutral`, Pred: `positive`, Confidence: 0.999917
   Text: 不但喜欢你的影片,还喜欢你的穿搭。以后可以分享一下吗?眼镜和帽子都超好看。

4. True: `negative`, Pred: `positive`, Confidence: 0.999913
   Text: 啊你怎麼不算一下妳可憐的人生,黛要堅強要加油喔,我們挺你

5. True: `negative`, Pred: `positive`, Confidence: 0.999913
   Text: 啊你怎麼不算一下妳可憐的人生,黛要堅強要加油喔,我們挺你

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
