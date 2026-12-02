# Research Report: bert-base-chinese (80/20, fold 3/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (80/20, fold 3/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_80_20/fold_03/checkpoints/checkpoint-1664`
- Best selection metric: `0.801`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.4496, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 30.7858, 'median': 17}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8002 |
| Macro Precision | 0.7981 |
| Macro Recall | 0.7981 |
| Macro F1 | 0.798 |
| Weighted Precision | 0.802 |
| Weighted Recall | 0.8002 |
| Weighted F1 | 0.801 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8297 | 0.8207 | 0.8251 | 184 |
| neutral | 0.7133 | 0.7425 | 0.7276 | 268 |
| positive | 0.8514 | 0.8311 | 0.8411 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 151 | 25 | 8 |
| neutral | 22 | 199 | 47 |
| positive | 9 | 55 | 315 |

## 6. Error Analysis Preview

1. True: `negative`, Pred: `positive`, Confidence: 0.999256
   Text: J 很棒啊 這個頻道 主旨 「跳脫舒適圈」 接受以往不一樣的體驗不就是頻道的意義嗎? 觀眾為什麼不能接受新的事物? 為什麼不能接受j的出現 I E成了你們的舒適圈? 看這麼多年 真的有成長嗎

2. True: `neutral`, Pred: `positive`, Confidence: 0.999142
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

3. True: `neutral`, Pred: `positive`, Confidence: 0.999001
   Text: 太好笑了吧 四部曲

4. True: `neutral`, Pred: `positive`, Confidence: 0.998993
   Text: 葡吉羅宋真的超好吃,外面脆脆的,都平日去排隊等出爐,奶露也很讚。乳酪也很讚

5. True: `neutral`, Pred: `negative`, Confidence: 0.998915
   Text: 我戒邪淫至今天 2091 天 ! 好吃的!吃久就比較不好吃!而不好吃的,吃久就比較沒有那麼不好吃了!現在的肉已經不是以前肉了!而現在的人心,也不是以前那樣的人心了!這就是為何愈來愈多現世報的原因了!因為 愈不持五戒,再加上日常生活中不良的習慣!各種文明病就接踵而至了!吃素吧!為天下蒼生留命,也是為了我們現在和未來的 身心靈體 請命!阿彌陀佛!我佛慈悲!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
