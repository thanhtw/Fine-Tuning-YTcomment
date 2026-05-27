# Research Report: hfl/chinese-roberta-wwm-ext (fold 3/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (fold 3/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/fold_03/checkpoints/checkpoint-3345`
- Best selection metric: `0.8151`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 31.0627, 'median': 17}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 30.5926, 'median': 18.5}`
- Train label distribution: `{'negative': 1194, 'neutral': 1698, 'positive': 2453}`
- Test label distribution: `{'negative': 133, 'neutral': 188, 'positive': 273}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8182 |
| Macro Precision | 0.8145 |
| Macro Recall | 0.8172 |
| Macro F1 | 0.8137 |
| Weighted Precision | 0.816 |
| Weighted Recall | 0.8182 |
| Weighted F1 | 0.8151 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8276 | 0.9023 | 0.8633 | 133 |
| neutral | 0.7826 | 0.6702 | 0.7221 | 188 |
| positive | 0.8333 | 0.8791 | 0.8556 | 273 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 120 | 7 | 6 |
| neutral | 20 | 126 | 42 |
| positive | 5 | 28 | 240 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999753
   Text: 把愛傳閱下去吧

2. True: `neutral`, Pred: `positive`, Confidence: 0.999736
   Text: 請繼續更新,看完我都想約姐妹出遊了

3. True: `neutral`, Pred: `negative`, Confidence: 0.999723
   Text: 推測具體位置是在往都蘭山產業道路的半山腰,附近都是種釋迦跟芒果,若是農地放這種微形屋就違反農地農用了,建地上放相對就還好~~

4. True: `neutral`, Pred: `positive`, Confidence: 0.999721
   Text: 好久不見!很懷念直播的時候!謝謝你還記得!超開心的跟大家一起打鬧

5. True: `neutral`, Pred: `negative`, Confidence: 0.9997
   Text: 這個業配內容太值得!! insta真是會找人!含金量超高

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
