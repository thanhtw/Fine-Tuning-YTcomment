# OpenAI Inference Implementation Summary

## What Was Created

### 1. Main Script
**File:** [scripts/infer_openai_channels.py](scripts/infer_openai_channels.py)

Enhanced OpenAI-based inference script with:
- ✅ Few-shot and one-shot learning modes
- ✅ OpenAI API integration using `.env` variables (`OpenAI_API_KEY`, `OpenAI_MODEL_NAME`)
- ✅ Automatic report generation with comprehensive metrics
- ✅ Confusion matrix calculation
- ✅ Error analysis and misclassified examples tracking
- ✅ Per-class metrics (precision, recall, F1-score)
- ✅ Research report generation in markdown format

### 2. Key Features

#### Report Generation Folder Structure
Creates `outputs/openai_inference_report/` with:
- `test_predictions.csv` - All predictions with true labels and confidence
- `per_class_metrics.csv` - Precision, recall, F1-score per class
- `confusion_matrix.csv` - Confusion matrix for error analysis
- `misclassified_examples.csv` - Incorrectly classified examples (sorted by confidence)
- `metrics.json` - Complete metrics in JSON format
- `research_report.md` - Comprehensive markdown report

#### Matches BERT Model Outputs
Report metrics mirror the BERT-base-chinese model structure:
```
outputs/openai_inference_report/
├── test_predictions.csv
├── per_class_metrics.csv
├── confusion_matrix.csv
├── misclassified_examples.csv
├── metrics.json
└── research_report.md
```

### 3. Usage Examples

#### Basic Inference (No Reports)
```bash
python scripts/infer_openai_channels.py \
  --input-path Data/raw_all_channels.csv
```

#### Full Evaluation with Reports
```bash
python scripts/infer_openai_channels.py \
  --input-path Data/test_set.csv \
  --true-labels-path test_true_labels.csv \
  --report-dir outputs/openai_inference_report
```

#### One-Shot Learning
```bash
python scripts/infer_openai_channels.py \
  --input-path Data/raw_all_channels.csv \
  --true-labels-path test_true_labels.csv \
  --inference-mode one-shot
```

#### Custom Parameters
```bash
python scripts/infer_openai_channels.py \
  --input-path Data/raw_all_channels.csv \
  --true-labels-path test_true_labels.csv \
  --batch-size 16 \
  --temperature 0.5 \
  --inference-mode few-shot
```

### 4. Output Files

#### 1. Predictions CSV
Path: `outputs/openai_raw_all_channels_predictions.csv`
```csv
channel_name,text,predicted
ChannelA,某条评论,positive
ChannelB,某条评论,negative
```

#### 2. Channel Comparison CSV  
Path: `outputs/openai_channel_sentiment_comparison.csv`
```csv
channel_name,negative,neutral,positive,total_comments
ChannelA,10,15,25,50
ChannelB,20,10,20,50
```

#### 3. Report Metrics (Optional - When True Labels Provided)

**test_predictions.csv**
```csv
text,true_label,predicted_label,confidence
某条评论,positive,positive,0.95
另一条评论,negative,neutral,0.92
```

**per_class_metrics.csv**
```csv
label,precision,recall,f1-score,support
negative,0.8797,0.8797,0.8797,266
neutral,0.7553,0.7533,0.7543,377
positive,0.8553,0.8569,0.8561,545
```

**confusion_matrix.csv**
```csv
True / Pred,negative,neutral,positive
negative,234,25,7
neutral,21,284,72
positive,11,67,467
```

**misclassified_examples.csv**
```csv
text,true_label,predicted_label,confidence
想請教rose spa...,positive,neutral,0.9998
Luke 同學怎麼...,positive,neutral,0.9997
```

**metrics.json**
```json
{
  "model_name": "openai_inference",
  "total_examples": 1188,
  "accuracy": 0.8291,
  "macro_f1": 0.8300,
  "weighted_f1": 0.8291,
  "misclassified_count": 197,
  "classification_report": {...}
}
```

**research_report.md**
Comprehensive markdown report with:
- Experimental setup summary
- Overall test metrics (accuracy, precision, recall, F1)
- Per-class performance table
- Confusion matrix table
- Error analysis
- Artifact listing

### 5. Test Files Created

- `test_inference_data.csv` - Sample test data with 10 comments
- `test_true_labels.csv` - Corresponding true labels for evaluation
- `OPENAI_INFERENCE_GUIDE.md` - Comprehensive usage guide

### 6. Dependencies Installed

- ✅ `openai` - OpenAI API client
- ✅ `scikit-learn` - For metrics calculation
- ✅ `python-dotenv` - Already installed

## Key Implementation Details

### Few-Shot Learning
Uses 3 diverse sentiment examples:
```python
FEW_SHOT_EXAMPLES = [
    {"text": "这个视频太棒了，我很喜欢！", "sentiment": "positive"},
    {"text": "内容很差，浪费时间。", "sentiment": "negative"},
    {"text": "这是一个视频。", "sentiment": "neutral"},
]
```

### One-Shot Learning
Uses single example:
```python
ONE_SHOT_EXAMPLE = {
    "text": "非常感谢分享这个有用的内容",
    "sentiment": "positive",
}
```

### Metrics Calculation
- Uses sklearn's `confusion_matrix()` and `classification_report()`
- Calculates per-class precision, recall, F1-score
- Generates macro and weighted averages
- Tracks misclassified examples with confidence

### Report Generation
- Automatically creates report directory
- Generates markdown research report with tables
- Exports metrics to JSON format
- Saves CSV files for easy analysis in spreadsheets

## Comparison with BERT Model

| Aspect | BERT Model | OpenAI Model |
|--------|-----------|-----------|
| Output Format | Same | ✅ Identical |
| Metrics Files | test_predictions.csv | ✅ Same |
| | per_class_metrics.csv | ✅ Same |
| | confusion_matrix.csv | ✅ Same |
| | misclassified_examples.csv | ✅ Same |
| | metrics.json | ✅ Same |
| | research_report.md | ✅ Same structure |
| Report Structure | Markdown tables | ✅ Same format |
| Error Analysis | Yes | ✅ Yes |

## Next Steps

1. Test with actual raw YouTube comments data
2. Compare OpenAI predictions against BERT model
3. Adjust few-shot examples for better accuracy
4. Fine-tune temperature and batch size for optimal performance
5. Use metrics reports to guide model improvements

## Documentation
See [OPENAI_INFERENCE_GUIDE.md](OPENAI_INFERENCE_GUIDE.md) for detailed usage guide
