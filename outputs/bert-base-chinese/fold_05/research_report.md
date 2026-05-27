# Research Report: bert-base-chinese (fold 5/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (fold 5/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/fold_05/checkpoints/checkpoint-2007`
- Best selection metric: `0.8443`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 31.0404, 'median': 17}`
- Representation summary (test): `{'count': 594, 'min': 3, 'max': 256, 'mean': 29.2458, 'median': 17.0}`
- Train label distribution: `{'negative': 1195, 'neutral': 1697, 'positive': 2453}`
- Test label distribution: `{'negative': 132, 'neutral': 189, 'positive': 273}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8434 |
| Macro Precision | 0.8461 |
| Macro Recall | 0.8421 |
| Macro F1 | 0.8437 |
| Weighted Precision | 0.846 |
| Weighted Recall | 0.8434 |
| Weighted F1 | 0.8443 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8968 | 0.8561 | 0.876 | 132 |
| neutral | 0.7612 | 0.8095 | 0.7846 | 189 |
| positive | 0.8801 | 0.8608 | 0.8704 | 273 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 113 | 15 | 4 |
| neutral | 8 | 153 | 28 |
| positive | 5 | 33 | 235 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `neutral`, Confidence: 0.998922
   Text: 之後該不會出一集歷史上的嬰兒食品

2. True: `neutral`, Pred: `negative`, Confidence: 0.998427
   Text: 重點是人沒文化吧

3. True: `positive`, Pred: `neutral`, Confidence: 0.998359
   Text: 看完想去買一瓶來做菜是正常的嗎

4. True: `neutral`, Pred: `negative`, Confidence: 0.998314
   Text: 真不懂一直針對J幹嘛_x000D_ 有沒有想過今天她只是員工,沒有老闆的同意她可以這樣參與企劃和拍片嗎?_x000D_ 會不會更多機率她就只是照著老闆的指示做事情_x000D_ 又或是因為Ian覺得他需要有個可以互動的對象不然他自己一個人很乾?_x000D_ 每個頻道本來就不可能符合每個人的喜好_x000D_ 也不可能永遠都一成不變_x000D_ 你覺得不好看你就跳過就好了_x000D_ 真的不喜歡這個頻道了你可以退訂可以不要加入會員頻道_x000D_ 可以"理性"的和老闆Ian表達你的意見_x000D_ 區區一個員工你罵她酸她有意義嗎?真正能決定重大決策的不是她欸 _x000D_ 沒想到嘟嘟人所謂的忠粉如此素質低下_x000D_ 看到不合自己喜好的影片或配置就在那邊崩潰網爆嫌棄人家_x000D_ 甚至人身攻擊別人的外表長相和聲音根本變相霸凌

5. True: `neutral`, Pred: `negative`, Confidence: 0.998278
   Text: 台灣做不到 慣老闆們絕對會想盡辦法壓榨員工,讓台灣人是為了工作而活著,想辦法踩著普通百姓以保證9成的利潤在手上卻餓不死員工 。

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
