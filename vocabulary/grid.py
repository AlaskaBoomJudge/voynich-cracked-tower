"""A compact spelling grid and checks on deleting its first glyph."""
from lexicon import *
from choice import design,predict
heads=('k','t','ch','sh')
def split(w):
    h=start(w)
    return (h,w[len(h):]) if h in heads and len(units(w))>1 else ('',w)
def grid(xs,save=False):
    a,b=byhalf(xs,3)
    grids=[]
    for t,u in [(a,b),(b,a)]:
        suffix=Counter()
        for w,n in t.items():
            h,s=split(w)
            if h:suffix[s]+=n
        ends=[s for s,n in suffix.most_common(12)]
        cells=[h+s for s in ends for h in heads]
        print(ends,'test counts',sum(u[w] for w in cells),u.total(),'observed cells',sum(u[w]>0 for w in cells),'min',min(u[w] for w in cells))
        grids.append(set(cells))
    overlap=grids[0]&grids[1]
    print('common cells',len(overlap),'combined',sum((a[w]+b[w]) for w in overlap))
    c=a+b
    print('all starts in grid',sum(n for w,n in c.items() if split(w)[0]),'types',sum(bool(split(w)[0]) for w in c))
    print('additional grouping experiment')
    for mode in ('KT','KT and benches','all four','tails including standalone'):
        def group(w):
            h,s=split(w)
            if not h:return w
            if mode=='tails including standalone':return s
            if mode=='all four':return '#'+s
            if h in ('k','t'):return 'K'+s
            return 'B'+s if mode!='KT' else w
        print(mode,measures(Counter(group(norm(x.w)) for x in xs))[:12])
    if save:
        with (dest/'grid.csv').open('w',newline='',encoding='utf8') as f:
            wr=csv.writer(f);wr.writerow(['ending','k','t','ch','sh','total','all_four_seen_in_each_half','top12_both'])
            sfx=Counter()
            for w,n in c.items():
                h,s=split(w)
                if h:sfx[s]+=n
            for s,n in sfx.most_common():
                wr.writerow([s,*[c[h+s] for h in heads],n,int(all(a[h+s] and b[h+s] for h in heads)),int('k'+s in overlap)])
    return overlap
def diagnostic(xs,overlap):
    # Predict one residual start among alternatives after hiding the initial and removed prefix.
    for label,keep in [('KT',('k','t')),('bench',('ch','sh')),('group',heads)]:
        data=[]
        for x in xs:
            w=norm(x.w);h,s=split(w)
            if w not in overlap or h not in keep:continue
            target=int(h in (('ch','sh') if label=='group' else (keep[1],)))
            prev=x.prev
            nxt=x.tokens[x.i+1] if x.i+1<len(x.tokens) and ok(x.tokens[x.i+1]) else ''
            baseline={'suffix'+s:1,'hand'+x.r.hand:1,'sec'+x.r.section:1,'var'+x.r.language:1,'handtail'+x.r.hand+s:.6}
            def info(a):return {'initial'+start(a):1,'last'+end(a):1,'shape'+shape(a):.7,'bareinitial'+start(norm(a)):.6}
            features={'base':baseline,'slot':{x.pos:1},'left':info(prev),'right':info(nxt)}
            data.append((x.half,x.sheet,None,target,features))
        y=np.array([t[3] for t in data]);foldno=np.array([t[0] for t in data]);print('comparison',label,len(y))
        for keys in [['base'],['base','slot'],['base','slot','left'],['base','slot','right'],['base','slot','left','right']]:
            mat=design(data,keys);pr=np.zeros(len(y))
            for k in (0,1):
                test=foldno==k
                use=np.count_nonzero(mat[~test],axis=0)>=6
                pr[test]=predict(mat[:,use],y,test)
            loss=-np.log2(np.where(y,pr,1-pr))
            if len(keys)==1:ref=loss
            delta=ref-loss
            print('+'.join(keys),'logloss %.4f gain %.4f halves %.4f %.4f accuracy %.3f'%(loss.mean(),delta.mean(),delta[foldno==0].mean(),delta[foldno==1].mean(),((pr>.5)==y).mean()))
if __name__=='__main__':
    xs=sample()
    overlap=grid(xs,True)
    diagnostic(xs,overlap)
    print('joined');grid(sample(True))
