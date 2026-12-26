"""Extra model experiment: compare a 4-gram model with the trigram baseline.

The decoding configuration is held constant (temperature=1.0, sampled output).
"""
import csv, json, random, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from tinygen.ngram import NGramModel, clean_corpus, generate
from tinygen.metrics import copy_rate, distinct_n
from tinygen.fact_check import check_announcement, load_facts

def main():
    train = clean_corpus((ROOT / 'data/announcements_train.txt').read_text(encoding='utf-8').splitlines())
    facts = load_facts(ROOT / 'data/timetable_facts.csv')
    model = NGramModel(n=4, k=0.01).fit(train)
    lines = [generate(model, random.Random(8200 + i), strategy='sample', temperature=1.0) for i in range(200)]
    out = ROOT / 'results/extra'
    out.mkdir(parents=True, exist_ok=True)
    (out / 'samples_n4_t1.0.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    verdicts = [check_announcement(x, facts) for x in lines]
    valid, impossible, no_claim = (verdicts.count(x) for x in ('valid','impossible','no_claim'))
    hall = impossible / (valid + impossible) if valid + impossible else 0.0
    metrics = {'n':4,'k':0.01,'strategy':'sample','temperature':1.0,'samples':200,
               'distinct_2':round(distinct_n(lines,2),4),'copy_rate':round(copy_rate(lines,train),4),
               'valid':valid,'impossible':impossible,'no_claim':no_claim,'hallucination_rate':round(hall,4)}
    (out / 'metrics.json').write_text(json.dumps(metrics, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(metrics, indent=2))
if __name__ == '__main__': main()
