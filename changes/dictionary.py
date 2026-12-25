"""Cross-hand retrieval using masked targets. No target glyphs in the context features."""
from moves import *
from itertools import permutations
from scipy.stats import rankdata
hands='123'
def tokens(ws):
    dataset=defaultdict(list)
    for seg in groups(ws):
        for j,w in enumerate(seg):
            if w.hand not in hands:continue
            v=[('role',w.role)]
            for step,side in [(-1,'left'),(1,'right')]:
                if not 0<=j+step<len(seg):continue
                raw=seg[j+step].text;a=core(raw)
                v.extend([(side+'-near',end(raw) if step<0 else start(raw)),
                    (side+'-far',units(a)[0 if step<0 else -1]),
                    (side+'-size',min(6,len(units(a)))),(side+'-spelling',a!=raw),(side+'-name',a)])
            dataset[w.hand,w.half].append((core(w.text),v,w.where()))
    return dataset
def model(dataset,exclude):
    names=sorted(set(k for records in dataset.values() for t,v,i in records for k in v if not k[0].endswith('name') or k[1] not in exclude))
    idx={w:i for i,w in enumerate(names)}
    matrices={};rates={};counts={};vocab={}
    for h in hands:
        for part in (0,1,2):
            records=dataset[h,0]+dataset[h,1] if part==2 else dataset[h,part]
            counts[h,part]=ct=Counter(t for t,v,i in records)
            vocab[h,part]=words={w:i for i,w in enumerate(ct)}
            z=np.zeros((len(ct),len(idx)))
            for t,v,i in records:
                for k in v:
                    if k in idx:z[words[t],idx[k]]+=1
            base=z.sum(0)/len(records)
            means=np.outer(list(ct.values()),base)
            # Context differences from a random position of that hand, with a small noise floor.
            matrices[h,part]=(z-means)/np.sqrt(means+3)
            rates[h,part]=np.array(list(ct.values()),float)/len(records)
    sets={
        'contacts':[i for i,(t,v) in enumerate(names) if t=='role' or t.endswith('near')],
        'profile':[i for i,(t,v) in enumerate(names) if not t.endswith('name')],
        'neighbors':[i for i,(t,v) in enumerate(names) if t.endswith('name')],
        'role':[i for i,(t,v) in enumerate(names) if t=='role']}
    def vec(h,p,words,kind):
        rows=[vocab[h,p][w] for w in words]
        if kind=='frequency':return np.log(rates[h,p][rows])
        z=matrices[h,p][rows][:,sets[kind]]
        return z/np.maximum(1e-10,np.linalg.norm(z,axis=1,keepdims=True))
    def sim(a,b,p,wa,wb,kind):
        x,y=vec(a,p,wa,kind),vec(b,p,wb,kind)
        if kind=='frequency':return -np.abs(x[:,None]-y[None,:])
        return x@y.T
    return sim,counts
def score(d):
    ranks=rankdata(-d,axis=1,method='average').diagonal()
    return np.array([(ranks==1).sum(),(ranks<=3).sum(),(1/ranks).sum(),ranks.sum()])
def retrieve(ws,save=True,R=4999):
    ds=tokens(ws)
    freq={h:Counter(t for t,v,l in rec) for h,rec in ds.items()}
    vocab={h:sorted(t for t in freq[h,0] if min(freq[h,0][t],freq[h,1][t])>=15) for h in hands}
    shared=sorted(set.intersection(*[{t for t,n in f.items() if n>=8} for f in freq.values()]))
    print('shared',len(shared),'independent vocabularies',list(map(len,vocab.values())))
    sim,counts=model(ds,set(shared))
    # One label permutation per hand. Pairwise direction scores remain correlated.
    n=len(shared);k=np.arange(n)
    def group(w):return units(w)[0],units(w)[-1]
    strata=encode([group(w) for w in shared]);print('have same-edge competitor',sum(np.bincount(strata)[strata]>1))
    rng=np.random.default_rng(879)
    def perm(g):
        z=np.argsort(g+rng.random((R,3,n)),axis=2)
        return z[:,:,np.argsort(np.argsort(g,kind='stable'))]
    tests=[perm(np.zeros(n)),perm(strata)]
    rows=[]
    for mode in ['frequency','role','neighbors','contacts','profile']:
        truths=[];choices=[];null=np.zeros((2,R,3))
        for a,b in permutations(hands,2):
            m=sim(a,b,2,shared,shared,mode)
            vals=score(m);truths.append(vals)
            ranks=rankdata(-m,axis=1,method='average')
            for i,w in enumerate(shared):
                best=np.argsort(-m[i])[:3]
                choices.append([mode,a,b,w,counts[a,2][w],counts[b,2][w],ranks[i,i],*[shared[j] for j in best]])
            for j,s in enumerate(tests):
                r=ranks[s[:,int(a)-1],s[:,int(b)-1]]
                null[j]+=np.column_stack(((r==1).sum(1),(r<=3).sum(1),(1/r).sum(1)))
        obs=np.sum(truths,0)
        print(mode,'correct, top3, mrr, mean rank',int(obs[0]),int(obs[1]),*np.round(obs[2:]/(6*n),4),'by direction',[int(x[0]) for x in truths])
        for tag,x in zip(('free','same ends'),null):
            print(tag,'average',np.round(x.mean(0),2),'p+',np.round(((x>=obs[:3]-1e-9).sum(0)+1)/(1+R),4))
        rows.extend(choices)
    if not save:return
    with (out/'masked_names.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('mode source destination word source_n dest_n same_word_rank guess1 guess2 guess3'.split());wr.writerows(rows)
    # Each hand now has its own roster. Match in half 0, check the rank of that exact suggestion in half 1.
    d=[];tri=[];aligned=defaultdict(dict)
    for a,b in permutations(hands,2):
        wa,wb=vocab[a],vocab[b]
        m0,m1=[sim(a,b,p,wa,wb,'profile') for p in [0,1]]
        r1=rankdata(-m1,axis=1,method='average')
        for i,w in enumerate(wa):
            j=np.argmax(m0[i]);v=wb[j]
            aligned[a,w][b]=(v,r1[i,j])
            d.append([a,b,w,v,w==v,*(freq[h,p][q] for h,q in [(a,w),(b,v)] for p in (0,1)),len(wb),round(float(m0[i,j]),4),int(m0[:,j].argmax()==i),round(float(m1[i,j]),4),r1[i,j],wb[np.argmax(m1[i])]])
    with (out/'candidates.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('source target A B same A0 A1 B0 B1 pool discovery_cos reciprocal validation_cos validation_rank validation_best'.split());wr.writerows(d)
    for sel in (True,False):
        z=[q for q in d if q[4]==sel]
        print('same',sel,len(z),'confirmed',sum(q[-2]==1 for q in z),'top3',sum(q[-2]<=3 for q in z),'expected uniform top3',round(sum(3/q[9] for q in z),2))
        print('replicate',[(q[0]+q[1],q[2],q[3]) for q in z if q[-2]==1])
    for (a,w),r in aligned.items():
        b,c=sorted(r);(v,i),(u,j)=r[b],r[c]
        if v==u:
            tri.append([a,w,b,c,v,i,j])
    print('triangles',tri)
    with (out/'third_hand.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('source word handB handC shared_guess validation_rank_B validation_rank_C'.split());wr.writerows(tri)
if __name__=='__main__':
    for code,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:
        print(code,j);retrieve(stream(code,j),code=='ZL' and not j)
