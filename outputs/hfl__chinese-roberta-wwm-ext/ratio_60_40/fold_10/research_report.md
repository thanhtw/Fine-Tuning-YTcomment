# Research Report: hfl/chinese-roberta-wwm-ext (60/40, fold 10/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (60/40, fold 10/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8156`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.3876, 'median': 18}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.4579, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8051 |
| Macro Precision | 0.8042 |
| Macro Recall | 0.8014 |
| Macro F1 | 0.8028 |
| Weighted Precision | 0.805 |
| Weighted Recall | 0.8051 |
| Weighted F1 | 0.805 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8506 | 0.8362 | 0.8433 | 531 |
| neutral | 0.7213 | 0.7175 | 0.7194 | 754 |
| positive | 0.8406 | 0.8506 | 0.8456 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 444 | 71 | 16 |
| neutral | 53 | 541 | 160 |
| positive | 25 | 138 | 928 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999932
   Text: 今天剛入手x5正打算跟白沙屯媽祖進香剛好看到妳的教學真的很即時又很好學 謝謝妳

2. True: `neutral`, Pred: `positive`, Confidence: 0.999931
   Text: 哇你好棒看了好多愛護動物的電影!真有愛心! 我推薦的: 微電影-分享愛 玉子 牛奶陰謀 茹素力量 狐狸與獵狗 黑鯨

3. True: `negative`, Pred: `positive`, Confidence: 0.99993
   Text: 3:08 這個無障礙廁所也太舒服了!

4. True: `neutral`, Pred: `positive`, Confidence: 0.999929
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

5. True: `neutral`, Pred: `positive`, Confidence: 0.999929
   Text: 哇~~~恭喜畢業!導演好會拍攝和說故事~~~去年底和女友在日本生活2個月,影片中的每一條都好有感覺!看到最後也是默默流下眼淚~在疏離感的國度生活遇到溫暖的人們需要珍惜

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
