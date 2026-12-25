"""Pronunciation-inspired controls. Intentionally coarse, with no historical sound assignments."""
from pathlib import Path
import re,unicodedata,itertools
from functools import lru_cache
base=Path(__file__).resolve().parent
data=base.parent/'data'/'raw'/'rt2026'
def source(book):
    if book=='Caesar':
        files=sorted(data.glob('*latin__caesar*.tess'))
    elif book=='Pliny':
        files=sorted(data.glob('*herbal__pliny*.tess'))
    else:raise ValueError(book)
    assert files
    return re.sub('<[^>]*>',' ',' '.join(t.read_text(encoding='utf8') for t in files))
def clean(s):
    s=unicodedata.normalize('NFD',s.lower().replace('æ','ae').replace('œ','oe'))
    return re.findall('[a-z]+',''.join(c for c in s if not unicodedata.combining(c)))
@lru_cache(None)
def syllables(word):
    # Each item is onset, nucleus, coda. Retain internal spellings such as qu.
    word=re.sub('^i(?=[aeiouy])','j',word)
    gs=re.findall('qu|ph|th|ch|ae|oe|au|.',word)
    vv=[i for i,g in enumerate(gs) if g[0] in 'aeiouy']
    out=[];a=0
    for j,v in enumerate(vv):
        if j+1==len(vv):b=len(gs)
        else:
            z=vv[j+1]
            b=max(v+1,z-1)
            if z>=v+3 and gs[z-1] in ('l','r') and gs[z-2] in ('p','b','t','d','c','g','f','ph','th','ch'):b-=1
        out.append((''.join(gs[a:v]),gs[v],''.join(gs[v+1:b])))
        a=b
    return tuple(out)
def beat(x):
    a,v,z=x
    return ('-' if not a else 'K' if a[0] in 'cgkq' else 'T' if a[0] in 'dt' else 'S' if a[0] in 'sxz' else 'P' if a[0] in 'bpfv' else 'N' if a[0] in 'mn' else 'R',
            {'ae':'e','oe':'e','au':'o','y':'i'}.get(v,v),
            '-' if not z else 'N' if z[-1] in 'mn' else 'R' if z[-1] in 'rl' else 'S' if z[-1] in 'sx' else 'T')
def cue_text(s):
    return [(w,x,beat(x)) for w in clean(s) for x in syllables(w)]
def streams(text):
    ws=[w for w in clean(text) if syllables(w)]
    ss=[x for w in ws for x in syllables(w)]
    beats=[beat(x) for x in ss]
    return {'word':ws,'syllable':ss,'coarse':beats,'nuclei':[x[1] for x in beats],
            'pairs':list(zip(ss[::2],ss[1::2])),
            'coarse_pairs':list(zip(beats[::2],beats[1::2])),
            'outer':[(w[0],w[-1],len(syllables(w))) for w in ws],
            'word_cues':[tuple(map(beat,syllables(w))) for w in ws],
            'one_per_word':[(beat(syllables(w)[0])[0],tuple(beat(x)[1] for x in syllables(w)),beat(syllables(w)[-1])[2]) for w in ws]}
