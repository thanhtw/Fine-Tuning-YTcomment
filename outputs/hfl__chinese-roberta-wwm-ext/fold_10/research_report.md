# Research Report: hfl/chinese-roberta-wwm-ext (fold 10/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (fold 10/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5346` / `593`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/fold_10/checkpoints/checkpoint-4683`
- Best selection metric: `0.8323`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5346, 'min': 3, 'max': 256, 'mean': 30.9366, 'median': 17.0}`
- Representation summary (test): `{'count': 593, 'min': 4, 'max': 256, 'mean': 31.7285, 'median': 18}`
- Train label distribution: `{'negative': 1194, 'neutral': 1698, 'positive': 2454}`
- Test label distribution: `{'negative': 133, 'neutral': 188, 'positive': 272}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8347 |
| Macro Precision | 0.8255 |
| Macro Recall | 0.8372 |
| Macro F1 | 0.8284 |
| Weighted Precision | 0.8345 |
| Weighted Recall | 0.8347 |
| Weighted F1 | 0.8323 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8 | 0.9323 | 0.8611 | 133 |
| neutral | 0.8037 | 0.6968 | 0.7464 | 188 |
| positive | 0.8727 | 0.8824 | 0.8775 | 272 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 124 | 7 | 2 |
| neutral | 24 | 131 | 33 |
| positive | 7 | 25 | 240 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `neutral`, Confidence: 0.999905
   Text: 為什麼這麼害怕洋叫妳老婆?

2. True: `neutral`, Pred: `positive`, Confidence: 0.999905
   Text: 滿喜歡日本人的生活水準。雖然維持環境辛苦,但一切都值得

3. True: `neutral`, Pred: `positive`, Confidence: 0.999904
   Text: 好愛看雙寶

4. True: `neutral`, Pred: `positive`, Confidence: 0.999903
   Text: 自己找~~好好笑 阿北好可愛

5. True: `positive`, Pred: `negative`, Confidence: 0.9999
   Text: 畫面調整中真的要笑死 還以為進廣告了

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
