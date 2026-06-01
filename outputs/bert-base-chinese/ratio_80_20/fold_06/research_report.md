# Research Report: bert-base-chinese (80/20, fold 6/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 6/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8302`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'min': 3, 'max': 256, 'mean': 30.9733, 'median': 18}`
- Representation summary (test): `{'count': 1188, 'min': 3, 'max': 256, 'mean': 30.4116, 'median': 17.0}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.83 |
| Macro Precision | 0.8313 |
| Macro Recall | 0.8297 |
| Macro F1 | 0.8298 |
| Weighted Precision | 0.8282 |
| Weighted Recall | 0.83 |
| Weighted F1 | 0.8284 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8755 | 0.8985 | 0.8868 | 266 |
| neutral | 0.7797 | 0.7135 | 0.7452 | 377 |
| positive | 0.8386 | 0.8771 | 0.8574 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 239 | 18 | 9 |
| neutral | 25 | 269 | 83 |
| positive | 9 | 58 | 478 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `neutral`, Confidence: 0.999944
   Text: 我沒有很常看影片,也感受長輩到對黑糖真的比較疼 就是重男輕女拉,對阿勳和阿庭也是

2. True: `positive`, Pred: `neutral`, Confidence: 0.999941
   Text: 昨天不小心在臉書偷跑已經看了一次現在再看一次 互鼻開頭是喉嚨卡住嗎哈哈哈哈

3. True: `neutral`, Pred: `positive`, Confidence: 0.999938
   Text: 好愛畢業式哦!

4. True: `neutral`, Pred: `positive`, Confidence: 0.999937
   Text: Haha nice to meet you South Korean boy!

5. True: `neutral`, Pred: `positive`, Confidence: 0.999936
   Text: 哇哈哈 我又看到最愛的台客了⋯⋯宇宙無敵的台客影片 就這樣吧⋯⋯拍心中分享心中 恣意隨性的想法都好

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
