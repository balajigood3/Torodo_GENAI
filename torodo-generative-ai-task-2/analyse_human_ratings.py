"""Summarise completed blind human ratings from results/human_ratings.csv.

Fill reads_well (1-5) and invents (yes/no) for rater_1 (120 rows) and
rater_2 (40 rows), then run: python analyse_human_ratings.py
"""
import csv
from collections import defaultdict
from pathlib import Path

PATH = Path(__file__).resolve().parent / 'results' / 'human_ratings.csv'

def main():
    with PATH.open(encoding='utf-8', newline='') as fh:
        rows = list(csv.DictReader(fh))
    ratings = defaultdict(dict)
    for row in rows:
        if not row['reads_well'] or not row['invents']:
            continue
        ratings[row['line']][row['rater']] = row
    paired = [v for v in ratings.values() if 'rater_1' in v and 'rater_2' in v]
    if not paired:
        print('No paired ratings yet. Complete the two raters columns first.')
        return
    read_agree = sum(int(x['rater_1']['reads_well']) == int(x['rater_2']['reads_well']) for x in paired) / len(paired)
    invent_agree = sum(x['rater_1']['invents'].strip().lower() == x['rater_2']['invents'].strip().lower() for x in paired) / len(paired)
    print(f'Paired lines: {len(paired)}')
    print(f'Exact agreement on reads_well: {read_agree:.3f}')
    print(f'Agreement on invents: {invent_agree:.3f}')
    grouped = defaultdict(list)
    for row in rows:
        if row['rater'] == 'rater_1' and row['reads_well'] and row['invents']:
            grouped[row['setting']].append(row)
    print('Rater 1 setting summaries:')
    for setting, group in sorted(grouped.items()):
        mean = sum(int(x['reads_well']) for x in group) / len(group)
        invent_rate = sum(x['invents'].lower() == 'yes' for x in group) / len(group)
        print(f'{setting}: mean_reads_well={mean:.3f}, invents_rate={invent_rate:.3f}, n={len(group)}')

if __name__ == '__main__':
    main()
