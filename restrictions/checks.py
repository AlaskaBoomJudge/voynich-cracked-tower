"""Check if held-out avoidance survives matching lengths or removing y>a and small words."""
from atlas import *
from simulate import ruleset
from paths import draw
def check():
    rules=ruleset()
    with (base/'controls.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('hand control panel eligible actual mean lo hi p_low'.split())
        for h in '12345':
            w=[a for a in stream() if a.hand==h];e,t=sets(w)
            starts=[units(a.text)[0] for a in w];ends=[units(a.text)[-1] for a in w]
            n=np.array([len(units(a.text)) for a in w])
            cats=sorted(set(starts+ends));a=np.searchsorted(cats,ends);b=np.searchsorted(cats,starts)
            M=np.array([[(x,y) in rules[h] for y in cats] for x in cats])
            Y=(cats.index('y'),cats.index('a'))
            def score(p):
                x=a[p[e]];y=b[p[e+1]]
                hits=M[x,y];less=hits&~((x==Y[0])&(y==Y[1]));big=(n[p[e]]>=2)&(n[p[e+1]]>=2)
                return [hits.sum(),less.sum(),(hits&big).sum(),(less&big).sum()]
            actual=score(np.arange(len(w)))
            for name,group in [('page_role_width',[(a.page,a.role,k) for a,k in zip(w,n)]),('page_position',[(a.page,a.j) for a in w])]:
                perm=draw(group,np.random.default_rng(273))
                scores=np.array([score(perm()) for i in range(999)])
                for i,panel in enumerate(['all','without_y_a','multi','both_filters']):
                    v=scores[:,i]
                    row=[h,name,panel,len(e) if i<2 else int(((n[e]>1)&(n[e+1]>1)).sum()),actual[i],round(v.mean(),2),
                         *np.percentile(v,[2.5,97.5]).round(2),(1+(v<=actual[i]).sum())/1000]
                    wr.writerow(row)
                    if name=='page_role_width':print(*row)
if __name__=='__main__':check()
