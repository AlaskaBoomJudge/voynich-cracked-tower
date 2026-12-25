"""Test competing explanations of optional initials, keeping the rest of each word visible."""
from boundaries import *
from choice import design,predict
from rules import matched as matching
def matched(records):
    # The shared estimator ignores bootstrap samples without a matched stratum.
    with np.errstate(invalid='ignore'):
        matching(records)
families={'d':'a','q':'o','y':'ktpf','o':'ktpf'}

def items(ds,p):
    g=families[p]
    for v,j,a,b in ds:
        tag=int(b.startswith(p))
        root=b[tag:]
        if root and root[0] in g:yield v,j,a,root,tag

def forecast(xs,d,p,save):
    data=list(items(d,p))
    # Internal glyph contacts learned solely from training sheets.
    inside=[Counter((x,y) for v in xs if v.half!=h for w in v.t if ok(w) for x,y in zip(units(w),units(w)[1:])) for h in (0,1)]
    y=np.array([c for v,j,a,b,c in data])
    foldno=np.array([v.half for v,j,a,b,c in data])
    print('family',p,len(y),y.sum())
    for key in 'ylnrsodm':
        z=[c for v,j,a,b,c in data if end(a)==key]
        if z:print(key,sum(z),len(z),round(np.mean(z)*100,1),end=' | ')
    print()
    keys=['context','clash','frequency','ending','lag','joint']
    preds={k:np.zeros(len(y)) for k in keys}
    for h in (0,1):
        test=foldno==h
        ic=inside[h]; totals=Counter()
        for (x,z),n in ic.items():totals[x]+=n
        features=[]
        for v,j,a,b,c in data:
            x=end(a);z=start(b)
            baseline={'hand'+v.r.hand:1,'var'+v.r.language:1,'sec'+v.r.section:1,'pos'+str(min(j,5)):1,
                'spelling'+b:1,'beg'+str(units(b)[:2]):1,'end'+end(b):1,'size'+str(min(6,len(units(b)))):.5}
            info={'context':baseline,'ending':{x:1},
                  'clash':{'flag':1. if x in tuple('oy' if p in 'dq' else 'nrdsm') else 0.},
                  'frequency':{'surprise':-np.log2((ic[x,z]+.5)/(totals[x]+16))/4},
                  'lag':{end(v.t[j-2]) if j>=2 and ok(v.t[j-2]) else 'none':1},
                  'joint':{'head'+start(a):1,'pair'+start(a)+x:.65,'hand'+v.r.hand+x:.65}}
            features.append((0,None,None,c,info))
        for name in keys:
            names=['context']+([] if name=='context' else ['ending','joint'] if name=='joint' else [name])
            mat=design(features,names)
            keep=(np.count_nonzero(mat[~test],axis=0)>=5)
            preds[name][test]=predict(mat[:,keep],y,test)
    losses={k:-np.log2(np.where(y,pr,1-pr)) for k,pr in preds.items()}
    for name in keys:
        gain=losses['context']-losses[name]
        print(name,'acc %.4f bits %.4f gain %.4f by fold %.4f %.4f'%(np.mean((preds[name]>.5)==y),losses[name].mean(),gain.mean(),*[gain[foldno==i].mean() for i in (0,1)]))
    if save:
        for k,(v,j,a,b,c) in enumerate(data):
            save.writerow([v.r.page,v.r.locus,j+1,v.r.hand,v.half,p,a,b,c,*[round(preds[m][k],6) for m in keys]])

def fixed(ds):
    # No training. Predict d and q after y, bare after r/s.
    for p in 'dq':
        d=[z for z in items(ds,p) if end(z[2]) in ('r','s','y') and z[2]!='y']
        def tally(d):
            print('n/correct/majority',len(d),sum((end(a)=='y')==c for v,j,a,b,c in d),max(sum(z[-1] for z in d),sum(not z[-1] for z in d)))
        print(p,end=' ');tally(d)
        for key,part in [('word2',[z for z in d if z[1]==1]),('later',[z for z in d if z[1]>1])]+[(h,[z for z in d if z[0].r.hand==h]) for h in '123']:
            print(key,end=' ');tally(part)
        if len(d)>500:
            print('matched hand and exact remainder, r/s vs y')
            matched((v,(v.r.hand,b),end(a)=='y',c) for v,j,a,b,c in d)
            print('matched paragraph and exact remainder')
            matched((v,(v.pid,b),end(a)=='y',c) for v,j,a,b,c in d)
    for root in ('aiin','ain','ar','al','ol','okain','okeey'):
        d=[(end(a),c) for v,j,a,b,c in items(ds,'d' if root[0]=='a' else 'q') if b==root]
        print(root,'prefixed/all',*['%s %d/%d'%(x,sum(c for z,c in d if z==x),sum(z==x for z,c in d)) for x in 'yrsln'])
if __name__=='__main__':
    xs=rows();d=list(links(xs))
    with (dest/'restorations.csv').open('w',newline='',encoding='utf8') as f:
        wr=csv.writer(f)
        wr.writerow(['page','locus','word_no','hand','test_half','prefix','previous','remainder','present','p_context','p_clash','p_frequency','p_ending','p_lag','p_joint'])
        for p in families:forecast(xs,d,p,wr)
    print('main');fixed(d)
    print('strict');fixed(list(links(xs,True)))
    print('joined');zs=rows(merge=True);fixed(list(links(zs)))
    print('short');fixed(list(links(rows(group='short',minimum=4,clean=3))))
