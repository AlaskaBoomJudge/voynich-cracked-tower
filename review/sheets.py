"""Repeat a diagnostic on two complementary sets of whole sheets, without refitting thresholds."""
import random
from collections import Counter
from check import tournament, drift_wheel, slot_order, bifolio, opening_counts


def partition(rows):
    meta = bifolio.page_meta()
    sizes = {}
    total = Counter()
    for r in rows:
        m = meta[r.page]
        sizes.setdefault(m['sheet'], Counter())[m['group']] += len(r.tokens)
        total[m['group']] += len(r.tokens)
    # Use only layout and metadata to balance the groups and overall word count.
    rng = random.Random(507)
    def score(side):
        counts = Counter()
        for sheet in side:
            counts.update(sizes[sheet])
        return abs(2 * counts.total() - total.total()) + sum(abs(2 * counts[g] - total[g]) for g in total)
    left = set(min((rng.sample(list(sizes), len(sizes)//2) for _ in range(5000)), key=score))
    return [[r for r in rows if (meta[r.page]['sheet'] in left) == select] for select in [True, False]]


if __name__ == '__main__':
    a, b = partition(tournament.rows())
    for fit, held in [(a, b), (b, a)]:
        print('Held tokens', sum(len(r.tokens) for r in held))
        print('Real opening matches', opening_counts(held))
        print('Real core link', slot_order.lag_profile([r.tokens for r in held], lags=(1,))[1][0])
        for habit in (0, 0.5):
            for seed in (1000, 1001):
                lines, _ = drift_wheel.make(0.7, pair_rule=habit)(fit, tournament.layout(held), random.Random(seed))
                sim = [r._replace(tokens=line) for r, line in zip(held, lines, strict=True)]
                print('Habit', habit, seed, 'openings', opening_counts(sim),
                      'core link', slot_order.lag_profile(lines, lags=(1,))[1][0])
