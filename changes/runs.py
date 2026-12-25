"""Runs with a constant nonempty remainder after dropping one grouped opening."""
from paths import *
def run(ws,fn,R,save=False):
    us=[units(fn(w.text)) for w in ws]
    forms=[u[1:] for u in us]
    x=encode(forms);valid=np.array([bool(t) for t in forms])
    s=encode([w.segment for w in ws]);h=encode([u[0] for u in us])
    if save:
        with (out/'runs.csv').open('w',newline='') as f:
            wr=csv.writer(f);wr.writerow('start hand length remainder surface normalized'.split())
            for seg in groups(ws):
                for key,g in groupby(seg,lambda w:units(fn(w.text))[1:]):
                    q=list(g)
                    if len(q)>=3 and key:wr.writerow([q[0].where(),q[0].hand,len(q),''.join(key),' '.join(w.text for w in q),' '.join(fn(w.text) for w in q)])
    def stat(p):
        a=x[p];v=valid[p];b=h[p]
        same=(a[:-1]==a[1:])&(s[:-1]==s[1:])&v[:-1]
        change=same&(b[:-1]!=b[1:])
        result=[same.sum(),change.sum()]
        current=same
        for k in range(3,7):
            current=current[:-1]&same[k-2:]
            result.append(current.sum())
        return result
    obs=stat(np.arange(len(ws)));rng=np.random.default_rng(6173)
    names='pair pair_changed triple four five six'.split()
    for label,g in [('page_role_edges',[(w.page,w.role,start(w.text),end(w.text)) for w in ws]),
        ('segment',s),('segment_fixed_ends',[(w.segment,w.role if w.role not in ('inside','second') else 'inner') for w in ws]),
        ('segment_same_head',list(zip(s,h))),('segment_same_remainder',list(zip(s,x)))]:
        shuffle=draw(g,rng)
        summary(label,obs,[stat(shuffle()) for _ in range(R)],names)
if __name__=='__main__':
    for c,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:
        ws=stream(c,j);main=c=='ZL' and not j
        print(c,j)
        if main:
            print('literal');run(ws,str,399)
        print('reduced');run(ws,core,1999 if main else 399,main)
        print('f108v.8',[(w.text,core(w.text)) for w in ws if w.page=='f108v' and w.locus=='8'])
