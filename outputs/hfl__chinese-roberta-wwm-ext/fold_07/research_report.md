# Research Report: hfl/chinese-roberta-wwm-ext (fold 7/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (fold 7/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/fold_07/checkpoints/checkpoint-2007`
- Best selection metric: `0.8387`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 31.0442, 'median': 17}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 30.7593, 'median': 17.0}`
- Train label distribution: `{'negative': 1194, 'neutral': 1697, 'positive': 2454}`
- Test label distribution: `{'negative': 133, 'neutral': 189, 'positive': 272}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8384 |
| Macro Precision | 0.843 |
| Macro Recall | 0.8242 |
| Macro F1 | 0.8319 |
| Weighted Precision | 0.8416 |
| Weighted Recall | 0.8384 |
| Weighted F1 | 0.8387 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.9043 | 0.782 | 0.8387 | 133 |
| neutral | 0.75 | 0.7937 | 0.7712 | 189 |
| positive | 0.8746 | 0.8971 | 0.8857 | 272 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 104 | 22 | 7 |
| neutral | 11 | 150 | 28 |
| positive | 0 | 28 | 244 |

## 6. Error Analysis Preview

1. True: `negative`, Pred: `neutral`, Confidence: 0.99925
   Text: 老板擺爛著教會了你46手衝法 空調掛床頭,萬一掉下來怎麼辦?不好意思我又製造焦慮,但床頭牆最好不要掛重東西

2. True: `negative`, Pred: `neutral`, Confidence: 0.999226
   Text: 我當初是遇過住第一天,然後第二天下午回房間發現房卡刷不過,找櫃台他還滿臉問號的幫我重設,結果房卡打開門看到我房間的玻璃整個裂開, 跑回去櫃台跟他講,他眼睛整個瞪到凸出來,開始狂打電話並且幫我換房間,感覺櫃台應該是開始準備罵人覺得出大包

3. True: `positive`, Pred: `neutral`, Confidence: 0.999217
   Text: 開箱行李箱時,怎麼沒有把國際駕照放進去呢?!建議可以加一下. 可以抽Laifen 吹風機嗎? 宮古島讓妳們一介紹,讓我很有衝動,三天兩夜衝一波耶!因為特休還有好幾天要休....

4. True: `positive`, Pred: `neutral`, Confidence: 0.999213
   Text: 真的被燒到欸......乾爹可以再加碼讓Hook追加一集嗎?

5. True: `negative`, Pred: `neutral`, Confidence: 0.999141
   Text: 拍謝有些地方收音沒收好

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
