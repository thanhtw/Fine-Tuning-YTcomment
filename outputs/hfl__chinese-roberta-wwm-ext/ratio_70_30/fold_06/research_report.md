# Research Report: hfl/chinese-roberta-wwm-ext (70/30, fold 6/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (70/30, fold 6/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8246`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 29.8742, 'median': 17}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 33.6785, 'median': 18.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8244 |
| Macro Precision | 0.8231 |
| Macro Recall | 0.8205 |
| Macro F1 | 0.821 |
| Weighted Precision | 0.8222 |
| Weighted Recall | 0.8244 |
| Weighted F1 | 0.8224 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8575 | 0.8769 | 0.8671 | 398 |
| neutral | 0.7719 | 0.6996 | 0.734 | 566 |
| positive | 0.8399 | 0.8851 | 0.8619 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 349 | 39 | 10 |
| neutral | 42 | 396 | 128 |
| positive | 16 | 78 | 724 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `neutral`, Confidence: 0.999947
   Text: 想請教rose spa那間是可以用什麼方式預約的

2. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: 天慈是真的好吃每次去買早餐都大排長龍 酉間食堂的大阪燒看起來不錯吃的感覺

3. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: 有2個男生朋友一起冒險 縮陽腹肚 謝謝你們影片

4. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: 我跟妹妹也參加了布袋淨灘 稍微的參與了台客感到榮幸 你的影片都陪伴過大家不少的有意義的時光,一個禮拜就等你更新的那一兩支影片 發佈何時會有活動可以參與,是種何時回想起來都會深刻的回憶 無論你在日本或台灣 或許思念會有點難受 但是只要你有持續的想創作的心 大家都會繼續支持你替你加油的! 台客劇場依舊是我的口袋名單... 請繼續加油並且健康愜意的拍下去吧! 衷心的感謝你!這10年來.....

5. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: 好愛畢業式哦!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
