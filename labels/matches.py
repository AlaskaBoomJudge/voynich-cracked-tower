"""Pair labels with running text, keeping all groups on each panel intact."""
from panels import *
def blocks():
    groups=[];discard=[]
    for p,rr in panels('P').items():
        runs=[(k,list(g)) for k,g in itertools.groupby(rr,lambda r:r.kind)]
        page=[]
        for i,(k,ll) in enumerate(runs):
            if k!='L':continue
            if i+1<len(runs) and runs[i+1][0]=='P':
                cc=[r for r in runs[i+1][1] if r.subkind=='0']
                if cc:page.append((ll,cc));continue
            discard+=ll
        if len(page)>1:groups.append(page)
        else:discard.extend(l for ll,_ in page for l in ll)
    print('within pharma',len(groups),'panels',sum(map(len,groups)),'blocks',sum(len(l) for g in groups for l,c in g),'labels',len(discard),'excluded')
    return groups
def pages(sec,byquire=False):
    groups=defaultdict(list)
    for p,rr in panels(sec).items():
        ll=[r for r in rr if r.kind=='L']
        cc=[r for r in rr if r.kind=='C' or (r.kind=='P' and r.subkind in ('0','1'))]
        if ll and cc:groups[rr[0].quire if byquire else 'all'].append((ll,cc))
    return [x for x in groups.values() if len(x)>1]
def grams(w):
    u=('^',*units(w),'$')
    return [u[i:i+3] for i in range(len(u)-2)]
def bag(ws):
    return Counter(k for w in ws for k in grams(w))
def vcos(a,b):
    norm=lambda x:math.sqrt(sum(v*v for v in x.values())) or 1.
    return sum(v*b[k] for k,v in a.items())/(norm(a)*norm(b))
def comp(a,b):
    raw=set(b);edited=set(map(norm,b));sub=set(k for w in b for k in grams(w))
    return [sum(w in raw for w in a),sum(norm(w) in edited for w in a),
            sum(w in raw and len(units(w))>=4 for w in a),
            sum(k in sub for w in a for k in grams(w)),vcos(bag(a),bag(b))]
def run(what,groups,mode='token',label=None,write=False):
    total=np.zeros(5);rng=np.random.default_rng(923);sims=np.zeros((49999,5))
    labtokens=0;hits=[]
    for page in groups:
        labels=[list(clean([l for l in ls if not label or l.subkind==label],mode)) for ls,_ in page]
        target=[list(clean(cc,'joined' if mode=='joined' else 'token')) for _,cc in page]
        n=len(labels);labtokens+=sum(map(len,labels))
        if write:
            for (ls,cc),a,b in zip(page,labels,target):
                for w in a:
                    for v in sorted(set(b)):
                        if norm(w)==norm(v):
                            hits.append([what,ls[0].page,ls[0].locus,ls[-1].locus,cc[0].locus,cc[-1].locus,w,v,'exact' if w==v else 'prefix'])
        M=np.array([[comp(a,b) for b in target] for a in labels])
        idx=np.arange(n);total+=M[idx,idx].sum(0)
        perms=rng.random((len(sims),n)).argsort(axis=1)
        sims+=M[idx,perms].sum(1)
    if write:
        with (out/(what+'.csv')).open('w',newline='') as f:
            wr=csv.writer(f);wr.writerow(['test','page','label_start','label_stop','text_start','text_stop','label_word','text_word','match']);wr.writerows(hits)
    print(what,mode,label or 'all','labels(tokens)',labtokens,'strata',list(map(len,groups)))
    for desc,obs,dist in zip(('raw','norm','raw4+','grams','cos'),total,sims.T):
        print(' ',desc,round(float(obs),4),'avg',round(float(dist.mean()),4),'95%',*[round(float(x),3) for x in np.quantile(dist,[.025,.975])],
              'p>=',round((1+int(sum(dist>=obs-1e-9)))/50000,5),'p<=',round((1+int(sum(dist<=obs+1e-9)))/50000,5))
if __name__=='__main__':
    gs=blocks()
    for m in ('token','joined','concat'):run('rows',gs,m,write=m=='token')
    for l in 'fc':run('rows',gs,label=l)
    for sec in 'PZB':
        g=pages(sec)
        if not g:continue
        run(sec+'pages',g,write=True);run(sec+'pages',g,'concat')
        g=pages(sec,True)
        if len(g)>1:run(sec+'quire',g)
