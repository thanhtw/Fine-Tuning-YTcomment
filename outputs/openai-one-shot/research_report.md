# Research Report: OpenAI (one-shot)

## 1. Experimental Setup

- Model: `OpenAI (one-shot)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Training stage: `Not applicable (inference-only method)`
- Batch size setting: `8`
- Max token length setting: `256`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'note': 'No local fine-tuning stage for OpenAI prompt inference.'}`
- Representation summary (test): `{'characters': {'count': 831, 'min': 1, 'max': 2999, 'mean': 39.0313, 'median': 18}, 'prompt_example_count': 1}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.7533 |
| Macro Precision | 0.7484 |
| Macro Recall | 0.7408 |
| Macro F1 | 0.7364 |
| Weighted Precision | 0.7517 |
| Weighted Recall | 0.7533 |
| Weighted F1 | 0.7442 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.7376 | 0.8098 | 0.772 | 184 |
| neutral | 0.7421 | 0.5261 | 0.6157 | 268 |
| positive | 0.7654 | 0.8865 | 0.8215 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 149 | 18 | 17 |
| neutral | 41 | 141 | 86 |
| positive | 12 | 31 | 336 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.0
   Text: 沒安裝過+1 已戒臉書多年,Meta不是好公司,早點斷捨離是好事,善哉善哉

2. True: `positive`, Pred: `neutral`, Confidence: 0.0
   Text: 發願「吃素一年」,或許可以成功。

3. True: `negative`, Pred: `neutral`, Confidence: 0.0
   Text: 其實台灣也有垃圾問題 甚至海邊的掩埋場是海廢的來源之一

4. True: `neutral`, Pred: `positive`, Confidence: 0.0
   Text: 謝謝你觀看!

5. True: `positive`, Pred: `neutral`, Confidence: 0.0
   Text: 真的攏賀呷捏~

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
