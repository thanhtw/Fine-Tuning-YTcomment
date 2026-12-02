# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 5/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 5/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_80_20/fold_05/checkpoints/checkpoint-2080`
- Best selection metric: `0.7962`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.5221, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 31.3093, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.7954 |
| Macro Precision | 0.8012 |
| Macro Recall | 0.7886 |
| Macro F1 | 0.7941 |
| Weighted Precision | 0.798 |
| Weighted Recall | 0.7954 |
| Weighted F1 | 0.7962 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8683 | 0.788 | 0.8262 | 184 |
| neutral | 0.7071 | 0.7388 | 0.7226 | 268 |
| positive | 0.8281 | 0.8391 | 0.8336 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 145 | 30 | 9 |
| neutral | 13 | 198 | 57 |
| positive | 9 | 52 | 318 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.999651
   Text: 廁所裡的擺假人真的可怕~

2. True: `neutral`, Pred: `negative`, Confidence: 0.999645
   Text: @st94012 中國人沒文化 ,眾所皆知! 誰要去哪個講個話,都會被抓去關的國家? 笑死

3. True: `neutral`, Pred: `negative`, Confidence: 0.999645
   Text: 上次去吃小滿西點覺得很普通...

4. True: `neutral`, Pred: `negative`, Confidence: 0.999635
   Text: 重點是人沒文化吧

5. True: `neutral`, Pred: `negative`, Confidence: 0.999548
   Text: 生活到底是有多糟糕 才會說出這樣的話

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
