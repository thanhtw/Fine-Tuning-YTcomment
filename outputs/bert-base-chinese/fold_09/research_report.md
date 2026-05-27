# Research Report: bert-base-chinese (fold 9/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (fold 9/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/fold_09/checkpoints/checkpoint-3345`
- Best selection metric: `0.8045`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 30.6543, 'median': 17}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 32.7205, 'median': 17.0}`
- Train label distribution: `{'negative': 1194, 'neutral': 1697, 'positive': 2454}`
- Test label distribution: `{'negative': 133, 'neutral': 189, 'positive': 272}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8064 |
| Macro Precision | 0.8102 |
| Macro Recall | 0.8088 |
| Macro F1 | 0.8087 |
| Weighted Precision | 0.8044 |
| Weighted Recall | 0.8064 |
| Weighted F1 | 0.8045 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8686 | 0.8947 | 0.8815 | 133 |
| neutral | 0.7544 | 0.6825 | 0.7167 | 189 |
| positive | 0.8077 | 0.8493 | 0.828 | 272 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 119 | 9 | 5 |
| neutral | 10 | 129 | 50 |
| positive | 8 | 33 | 231 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999859
   Text: 恭喜

2. True: `neutral`, Pred: `positive`, Confidence: 0.999776
   Text: 讚!

3. True: `neutral`, Pred: `negative`, Confidence: 0.999775
   Text: 真沒水準的人,已檢舉

4. True: `neutral`, Pred: `positive`, Confidence: 0.999768
   Text: 相比其他頻道注重點閱率,追求刺激眼球,最近越來越喜歡這種生活的影片,值得細細思考人生,看完影片可以真正留下什麼,像是讀完了一篇有意義的文章一樣

5. True: `neutral`, Pred: `positive`, Confidence: 0.999754
   Text: 不客氣鼻 也謝謝你願意看

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
