# Research Report: bert-base-chinese (80/20, fold 1/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 1/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_80_20/fold_01/checkpoints/checkpoint-1248`
- Best selection metric: `0.7984`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.3145, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 31.3261, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.7978 |
| Macro Precision | 0.8041 |
| Macro Recall | 0.7955 |
| Macro F1 | 0.7994 |
| Weighted Precision | 0.7994 |
| Weighted Recall | 0.7978 |
| Weighted F1 | 0.7984 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8786 | 0.8261 | 0.8515 | 184 |
| neutral | 0.708 | 0.7239 | 0.7159 | 268 |
| positive | 0.8255 | 0.8364 | 0.8309 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 152 | 23 | 9 |
| neutral | 16 | 194 | 58 |
| positive | 5 | 57 | 317 |

## 6. Error Analysis Preview

1. True: `negative`, Pred: `positive`, Confidence: 0.998912
   Text: 支持 Jeannie 沒做錯事,請大家不要網路霸凌,都是DoDo團隊的人,有他們才會有好影片看,不喜歡就按叉叉不要看就好,我反而覺得Ian一個人偏乾需要E人跟他互動,Ian支持他入鏡頭,我就支持,因為我是Do粉,我要一起散播愛

2. True: `neutral`, Pred: `positive`, Confidence: 0.998888
   Text: 耶!你喜歡風景太好了

3. True: `neutral`, Pred: `positive`, Confidence: 0.998756
   Text: 讓一些想飛不會飛的人能去享受 才示科技進步的意義 眼鏡是全景最好的方式 當下就是享受風景

4. True: `neutral`, Pred: `positive`, Confidence: 0.998505
   Text: Birdy 的毛披肩很溫暖 很對比 你穿好少

5. True: `positive`, Pred: `neutral`, Confidence: 0.998403
   Text: 台新國泰航空世界卡可以考慮

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
