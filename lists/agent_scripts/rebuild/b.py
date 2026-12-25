from r import *
B=parse()
num=lambda l:int((re.match(r'f(\d+)',l['page']) or [0,'86'])[1])
order={p:i for i,p in enumerate(dict.fromkeys(l['page'] for l in B))}
for nm,f in (('page order even',lambda l:order[l['page']]%2==0),('page order odd',lambda l:order[l['page']]%2==1),('folio odd',lambda l:num(l)%2==1),('folio even',lambda l:num(l)%2==0),('recto',lambda l:'r' in l['page']),('verso',lambda l:'v' in l['page'])):show(nm,pairs([l for l in B if f(l)]),range(1,5))
show('line length <=9 words',pairs([l for l in B if len(l['W'])<=9]),range(1,5));show('line length >=10',pairs([l for l in B if len(l['W'])>=10]),range(1,5))
show('both words >=5',pairs(B,pf=lambda a,b:min(len(a),len(b))>=5));show('both words <=4',pairs(B,pf=lambda a,b:max(len(a),len(b))<=4));show('one long one short',pairs(B,pf=lambda a,b:(len(a)>=5)!=(len(b)>=5)));show('both >=3',pairs(B,pf=lambda a,b:min(len(a),len(b))>=3))
show('not identical pairs only',pairs(B,pf=lambda a,b:a!=b))
for nm,f in (('shared first',lambda a,b:a[0]==b[0]),('shared last',lambda a,b:a[-1]==b[-1]),('shared length',lambda a,b:len(a)==len(b)),('exact repeat',lambda a,b:a==b),('at most 1 edit',lambda a,b:round((1-lik(a,b))*max(len(a),len(b)))<=1),('likeness>=.5',lambda a,b:lik(a,b)>=.5),('minus edits count',lambda a,b:-(1-lik(a,b))*max(len(a),len(b))),('minus length diff',lambda a,b:-abs(len(a)-len(b)))):show(nm,pairs(B,f=lambda a,b,f=f:float(f(a,b))))
M=parse(merge=True)
for nm,f in (('merged shared first',lambda a,b:a[0]==b[0]),('merged shared last',lambda a,b:a[-1]==b[-1]),('merged shared length',lambda a,b:len(a)==len(b))):show(nm,pairs(M,f=lambda a,b,f=f:float(f(a,b))))

print('--- extras')
R=pairs(B)
sec=[l for l in B if l['I']!='B'];show('without section B',pairs(sec),range(1,5));show('L=B without section B',pairs([l for l in sec if l['L']=='B']),range(1,5))
a=summ(pairs([l for l in B if l['L']=='A']));b=summ(pairs([l for l in B if l['L']=='B']))
for d in (1,2):print('A minus B d',d,a[d-1][0]-b[d-1][0],'se',np.hypot(a[d-1][3],b[d-1][3]))
Np=4000
def shuf(lines,name,f=lik):
    S=np.zeros((Np,3));N=np.zeros(3);O=np.zeros(3)
    for l in lines:
        ix=[i for i,e in enumerate(l['E']) if e];m=len(ix)
        if m<3:continue
        M=np.array([[f(l['W'][i],l['W'][j]) for j in ix] for i in ix]);M=M-(M.sum()-np.trace(M))/(m*(m-1))
        p=np.argsort(rng.random((Np,m)),1)
        for x in range(m):
            for y in range(x+1,m):
                d=ix[y]-ix[x]
                if d<3:S[:,d]+=M[p[:,x],p[:,y]];N[d]+=1;O[d]+=M[x,y]
    print('shuffle',name,*[f"d{d} obs {O[d]/N[d]*100:+.2f} z {(O[d]-S[:,d].mean())/S[:,d].std():+.2f} p2 {(1+(abs(S[:,d])>=abs(O[d])).sum())/(Np+1):.4f}" for d in (1,2)],flush=True)
for k in 'LHI':
    for v in sorted({l[k] for l in B}):shuf([l for l in B if l[k]==v],k+'='+v)
shuf(sec,'without sec B')
for nm,f in (('first',lambda a,b:a[0]==b[0]),('last',lambda a,b:a[-1]==b[-1]),('len',lambda a,b:len(a)==len(b)),('same',lambda a,b:a==b),('>=.5',lambda a,b:lik(a,b)>=.5),('<=1 edit',lambda a,b:round((1-lik(a,b))*max(len(a),len(b)))<=1)):shuf(B,nm,lambda a,b,f=f:float(f(a,b)))
# raw rates
for nm,f in (('same',lambda a,b:a==b),('>=.5',lambda a,b:lik(a,b)>=.5),('first',lambda a,b:a[0]==b[0]),('last',lambda a,b:a[-1]==b[-1]),('len',lambda a,b:len(a)==len(b))):
    Q=pairs(B,f=lambda a,b,f=f:float(f(a,b)));print('raw %',nm,[round(Q[Q[:,2]==d,3].mean()*100,2) for d in range(1,7)])
print('raw % lik',[round(R[R[:,2]==d,3].mean()*100,2) for d in range(1,7)])
# cross-line position control
for off in (1,2,3):
    for end in (0,1):
        X=[];pg={}
        for i in range(len(B)-off):
            a,b=B[i],B[i+off]
            if a['page']!=b['page']:continue
            pi=pg.setdefault(a['page'],len(pg));na,nb=len(a['W']),len(b['W'])
            r=[]
            for x in range(na):
                if not a['E'][x]:continue
                for y in range(nb):
                    if b['E'][y]:
                        d=abs((x-na)-(y-nb)) if end else abs(x-y)
                        r.append((d,lik(a['W'][x],b['W'][y])))
            rr=[v for d,v in r if d]
            if len(rr)<2:continue
            m=np.mean(rr);X+=[(pi,i,d,v,v-m) for d,v in r if d]
        show(f'crossline +{off} from {"end" if end else "start"}',np.array(X),range(1,5))
# pairs by edge position
for lo,hi,nm in ((1,2,'d2 pair starting at 2nd word'),(2,3,'at 3rd'),(3,4,'at 4th'),(4,99,'at 5th+')):
    pg={};X=[]
    for li,l in enumerate(B):
        ix=[i for i,e in enumerate(l['E']) if e];r=[(i,j,lik(l['W'][i],l['W'][j])) for i in ix for j in ix if j>i]
        if len(r)<2:continue
        m=np.mean([v for *_,v in r]);pi=pg.setdefault(l['page'],len(pg));X+=[(pi,li,j-i,v,v-m) for i,j,v in r if lo<=i<hi]
    show(nm,np.array(X),range(1,3))
# first-order test: same middle word (or its first+last sign), swap the follower between triples of same page
for nm,key in (('middle word',lambda w:w),('middle first+last sign',lambda w:(w[0],w[-1]))):
    lm={};T=defaultdict(list)
    for li,l in enumerate(B):
        ix=[i for i,e in enumerate(l['E']) if e];v=[lik(l['W'][i],l['W'][j]) for i in ix for j in ix if j>i]
        if len(v)<2:continue
        lm[li]=np.mean(v)
        for i in ix:
            if i+2 in ix and i+1 in ix:T[l['page'],key(l['W'][i+1])].append((li,l['W'][i],l['W'][i+2]))
    cm={}
    def cross(p,q):
        if (p,q) not in cm:
            A=[w for w,e in zip(B[p]['W'],B[p]['E']) if e];C=[w for w,e in zip(B[q]['W'],B[q]['E']) if e]
            cm[p,q]=np.mean([lik(a,c) for a in A for c in C])
        return cm[p,q]
    P=defaultdict(list)
    for (p,k),t in T.items():
        for i,(li,a,c) in enumerate(t):
            o=[lik(a,c2)-cross(li,lj) for j,(lj,a2,c2) in enumerate(t) if lj!=li]
            if o:P[p].append((lik(a,c)-lm[li],np.mean(o)))
    ps=[np.array(v) for v in P.values()];s=np.array([v.sum(0) for v in ps]);n=np.array([len(v) for v in ps])
    w=rng.multinomial(len(ps),[1/len(ps)]*len(ps),size=2000);b=(w@s)/(w@n)[:,None]*100
    f=lambda z:'[%+.2f,%+.2f]'%tuple(np.percentile(z,[2.5,97.5]));o=s.sum(0)/n.sum()*100
    print('first-order, matched on',nm,'n',n.sum(),'actual d2 dev %+.2f'%o[0],f(b[:,0]),'swapped follower %+.2f'%o[1],f(b[:,1]),'difference %+.2f'%(o[0]-o[1]),f(b[:,0]-b[:,1]))
