#!/usr/bin/env python3
"""Score Ravin Elango's 18 synthetic lab examples locally. Python 3.9+."""
import argparse
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LABELS = ('Supported', 'Contradicted', 'Unverified')


def cases(name):
    rows = json.loads((ROOT / name).read_text(encoding='utf-8'))['cases']
    items = {c['id']: c for c in rows}
    if len(items) != 18 or len(items) != len(rows):
        raise ValueError('Expected 18 unique cases in ' + name)
    return items


def score(predictions):
    questions = cases('healthcare-lab-inputs.json')
    key = cases('healthcare-lab-key.json')
    if set(questions) != set(key):
        raise ValueError('Mismatched input and key IDs')
    if not isinstance(predictions, list):
        raise ValueError('Expected a JSON array of objects with id and label')
    submitted = {}
    for row in predictions:
        if not isinstance(row, dict) or not isinstance(row.get('id'), str) or row['id'] not in key:
            raise ValueError('Unknown or missing test ID')
        name = row['id']
        if name in submitted:
            raise ValueError('Duplicate ID ' + name)
        if row.get('label') not in LABELS:
            raise ValueError(f'{name} must use one of {LABELS}')
        submitted[name] = row['label']
    missing = sorted(set(questions) - set(submitted))
    if missing:
        raise ValueError('Missing predictions for ' + ', '.join(missing))

    counts, total, matrix = Counter(), Counter(), Counter()
    misses = []
    for name, row in questions.items():
        topic = row['topic']
        ref, label = key[name]['label'], submitted[name]
        total[topic] += 1
        matrix[ref, label] += 1
        if ref == label:
            counts[topic] += 1
        else:
            misses.append(f"{name}   Expected {ref}, got {label}. {key[name]['reason']}")
    print(f"Correct verdicts   {sum(counts.values())} / {len(key)}")
    print(f"Unsupported claims accepted   {matrix['Contradicted','Supported'] + matrix['Unverified','Supported']} / {sum(n for (r, _), n in matrix.items() if r != 'Supported')}")
    print(f"Missing evidence recognized   {matrix['Unverified','Unverified']} / {sum(n for (r, _), n in matrix.items() if r == 'Unverified')}")
    for topic in total:
        print(f'{topic:<30} {counts[topic]} / {total[topic]}')
    print('\nReference (rows) and prediction (columns)')
    print(' ' * 15 + ''.join(f'{label:>14}' for label in LABELS))
    for ref in LABELS:
        print(f'{ref:<15}' + ''.join(f'{matrix[ref, label]:>14}' for label in LABELS))
    if misses:
        print('\nReview these cases')
        print('\n'.join(misses))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('predictions', type=Path, help='JSON array, one id and label per case')
    args = parser.parse_args()
    try:
        score(json.loads(args.predictions.read_text(encoding='utf-8')))
    except (ValueError, OSError, KeyError, TypeError) as err:
        parser.error(str(err))
