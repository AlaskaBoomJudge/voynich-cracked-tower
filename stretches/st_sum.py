"""Summary of st_*.jsonl: per text the best guide on every score, and how right the solution is."""
import json,sys,os,collections,numpy as np
D=os.path.dirname(os.path.abspath(__file__))
def load(p):
    f=f"{D}/st_{p}.jsonl"; o=collections.OrderedDict()
    if os.path.exists(f):
        for l in open(f,encoding="utf8"): d=json.loads(l); o.setdefault(d["name"],[]).append(d)
    return o
if __name__=="__main__":
    for p in sys.argv[1:]:
        print("==",p)
        for n,R in load(p).items():
            t=[]
            for k in("halves","agree","unseen","wagree","wfit"): b=max(R,key=lambda d:d[k]); t.append(f"{k} {b[k]:.2f} {b['guide']}{'*' if b['same'] else ''}")
            sm=[d for d in R if d["same"]]; w=[d for d in R if not d["same"]]
            print(f"{n[:62]:62s} own {R[0]['own']:5.0f} | "+" | ".join(t)+(" || same: "+"; ".join(f"{d['guide']} {d['right']}/{d['of']} h{d['halves']:.0f} a{d['agree']:.2f} u{d['unseen']:.0f} w{d['wagree']:.2f} f{d['wfit']:.0f} ({d['agright']}/{d['nag']})" for d in sm) if sm else "")+(f" || best wrong h{max(d['halves'] for d in w):.0f} a{max(d['agree'] for d in w):.2f} u{max(d['unseen'] for d in w):.0f} w{max(d['wagree'] for d in w):.2f} f{max(d['wfit'] for d in w):.0f}" if w and sm else ""))
