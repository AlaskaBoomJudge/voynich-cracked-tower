from own import *
for code in ('IT','ZL'):
    P=clean(read(code)); U=units(P); print(code,'pages',len({u[1] for u in U}),'sheets',len({u[0] for u in U})); show(code+' own measure',U)
    for h in ('1','2','23','5'): show(code+' scribe '+h,units(P,hand=h))
    show(code+' first row of paragraph dropped',[u for u in U if u[4]>0])
    show(code+' only rows with one break',[u for u in U if u[3]==2])
    show(code+' r pages',[u for u in U if 'r' in u[1]]);show(code+' v pages',[u for u in U if 'v' in u[1]])
    g=np.random.default_rng(2)
    # chance: re-pair right pieces with left pieces of other rows of the same page and same gap number
    def gl(L,Rt,pg,perm):
        x=[]
        for p in pg: 
            ix=pg[p]; j=g.permutation(ix) if perm else ix; x+=[(L[a],Rt[b]) for a,b in zip(ix,j)]
        return cor(x)
    L=[];Rt=[];pg={}
    for p,v in P.items():
        if v['sec']!='H': continue
        for r in v['rows']:
            if r['P']:
                for s in range(len(r['seg'])-1):
                    if r['z'][s] and r['z'][s+1]: pg.setdefault((p,s),[]).append(len(L)); L.append(r['z'][s][-1]); Rt.append(r['z'][s+1][0])
    o=gl(L,Rt,pg,0); X=np.array([gl(L,Rt,pg,1) for _ in range(4000)]); print('  all broken rows',len(L),'gap link',round(o,3),'shuffled rows within page mean',X.mean().round(3),'sd',X.std().round(3),'p',(1+(X>=o).sum())/4001)
    for t,k in (('position in row/paragraph removed',dict(pos=True)),('plus skin brightness removed',dict(pos=True,skin=True)),('surface degree 4',dict(deg=4,pos=True)),('surface degree 0',dict(deg=0)),('PLACEBO skin brightness itself',dict(which=4))):
        show(code+' '+t,units(clean(read(code),**k)))
    # unbroken rows, does same height matter, or time? link by lag in the row, and turn, and the two ends of one row
    P=clean(read(code),pos=True)
    for hs in ('1','23'):
        B={}
        for p,v in P.items():
            if v['h'] not in hs: continue
            for r,q in zip(v['rows'],v['rows'][1:]+[None]):
                if not r['P'] or len(r['seg'])>1: continue
                z=r['z'][0]
                for l in range(1,8): B.setdefault(f'lag{l}',[]).extend(zip(z,z[l:]))
                if len(z)>5: B.setdefault('two ends of row',[]).append((z[0],z[-1]))
                if q and q['P'] and not q['new'] and len(q['seg'])==1 and len(z)>5: B.setdefault('turn',[]).append((z[-1],q['z'][0][0])) if q['z'][0] else 0; B.setdefault('last word, last word below',[]).append((z[-1],q['z'][0][-1])) if q['z'][0] else 0
        print('  unbroken',code,hs,{k:round(cor(b),3) for k,b in B.items()})
