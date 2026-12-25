from r import *
B=parse()
print('lines',len(B),'pages',len({l['page'] for l in B}),'words',sum(len(l['W']) for l in B),'eligible',sum(map(lambda l:sum(l['E']),B)))
R=pairs(B);show('BASE',R)
print('lines used',len(set(R[:,1])),'sd of likeness within line',R[:,4].std()*100)
# per-line equal weights
for d in (1,2,3,4):
    k=R[:,2]==d;u=np.bincount(R[k,1].astype(int),R[k,4]);n=np.bincount(R[k,1].astype(int));print('line-equal d',d,round((u[n>0]/n[n>0]).mean()*100,3))
# permutation within line
Np=4000;S=np.zeros((Np,7));N=np.zeros(7);O=np.zeros(7)
for l in B:
    ix=[i for i,e in enumerate(l['E']) if e];m=len(ix)
    if m<3:continue
    M=np.array([[lik(l['W'][i],l['W'][j]) for j in ix] for i in ix]);mu=(M.sum()-m)/(m*(m-1));M=M-mu
    p=np.argsort(rng.random((Np,m)),1)
    for x in range(m):
        for y in range(x+1,m):
            d=ix[y]-ix[x]
            if d<7:S[:,d]+=M[p[:,x],p[:,y]];N[d]+=1;O[d]+=M[x,y]
for d in range(1,7):
    a=S[:,d]/N[d]*100;o=O[d]/N[d]*100;print('shuffle d',d,f'obs {o:+.3f} null {a.mean():+.3f} sd {a.std():.3f} z {(o-a.mean())/a.std():+.2f} p2 {(1+(abs(a)>=abs(o)).sum())/(Np+1):.4f}')
show('same segment only',pairs(B,seg=True));show('gaps closed',pairs(B,close=True))
show('comma joined',pairs(parse('join')));show('whole lines kept',pairs(parse(keepall=True)));show('whole+comma joined',pairs(parse('join',keepall=True)))
show('ch sh iin ee single',pairs(parse(merge=True)));show('merged, comma joined',pairs(parse('join',merge=True)))
for key in 'LHI':
    for v in sorted({l[key] for l in B}):
        s=[l for l in B if l[key]==v]
        R1=pairs(s)
        if len(R1)>300:show(f'${key}={v} pages {len({l["page"] for l in s})}',R1,range(1,5))
num=lambda l:int(re.match(r'f(\d+)',l['page'])[1])
order={p:i for i,p in enumerate(dict.fromkeys(l['page'] for l in B))}
for nm,f in (('page order even',lambda l:order[l['page']]%2==0),('page order odd',lambda l:order[l['page']]%2==1),('folio odd',lambda l:num(l)%2==1),('folio even',lambda l:num(l)%2==0),('recto',lambda l:'r' in l['page']),('verso',lambda l:'v' in l['page'])):show(nm,pairs([l for l in B if f(l)]),range(1,5))
show('line length <=9 words',pairs([l for l in B if len(l['W'])<=9]),range(1,5));show('line length >=10',pairs([l for l in B if len(l['W'])>=10]),range(1,5))
show('both words >=5',pairs(B,pf=lambda a,b:min(len(a),len(b))>=5));show('both words <=4',pairs(B,pf=lambda a,b:max(len(a),len(b))<=4));show('one long one short',pairs(B,pf=lambda a,b:(len(a)>=5)!=(len(b)>=5)));show('both >=3',pairs(B,pf=lambda a,b:min(len(a),len(b))>=3))
show('not identical pairs only',pairs(B,pf=lambda a,b:a!=b))
for nm,f in (('shared first',lambda a,b:a[0]==b[0]),('shared last',lambda a,b:a[-1]==b[-1]),('shared length',lambda a,b:len(a)==len(b)),('exact repeat',lambda a,b:a==b),('at most 1 edit',lambda a,b:round((1-lik(a,b))*max(len(a),len(b)))<=1),('likeness>=.5',lambda a,b:lik(a,b)>=.5),('minus edits count',lambda a,b:-(1-lik(a,b))*max(len(a),len(b))),('minus length diff',lambda a,b:-abs(len(a)-len(b)))):show(nm,pairs(B,f=lambda a,b,f=f:float(f(a,b))))
M=parse(merge=True)
for nm,f in (('merged shared first',lambda a,b:a[0]==b[0]),('merged shared last',lambda a,b:a[-1]==b[-1]),('merged shared length',lambda a,b:len(a)==len(b))):show(nm,pairs(M,f=lambda a,b,f=f:float(f(a,b))))
