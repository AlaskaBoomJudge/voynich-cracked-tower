"""Tests 1 (paint) and 2 (outline) of FROZEN.md. Choices the frozen text left open were fixed here before any result was seen."""
from cut import *
from multiprocessing import Pool
COL=('green','brown','blue','red')
def lines(r,m,bh):
    """width (px) and tone (natural log of light against skin, r g b) of the pen lines inside mask m"""
    pk=nd.maximum_filter(bh,9);on=m&(bh>.5*pk)&(pk>.12)
    l,n=nd.label(on,np.ones((3,3)));c=np.bincount(l.ravel(),minlength=n+1);c[0]=0;on&=(c>40)[l]
    if on.sum()<1500:return None
    per=sum((on&~np.roll(on,s,a)).sum() for a in(0,1) for s in(1,-1))*np.pi/4      # Crofton length of the edge
    top=on&(bh>=nd.maximum_filter(bh,5));v=np.log(np.clip(r[top],.05,1.3))
    return [2*on.sum()/per]+np.median(v,0).tolist()+[int(on.sum())]
def page(p):
    a,r,k,solid,fg0,paint,pen,text=cut(p)
    lum=r.mean(2);h,w=lum.shape;c=slice(int(.15*h),int(.85*h)),slice(int(.2*w),int(.8*w))
    bare=(~nd.binary_dilation(fg0,iterations=6)&(lum>.93)&(lum<1.08))[c];s=a[c][bare]
    lm=np.median(s,0);skin=np.log(lm).tolist()+[float((a[c].mean(2)[bare]/nd.gaussian_filter(a[c].mean(2),20)[bare]).std())]
    bh=nd.grey_closing(lum,(11,11))-lum;o=dict(skin=skin,writing=lines(r,text&~nd.binary_dilation(paint&nd.binary_opening(paint,iterations=4),iterations=6),bh))
    if not k.any():return p,o
    q=nd.gaussian_filter(r,(1.5,1.5,0));mx,mn=q.max(2),q.min(2);ch=mx-mn
    body=nd.binary_opening(solid&(mn<.86)&(ch>.12),iterations=2)
    R,G,B=q[...,0],q[...,1],q[...,2]
    cl=np.full(lum.shape,-1);cl[body&(G>=R)&(B<=G+.05)]=0;cl[body&(R>G)]=1;cl[body&(B>G+.05)&(B>R)]=2
    cl[body&(R>G)&((R-G)>.72*(R-B))]=3
    ln=nd.binary_dilation(pen&(lum<.75)&(bh>.14),iterations=5);P=[]
    for i in range(4):
        m=cl==i;m=nd.binary_opening(m,iterations=2);sh=m.sum()/max(solid.sum(),1)
        if m.sum()<1500:P.append([float(np.log(sh+.003))]+[None]*5);continue
        v=np.log(np.clip(r[m&~pen],.03,1.3)) if (m&~pen).sum()>500 else np.log(np.clip(r[m],.03,1.3))
        md=np.median(v,0);L=np.log(np.clip(nd.gaussian_filter(lum,3)[m],.03,1.3))
        e=m&~nd.binary_erosion(m);lone=e&~nd.binary_dilation((cl>=0)&(cl!=i),iterations=4)   # edge that is the paint's own
        P.append([float(np.log(sh+.003)),float(md.mean()),float(md[0]-md[1]),float(md[2]-md[1]),float(np.subtract(*np.percentile(L,(75,25)))),
                  float((lone&~ln).sum()/max(lone.sum(),1))])
    o['paint']=P;o['pic']=int(solid.sum())
    o['draw']=lines(r,nd.binary_dilation(k,iterations=2)&~nd.binary_dilation(cl>=0,iterations=6),bh)
    return p,o
# ---- one comparison for all
BK=[[s for s in SH if s['k'][0]==b] for b in 'ABCDEFG']
def zs(M): return (M-np.nanmean(M,0))/np.nanstd(M,0)
def dist(X,Y):
    """root mean square difference over the values both have"""
    d=X[:,None]-Y[None];return np.sqrt(np.nanmean(d*d,2))
def tables(F1,F2,use=None):
    """F1,F2: leaf values, rows = sheets in SH order. one table of likeness per booklet"""
    T=[];i=0
    for b in BK:
        ix=np.arange(i,i+len(b));i+=len(b)
        if use is not None:ix=ix[use[ix]]
        ix=ix[~(np.isnan(F1[ix]).all(1)|np.isnan(F2[ix]).all(1))]
        if len(ix)>1:T.append((ix,-dist(F1[ix],F2[ix])))
    return T
def perms(ns,N,rg): return [np.argsort(rg.random((N,n)),1) for n in ns]
FOL=np.array([s['fol'] for s in SH])
def stat(T,P=None,hold=False):
    """mean true minus mean other, weighted by sheets. P: deals; first value = as bound"""
    num=0;den=0;xx=xy=0;parts=[]
    for j,(ix,t) in enumerate(T):
        n=len(ix);id_=np.arange(n)[None];pp=id_ if P is None else np.r_[id_,P[j]]
        def f(t):
            s=t[id_,pp].sum(1);return s/n-(t.sum()-s)/(n*n-n)
        parts.append((n,f(t),t,pp))
    if not hold:return sum(n*x for n,x,*_ in parts)/sum(n for n,*_ in parts)
    # leaf distance held: likeness = booklet + slope*distance + partner; the partner term
    A=np.zeros((len(parts[0][3]),2,2));b=np.zeros((len(parts[0][3]),2))
    for (n,_,t,pp),(ix,_t) in zip(parts,T):
        D=np.abs(FOL[ix,0][:,None]-FOL[ix,1][None]).astype(float);D-=D.mean();y=t-t.mean();i=np.arange(n)[None]
        A[:,0,0]+=(D*D).sum();A[:,1,1]+=n-1;c=D[i,pp].sum(1);A[:,0,1]+=c;A[:,1,0]+=c;b[:,0]+=(D*y).sum();b[:,1]+=y[i,pp].sum(1)
    det=A[:,0,0]*A[:,1,1]-A[:,0,1]**2;return (A[:,0,0]*b[:,1]-A[:,0,1]*b[:,0])/det
def test(F1,F2,N=20000,seed=1,use=None,hold=False):
    T=tables(F1,F2,use)
    if not T:return None
    x=stat(T,perms([len(t[0]) for t in T],N,np.random.default_rng(seed)),hold)
    return dict(diff=float(x[0]),z=float((x[0]-x[1:].mean())/x[1:].std()),p=float((1+(x[1:]>=x[0]-1e-12).sum())/len(x)),sheets=int(sum(len(t[0]) for t in T)),null=x)
def nm(x): return np.array([np.nan if v is None else v for v in x],float)
if __name__=='__main__':
    f=H+'/measures.json'
    with Pool(8) as P:M=dict(P.map(page,PAGES))
    json.dump(M,open(f,'w'),indent=0)
    out=[];say=lambda *x:out.append(' '.join(map(str,x)))
    def grid(kind):
        """page values [sheet, half, face, value]"""
        G=[]
        for s in SH:
            for l in s['fol']:
                for z in 'rv':
                    o=M[f'f{l}{z}']
                    if kind=='skin':v=nm(o['skin'])
                    elif kind=='paint':v=np.concatenate([nm(x) for x in o['paint']]) if 'paint' in o else np.full(24,np.nan)
                    elif kind=='line':
                        d=o.get('draw');v=np.array([np.log(d[0]),np.mean(d[1:4])]) if d else np.full(2,np.nan)
                    G.append(v)
        return np.array(G).reshape(len(SH),2,2,-1)
    import warnings;warnings.simplefilter('ignore')
    G={k:grid(k) for k in ('skin','paint','line')};leaf={k:zs(np.nanmean(v,2).reshape(42,-1)).reshape(21,2,-1) for k,v in G.items()}
    def free(Y,S):
        """take out what a straight line on the four skin values explains, over all 42 leaves"""
        y=Y.reshape(42,-1).copy();x=np.c_[np.ones(42),S.reshape(42,-1)]
        for j in range(y.shape[1]):
            g=~np.isnan(y[:,j])
            if g.sum()>12:y[g,j]-=x[g]@np.linalg.lstsq(x[g],y[g,j],rcond=None)[0]
        return zs(y).reshape(21,2,-1)
    sets={'skin alone':leaf['skin'],'TEST 1 paint':leaf['paint'],'  paint, skin taken out':free(leaf['paint'],leaf['skin']),
          'TEST 2 outline':leaf['line'],'  outline, skin taken out':free(leaf['line'],leaf['skin'])}
    num=np.array([int(s['k'][1]) for s in SH]);mid=(num!=1)&(num!=4)
    say('Leaves: 42 in 21 sheets. diff = true partners minus other pairs, in units of likeness (0 = nothing). Passing needs p <= .0125.\n')
    say(f"{'':28}{'diff':>7}{'z':>7}{'p':>8} | distance held: diff, p | middle sheets only: diff, p, sheets");RES={}
    for k,v in sets.items():
        a=test(v[:,0],v[:,1]);b=test(v[:,0],v[:,1],hold=True);c=test(v[:,0],v[:,1],use=mid);RES[k]=a
        say(f"{k:28}{a['diff']:7.3f}{a['z']:7.2f}{a['p']:8.4f} | {b['diff']:7.3f} {b['p']:.4f} | {c['diff']:7.3f} {c['p']:.4f} {c['sheets']}")
    # paint must beat skin: same deals, difference of the two standardized scores
    for k in ('TEST 1 paint','TEST 2 outline'):
        a,b=RES[k],RES['skin alone'];u=[(x['null']-x['null'][1:].mean())/x['null'][1:].std() for x in (a,b)];d=u[0]-u[1]
        say(f"{k} beats skin alone: z difference {d[0]:.2f}, p {(1+(d[1:]>=d[0]).sum())/len(d):.4f}")
    say('\nParts (not tests, no pass mark)')
    nmz=['share','light','red-green','blue-green','unevenness','edge off the line']
    for i,c in enumerate(COL):
        j=np.arange(i*6,i*6+6);v=sets['TEST 1 paint'][:,:,j];a=test(v[:,0],v[:,1]);n=(~np.isnan(v[...,1])).sum()
        say(f"  paint {c:8} painted on {n:2} of 42 leaves  diff {a['diff']:6.3f}  p {a['p']:.3f}")
    for i,c in enumerate(nmz):
        v=sets['TEST 1 paint'][:,:,np.arange(4)*6+i];a=test(v[:,0],v[:,1]);say(f"  paint {c:18} diff {a['diff']:6.3f}  p {a['p']:.3f}")
    for i,c in enumerate(('width','darkness')):
        v=sets['TEST 2 outline'][:,:,[i]];a=test(v[:,0],v[:,1]);say(f"  outline {c:16} diff {a['diff']:6.3f}  p {a['p']:.3f}")
    say('\nBy face (single pages). Outer = front of first leaf with back of second. Inner = back of first with front of second.')
    for k in ('skin','paint','line'):
        g=zs(G[k].reshape(84,-1)).reshape(21,2,2,-1);t=[]
        for nme,x,y in (('outer',0,1),('inner',1,0),('front-front',0,0),('back-back',1,1)):
            a=test(g[:,0,x],g[:,1,y]);t.append(f"{nme} {a['diff']:.3f} (p {a['p']:.3f})")
        say(f"  {k:6}",'; '.join(t))
    say('\nHow alike are the front and back of one leaf? Correlation inside booklets, averaged over values; and partner leaves the same way')
    def corr(X,Y,b):
        r=[]
        for j in range(X.shape[-1]):
            x,y=X[:,j].copy(),Y[:,j].copy();g=~(np.isnan(x)|np.isnan(y))
            if g.sum()<12:continue
            x,y,bb=x[g],y[g],b[g]
            for q in np.unique(bb):
                m=(x[bb==q].mean()+y[bb==q].mean())/2;x[bb==q]-=m;y[bb==q]-=m
            r.append((x@y)/((x@x+y@y)/2))
        return float(np.mean(r))
    bk=np.array([ord(s['k'][0]) for s in SH]);RHO={}
    # chance level of this correlation is below 0 because booklet means are taken out; it is found by dealing
    rg=np.random.default_rng(5)
    def deal(b,rg):
        o=np.arange(len(b))
        for q in np.unique(b):
            i=np.where(b==q)[0];o[i]=rg.permutation(i)
        return o
    for k in ('skin','paint','line'):
        g=G[k].reshape(42,2,-1);b2=np.repeat(bk,2);fb=corr(g[:,0],g[:,1],b2);f0=np.mean([corr(g[:,0],g[deal(b2,rg),1],b2) for _ in range(200)])
        v=leaf[k];pr=corr(v[:,0],v[:,1],bk);p0=np.mean([corr(v[:,0],v[deal(bk,rg),1],bk) for _ in range(200)])
        RHO[k]=max(0,(fb-f0)/(1-f0));say(f"  {k:6} front-back {fb:.2f} (chance {f0:.2f}, net {RHO[k]:.2f}); partners {pr:.2f} (chance {p0:.2f}, net {(pr-p0)/(1-p0):.2f})")
    say('\nPlanted sheet effect: partners dealt at random, then a shared value of size s (in spreads between leaves) added to both leaves. Share found at p <= .0125, 400 runs each')
    def power(v,s,n=400,N=2000,seed=9):
        rg=np.random.default_rng(seed);hit=0
        for _ in range(n):
            y=v[deal(bk,rg),1]+s*(u:=rg.normal(size=(21,v.shape[2])));x=v[:,0]+s*u
            z=zs(np.r_[x,y]);T=tables(z[:21],z[21:]);q=stat(T,perms([len(t[0]) for t in T],N,rg));hit+=(1+(q[1:]>=q[0]-1e-12).sum())/(N+1)<=.0125
        return hit/n
    for k,t in (('paint','TEST 1 paint'),('line','TEST 2 outline')):
        S=[0,.3,.4,.5,.6,.7,.8,1,1.25,1.5,2,3];w=[power(sets[t],s) for s in S]
        say(f'  {t}: '+'  '.join(f's={s}: {x:.0%}' for s,x in zip(S,w)));ok=[s for s,x in zip(S,w) if x>=.8]
        say(f"    smallest found 80% of the time: s = {ok[0] if ok else 'none up to 3'}"+(f' (partner correlation about {ok[0]**2/(1+ok[0]**2):.2f})' if ok else ''))
        rho=RHO[k];s=np.sqrt(rho/(1-rho));say(f"    medium effect (partners as alike as own front and back, correlation {rho:.2f}, s = {s:.2f}): found {power(sets[t],s):.0%}")
    say('\nDrawing ink against writing ink (log of light against skin; mean absolute gap over r g b, unpainted lines)')
    own=[];oth=[];lab=[]
    for s in SH:
        for l in s['fol']:
            q=[M[f'f{l}{z}'] for z in 'rv']
            for i in (0,1):
                d=q[i].get('draw');a,b=q[i]['writing'],q[1-i]['writing']
                if d and a and b:own.append(np.abs(np.subtract(d[1:4],a[1:4])).mean());oth.append(np.abs(np.subtract(d[1:4],b[1:4])).mean());lab.append(l)
    d=np.subtract(oth,own);u=np.array([d[np.array(lab)==l].sum() for l in sorted(set(lab))]);rg=np.random.default_rng(3)
    nul=(rg.choice([-1,1],(20000,len(u)))*u).sum(1);say(f"  pages {len(d)}, leaves {len(u)}: gap to own page's writing {np.mean(own):.3f}, to the leaf's other page {np.mean(oth):.3f}; own nearer by {d.mean():.3f}, p {(1+(nul>=u.sum()).sum())/20001:.4f} (sign flips by leaf)")
    dw=np.array([[np.mean(o['draw'][1:4]),np.mean(o['writing'][1:4]),o['draw'][0],o['writing'][0]] for o in M.values() if o.get('draw') and o['writing']])
    say(f"  drawing lines: tone {dw[:,0].mean():.2f}, width {dw[:,2].mean():.2f} px; writing: tone {dw[:,1].mean():.2f}, width {dw[:,3].mean():.2f} px; across pages tone correlation {np.corrcoef(dw[:,0],dw[:,1])[0,1]:.2f}, width {np.corrcoef(dw[:,2],dw[:,3])[0,1]:.2f}")
    miss=[p for p,o in M.items() if not o.get('draw')];say('\nMissing: f1r has no plant. Too little unpainted line to measure: '+(', '.join(x for x in miss if x!='f1r') or 'none'))
    open(H+'/measure.txt','w',encoding='utf8').write('\n'.join(out)+'\n');print('\n'.join(out))
