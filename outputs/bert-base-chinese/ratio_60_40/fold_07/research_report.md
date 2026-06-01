# Research Report: bert-base-chinese (60/40, fold 7/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (60/40, fold 7/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.813`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 30.9239, 'median': 18}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.7664, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8068 |
| Macro Precision | 0.8023 |
| Macro Recall | 0.8063 |
| Macro F1 | 0.8035 |
| Weighted Precision | 0.8046 |
| Weighted Recall | 0.8068 |
| Weighted F1 | 0.805 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8248 | 0.8776 | 0.8504 | 531 |
| neutral | 0.7489 | 0.6844 | 0.7152 | 754 |
| positive | 0.8333 | 0.857 | 0.845 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 466 | 44 | 21 |
| neutral | 72 | 516 | 166 |
| positive | 27 | 129 | 935 |

## 6. Error Analysis Preview

1. True: `negative`, Pred: `neutral`, Confidence: 0.999921
   Text: @wen128 每個人的感受不同,是甘你什麼事??我們指的是我們自己家人,跟你有什麼關係??別自己跳進起乩好嗎

2. True: `negative`, Pred: `neutral`, Confidence: 0.999915
   Text: 支持 Jeannie 沒做錯事,請大家不要網路霸凌,都是DoDo團隊的人,有他們才會有好影片看,不喜歡就按叉叉不要看就好,我反而覺得Ian一個人偏乾需要E人跟他互動,Ian支持他入鏡頭,我就支持,因為我是Do粉,我要一起散播愛

3. True: `positive`, Pred: `neutral`, Confidence: 0.999912
   Text: 別忘了吃 小男孩kaviar配白煮蛋 超市小姐說他從小到大阿嬤都教他都這樣吃 BTW,超市小姐也是很可愛 我是女生但他說什麼我都買了

4. True: `neutral`, Pred: `positive`, Confidence: 0.999912
   Text: 看完好想去瑞典呀

5. True: `neutral`, Pred: `positive`, Confidence: 0.999909
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
