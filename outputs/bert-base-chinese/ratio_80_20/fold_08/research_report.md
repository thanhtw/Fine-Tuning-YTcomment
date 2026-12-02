# Research Report: bert-base-chinese (80/20, fold 8/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 8/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_80_20/fold_08/checkpoints/checkpoint-1664`
- Best selection metric: `0.7969`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.2594, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 31.5463, 'median': 17}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.7978 |
| Macro Precision | 0.792 |
| Macro Recall | 0.7946 |
| Macro F1 | 0.7931 |
| Weighted Precision | 0.7962 |
| Weighted Recall | 0.7978 |
| Weighted F1 | 0.7969 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8158 | 0.8424 | 0.8289 | 184 |
| neutral | 0.7188 | 0.6866 | 0.7023 | 268 |
| positive | 0.8416 | 0.8549 | 0.8482 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 155 | 24 | 5 |
| neutral | 28 | 184 | 56 |
| positive | 7 | 48 | 324 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999266
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

2. True: `positive`, Pred: `neutral`, Confidence: 0.999238
   Text: 昨天不小心在臉書偷跑已經看了一次現在再看一次 互鼻開頭是喉嚨卡住嗎哈哈哈哈

3. True: `neutral`, Pred: `positive`, Confidence: 0.999205
   Text: 好久不見!很懷念直播的時候!謝謝你還記得!超開心的跟大家一起打鬧

4. True: `neutral`, Pred: `positive`, Confidence: 0.999174
   Text: 哇你好棒看了好多愛護動物的電影!真有愛心! 我推薦的: 微電影-分享愛 玉子 牛奶陰謀 茹素力量 狐狸與獵狗 黑鯨

5. True: `neutral`, Pred: `positive`, Confidence: 0.999173
   Text: 讚!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
