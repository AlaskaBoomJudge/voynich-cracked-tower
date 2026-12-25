"""The one scoring run on lines broken by drawings."""
from practice import *
def units(P,pick):
    out=[]
    for p,h,V in layout(P,None):
        if not pick(p,P[p]): continue
        for a,b in V:
            z=lambda q:(P[p]['rows'][q['row']]['z'],P[p]['rows'][q['row']]['w'])
            def part(q):
                zz,w=z(q); s=q['s']; g=[x[4] if x else None for x in w]
                return [x for x,y in zip(zz,g) if y==s],[x for x,y in zip(zz,g) if y==s+1]
            out.append((P[p]['sheet'],p,(*part(a),*part(b))))
    return out
def boot(U,rng,n=2000):
    by={}
    for s,p,u in U: by.setdefault(s,[]).append(u)
    k=list(by); X=[]
    for _ in range(n): X.append(full([u for i in rng.integers(len(k),size=len(k)) for u in by[k[i]]]))
    return np.nanquantile(np.array(X),[.025,.975],axis=0)
def full(U):
    off=corr([(a[-1],d[0]) for a,b,c,d in U]+[(c[-1],b[0]) for a,b,c,d in U])[0]
    s=score(U); return np.r_[s,off,s[1]-off]
if __name__=='__main__':
    rng=np.random.default_rng(11)
    for code in ('IT','ZL'):
        P=clean(load(code)); H_=lambda p,v:v['sec']=='H'
        G=[('ALL plant pages',H_)]+[(f'scribe {h}',lambda p,v,h=h:v['sec']=='H' and v['hand'] in h) for h in ('1','2','3','5','23')]
        G+=[('right-hand pages',lambda p,v:H_(p,v) and 'r' in p),('left-hand pages',lambda p,v:H_(p,v) and 'v' in p),('other sections',lambda p,v:not H_(p,v))]
        for t,f in G:
            U=units(P,f)
            if len(U)<12: print(code,t,'too few',len(U)); continue
            s=full([u[2] for u in U]); b=boot(U,rng)
            print(f"{code} {t:17s} pairs {len(U)} pages {len({u[1] for u in U})} sheets {len({u[0] for u in U})} S {s[0]:+.3f} [{b[0,0]:+.3f},{b[1,0]:+.3f}] | gap {s[1]:+.3f} [{b[0,1]:+.2f},{b[1,1]:+.2f}] turn {s[2]:+.3f} [{b[0,2]:+.2f},{b[1,2]:+.2f}] leftblock {s[3]:+.3f} rightblock {s[4]:+.3f} | gap one row off {s[5]:+.3f}, gap minus that {s[6]:+.3f} [{b[0,6]:+.2f},{b[1,6]:+.2f}]",flush=True)
