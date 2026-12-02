# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 1/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 1/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_80_20/fold_01/checkpoints/checkpoint-832`
- Best selection metric: `0.7992`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.4728, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 31.5066, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.799 |
| Macro Precision | 0.8048 |
| Macro Recall | 0.7907 |
| Macro F1 | 0.797 |
| Weighted Precision | 0.8004 |
| Weighted Recall | 0.799 |
| Weighted F1 | 0.7992 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8743 | 0.7935 | 0.8319 | 184 |
| neutral | 0.7159 | 0.7239 | 0.7199 | 268 |
| positive | 0.8244 | 0.8549 | 0.8394 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 146 | 28 | 10 |
| neutral | 15 | 194 | 59 |
| positive | 6 | 49 | 324 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.992986
   Text: 耶!你喜歡風景太好了

2. True: `neutral`, Pred: `positive`, Confidence: 0.992394
   Text: 好久不見!很懷念直播的時候!謝謝你還記得!超開心的跟大家一起打鬧

3. True: `positive`, Pred: `negative`, Confidence: 0.991785
   Text: 這集太水了~~~~~

4. True: `neutral`, Pred: `positive`, Confidence: 0.991042
   Text: 讚!

5. True: `neutral`, Pred: `positive`, Confidence: 0.990025
   Text: 從四季開始進音樂之後就一路雞皮疙瘩到結束每次看完導演的影片都讓人有所反思 更愛惜生命的一切 希望接下來你新的生活挑戰都可以順利

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
