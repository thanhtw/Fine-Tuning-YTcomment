# OpenAI Inference Script with Comprehensive Reporting

## Overview

The `infer_openai_channels.py` script provides sentiment analysis inference using the OpenAI API with few-shot and one-shot learning capabilities. It generates detailed evaluation reports similar to the BERT model training pipeline.

## Features

✅ **Few-shot and One-shot Learning** - Multiple or single example-based inference  
✅ **Automatic Report Generation** - Comprehensive metrics and analysis on the labeled test split  
✅ **Detailed Metrics** - Classification reports, confusion matrix, error analysis  
✅ **Channel Sentiment Aggregation** - Per-channel sentiment comparison  
✅ **Flexible Configuration** - Adjustable temperature, batch size, and more  

## Installation

Make sure you have the required dependencies:

```bash
pip install openai scikit-learn python-dotenv transformers
```

## Configuration

The script uses environment variables from `.env`:

```
OpenAI_API_KEY=your_openai_api_key
OpenAI_MODEL_NAME=openai_model_name
```

## Usage

### Basic Usage

Run inference with few-shot learning (default):

```bash
python scripts/infer_openai_channels.py \
  --input-path Data/raw_all_channels.csv
```

### Default Evaluation Report

By default, the script evaluates on the canonical test split rebuilt from `Data/FinalYTcomment.xlsx` using the same `TEST_SIZE` and `SEED` values as model training:

```bash
python scripts/infer_openai_channels.py \
  --input-path Data/raw_all_channels.csv \
  --report-dir outputs/openai_inference_report
```

### With Custom True Labels

If you want to override the default test-split evaluation, provide a CSV file with true labels:

```bash
python scripts/infer_openai_channels.py \
  --input-path Data/raw_all_channels.csv \
  --true-labels-path test_true_labels.csv \
  --report-dir outputs/openai_inference_report
```

### One-Shot Learning

Use single-example inference instead of few-shot:

```bash
python scripts/infer_openai_channels.py \
  --inference-mode one-shot \
  --input-path Data/raw_all_channels.csv \
  --true-labels-path test_true_labels.csv
```

### Custom Parameters

```bash
python scripts/infer_openai_channels.py \
  --input-path Data/raw_all_channels.csv \
  --output-path outputs/custom_predictions.csv \
  --batch-size 16 \
  --temperature 0.5 \
  --max-tokens 150 \
  --inference-mode few-shot \
  --true-labels-path test_true_labels.csv \
  --report-dir outputs/openai_custom_report
```

## Arguments

| Argument | Default | Description |
|----------|---------|-------------|
| `--input-path` | `Data/raw_all_channels.csv` | Path to input CSV with comments |
| `--output-path` | `outputs/openai_raw_all_channels_predictions.csv` | CSV file for row-level predictions |
| `--compare-path` | `outputs/openai_channel_sentiment_comparison.csv` | CSV file for per-channel sentiment |
| `--report-dir` | `outputs/openai_inference_report` | Directory for detailed reports |
| `--true-labels-path` | None | Optional CSV with true labels for custom evaluation override |
| `--eval-data-path` | `DATA_PATH` from `.env` | Excel dataset used to rebuild the default evaluation split |
| `--eval-test-size` | `TEST_SIZE` from `.env` | Test split ratio for evaluation |
| `--eval-seed` | `SEED` from `.env` | Random seed for evaluation split |
| `--batch-size` | 32 | Comments per batch |
| `--inference-mode` | `few-shot` | `few-shot` or `one-shot` |
| `--temperature` | 0.3 | Model temperature (0-1, lower = more deterministic) |
| `--max-tokens` | 100 | Maximum response tokens |
| `--empty-label` | `neutral` | Label for empty/cleaned text |

## Input Data Format

### Comments CSV

```csv
channel_name,text
ChannelA,这是一个很棒的视频
ChannelB,太差了，浪费时间
```

### True Labels CSV (Optional)

```csv
text,true_label
这是一个很棒的视频,positive
太差了，浪费时间,negative
```

## Output Files

### 1. Predictions CSV
**File:** `openai_raw_all_channels_predictions.csv`

```csv
channel_name,text,predicted
ChannelA,这是一个很棒的视频,positive
ChannelB,太差了，浪费时间,negative
```

### 2. Channel Comparison CSV
**File:** `openai_channel_sentiment_comparison.csv`

```csv
channel_name,negative,neutral,positive,total_comments
ChannelA,10,15,25,50
ChannelB,20,10,20,50
```

### 3. Report Directory

The script creates a comprehensive report in `--report-dir`, using either:
- the default test split rebuilt from `FinalYTcomment.xlsx`, or
- the CSV passed to `--true-labels-path`

#### `test_predictions.csv`
All predictions with true labels and confidence scores:
```csv
text,true_label,predicted_label,confidence
这是一个很棒的视频,positive,positive,0.95
太差了，浪费时间,negative,negative,0.92
```

#### `per_class_metrics.csv`
Per-class precision, recall, F1-score:
```csv
label,precision,recall,f1-score,support
negative,0.88,0.88,0.88,266
neutral,0.75,0.75,0.75,377
positive,0.85,0.86,0.86,545
```

#### `confusion_matrix.csv`
Confusion matrix for error analysis:
```csv
True / Pred,negative,neutral,positive
negative,234,25,7
neutral,21,284,72
positive,11,67,467
```

#### `misclassified_examples.csv`
Examples that were incorrectly classified (sorted by confidence):
```csv
text,true_label,predicted_label,confidence
想請教rose spa...,positive,neutral,0.9998
Luke 同學怎麼...,positive,neutral,0.9997
```

#### `metrics.json`
Complete metrics in JSON format:
```json
{
  "model_name": "openai_inference",
  "total_examples": 1188,
  "inference_mode": "few-shot",
  "temperature": 0.3,
  "accuracy": 0.8291,
  "macro_f1": 0.8300,
  "weighted_f1": 0.8291,
  "misclassified_count": 197,
  "classification_report": { ... }
}
```

#### `research_report.md`
Comprehensive markdown report with analysis summary

## Example Workflow

### Step 1: Run Inference on Raw Data
```bash
python scripts/infer_openai_channels.py \
  --input-path Data/raw_all_channels.csv \
  --output-path outputs/openai_predictions.csv
```

### Step 2: Evaluate Against Test Set
```bash
python scripts/infer_openai_channels.py \
  --input-path Data/test_set.csv \
  --true-labels-path Data/test_labels.csv \
  --output-path outputs/openai_test_predictions.csv \
  --report-dir outputs/openai_evaluation_report
```

### Step 3: View Results
```bash
# View per-class metrics
cat outputs/openai_evaluation_report/per_class_metrics.csv

# View misclassified examples
cat outputs/openai_evaluation_report/misclassified_examples.csv

# View full report
cat outputs/openai_evaluation_report/research_report.md
```

## Few-Shot vs One-Shot Learning

### Few-Shot (Default)
Uses 3 diverse example comments with explanations:
- Positive example: "这个视频太棒了，我很喜欢！"
- Negative example: "内容很差，浪费时间。"
- Neutral example: "这是一个视频。"

### One-Shot
Uses a single reference example:
- "非常感谢分享这个有用的内容" (positive)

**Recommendation:** Few-shot learning typically produces better results due to more diverse examples.

## Performance Tips

1. **Batch Size**: Larger batches are faster but use more API calls. Default 32 is balanced.
2. **Temperature**: Lower temperature (0.1-0.3) produces more consistent results. Higher (0.7-1.0) produces more varied outputs.
3. **Max Tokens**: 100 is usually sufficient for label + brief explanation. Reduce for faster inference.
4. **Inference Mode**: Few-shot performs better but costs more tokens per request.

## Troubleshooting

### "OpenAI_API_KEY not found in .env file"
- Make sure `.env` file exists in project root
- Verify `OpenAI_API_KEY` variable is set (without underscore at the end)

### "OpenAI_MODEL_NAME not found in .env file"
- Check `.env` file has `OpenAI_MODEL_NAME` defined
- Common models: `gpt-4`, `gpt-4-turbo`, `gpt-3.5-turbo`

### No report files generated
- Report files are only created when `--true-labels-path` is provided
- True labels file must have columns: `text` and `true_label`
- Text must match exactly with input data text

## Sentiment Labels

The script supports three sentiment categories:
- **positive**: Appreciation, praise, satisfaction
- **neutral**: Factual, descriptive, no clear emotion
- **negative**: Criticism, dissatisfaction, disapproval
