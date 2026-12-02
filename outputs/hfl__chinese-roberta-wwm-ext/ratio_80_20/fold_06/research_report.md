# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 6/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 6/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_80_20/fold_06/checkpoints/checkpoint-1248`
- Best selection metric: `0.8022`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.3698, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 31.9182, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8014 |
| Macro Precision | 0.8004 |
| Macro Recall | 0.8027 |
| Macro F1 | 0.8014 |
| Weighted Precision | 0.8033 |
| Weighted Recall | 0.8014 |
| Weighted F1 | 0.8022 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8378 | 0.8424 | 0.8401 | 184 |
| neutral | 0.7133 | 0.7425 | 0.7276 | 268 |
| positive | 0.8501 | 0.8232 | 0.8365 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 155 | 19 | 10 |
| neutral | 24 | 199 | 45 |
| positive | 6 | 61 | 312 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.998892
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

2. True: `neutral`, Pred: `positive`, Confidence: 0.998874
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

3. True: `negative`, Pred: `positive`, Confidence: 0.998551
   Text: 我個人覺得很棒很用心他們花很多的金錢跟心力從台灣跑到那麼遠的地方去拍攝還說無聊!

4. True: `neutral`, Pred: `positive`, Confidence: 0.998544
   Text: 把愛傳閱下去吧

5. True: `neutral`, Pred: `positive`, Confidence: 0.998467
   Text: I still refuse to believe she’s partially Chihuahua.. she’s beagle!!!!!!!!!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
