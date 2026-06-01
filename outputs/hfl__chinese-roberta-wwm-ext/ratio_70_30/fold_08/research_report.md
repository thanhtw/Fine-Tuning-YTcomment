# Research Report: hfl/chinese-roberta-wwm-ext (70/30, fold 8/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (70/30, fold 8/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `4157` / `1782`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8254`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 4157, 'min': 3, 'max': 256, 'mean': 30.8064, 'median': 18}`
- Representation summary (test): `{'count': 1782, 'min': 3, 'max': 256, 'mean': 31.5039, 'median': 17.0}`
- Train label distribution: `{'negative': 929, 'neutral': 1320, 'positive': 1908}`
- Test label distribution: `{'negative': 398, 'neutral': 566, 'positive': 818}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8232 |
| Macro Precision | 0.8244 |
| Macro Recall | 0.8236 |
| Macro F1 | 0.8236 |
| Weighted Precision | 0.8215 |
| Weighted Recall | 0.8232 |
| Weighted F1 | 0.822 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8744 | 0.892 | 0.8831 | 398 |
| neutral | 0.7618 | 0.712 | 0.7361 | 566 |
| positive | 0.8371 | 0.8667 | 0.8517 | 818 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 355 | 33 | 10 |
| neutral | 35 | 403 | 128 |
| positive | 16 | 93 | 709 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999946
   Text: 導演一直以來都很喜歡你的題材,那些生活中微小卻常被忽略的重要細節,總是特別打動人。 看到你離開台灣到異鄉生活,我其實很有感觸。我自己也是為了家人、老婆和小孩搬離台灣,原本在台灣的工作暫停了,收入也沒了,甚至把房子拿去抵押貸款,來到澳洲重新開始。不是因為台灣不好,只是希望孩子能擁有一個不一樣的人生。 或許不管做什麼決定,我們都可能會犯錯,但我真心希望你在新的頻道裡,能找到工作、生活與家庭之間的平衡。說真的,當一個爸爸很容易,但當一個好爸爸,並不容易。 祝福你,不要放棄曾經的夢想,也祝福你的未來會更好。或許宇宙、或是神,早已為我們準備好了最好的安排,只是在那之前,我們都得先跌跌撞撞,走過一段遍體鱗傷的路。

2. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: 沒錯沒錯

3. True: `positive`, Pred: `neutral`, Confidence: 0.999945
   Text: 想請教rose spa那間是可以用什麼方式預約的

4. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: 耶!歡迎來我家鄉~推坑成功就是開心!

5. True: `neutral`, Pred: `positive`, Confidence: 0.999944
   Text: 哇你好棒看了好多愛護動物的電影!真有愛心! 我推薦的: 微電影-分享愛 玉子 牛奶陰謀 茹素力量 狐狸與獵狗 黑鯨

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
