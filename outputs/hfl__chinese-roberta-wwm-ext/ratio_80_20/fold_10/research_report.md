# Research Report: hfl/chinese-roberta-wwm-ext (80/20, fold 10/10)

## 1. Experimental Setup

- Model: `hfl/chinese-roberta-wwm-ext (80/20, fold 10/10)`
- Data file: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/Data/FinalYTcomment_70pct.xlsx`
- Random seed: `42`
- Train/test split: `3323` / `831`
- Epochs: `10`
- Batch size: `8`
- Max token length: `256`
- Learning rate: `2e-05`
- Weight decay: `0.01`
- Best checkpoint: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_80_20/fold_10/checkpoints/checkpoint-2912`
- Best selection metric: `0.8027`

## 2. Dataset Summary

- Total examples: `4154`
- Full label distribution: `{'negative': 920, 'neutral': 1338, 'positive': 1896}`
- Character length summary (all): `{'count': 4154, 'min': 1, 'max': 3049, 'mean': 39.6143, 'median': 17.0}`
- Representation summary (train): `{'count': 3323, 'min': 3, 'max': 256, 'mean': 31.7514, 'median': 18}`
- Representation summary (test): `{'count': 831, 'min': 3, 'max': 256, 'mean': 30.3923, 'median': 18}`
- Train label distribution: `{'negative': 736, 'neutral': 1070, 'positive': 1517}`
- Test label distribution: `{'negative': 184, 'neutral': 268, 'positive': 379}`

## 3. Overall Test Metrics

| Metric | Value |
| --- | --- |
| Accuracy | 0.8026 |
| Macro Precision | 0.803 |
| Macro Recall | 0.7963 |
| Macro F1 | 0.7995 |
| Weighted Precision | 0.8031 |
| Weighted Recall | 0.8026 |
| Weighted F1 | 0.8027 |

## 4. Per-Class Performance

| Label | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| negative | 0.8457 | 0.8043 | 0.8245 | 184 |
| neutral | 0.7269 | 0.7351 | 0.731 | 268 |
| positive | 0.8364 | 0.8496 | 0.8429 | 379 |

## 5. Confusion Matrix

| True / Pred | negative | neutral | positive |
| --- | --- | --- | --- |
| negative | 148 | 27 | 9 |
| neutral | 17 | 197 | 54 |
| positive | 10 | 47 | 322 |

## 6. Error Analysis Preview

1. True: `positive`, Pred: `negative`, Confidence: 0.999903
   Text: 我個人覺得很棒很用心他們花很多的金錢跟心力從台灣跑到那麼遠的地方去拍攝還說無聊!

2. True: `neutral`, Pred: `negative`, Confidence: 0.999896
   Text: 拜託拜託很難吃不要來了,我們台南人的內行的店又要更多人排隊了

3. True: `positive`, Pred: `negative`, Confidence: 0.999895
   Text: 瑞典每個地方都是冰封 的世界、每個地方都雪不管城市或郊區,還有各種滑冰工具,覺得好無聊的冰冷國家,不過還是謝謝兩位的介紹

4. True: `neutral`, Pred: `negative`, Confidence: 0.999889
   Text: 上次去吃小滿西點覺得很普通...

5. True: `neutral`, Pred: `negative`, Confidence: 0.999886
   Text: 真不懂一直針對J幹嘛_x000D_ 有沒有想過今天她只是員工,沒有老闆的同意她可以這樣參與企劃和拍片嗎?_x000D_ 會不會更多機率她就只是照著老闆的指示做事情_x000D_ 又或是因為Ian覺得他需要有個可以互動的對象不然他自己一個人很乾?_x000D_ 每個頻道本來就不可能符合每個人的喜好_x000D_ 也不可能永遠都一成不變_x000D_ 你覺得不好看你就跳過就好了_x000D_ 真的不喜歡這個頻道了你可以退訂可以不要加入會員頻道_x000D_ 可以"理性"的和老闆Ian表達你的意見_x000D_ 區區一個員工你罵她酸她有意義嗎?真正能決定重大決策的不是她欸 _x000D_ 沒想到嘟嘟人所謂的忠粉如此素質低下_x000D_ 看到不合自己喜好的影片或配置就在那邊崩潰網爆嫌棄人家_x000D_ 甚至人身攻擊別人的外表長相和聲音根本變相霸凌

## 7. Saved Artifacts

- `classification_report.txt`
- `metrics.json`
- `per_class_metrics.csv`
- `confusion_matrix.csv`
- `training_history.csv`
- `misclassified_examples.csv`
- `test_predictions.csv`
