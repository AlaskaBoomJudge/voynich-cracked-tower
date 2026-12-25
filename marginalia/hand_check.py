"""Measure whether the final y alone distinguishes the two well-sampled hands.
Run with python -B marginalia/hand_check.py from the project root.
"""
import csv
from collections import Counter
from pathlib import Path
import sys

folder = Path(__file__).resolve().parent
root = folder.parent
sys.path.insert(0, str(root / 'rhythm'))
from collect import head, patch, Image, np, nd
from ruler import track


def output(filename, values):
    with (folder / filename).open('w', encoding='utf8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(values[0]))
        w.writeheader()
        w.writerows(values)


def benchmark():
    with (root / 'rhythm' / 'strokes.csv').open(encoding='utf8') as f:
        accepted = [r for r in csv.DictReader(f) if r['use'] == '1']
    assert not any(r['page'] == 'f116v' for r in accepted)
    print('All accepted sheey by hand', Counter(r['hand'] for r in accepted if r['text'] == 'sheey'))
    predictions = []
    for sample in ['sheey', 'eey']:
        entries = [r for r in accepted if r['hand'] in ('2','3') and
                   (r['text'] == sample if sample == 'sheey' else r['text'].endswith(sample))]
        hands = np.array([int(r['hand']) for r in entries])
        groups = np.array([r['sheet'] for r in entries])
        for features in [('sweep', 'bend'), ('sweep',)]:
            x = np.array([[float(r[c]) for c in features] for r in entries])
            predicted = np.zeros(len(x), dtype=int)
            for sheet in sorted(set(groups)):
                test = groups == sheet
                train = ~test
                scale = x[train].std(0)
                centers = np.array([x[train & (hands == h)].mean(0) for h in (2,3)])
                distance = (((x[test, None, :] - centers) / scale) ** 2).sum(axis=2)
                predicted[test] = distance.argmin(axis=1) + 2
            byhand = [((hands == h) & (predicted == h)).sum().item() for h in (2,3)]
            totals = [(hands == h).sum().item() for h in (2,3)]
            print(sample, features, len(set(groups)), 'sheets', byhand, 'of', totals,
                  'balanced', round(float(np.mean(np.divide(byhand, totals))), 4))
            for i,r in enumerate(entries):
                predictions.append(dict(sample=sample, features='+'.join(features), id=r['id'],
                    sheet=r['sheet'], assigned=hands[i], predicted=predicted[i],
                    sweep=r['sweep'], bend=r['bend']))
    output('hand-tests.csv', predictions)


def inspect():
    small = np.array(Image.open(root / 'data/raw/beinecke_half/f116v.jpg').convert('L'))
    full = np.array(Image.open(folder / 'f116v-yale.jpg').convert('L'))
    raw = np.maximum(nd.uniform_filter(small.astype('f'),31)-small-3,0.)
    # Word envelope read visually. No registered running-text box for this note.
    b = dict(width=64,right=460,center=293,height=19)
    a = head(raw,b,'y','sheey')
    print('Automatic location and head score',a)
    manual = [(x,y) for y in range(294,297) for x in range(457,460)]
    positions = [(a['ux'], a['uy'])] + manual
    results = []
    for im in (small, full):
        vals = track(np.stack([patch(im,x,y,im.shape[1]/1400) for x,y in positions]))
        for i,(x,y) in enumerate(positions):
            results.append(dict(scan_width=im.shape[1], placement='manual' if i else 'auto',
                x=x,y=y, score='' if i else a['uscore'],
                ok6=vals['ok6'][i], ok8=vals['ok'][i], ok10=vals['ok10'][i],
                sweep=vals['sweep'][i] if vals['ok'][i] else '',
                bend=vals['bend'][i] if vals['ok'][i] else ''))
        print(im.shape[1],'auto trace pass',int(vals['ok'][0]),
              'manual pass count for each depth', [int(vals[k][1:].sum()) for k in ('ok6','ok','ok10')])
    output('placement.csv',results)


if __name__ == '__main__':
    benchmark()
    inspect()
