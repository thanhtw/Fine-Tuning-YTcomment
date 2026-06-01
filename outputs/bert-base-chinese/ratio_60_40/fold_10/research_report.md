# Research Report: bert-base-chinese (60/40, fold 10/10)

## 1. Experimental Setup

- Model: `bert-base-chinese (60/40, fold 10/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `3563` / `2376`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `N/A`
- Best selection metric: `0.8106`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 3563, 'min': 3, 'max': 256, 'mean': 31.2324, 'median': 17}`
- Representation summary (test): `{'count': 2376, 'min': 3, 'max': 256, 'mean': 30.3039, 'median': 17.0}`
- Train label distribution: `{'negative': 796, 'neutral': 1132, 'positive': 1635}`
- Test label distribution: `{'negative': 531, 'neutral': 754, 'positive': 1091}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8047 |
| Macro Precision | 0.8016 |
| Macro Recall | 0.8038 |
| Macro F1 | 0.8026 |
| Weighted Precision | 0.8039 |
| Weighted Recall | 0.8047 |
| Weighted F1 | 0.8042 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8346 | 0.855 | 0.8447 | 531 |
| neutral | 0.7306 | 0.7122 | 0.7213 | 754 |
| positive | 0.8396 | 0.8442 | 0.8419 | 1091 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 454 | 60 | 17 |
| neutral | 58 | 537 | 159 |
| positive | 32 | 138 | 921 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999942
   Text: 謝謝導演的影片!雖然看了有些感傷⋯但也很多同感,讓人覺得我們不孤單! 我自己也是在去年放下工作來到了東京,和已經待在東京十年的老婆一起生活,從頭開始學習日語,雖然學習了半年的日文,但還是講得二二六六,今年底簽證也就要到期了,希望可以在今年底之前找到工作! 祝福導演和導演的家人身體健康!平安快樂!上帝會保守一切順利!

2. True: `neutral`, Pred: `positive`, Confidence: 0.999941
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

3. True: `neutral`, Pred: `positive`, Confidence: 0.999941
   Text: 看完好想去瑞典呀

4. True: `neutral`, Pred: `positive`, Confidence: 0.99994
   Text: 店家长得真好。祝愿素食情侣早生天才后代。

5. True: `neutral`, Pred: `positive`, Confidence: 0.999939
   Text: 恭喜

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
