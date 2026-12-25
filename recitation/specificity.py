"""Check apparent Latin transitions against nonlinguistic output and cross-hand reuse."""
from vowels import *
from learn import learn,item
import subprocess,json
def generate(reps):
    config={'reps':reps}
    for h in '123':
        config[h]={'models':[learn(list(rows(h,half=1-b))) for b in (0,1)],
                   'items':[[fold[r.page],item(r,g,f)] for r,g,f in rows(h)]}
    proc=subprocess.run(['node',str(base/'foils.cjs')],input=json.dumps(config),check=True,text=True,stdout=subprocess.PIPE)
    out=defaultdict(list)
    for line in proc.stdout.splitlines():out[line[0]].append(np.array([letters.index(c) for c in line[1:]]))
    return out
def profile(x,e,g):
    m=counts(x,e);f=np.bincount(x,minlength=5);p=f/f.sum()
    return centered(x,e,g),p
def conditional(w,source):
    # Reweight a Latin transition matrix to have the target proportions for both ends.
    # All 120 mappings use the same target counts. This deliberately forgives marginal mismatches.
    m=counts(*source[:2]);left=m.sum(1);right=m.sum(0)
    start=2.**w.reshape(-1,5,5)
    for i in range(60):
        start*=left[None,:,None]/start.sum(2)[:,:,None]
        start*=right[None,None,:]/start.sum(1)[:,None,:]
    iid=np.outer(left,right)/m.sum()
    return (np.log2(start/iid)*m).sum((1,2))/m.sum()
def run(reps=80):
    foil=generate(reps);books={b:vowel_stream(b) for b in ['Pliny','Caesar']}
    ref={h:extract(get_layout(h)) for h in '123'}
    print('Y fractions, highest Latin fractions')
    for h,(x,e,g) in ref.items():print(h,round(np.mean(x==2),4),len(e))
    for b,x in books.items():print(b,round(max(np.bincount(x))/len(x),4))
    report=[]
    for b,other in [('Pliny','Caesar'),('Caesar','Pliny')]:
        scores={};src=books[other];w=variants(table(books[b]))
        print('reference',b,'positive',other)
        for h,(x,e,g) in ref.items():
            a=src[:len(x)];obs=w@centered(x,e,g);scores[h]=obs;real=obs.max()
            nmat=np.array([centered(z,e,g) for z in foil[h]])@w.T
            null=nmat.max(1)
            assert len(null)==reps
            hit=conditional(w,(x,e));pos=conditional(w,(a,e))
            print(h,'max score %.5f, free median %.5f, free >= %d/%d, best adjusted vs independent %.5f, positive %.5f'%(real,np.median(null),sum(null>=real),len(null),hit.max(),pos.max()))
            print(' free 5-95%',np.round(np.quantile(null,[.05,.95]),5),'same score reversed %.5f'%((variants(table(books[b]).T)@centered(x,e,g)).max()))
            report.append([b,h,real,np.median(null),sum(null>=real),len(null),hit.max(),pos.max()])
        print('transfer of best maps. Rows=train, columns=applied to 1,2,3')
        for h in ref:
            print(h,''.join(letters[j] for j in perms[scores[h].argmax()]),np.round([s[scores[h].argmax()] for s in scores.values()],5))
        pooled=sum(scores.values())
        print('pooled map',''.join(letters[j] for j in perms[pooled.argmax()]),np.round([s[pooled.argmax()] for s in scores.values()],5))
    with (base/'specificity.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('source hand best free_median free_ge samples adjusted_best positive_best'.split());wr.writerows(report)
if __name__=='__main__':run()
