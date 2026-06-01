# Model Comparison

## Summary

- Best macro F1: `hfl/chinese-roberta-wwm-ext (70/30)` (0.8145)
- Best accuracy: `hfl/chinese-roberta-wwm-ext (70/30)` (0.8167)

## Comparison Table

| Method | Type | Split Ratio | Accuracy | Macro Precision | Macro Recall | Macro F1 | Weighted Precision | Weighted Recall | Weighted F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hfl/chinese-roberta-wwm-ext (70/30) | transformer | 70/30 | 0.8167 | 0.8152 | 0.8144 | 0.8145 | 0.8149 | 0.8167 | 0.8154 |
| hfl/chinese-roberta-wwm-ext (80/20) | transformer | 80/20 | 0.8161 | 0.8156 | 0.8135 | 0.8142 | 0.8145 | 0.8161 | 0.8149 |
| bert-base-chinese (70/30) | transformer | 70/30 | 0.8149 | 0.8129 | 0.8128 | 0.8127 | 0.8135 | 0.8149 | 0.814 |
| bert-base-chinese (80/20) | transformer | 80/20 | 0.8099 | 0.8079 | 0.8088 | 0.8079 | 0.808 | 0.8099 | 0.8085 |
| hfl/chinese-roberta-wwm-ext (60/40) | transformer | 60/40 | 0.809 | 0.8073 | 0.8049 | 0.8059 | 0.8076 | 0.809 | 0.8081 |
| bert-base-chinese (60/40) | transformer | 60/40 | 0.8088 | 0.8064 | 0.8055 | 0.8057 | 0.8072 | 0.8088 | 0.8078 |
| Corpus Lexicon Baseline | corpus | 80/20 | 0.5354 | 0.5123 | 0.4957 | 0.49 | 0.5119 | 0.5354 | 0.5084 |

## Report Folders

- `hfl/chinese-roberta-wwm-ext (70/30)`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_70_30`
- `hfl/chinese-roberta-wwm-ext (80/20)`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_80_20`
- `bert-base-chinese (70/30)`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_70_30`
- `bert-base-chinese (80/20)`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_80_20`
- `hfl/chinese-roberta-wwm-ext (60/40)`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext/ratio_60_40`
- `bert-base-chinese (60/40)`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese/ratio_60_40`
- `Corpus Lexicon Baseline`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/corpus-lexicon-baseline`