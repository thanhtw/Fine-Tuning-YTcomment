# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 6/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 6/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8348`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 31.1229, 'median': 18}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 30.5867, 'median': 17.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8333 |
| Macro Precision | 0.8362 |
| Macro Recall | 0.8341 |
| Macro F1 | 0.8348 |
| Weighted Precision | 0.8319 |
| Weighted Recall | 0.8333 |
| Weighted F1 | 0.8322 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8922 | 0.9023 | 0.8972 | 266 |
| neutral | 0.774 | 0.7268 | 0.7497 | 377 |
| positive | 0.8425 | 0.8734 | 0.8577 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 240 | 15 | 11 |
| neutral | 25 | 274 | 78 |
| positive | 4 | 65 | 476 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999928
   Text: 請繼續更新,看完我都想約姐妹出遊了

2. True: `neutral`, Pred: `positive`, Confidence: 0.999928
   Text: 哇哈哈 我又看到最愛的台客了⋯⋯宇宙無敵的台客影片 就這樣吧⋯⋯拍心中分享心中 恣意隨性的想法都好

3. True: `neutral`, Pred: `positive`, Confidence: 0.999926
   Text: 雖然雪寶很可愛 but I still wanna remind you that Eric is the true love(講的像有其他人也支持一樣

4. True: `neutral`, Pred: `positive`, Confidence: 0.999925
   Text: 林同學的眼神很嫵媚耶

5. True: `neutral`, Pred: `positive`, Confidence: 0.999922
   Text: 速度冠軍

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
