"""Are adjacent lines more alike than expected given the paragraph?

Retain each paragraph's first line in place and exclude it from comparisons.
Shuffle the remaining whole lines within their own paragraph. Count all
cross-line token pairs, including multiplicities. Test the pooled rates.
"""
import random
import numpy as np
from check import tournament, line_initials, drift_wheel, bifolio
import corpus, voynich, generators, controls
from fingerprint import within_one_edit


def test(rows, trim=False, draws=4999, shuffle='full'):
    rng = np.random.default_rng(470)
    totals = np.zeros((draws + 1, 3), dtype=np.int64)
    for para in line_initials.paragraphs_of_rows(rows):
        lines = [r.tokens[1:-1] if trim else r.tokens for r in para]
        n = len(lines)
        table = np.zeros((n, n, 3), dtype=np.int64)
        for i, a in enumerate(lines):
            for j, b in enumerate(lines[:i]):
                same = near = 0
                for x in a:
                    for y in b:
                        if x == y:
                            same += 1
                        elif within_one_edit(x, y):
                            near += 1
                table[i, j] = table[j, i] = same, near, len(a) * len(b)
        order = np.tile(np.arange(n), (draws + 1, 1))
        if shuffle == 'full':
            rng.permuted(order[1:], axis=1, out=order[1:])
        elif shuffle == 'length':
            for size in sorted({len(line) for line in lines}):
                ix = [i for i, line in enumerate(lines) if len(line) == size]
                order[1:, ix] = rng.permuted(order[1:, ix], axis=1)
        elif shuffle == 'local':
            # Preserve the last line too. Move other lines by at most three.
            for start in range(0, n - 1, 4):
                block = order[1:, start:min(start + 4, n - 1)]
                rng.permuted(block, axis=1, out=block)
        else:
            raise ValueError(shuffle)
        totals += table[order[:, :-1], order[:, 1:]].sum(axis=1)
    print('observed counts', totals[0])
    for k, label in enumerate(['identical', 'one edit']):
        rates = totals[:, k] / totals[:, 2]
        real, null = rates[0], rates[1:]
        p = (1 + np.count_nonzero(null >= real)) / len(rates)
        print(f'{label}: {real:.6f} vs {null.mean():.6f}, ratio {real/null.mean():.3f}, upper-tail p {p:.4f}')


if __name__ == '__main__':
    rows = tournament.rows()
    fit, held = tournament.split(rows)
    print('All')
    test(rows)
    print('All, interior words only')
    test(rows, trim=True)
    print('Shuffle only lines of equal token count')
    test(rows, shuffle='length')
    print('Shuffle locally, keeping paragraph endings')
    test(rows, shuffle='local')
    print('Fuse uncertain spaces')
    fused = [tournament.Row(r.page, r.para_start, [w for w in r.words(False) if voynich.is_clean(w)])
             for r in corpus.primary_lines()]
    test([r for r in fused if r.tokens])
    print('One edit in wheel units, not individual EVA characters')
    test([r._replace(tokens=[tuple(u for _, u in generators.wheel_parse(w)) for w in r.tokens])
          for r in rows])
    for name, tokens in [('Latin (Pliny)', controls.pliny()), ('German', controls.german())]:
        print(name, 'reflowed on full layout')
        assert len(tokens) >= sum(len(r.tokens) for r in rows)
        lines = generators.pour(tokens, tournament.layout(rows))
        test([r._replace(tokens=l) for r, l in zip(rows, lines, strict=True)])
    for label, sample in [('fit', fit), ('held', held)]:
        print(label)
        test(sample)
    for lang in ('A', 'B'):
        print(lang)
        meta = bifolio.page_meta()
        test([r for r in rows if meta[r.page]['group'][1] == lang])
    for seed in (1000, 1001):
        print('Drift, held layout', seed)
        lines, _ = drift_wheel.make(0.7, pair_rule=0)(fit, tournament.layout(held), random.Random(seed))
        test([r._replace(tokens=l) for r, l in zip(held, lines, strict=True)])
