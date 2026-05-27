# Research Report: bert-base-chinese (fold 7/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (fold 7/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/fold_07/checkpoints/checkpoint-4683`
- Best selection metric: `0.8345`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 30.8851, 'median': 17}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 30.6431, 'median': 17.0}`
- Train label distribution: `{'negative': 1194, 'neutral': 1697, 'positive': 2454}`
- Test label distribution: `{'negative': 133, 'neutral': 189, 'positive': 272}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8333 |
| Macro Precision | 0.8387 |
| Macro Recall | 0.8293 |
| Macro F1 | 0.8331 |
| Weighted Precision | 0.8371 |
| Weighted Recall | 0.8333 |
| Weighted F1 | 0.8345 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.9016 | 0.8271 | 0.8627 | 133 |
| neutral | 0.7451 | 0.8042 | 0.7735 | 189 |
| positive | 0.8694 | 0.8566 | 0.863 | 272 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 110 | 15 | 8 |
| neutral | 10 | 152 | 27 |
| positive | 2 | 37 | 233 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999921
   Text: 上禮拜才剛去胡志明玩五天回來 一點也不輸給大城市好嗎 好好玩 還想去

2. True: `neutral`, Pred: `positive`, Confidence: 0.999916
   Text: 我去年10月開始帶著全家搬到廣島工作...我目前還找不到回台灣的理由(小孩子也是) 裡面講的我都贊同也感同身受... 謝謝,我也會繼續努力

3. True: `neutral`, Pred: `positive`, Confidence: 0.999911
   Text: 相信Ian是要帶大家跳脫舒適圈才會讓J加入影片的,目的達到了。

4. True: `neutral`, Pred: `positive`, Confidence: 0.999901
   Text: 您這是台客劇場,所以不只是台灣劇場,所以不管去那您都是台客

5. True: `neutral`, Pred: `positive`, Confidence: 0.99989
   Text: 你應該再多買一小袋裝的糖果送給這個美女,他一定對臺灣人令眼相看。

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
