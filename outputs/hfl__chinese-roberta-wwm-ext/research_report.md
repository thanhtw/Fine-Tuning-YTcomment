# Research Report: hfl/chinese-roberta-wwm-ext

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Validation strategy: `10`-fold stratified cross-validation
- Average fold train/eval size: `5345.1` / `593.9`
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
- Representation summary (train): `{'count': 53451, 'min': 3, 'max': 256, 'mean': 31.0157, 'median': 17}`
- Representation summary (test): `{'count': 5939, 'min': 3, 'max': 256, 'mean': 31.0157, 'median': 17}`
- Average train label distribution per fold: `{'negative': 1194.3, 'neutral': 1697.4, 'positive': 2453.4}`
- Average eval label distribution per fold: `{'negative': 132.7, 'neutral': 188.6, 'positive': 272.6}`
- Fold metric means: `{'eval_loss': 1.113405, 'eval_accuracy': 0.828087, 'eval_precision_macro': 0.827236, 'eval_recall_macro': 0.825568, 'eval_f1_macro': 0.82558, 'eval_precision_weighted': 0.828161, 'eval_recall_weighted': 0.828087, 'eval_f1_weighted': 0.827444}`
- Fold metric stds: `{'eval_loss': 0.190801, 'eval_accuracy': 0.008577, 'eval_precision_macro': 0.008777, 'eval_recall_macro': 0.00825, 'eval_f1_macro': 0.007582, 'eval_precision_weighted': 0.009484, 'eval_recall_weighted': 0.008577, 'eval_f1_weighted': 0.008962}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8281 |
| Macro Precision | 0.8261 |
| Macro Recall | 0.8256 |
| Macro F1 | 0.8258 |
| Weighted Precision | 0.8272 |
| Weighted Recall | 0.8281 |
| Weighted F1 | 0.8276 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8601 | 0.8666 | 0.8634 | 1327 |
| neutral | 0.761 | 0.7397 | 0.7502 | 1886 |
| positive | 0.857 | 0.8705 | 0.8637 | 2726 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 1150 | 135 | 42 |
| neutral | 137 | 1395 | 354 |
| positive | 50 | 303 | 2373 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999951
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

2. True: `neutral`, Pred: `positive`, Confidence: 0.999951
   Text: 謝謝導演的影片!雖然看了有些感傷⋯但也很多同感,讓人覺得我們不孤單! 我自己也是在去年放下工作來到了東京,和已經待在東京十年的老婆一起生活,從頭開始學習日語,雖然學習了半年的日文,但還是講得二二六六,今年底簽證也就要到期了,希望可以在今年底之前找到工作! 祝福導演和導演的家人身體健康!平安快樂!上帝會保守一切順利!

3. True: `neutral`, Pred: `positive`, Confidence: 0.999948
   Text: ​感謝感謝,之前有看到這間店,但是沒看到怎麼預約,剛好看到妳有介紹,感謝回覆

4. True: `neutral`, Pred: `positive`, Confidence: 0.999945
   Text: 最後那位同學用中文說“我愛你”的時候,超級感人,希望大家都好好的:)

5. True: `neutral`, Pred: `positive`, Confidence: 0.999938
   Text: Haha nice to meet you South Korean boy!

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
- `cross_validation_metrics.csv`
- `fold_01/ ... fold_10/`
