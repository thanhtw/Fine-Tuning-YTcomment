# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 9/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 9/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_80_20/fold_09/checkpoints/checkpoint-3744`
- Best selection metric: `0.8058`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.7222, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 30.509, 'median': 17}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8063 |
| Macro Precision | 0.8071 |
| Macro Recall | 0.8081 |
| Macro F1 | 0.8075 |
| Weighted Precision | 0.8055 |
| Weighted Recall | 0.8063 |
| Weighted F1 | 0.8058 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8503 | 0.8641 | 0.8571 | 184 |
| neutral | 0.7433 | 0.7239 | 0.7335 | 268 |
| positive | 0.8277 | 0.8364 | 0.832 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 159 | 16 | 9 |
| neutral | 17 | 194 | 57 |
| positive | 11 | 51 | 317 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999933
   Text: 好久不見!很懷念直播的時候!謝謝你還記得!超開心的跟大家一起打鬧

2. True: `neutral`, Pred: `positive`, Confidence: 0.999929
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

3. True: `neutral`, Pred: `positive`, Confidence: 0.999927
   Text: 好期待有一天可以出現哆啦A夢版。 那就真的是美夢成真了

4. True: `neutral`, Pred: `positive`, Confidence: 0.999925
   Text: Haha nice to meet you South Korean boy!

5. True: `neutral`, Pred: `positive`, Confidence: 0.999924
   Text: 今天剛入手x5正打算跟白沙屯媽祖進香剛好看到妳的教學真的很即時又很好學 謝謝妳

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
