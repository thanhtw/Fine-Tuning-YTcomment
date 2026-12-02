# Research Report: bert-base-chinese (80/20, fold 6/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 6/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_80_20/fold_06/checkpoints/checkpoint-2496`
- Best selection metric: `0.8019`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.2073, 'median': 17}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 31.7545, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8002 |
| Macro Precision | 0.8036 |
| Macro Recall | 0.8014 |
| Macro F1 | 0.8018 |
| Weighted Precision | 0.8049 |
| Weighted Recall | 0.8002 |
| Weighted F1 | 0.8019 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8596 | 0.8315 | 0.8453 | 184 |
| neutral | 0.6952 | 0.7575 | 0.725 | 268 |
| positive | 0.856 | 0.8153 | 0.8351 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 153 | 24 | 7 |
| neutral | 20 | 203 | 45 |
| positive | 5 | 65 | 309 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `neutral`, Confidence: 0.999848
   Text: 別忘了吃 小男孩kaviar配白煮蛋 超市小姐說他從小到大阿嬤都教他都這樣吃 BTW,超市小姐也是很可愛 我是女生但他說什麼我都買了

2. True: `neutral`, Pred: `positive`, Confidence: 0.999847
   Text: Haha nice to meet you South Korean boy!

3. True: `neutral`, Pred: `positive`, Confidence: 0.999845
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

4. True: `negative`, Pred: `neutral`, Confidence: 0.99984
   Text: 我沒遇到但也不代表沒有~ 捷克沒有

5. True: `neutral`, Pred: `positive`, Confidence: 0.999837
   Text: 把愛傳閱下去吧

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
