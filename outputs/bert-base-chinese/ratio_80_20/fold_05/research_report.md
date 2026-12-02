# Research Report: bert-base-chinese (80/20, fold 5/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 5/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_80_20/fold_05/checkpoints/checkpoint-4160`
- Best selection metric: `0.793`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.3641, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 31.1276, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.793 |
| Macro Precision | 0.7901 |
| Macro Recall | 0.7931 |
| Macro F1 | 0.7915 |
| Weighted Precision | 0.7931 |
| Weighted Recall | 0.793 |
| Weighted F1 | 0.793 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8191 | 0.837 | 0.828 | 184 |
| neutral | 0.7164 | 0.7164 | 0.7164 | 268 |
| positive | 0.8347 | 0.8259 | 0.8302 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 154 | 21 | 9 |
| neutral | 23 | 192 | 53 |
| positive | 11 | 55 | 313 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999922
   Text: 好久不見!很懷念直播的時候!謝謝你還記得!超開心的跟大家一起打鬧

2. True: `neutral`, Pred: `positive`, Confidence: 0.999921
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

3. True: `neutral`, Pred: `positive`, Confidence: 0.999921
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

4. True: `neutral`, Pred: `positive`, Confidence: 0.999921
   Text: 葡吉的奶露真的讚,羅宋大推加熊賀

5. True: `neutral`, Pred: `positive`, Confidence: 0.99992
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
