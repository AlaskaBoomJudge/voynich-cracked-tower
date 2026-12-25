"""Fit overlapping word parts. Test the extra contribution of specific, undirected one-step edits."""
from cuts import *
from scipy.sparse import csr_matrix,hstack
from moves import Move
@lru_cache(250000)
def tag(a,b):
    e=edit(a,b)
    if e.side not in 'LRI':return None
    return Move(e.side,e.i,*sorted([e.old,e.new]))
def run(ws):
    left,right,w,X=test(ws,export=True)
    cells,edges,mat=data(ws)
    f=np.array([q.half for q in ws])
    vocab=sorted({core(q.text) for q in ws});idx={c:i for i,c in enumerate(vocab)}
    words=np.array([idx[core(q.text)] for q in ws])
    n=len(vocab)
    # Count each undirected instruction in the other half. A minimum of 8 uses on two word pairs.
    counts=[Counter(),Counter()];bases=[defaultdict(set),defaultdict(set)]
    for i,u in enumerate(ws):
        if u.before!='plain':continue
        a,b=sorted((words[i-1],words[i]))
        t=tag(vocab[a],vocab[b])
        if t:
            counts[f[i]][t]+=1;bases[f[i]][t].add((a,b))
    eligible=[]
    for k in (0,1):
        eligible.append([t for t,q in counts[1-k].items() if q>=8 and len(bases[1-k][t])>=2])
    cat={t:i for i,t in enumerate(dict.fromkeys(eligible[0]+eligible[1]))}
    both={};ii=[];jj=[];values=[]
    @lru_cache(None)
    def lookup(i,j):
        return cat.get(tag(vocab[i],vocab[j]),-1)
    for row,(a,b) in enumerate(zip(left.tolist(),right.tolist())):
        for u,v in ((a,b),(b,a)):
            for i,d in edges[u]:
                if d!=0 or i==v:continue
                for k,z in ((u,1),(v,-1)):
                    r,s=sorted((int(words[i]),int(words[k])))
                    j=lookup(r,s)
                    if j>=0:ii.append(row);jj.append(j);values.append(z)
    logits=csr_matrix((values,(ii,jj)),shape=(len(left),len(cat)),dtype=float)
    features=components(ws)[:,:9]
    names=['many','instructions'];models={name:[] for name in names}
    pred={name:np.zeros(len(w)) for name in names}
    book=[]
    for k in (0,1):
        train=f[left]!=k
        for t in names:
            own=[] if t=='many' else eligible[k]
            x=hstack([csr_matrix(X[:,:27],dtype=float),logits[:,[cat[q] for q in own]]],format='csr')
            m=x[train];wt=w[train]
            def fn(b):
                u=m@b
                return wt@np.logaddexp(0,-u)+2*(b@b),4*b-m.T@(wt*expit(-u))
            r=minimize(fn,np.zeros(x.shape[1]),method='L-BFGS-B',jac=True,options={'ftol':1e-10})
            assert r.success,r.message
            pred[t][~train]=x[~train]@r.x
            h=np.zeros(len(cat))
            for a,v in zip(own,r.x[27:]):
                h[cat[a]]=v
                book.append([k,codeof(a),counts[1-k][a],len(bases[1-k][a]),v])
            models[t].append([r.x[:27].tolist(),h.tolist()])
            print('held out half',k,t,'number of extra edits',len(own),'first 27 coefficients',r.x[:27].reshape(-1,3).round(3))
    # Include the operation on every possible pair of words on a page, even if absent from current adjacencies.
    pairs={}
    for page in groups(ws,'page'):
        ids=sorted({idx[core(u.text)] for u in page})
        for i,j in combinations(ids,2):
            t=lookup(i,j)
            if t>=0:pairs[i*n+j]=t
    out=dict(cells=cells,edges=edges,params=models,fold=f.tolist(),words=words.tolist(),size=n,edit=pairs,
             features=features.tolist())
    (ROOT/'rich.json').write_text(pack(out))
    with (ROOT/'one_step.csv').open('w',newline='') as file:
        wr=csv.writer(file);wr.writerow('test_half instruction training_examples training_bases log_weight'.split());wr.writerows(book)
    sc={t:1-np.logaddexp(0,-p)/math.log(2) for t,p in pred.items()};sc['extra']=sc['instructions']-sc['many']
    sid=encode([ws[i].sheet for i in left]);m=sid.max()+1
    draws=np.random.default_rng(123).multinomial(m,[1/m]*m,size=4999)
    den=draws@np.bincount(sid,weights=w)
    for k,q in sc.items():
        z=w*q*1000
        print(k,'gain %.3f'%float(z.sum()/w.sum()),np.percentile((draws@np.bincount(sid,weights=z))/den,[2.5,97.5]).round(3))
if __name__=='__main__':run(corpus())
