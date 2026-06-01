# Research Report: bert-base-chinese (60/40, fold 4/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (60/40, fold 4/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8233`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.0303, 'median': 18}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.6069, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8245 |
| Macro Precision | 0.8234 |
| Macro Recall | 0.8232 |
| Macro F1 | 0.8216 |
| Weighted Precision | 0.8226 |
| Weighted Recall | 0.8245 |
| Weighted F1 | 0.822 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8457 | 0.8983 | 0.8712 | 531 |
| neutral | 0.7915 | 0.6897 | 0.7371 | 754 |
| positive | 0.8329 | 0.8818 | 0.8566 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 477 | 32 | 22 |
| neutral | 63 | 520 | 171 |
| positive | 24 | 105 | 962 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999955
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

2. True: `neutral`, Pred: `positive`, Confidence: 0.999954
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

3. True: `neutral`, Pred: `positive`, Confidence: 0.999953
   Text: 滿喜歡日本人的生活水準。雖然維持環境辛苦,但一切都值得

4. True: `neutral`, Pred: `positive`, Confidence: 0.999953
   Text: 看得出来少喭很喜欢小孩耶

5. True: `neutral`, Pred: `positive`, Confidence: 0.999952
   Text: 我跟妹妹也參加了布袋淨灘 稍微的參與了台客感到榮幸 你的影片都陪伴過大家不少的有意義的時光,一個禮拜就等你更新的那一兩支影片 發佈何時會有活動可以參與,是種何時回想起來都會深刻的回憶 無論你在日本或台灣 或許思念會有點難受 但是只要你有持續的想創作的心 大家都會繼續支持你替你加油的! 台客劇場依舊是我的口袋名單... 請繼續加油並且健康愜意的拍下去吧! 衷心的感謝你!這10年來.....

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
