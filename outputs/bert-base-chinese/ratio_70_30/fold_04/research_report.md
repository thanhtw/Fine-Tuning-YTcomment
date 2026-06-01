# Research Report: bert-base-chinese (70/30, fold 4/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (70/30, fold 4/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8082`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 30.8078, 'median': 17}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 30.9848, 'median': 18.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8064 |
| Macro Precision | 0.8016 |
| Macro Recall | 0.8052 |
| Macro F1 | 0.8027 |
| Weighted Precision | 0.8042 |
| Weighted Recall | 0.8064 |
| Weighted F1 | 0.8047 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8242 | 0.8719 | 0.8474 | 398 |
| neutral | 0.7447 | 0.6855 | 0.7139 | 566 |
| positive | 0.8357 | 0.8582 | 0.8468 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 347 | 36 | 15 |
| neutral | 55 | 388 | 123 |
| positive | 19 | 97 | 702 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999938
   Text: 好愛畢業式哦!

2. True: `negative`, Pred: `positive`, Confidence: 0.999938
   Text: 剪輯片師還是很神! 可惜拍攝的味道差了一味道 剛開始時雙C的感覺! 我也不知道怎摸說. 不是美景不美~是當初雙C的雀躍愉快的拍攝心情! 讓我快樂的觀賞

3. True: `neutral`, Pred: `positive`, Confidence: 0.999937
   Text: 好愛看雙寶

4. True: `neutral`, Pred: `positive`, Confidence: 0.999937
   Text: 今天剛入手x5正打算跟白沙屯媽祖進香剛好看到妳的教學真的很即時又很好學 謝謝妳

5. True: `negative`, Pred: `positive`, Confidence: 0.999937
   Text: 謝謝妳總是帶我們看這個世界很多人不想去的奇幻角落,給妳一個respect I

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
