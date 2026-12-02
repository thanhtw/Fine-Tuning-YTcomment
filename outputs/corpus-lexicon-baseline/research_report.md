# Research Report: Corpus Lexicon Baseline

## 1. Experimental Setup

- Model: `Corpus Lexicon Baseline`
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
- Representation summary (train): `{'count': 3323, 'note': 'No training stage for corpus baseline.'}`
- Representation summary (test): `{'match_count': {'count': 831, 'min': 0, 'max': 263, 'mean': 5.0205, 'median': 2}, 'absolute_score': {'count': 831, 'min': 0.0, 'max': 20.633502, 'mean': 0.6914, 'median': 0.3901}}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.5584 |
| Macro Precision | 0.5523 |
| Macro Recall | 0.5164 |
| Macro F1 | 0.5122 |
| Weighted Precision | 0.5481 |
| Weighted Recall | 0.5584 |
| Weighted F1 | 0.5296 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.6081 | 0.4891 | 0.5422 | 184 |
| neutral | 0.4855 | 0.25 | 0.33 | 268 |
| positive | 0.5633 | 0.81 | 0.6645 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 90 | 12 | 82 |
| neutral | 45 | 67 | 156 |
| positive | 13 | 59 | 307 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 1.0
   Text: 幾瓜好像沒有IG 哈哈哈可以去看立方IG的幾瓜精選~

2. True: `neutral`, Pred: `positive`, Confidence: 1.0
   Text: 孕期會覺得薯條莫名好吃可以吃出人間美味感!而且還要麥當勞的,超奇怪

3. True: `neutral`, Pred: `negative`, Confidence: 1.0
   Text: 是個忘記改的傻鼻⋯

4. True: `negative`, Pred: `positive`, Confidence: 1.0
   Text: 自由行去瑞士真心不推薦去少女峰,浪費錢浪費時間,只因為比較有名而已,有太多太多好看好玩的山峰可以去玩

5. True: `neutral`, Pred: `positive`, Confidence: 1.0
   Text: 找到男朋友了嗎

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
