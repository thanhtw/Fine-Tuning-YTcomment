# Research Report: hfl/chinese-roberta-wwm-ext (70/30, fold 4/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (70/30, fold 4/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8176`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 30.9644, 'median': 17}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 31.1352, 'median': 18.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8137 |
| Macro Precision | 0.8146 |
| Macro Recall | 0.8093 |
| Macro F1 | 0.8118 |
| Weighted Precision | 0.8129 |
| Weighted Recall | 0.8137 |
| Weighted F1 | 0.8131 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8711 | 0.8492 | 0.8601 | 398 |
| neutral | 0.7327 | 0.712 | 0.7222 | 566 |
| positive | 0.84 | 0.8667 | 0.8532 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 338 | 47 | 13 |
| neutral | 41 | 403 | 122 |
| positive | 9 | 100 | 709 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.99993
   Text: 好愛畢業式哦!

2. True: `neutral`, Pred: `positive`, Confidence: 0.999929
   Text: 好愛看雙寶

3. True: `negative`, Pred: `positive`, Confidence: 0.999928
   Text: 跟各位分享經驗,冬天的台東濕濕冷冷,體感上面我覺得不舒適,尤其是特別來旅遊,想看台東藍這樣美好天氣的月份,冬天真的不是很美麗

4. True: `neutral`, Pred: `positive`, Confidence: 0.999928
   Text: 今天剛入手x5正打算跟白沙屯媽祖進香剛好看到妳的教學真的很即時又很好學 謝謝妳

5. True: `negative`, Pred: `positive`, Confidence: 0.999928
   Text: 跟各位分享經驗,冬天的台東濕濕冷冷,體感上面我覺得不舒適,尤其是特別來旅遊,想看台東藍這樣美好天氣的月份,冬天真的不是很美麗

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
