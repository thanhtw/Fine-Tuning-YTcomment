# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 4/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 4/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_80_20/fold_04/checkpoints/checkpoint-1248`
- Best selection metric: `0.8129`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.4321, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 31.6691, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8111 |
| Macro Precision | 0.8101 |
| Macro Recall | 0.8072 |
| Macro F1 | 0.8073 |
| Weighted Precision | 0.8176 |
| Weighted Recall | 0.8111 |
| Weighted F1 | 0.8129 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8343 | 0.7935 | 0.8134 | 184 |
| neutral | 0.7119 | 0.8022 | 0.7544 | 268 |
| positive | 0.8842 | 0.8259 | 0.854 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 146 | 31 | 7 |
| neutral | 19 | 215 | 34 |
| positive | 10 | 56 | 313 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `negative`, Confidence: 0.999181
   Text: 這次標題 沒騙人

2. True: `neutral`, Pred: `negative`, Confidence: 0.999175
   Text: @st94012 中國人沒文化 ,眾所皆知! 誰要去哪個講個話,都會被抓去關的國家? 笑死

3. True: `positive`, Pred: `negative`, Confidence: 0.999171
   Text: J這麼棒的人,怎麼被一堆黑,不理解。

4. True: `neutral`, Pred: `negative`, Confidence: 0.999067
   Text: 這個講得不錯 看到有些香港 中國人 說 日本冷漠 或是有禮貌 但不熱情 (通常是觀光客 會這樣說) 但其實 是不想要侵犯他人隱私 除非你想主動提 而且必須先有一定交情 我有被 台灣 中國人 騙過錢 但日本還沒有.. 那種熱情 沒有邊界感 現在變成 A你錢的一種手段 家人更是被朋友 搞的投資詐騙 損失數百萬 那日本這種 邊界感 認真 自肅的個性 反而是好事 特別是現在 詐騙方式太多了 沒有以前可以隨便交朋友那麼單純 日本這種 國民性 反而是能更好保護自己的 一種社會氣氛 不會過多介入 也不會去探你 隱私 要不要成為好朋友 深入交流能自己決定 而不是認識 沒多久就開始打聽你的收入 工作 等各種隱私 (有很多人 認為 分享隱私 才是熱情 .但一些國家這是大忌 超沒禮貌) 然後有一些規範 市容 才會看起來 漂亮 而不是 每個都要自由 搞得醜得要死 車子要自由 結果 車禍死亡人數 高於 日本. 要人權 各種重刑犯 都可教化 不敢判死 事情沒有完全 好跟不好 但你選擇一方 就無法兼顧另一端.

5. True: `neutral`, Pred: `negative`, Confidence: 0.998551
   Text: 用幾次就刪了,幾乎都在吵,尤其一堆政治文,看了就很煩

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
