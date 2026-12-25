"""Search for what stays similar across lines. Compare the same local swaps as wheel.py."""
from wheel import *
from itertools import pairwise
from math import sqrt
def counts_line(line):
    features=defaultdict(Counter)
    for w in line.tokens[1:-1]:
        u=units(w)
        features['word'][w]+=1
        features['start'][u[0]]+=1
        features['end'][u[-1]]+=1
        features['ending'][u[-2:]]+=1
        features['opening'][u[:2]]+=1
        features['length'][len(u)]+=1
        features['units'].update(u)
        features['bigrams'].update(pairwise(u))
        for k,opts in [('kt',('k','t')),('chsh',('ch','sh')),('lr',('l','r')),('ee',('e','ee','eee')),('ao',('a','o')),('ds',('d','s')),('ii',('i','ii','iii'))]:
            features[k].update([x for x in u if x in opts])
    return features
def info(p):
    lines=[counts_line(r) for r in p]
    n=len(lines)
    tabs={}
    for key in lines[0]:
        keys=sorted(set().union(*(set(l[key]) for l in lines)))
        if not keys:continue
        x=np.array([[l[key][t] for t in keys] for l in lines],float)
        den=x.sum(axis=1,keepdims=True)
        # Deviations from the paragraph mix, scaled for length.
        x=(x-den*x.sum(axis=0)/x.sum())/np.sqrt(np.maximum(1,den))
        tabs[key]=x@x.T
        if key=='units':
            for unit in ['q','o','y','a','ch','sh','k','t','e','ee','i','ii','d','s','l','r','n']:
                if unit in keys:
                    v=x[:,keys.index(unit)]
                    tabs['u_'+unit]=np.outer(v,v)
    near=np.zeros((n,n))
    for i,u in enumerate(p):
        for j,v in enumerate(p[:i]):
            a=u.tokens[1:-1];b=v.tokens[1:-1]
            near[i,j]=near[j,i]=sum(w!=z and within_one_edit(w,z) for w in a for z in b)/max(1,len(a)*len(b))
    tabs['near']=near
    return tabs
def samples():
    records=[]
    for p in paras:
        if len(p)<4:continue
        tabs=info(p)
        s=seq(p)
        for i in range(len(p)-3):
            v={key:difference([i,i+1,i+2,i+3],t) for key,t in tabs.items()}
            records.append((p,i,s[i:i+4],v))
    return records
def examine(records):
    cols=sorted(set().union(*(set(r[-1]) for r in records)))
    f=np.array([split(r[0]) for r in records])
    v=np.array([[r[-1].get(k,0) for k in cols] for r in records])
    ids=[sheet(r[0]) for r in records]
    g=sorted(set(ids))
    z=np.zeros((len(g),len(cols)))
    np.add.at(z,[g.index(i) for i in ids],v)
    for k,x in enumerate(cols):
        print('%9s %5.2f %5.2f %5.2f %5.2f'%(x,np.mean(.5+.5*np.sign(v[:,k].round(9))),z[:,k].sum()/np.linalg.norm(z[:,k]),*(v[f==i,k].sum()/np.linalg.norm(v[f==i,k]) for i in [0,1])))
    # Fit conditional logistic models to signed score differences on each training fold.
    sets=[['near'],['units'],['bigrams'],['word'],['kt','chsh','ee','ii','lr','ao','ds'],['units','bigrams','word','near','kt','chsh','ee','ii','lr','ao','ds','length','start','end'],cols]
    output=[]
    for fold_id in [0,1]:
        rules=fit([p for p in paras if split(p)!=fold_id])
        opening_score=np.array([difference(r[2],rules['table']) for r in records])
        def train(v):
            a=v[f!=fold_id]; u=v[f==fold_id]
            s=a.std(axis=0)+1e-7
            a=a/s; u=u/s
            w=np.zeros(a.shape[1])
            for _ in range(10):
                p=1/(1+np.exp(np.clip(a@w,-50,50)))
                w+=np.linalg.solve((a.T*(p*(1-p)))@a+np.eye(len(w))*50,a.T@p-50*w)
            return u@w
        o=opening_score[f==fold_id]
        vals=[o]
        names=['initial']
        for subset in sets:
            y=train(v[:,[cols.index(k) for k in subset]])
            vals.extend([y,o+y]); name=subset[0] if len(subset)==1 else str(len(subset))+' traits'
            names.extend([name,'init+'+name])
        output.extend(zip([i for i,h in zip(ids,f) if h==fold_id],np.array(vals).T))
    summarize(output,names)
if __name__=='__main__':
    examine(samples())
