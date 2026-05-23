# Model Comparison

## Summary

- Best macro F1: `bert-base-chinese` (0.83)
- Best accuracy: `bert-base-chinese` (0.8291)

## Comparison Table

| Method | Type | Accuracy | Macro Precision | Macro Recall | Macro F1 | Weighted Precision | Weighted Recall | Weighted F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bert-base-chinese | transformer | 0.8291 | 0.8301 | 0.83 | 0.83 | 0.829 | 0.8291 | 0.8291 |
| hfl/chinese-roberta-wwm-ext | transformer | 0.8258 | 0.8298 | 0.8233 | 0.8262 | 0.8247 | 0.8258 | 0.8248 |
| OpenAI (few-shot) | prompting | 0.7441 | 0.7438 | 0.7242 | 0.7274 | 0.7391 | 0.7441 | 0.7344 |
| OpenAI (one-shot) | prompting | 0.7433 | 0.7363 | 0.7279 | 0.7268 | 0.7373 | 0.7433 | 0.7347 |
| Corpus Lexicon Baseline | corpus | 0.5354 | 0.5123 | 0.4957 | 0.49 | 0.5119 | 0.5354 | 0.5084 |

## Report Folders

- `bert-base-chinese`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese`
- `hfl/chinese-roberta-wwm-ext`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext`
- `OpenAI (few-shot)`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/openai-few-shot`
- `OpenAI (one-shot)`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/openai-one-shot`
- `Corpus Lexicon Baseline`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/corpus-lexicon-baseline`