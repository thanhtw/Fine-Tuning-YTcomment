# Research Report: OpenAI (one-shot)

## 1. Experimental Setup

- Model: `OpenAI (one-shot)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4751` / `1188`
- Training stage: `Not applicable (inference-only method)`
- Batch size setting: `8`
- Max token length setting: `256`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Train label distribution: `{'negative': 1061, 'neutral': 1509, 'positive': 2181}`
- Test label distribution: `{'negative': 266, 'neutral': 377, 'positive': 545}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4751, 'note': 'No local fine-tuning stage for OpenAI prompt inference.'}`
- Representation summary (test): `{'characters': {'count': 1188, 'min': 1, 'max': 2170, 'mean': 34.0278, 'median': 17.0}, 'prompt_example_count': 1}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.7433 |
| Macro Precision | 0.7363 |
| Macro Recall | 0.7279 |
| Macro F1 | 0.7268 |
| Weighted Precision | 0.7373 |
| Weighted Recall | 0.7433 |
| Weighted F1 | 0.7347 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.7636 | 0.7895 | 0.7763 | 266 |
| neutral | 0.6842 | 0.5172 | 0.5891 | 377 |
| positive | 0.7611 | 0.8771 | 0.815 | 545 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 210 | 35 | 21 |
| neutral | 53 | 195 | 129 |
| positive | 12 | 55 | 478 |

## 6. Error Analysis Preview

1. True: `negative`, Pred: `neutral`, Confidence: 0.0
   Text: 事實證明,很多人真的會被新聞帶風向,然後不去了解背後的原由,也代表淪為政治操弄的多數人;換言之,台灣今天被冠了莫須有的罪,他國人民不也會貼我們標籤,念書卻無腦...... 第二,非洲不是國家,沒記錯超過50個國家,以偏概全真的挺不好的,起碼埃及、南非、衣索比亞、肯亞知道吧,難怪坦尚尼亞、甘比亞等留學生來台被問到無言。 我有兩個本國朋友在柬埔寨從事飯店、銀行工作,在首都金邊,年初也帶家人去那裡玩,沒什麼問題,頂多飲食不適應而已;柬埔寨跟片中6:50的先生所言的哥倫比亞一樣,犯罪集團通常會在某區,你不會進去也不可能進去,你不去踩線、人家也不想鳥你浪費資源,另類的安全。

2. True: `neutral`, Pred: `positive`, Confidence: 0.0
   Text: 南無阿彌陀佛

3. True: `negative`, Pred: `neutral`, Confidence: 0.0
   Text: 群組每天早午晚安 無聊

4. True: `negative`, Pred: `positive`, Confidence: 0.0
   Text: 留言刷一排 沒有j小姐就是爽

5. True: `negative`, Pred: `neutral`, Confidence: 0.0
   Text: 原來以前沒有 我想說二十年前去好無聊 竟然不知道要下水看海龜 XDDDD

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
