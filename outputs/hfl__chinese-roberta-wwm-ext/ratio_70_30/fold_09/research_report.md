# Research Report: hfl/chinese-roberta-wwm-ext (70/30, fold 9/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (70/30, fold 9/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8228`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 30.9719, 'median': 18}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 31.1178, 'median': 17.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8221 |
| Macro Precision | 0.8224 |
| Macro Recall | 0.818 |
| Macro F1 | 0.8193 |
| Weighted Precision | 0.8199 |
| Weighted Recall | 0.8221 |
| Weighted F1 | 0.8201 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8682 | 0.8769 | 0.8725 | 398 |
| neutral | 0.7637 | 0.6908 | 0.7254 | 566 |
| positive | 0.8353 | 0.8863 | 0.86 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 349 | 42 | 7 |
| neutral | 39 | 391 | 136 |
| positive | 14 | 79 | 725 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999933
   Text: 要吃好吃的東西喔

2. True: `neutral`, Pred: `positive`, Confidence: 0.999933
   Text: 耶!你喜歡風景太好了

3. True: `neutral`, Pred: `positive`, Confidence: 0.999933
   Text: 踏穩腳步,持續前進~ 我相信有天會出現一個團聚的時刻,然後永不分離

4. True: `neutral`, Pred: `positive`, Confidence: 0.99993
   Text: 我跟妹妹也參加了布袋淨灘 稍微的參與了台客感到榮幸 你的影片都陪伴過大家不少的有意義的時光,一個禮拜就等你更新的那一兩支影片 發佈何時會有活動可以參與,是種何時回想起來都會深刻的回憶 無論你在日本或台灣 或許思念會有點難受 但是只要你有持續的想創作的心 大家都會繼續支持你替你加油的! 台客劇場依舊是我的口袋名單... 請繼續加油並且健康愜意的拍下去吧! 衷心的感謝你!這10年來.....

5. True: `negative`, Pred: `positive`, Confidence: 0.999929
   Text: 瑞典每個地方都是冰封 的世界、每個地方都雪不管城市或郊區,還有各種滑冰工具,覺得好無聊的冰冷國家,不過還是謝謝兩位的介紹

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
