from r import *
B=parse()
def corr(L,name,f=lik):
    pg={};A=[]
    for i,a in enumerate(L):
        pi=pg.setdefault(a['page'],len(pg))
        ix=[x for x,e in enumerate(a['E']) if e];v=[(y-x,f(a['W'][x],a['W'][y])) for x in ix for y in ix if y>x]
        if len(v)>1:
            m=np.mean([u for _,u in v]);A+=[(0,pi,d,u-m) for d,u in v if d<4]
        for off in (1,2,3):
            if i+off>=len(L) or L[i+off]['page']!=a['page']:continue
            b=L[i+off];r=[(abs(x-y),f(a['W'][x],b['W'][y])) for x in ix for y,e in enumerate(b['E']) if e and x!=y]
            if len(r)>1:
                m=np.mean([u for _,u in r]);A+=[(1,pi,d,u-m) for d,u in r if d<4]
    A=np.array(A);P=len(pg);w=rng.multinomial(P,[1/P]*P,size=3000);o=[]
    for d in (1,2,3):
        q=[]
        for t in (0,1):
            k=(A[:,0]==t)&(A[:,2]==d);p=A[k,1].astype(int);s=np.bincount(p,A[k,3],P);n=np.bincount(p,minlength=P);q.append((s.sum()/n.sum()*100,(w@s)/(w@n)*100))
        z=q[0][1]-q[1][1];o.append('d%d %+.2f [%+.2f,%+.2f]'%(d,q[0][0]-q[1][0],*np.percentile(z,[2.5,97.5])))
    print(f'position-corrected {name:22s}','  '.join(o),flush=True)
corr(B,'all')
for n,s in (('A',[l for l in B if l['L']=='A']),('B',[l for l in B if l['L']=='B']),('section B',[l for l in B if l['I']=='B']),('without section B',[l for l in B if l['I']!='B']),('section S',[l for l in B if l['I']=='S']),('hand 2 outside sec B',[l for l in B if l['I']!='B' and l['H']=='2'])):corr(s,n)
corr(parse(merge=True),'merged');corr(parse('join'),'comma joined');corr(parse(keepall=True),'whole lines')
corr(B,'shared first',lambda a,b:float(a[0]==b[0]));corr(B,'shared last',lambda a,b:float(a[-1]==b[-1]))
corr(B,'shared length',lambda a,b:float(len(a)==len(b)));corr(B,'same',lambda a,b:float(a==b))
# does d2 survive removing the q / non-q first sign?
corr([dict(l,W=[w[1:] if w[0]=='q' and len(w)>1 else w for w in l['W']]) for l in B],'initial q removed')
