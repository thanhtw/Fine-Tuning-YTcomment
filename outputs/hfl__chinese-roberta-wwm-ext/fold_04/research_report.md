# Research Report: hfl/chinese-roberta-wwm-ext (fold 4/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (fold 4/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Train/test split: `5345` / `594`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/fold_04/checkpoints/checkpoint-6021`
- Best selection metric: `0.8229`

## 2. Dataset Summary

- Total examples: `5939`
- Full label distribution: `{'negative': 1327, 'neutral': 1886, 'positive': 2726}`
- Character length summary (all): `{'count': 5939, 'min': 1, 'max': 3049, 'mean': 38.5553, 'median': 17}`
- Representation summary (train): `{'count': 5345, 'min': 3, 'max': 256, 'mean': 30.9805, 'median': 18}`
- Representation summary (test): `{'count': 594, 'min': 4, 'max': 256, 'mean': 31.3316, 'median': 17.0}`
- Train label distribution: `{'negative': 1195, 'neutral': 1697, 'positive': 2453}`
- Test label distribution: `{'negative': 132, 'neutral': 189, 'positive': 273}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8232 |
| Macro Precision | 0.8195 |
| Macro Recall | 0.8215 |
| Macro F1 | 0.8205 |
| Weighted Precision | 0.8227 |
| Weighted Recall | 0.8232 |
| Weighted F1 | 0.8229 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.837 | 0.8561 | 0.8464 | 132 |
| neutral | 0.7676 | 0.7513 | 0.7594 | 189 |
| positive | 0.854 | 0.8571 | 0.8556 | 273 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 113 | 11 | 8 |
| neutral | 15 | 142 | 32 |
| positive | 7 | 32 | 234 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999951
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

2. True: `neutral`, Pred: `positive`, Confidence: 0.999951
   Text: 謝謝導演的影片!雖然看了有些感傷⋯但也很多同感,讓人覺得我們不孤單! 我自己也是在去年放下工作來到了東京,和已經待在東京十年的老婆一起生活,從頭開始學習日語,雖然學習了半年的日文,但還是講得二二六六,今年底簽證也就要到期了,希望可以在今年底之前找到工作! 祝福導演和導演的家人身體健康!平安快樂!上帝會保守一切順利!

3. True: `neutral`, Pred: `positive`, Confidence: 0.999948
   Text: ​感謝感謝,之前有看到這間店,但是沒看到怎麼預約,剛好看到妳有介紹,感謝回覆

4. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: 最後那位同學用中文說“我愛你”的時候,超級感人,希望大家都好好的:)

5. True: `negative`, Pred: `positive`, Confidence: 0.999938
   Text: 謝謝妳總是帶我們看這個世界很多人不想去的奇幻角落,給妳一個respect I

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
