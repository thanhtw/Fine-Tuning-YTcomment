# Research Report: bert-base-chinese (70/30, fold 10/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (70/30, fold 10/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8165`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 30.8448, 'median': 17}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 30.8984, 'median': 17.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8148 |
| Macro Precision | 0.8094 |
| Macro Recall | 0.8163 |
| Macro F1 | 0.8119 |
| Weighted Precision | 0.8128 |
| Weighted Recall | 0.8148 |
| Weighted F1 | 0.813 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8283 | 0.897 | 0.8613 | 398 |
| neutral | 0.7538 | 0.6926 | 0.7219 | 566 |
| positive | 0.846 | 0.8594 | 0.8526 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 357 | 32 | 9 |
| neutral | 55 | 392 | 119 |
| positive | 19 | 96 | 703 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999947
   Text: 今天剛入手x5正打算跟白沙屯媽祖進香剛好看到妳的教學真的很即時又很好學 謝謝妳

2. True: `neutral`, Pred: `positive`, Confidence: 0.999946
   Text: 哇哈哈 我又看到最愛的台客了⋯⋯宇宙無敵的台客影片 就這樣吧⋯⋯拍心中分享心中 恣意隨性的想法都好

3. True: `neutral`, Pred: `positive`, Confidence: 0.999946
   Text: 我跟妹妹也參加了布袋淨灘 稍微的參與了台客感到榮幸 你的影片都陪伴過大家不少的有意義的時光,一個禮拜就等你更新的那一兩支影片 發佈何時會有活動可以參與,是種何時回想起來都會深刻的回憶 無論你在日本或台灣 或許思念會有點難受 但是只要你有持續的想創作的心 大家都會繼續支持你替你加油的! 台客劇場依舊是我的口袋名單... 請繼續加油並且健康愜意的拍下去吧! 衷心的感謝你!這10年來.....

4. True: `neutral`, Pred: `positive`, Confidence: 0.999946
   Text: 哇你好棒看了好多愛護動物的電影!真有愛心! 我推薦的: 微電影-分享愛 玉子 牛奶陰謀 茹素力量 狐狸與獵狗 黑鯨

5. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: 踏穩腳步,持續前進~ 我相信有天會出現一個團聚的時刻,然後永不分離

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
