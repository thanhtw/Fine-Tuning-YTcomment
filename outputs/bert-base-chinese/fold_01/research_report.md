# Research Report: bert-base-chinese (fold 1/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (fold 1/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/fold_01/checkpoints/checkpoint-1338`
- Best selection metric: `0.8394`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 31.0559, 'median': 17}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 29.1061, 'median': 17.0}`
- Train label distribution: `{'negative': 1194, 'neutral': 1698, 'positive': 2453}`
- Test label distribution: `{'negative': 133, 'neutral': 188, 'positive': 273}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8384 |
| Macro Precision | 0.837 |
| Macro Recall | 0.8449 |
| Macro F1 | 0.8402 |
| Weighted Precision | 0.8422 |
| Weighted Recall | 0.8384 |
| Weighted F1 | 0.8394 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8686 | 0.8947 | 0.8815 | 133 |
| neutral | 0.7488 | 0.8085 | 0.7775 | 188 |
| positive | 0.8937 | 0.8315 | 0.8615 | 273 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 119 | 13 | 1 |
| neutral | 10 | 152 | 26 |
| positive | 8 | 38 | 227 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `negative`, Confidence: 0.992627
   Text: 瑞典每個地方都是冰封 的世界、每個地方都雪不管城市或郊區,還有各種滑冰工具,覺得好無聊的冰冷國家,不過還是謝謝兩位的介紹

2. True: `positive`, Pred: `negative`, Confidence: 0.991977
   Text: 我個人覺得很棒很用心他們花很多的金錢跟心力從台灣跑到那麼遠的地方去拍攝還說無聊!

3. True: `neutral`, Pred: `positive`, Confidence: 0.989936
   Text: 不但喜欢你的影片,还喜欢你的穿搭。以后可以分享一下吗?眼镜和帽子都超好看。

4. True: `neutral`, Pred: `positive`, Confidence: 0.989587
   Text: Haha nice to meet you South Korean boy!

5. True: `neutral`, Pred: `negative`, Confidence: 0.986795
   Text: J好可憐,上個班被老闆叫出來拍影片,還要被你們這些hater罵,薪水真難賺,網路社會變成這樣了嗎,看人不爽就網暴別人?

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
