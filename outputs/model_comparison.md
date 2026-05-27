# Model Comparison

## Summary

- Best macro F1: `bert-base-chinese` (0.827)
- Best accuracy: `hfl/chinese-roberta-wwm-ext` (0.8281)

## Comparison Table

| Method | Type | Accuracy | Macro Precision | Macro Recall | Macro F1 | Weighted Precision | Weighted Recall | Weighted F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bert-base-chinese | transformer | 0.8272 | 0.8263 | 0.8277 | 0.827 | 0.8266 | 0.8272 | 0.8269 |
| hfl/chinese-roberta-wwm-ext | transformer | 0.8281 | 0.8261 | 0.8256 | 0.8258 | 0.8272 | 0.8281 | 0.8276 |
| OpenAI (one-shot) | prompting | 0.7466 | 0.7399 | 0.7319 | 0.7306 | 0.7407 | 0.7466 | 0.7381 |
| OpenAI (few-shot) | prompting | 0.7458 | 0.7452 | 0.7247 | 0.7263 | 0.7416 | 0.7458 | 0.7344 |
| Corpus Lexicon Baseline | corpus | 0.5354 | 0.5123 | 0.4957 | 0.49 | 0.5119 | 0.5354 | 0.5084 |

## Report Folders

- `bert-base-chinese`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/bert-base-chinese`
- `hfl/chinese-roberta-wwm-ext`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/hfl__chinese-roberta-wwm-ext`
- `OpenAI (one-shot)`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/openai-one-shot`
- `OpenAI (few-shot)`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/openai-few-shot`
- `Corpus Lexicon Baseline`: `/home/selab/Desktop/Thomas/Fine-Tuning-YTcomment/outputs/corpus-lexicon-baseline`