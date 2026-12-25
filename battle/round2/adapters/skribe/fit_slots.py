"""Rebuilds a slot file for his slot_ok() from the learning sheets of one work folder (his own slots.json was not downloaded).
Start: Zattera's published template. Then switch single entries (piece, slot) on or off as long as this pays:
each entry costs PRICE of the running words, each accepted running word earns its share. Twelve slots, his piece list, his left-to-right reading."""
import sys,json,re
from pathlib import Path
from collections import Counter
from prepare import SLOTS
PRICE=.0015; P=re.compile(r'cth|ckh|cph|cfh|ch|sh|e+|i+|[a-z]')
def ok(g,S):
    c=-1
    for x in g:
        c=next((k for k in range(c+1,len(S)) if x in S[k]),None)
        if c is None: return False
    return True
def fit(words):
    W=Counter(tuple(P.findall(w)) for w in words); N=sum(W.values()); S=[set(s.split()) for s in SLOTS]; pieces=sorted({x for g in W for x in g})
    has={x:[g for g in W if x in g] for x in pieces}; state={g:ok(g,S) for g in W}; go=True
    while go:
        go=False
        for x in pieces:
            for s in S:
                s^={x}; new={g:ok(g,S) for g in has[x]}; gain=sum(W[g]*(new[g]-state[g]) for g in new)/N-PRICE*(1 if x in s else -1)
                if gain>1e-9: state.update(new); go=True
                else: s^={x}
    return S,sum(W[g] for g in W if state[g])/N
if __name__=="__main__":
    d=Path(sys.argv[1]); w=[w for l in json.load(open(d/"corpus.json",encoding="utf8")) for w in l["ws"]]
    S,c=fit(w); h=len(w)//2; S1,_=fit(w[:h]); un=sum(ok(P.findall(x),S1) for x in w[h:])/(len(w)-h)
    (d/"night_generator/slots.json").write_text(json.dumps([sorted(s) for s in S])); print(d.name,"accepts %.1f%% of the learning words, entries %d; fitted on the first half, accepts %.1f%% of the second"%(100*c,sum(map(len,S)),100*un)); print("  "," | ".join(" ".join(sorted(s)) for s in S))
