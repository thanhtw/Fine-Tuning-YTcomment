# Research Report: bert-base-chinese (80/20, fold 2/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 2/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.7814`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.4529, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 30.7726, 'median': 17}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.7786 |
| Macro Precision | 0.7776 |
| Macro Recall | 0.777 |
| Macro F1 | 0.7755 |
| Weighted Precision | 0.7734 |
| Weighted Recall | 0.7786 |
| Weighted F1 | 0.774 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8429 | 0.875 | 0.8587 | 184 |
| neutral | 0.6943 | 0.5933 | 0.6398 | 268 |
| positive | 0.7956 | 0.8628 | 0.8278 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 161 | 21 | 2 |
| neutral | 27 | 159 | 82 |
| positive | 3 | 49 | 327 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `neutral`, Confidence: 0.999942
   Text: @XuanLin等你再去澳門找答案,然後我想說當年立方的歌唱比賽,我也有看

2. True: `positive`, Pred: `neutral`, Confidence: 0.999941
   Text: Patrick 是大豬哥,看到賣糖女孩,目不轉睛,店在那? 我也要去...

3. True: `positive`, Pred: `neutral`, Confidence: 0.999941
   Text: 想要美萍美華VS舅舅小阿姨 還要美萍VS前夫

4. True: `positive`, Pred: `neutral`, Confidence: 0.999937
   Text: Luke 同學怎麼有點貌似金宣虎

5. True: `negative`, Pred: `neutral`, Confidence: 0.999937
   Text: 伊朗目前戰爭中不推薦喔 敘利亞採落地簽證,伊朗部分如果到時候情況好轉,可以做預審落地簽證,我們頻道有拍過喔

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
