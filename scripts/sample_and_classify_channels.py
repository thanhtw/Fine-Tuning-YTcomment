"""Retain a random 70% of raw comments, classify, and export channel totals."""
from __future__ import annotations

import argparse
import csv
import json
import random
import time
from collections import Counter, defaultdict
from pathlib import Path

import torch
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font
from transformers import AutoModelForSequenceClassification, AutoTokenizer

from infer_raw_channels import DEFAULT_INPUT_PATH, DEFAULT_MODEL_DIR, PROJECT_ROOT, predict_batch
from ytcomment_finetune.data import preprocess_text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, default=42)
    parser.add_argument('--batch-size', type=int, default=128)
    args = parser.parse_args()
    torch.set_num_threads(8)
    sampled_path = PROJECT_ROOT / 'Data/raw_all_channels_70pct.csv'
    out = PROJECT_ROOT / 'outputs/roberta_70pct'
    out.mkdir(parents=True, exist_ok=True)
    predictions_path = out / 'comment_predictions.csv'
    excel_path = out / 'channel_classification_summary.xlsx'
    with DEFAULT_INPUT_PATH.open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames
        original_count = sum(1 for _ in reader)
    removed_count = round(original_count * 0.30)
    removed_indices = set(random.Random(args.seed).sample(range(original_count), removed_count))
    with DEFAULT_INPUT_PATH.open(encoding='utf-8-sig', newline='') as source, sampled_path.open('w', encoding='utf-8-sig', newline='') as target:
        writer = csv.DictWriter(target, fieldnames=fields)
        writer.writeheader()
        for index, row in enumerate(csv.DictReader(source)):
            if index not in removed_indices:
                writer.writerow(row)
    retained_count = original_count - removed_count
    print(f'Sampled {retained_count:,}/{original_count:,} rows; removed {removed_count:,}; seed={args.seed}', flush=True)
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    tokenizer = AutoTokenizer.from_pretrained(DEFAULT_MODEL_DIR, local_files_only=True)
    model = AutoModelForSequenceClassification.from_pretrained(DEFAULT_MODEL_DIR, local_files_only=True).to(device).eval()
    if device.type == 'cuda':
        model.half()
    labels = {int(k): v for k, v in model.config.id2label.items()}
    label_order = [labels[k] for k in sorted(labels)]
    counts = defaultdict(Counter)
    processed = empty_count = 0
    started = time.monotonic()
    with sampled_path.open(encoding='utf-8-sig', newline='') as source, predictions_path.open('w', encoding='utf-8-sig', newline='') as target:
        writer = csv.DictWriter(target, fieldnames=[*fields, 'predicted'])
        writer.writeheader()
        pending = []

        def flush():
            nonlocal processed, empty_count
            texts = [preprocess_text(row['text']) for row in pending]
            empty_count += sum(not text for text in texts)
            predictions = predict_batch(model, tokenizer, texts, device, 256, labels)
            for row, label in zip(pending, predictions):
                writer.writerow({**row, 'predicted': label})
                counts[row['channel_name']][label] += 1
            processed += len(pending)
            pending.clear()
            if processed % (args.batch_size * 100) == 0 or processed == retained_count:
                print(f'Classified {processed:,}/{retained_count:,} ({100 * processed / retained_count:.1f}%), {processed / (time.monotonic() - started):.0f} comments/sec', flush=True)

        for row in csv.DictReader(source):
            pending.append(row)
            if len(pending) >= args.batch_size:
                flush()
        if pending:
            flush()
    assert processed == retained_count == sum(sum(c.values()) for c in counts.values())
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = 'Channel summary'
    sheet.append(['channel_name', *label_order, 'total_comments'])
    totals = Counter()
    for channel in sorted(counts):
        # Explicit string type preserves channel names that begin with '='.
        sheet.append([channel, *(counts[channel][label] for label in label_order), sum(counts[channel].values())])
        sheet.cell(sheet.max_row, 1).data_type = 's'
        totals.update(counts[channel])
    sheet.append(['TOTAL', *(totals[label] for label in label_order), processed])
    sheet.freeze_panes = 'B2'
    sheet.auto_filter.ref = f'A1:E{sheet.max_row - 1}'
    sheet.column_dimensions['A'].width = 42
    for column in 'BCDE':
        sheet.column_dimensions[column].width = 20
    for row in (sheet[1], sheet[sheet.max_row]):
        for cell in row:
            cell.font = Font(bold=True)
    metadata = {
        'source': str(DEFAULT_INPUT_PATH.relative_to(PROJECT_ROOT)),
        'sampled_file': str(sampled_path.relative_to(PROJECT_ROOT)),
        'model': str(DEFAULT_MODEL_DIR.relative_to(PROJECT_ROOT)),
        'seed': args.seed, 'sampling': 'Uniform random removal across the entire file; original row order preserved',
        'original_comments': original_count, 'removed_comments': removed_count,
        'retained_comments': retained_count, 'classified_comments': processed,
        'channels': len(counts), 'class_totals': dict(totals),
        'max_token_length': 256, 'device': str(device), 'inference_dtype': str(model.dtype),
        'empty_after_preprocessing': empty_count,
        'empty_text_policy': 'Classified by the model using tokenizer special tokens, without a fallback label',
    }
    info = workbook.create_sheet('Run details')
    info.append(['setting', 'value'])
    for key, value in metadata.items():
        info.append([key, json.dumps(value, ensure_ascii=False) if isinstance(value, dict) else value])
    info.column_dimensions['A'].width = 30
    info.column_dimensions['B'].width = 110
    workbook.save(excel_path)
    (out / 'run_details.json').write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    check = load_workbook(excel_path, read_only=True, data_only=True)
    rows = list(check['Channel summary'].values)
    assert rows[-1][-1] == retained_count
    assert all(sum(row[1:-1]) == row[-1] for row in rows[1:])
    check.close()
    print(json.dumps(metadata, ensure_ascii=False, indent=2), flush=True)
    print(f'Saved and verified: {excel_path}', flush=True)


if __name__ == '__main__':
    main()
