# Research Report: bert-base-chinese

## 1. Experimental Setup

- Model: `bert-base-chinese`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment.xlsx`
- Random seed: `42`
- Validation strategy: `10`-fold stratified cross-validation
- Average fold train/eval size: `5345.1` / `593.9`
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
- Representation summary (train): `{'count': 53451, 'min': 3, 'max': 256, 'mean': 30.8609, 'median': 17}`
- Representation summary (test): `{'count': 5939, 'min': 3, 'max': 256, 'mean': 30.8609, 'median': 17}`
- Average train label distribution per fold: `{'negative': 1194.3, 'neutral': 1697.4, 'positive': 2453.4}`
- Average eval label distribution per fold: `{'negative': 132.7, 'neutral': 188.6, 'positive': 272.6}`
- Fold metric means: `{'eval_loss': 1.036903, 'eval_accuracy': 0.827241, 'eval_precision_macro': 0.827503, 'eval_recall_macro': 0.827727, 'eval_f1_macro': 0.826786, 'eval_precision_weighted': 0.827692, 'eval_recall_weighted': 0.827241, 'eval_f1_weighted': 0.826687}`
- Fold metric stds: `{'eval_loss': 0.305652, 'eval_accuracy': 0.013062, 'eval_precision_macro': 0.012563, 'eval_recall_macro': 0.013189, 'eval_f1_macro': 0.012532, 'eval_precision_weighted': 0.014324, 'eval_recall_weighted': 0.013062, 'eval_f1_weighted': 0.013566}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8272 |
| Macro Precision | 0.8263 |
| Macro Recall | 0.8277 |
| Macro F1 | 0.827 |
| Weighted Precision | 0.8266 |
| Weighted Recall | 0.8272 |
| Weighted F1 | 0.8269 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8652 | 0.8802 | 0.8726 | 1327 |
| neutral | 0.76 | 0.7439 | 0.7519 | 1886 |
| positive | 0.8538 | 0.8591 | 0.8565 | 2726 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 1168 | 115 | 44 |
| neutral | 126 | 1403 | 357 |
| positive | 56 | 328 | 2342 |

## 6. Error Analysis Preview

1. True: `neutral`, Pred: `positive`, Confidence: 0.999962
   Text: 哇,感謝分享,竺玉Yang吃的那碗是白醬嗎?料好滿滿滿喔!住台中真幸福,Hao的笑聲好可愛

2. True: `neutral`, Pred: `positive`, Confidence: 0.999961
   Text: 導演一直以來都很喜歡你的題材,那些生活中微小卻常被忽略的重要細節,總是特別打動人。 看到你離開台灣到異鄉生活,我其實很有感觸。我自己也是為了家人、老婆和小孩搬離台灣,原本在台灣的工作暫停了,收入也沒了,甚至把房子拿去抵押貸款,來到澳洲重新開始。不是因為台灣不好,只是希望孩子能擁有一個不一樣的人生。 或許不管做什麼決定,我們都可能會犯錯,但我真心希望你在新的頻道裡,能找到工作、生活與家庭之間的平衡。說真的,當一個爸爸很容易,但當一個好爸爸,並不容易。 祝福你,不要放棄曾經的夢想,也祝福你的未來會更好。或許宇宙、或是神,早已為我們準備好了最好的安排,只是在那之前,我們都得先跌跌撞撞,走過一段遍體鱗傷的路。

3. True: `neutral`, Pred: `positive`, Confidence: 0.999959
   Text: 速度冠軍

4. True: `neutral`, Pred: `positive`, Confidence: 0.999959
   Text: 太好笑了吧 四部曲

5. True: `neutral`, Pred: `positive`, Confidence: 0.999957
   Text: 謝謝導演的影片!雖然看了有些感傷⋯但也很多同感,讓人覺得我們不孤單! 我自己也是在去年放下工作來到了東京,和已經待在東京十年的老婆一起生活,從頭開始學習日語,雖然學習了半年的日文,但還是講得二二六六,今年底簽證也就要到期了,希望可以在今年底之前找到工作! 祝福導演和導演的家人身體健康!平安快樂!上帝會保守一切順利!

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
