"""Run from the project root with python -B review/check.py. Prints only."""
import json
import random
import sys
from collections import Counter
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
import bifolio, cipher, drift_wheel, generators, line_initials, multiword, slot_order, tournament


def opening_counts(rows):
    observed = expected = pairs = 0
    for para in line_initials.paragraphs_of_rows(rows):
        initials = [multiword.first_unit(r.tokens[0]) for r in para]
        pairs += len(initials) - 1
        observed += sum(a == b for a, b in zip(initials, initials[1:]))
        # Each ordered pair of distinct lines has probability 1/n of adjacency.
        expected += sum(n * (n - 1) for n in Counter(initials).values()) / len(initials)
    return pairs, observed, round(expected, 2), round(observed / expected, 4)


def main():
    rows = tournament.rows()
    fit, held = tournament.split(rows)
    meta = bifolio.page_meta()
    print('Words', sum(len(r.tokens) for r in rows))
    print('Opening matches: pairs, actual, expected, ratio')
    for name, sample in [('full', rows), ('fit', fit), ('held', held)]:
        print(name, opening_counts(sample))
    for key, i in [('language', 1), ('hand', 2)]:
        for value in sorted({meta[r.page]['group'][i] or '?' for r in rows}):
            sample = [r for r in rows if meta[r.page]['group'][i] == value]
            if len(sample) > 100:
                print(key, value, opening_counts(sample))
    sheets = lambda rs: {meta[r.page]['sheet'] for r in rs}
    print('Held sheets also in fit', len(sheets(held) & sheets(fit)), '/', len(sheets(held)))
    print('Held words on shared sheets', sum(len(r.tokens) for r in held if meta[r.page]['sheet'] in sheets(fit)), '/', sum(len(r.tokens) for r in held))
    layout = tournament.layout(held)
    real = [r.tokens for r in held]
    target = tournament.fp(real)
    sigma = json.loads((ROOT / 'results/noise.json').read_text())
    print('Held core link', slot_order.lag_profile(real, lags=(1,))[1])
    for name, gen in [('plain', generators.wheel_counted_pos),
                      ('Latin', cipher.ENTRIES['cipher: core']),
                      ('drift', drift_wheel.make(0.7, pair_rule=0)),
                      ('drift + habit', drift_wheel.make(0.7))]:
        fps = []
        for seed in (1000, 1001):
            lines, nparams = gen(fit, layout, random.Random(seed))
            if name == 'Latin':
                print('Latin', cipher.INFO['cipher: core'])
            fps.append(tournament.fp(lines, seed=seed-1000))
            simulated = [r._replace(tokens=line) for r, line in zip(held, lines, strict=True)]
            print(name, seed, 'opening', opening_counts(simulated),
                  'core link', round(slot_order.lag_profile(lines, lags=(1,))[1][0], 5))
        z = {m: (mean(f[m] for f in fps) - target[m]) / sigma[m] for m in tournament.METRICS}
        misses = {m: round(v, 2) for m, v in z.items() if abs(v) > 2}
        print(name, nparams, 'pass', len(z)-len(misses), 'misses', misses)


if __name__ == '__main__':
    main()
