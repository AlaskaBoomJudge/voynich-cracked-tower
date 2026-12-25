"""One-step forecasts for the four starts. No information from the target
other than that it belongs to the four-way stream. Inputs are past choices."""
from tracks import *
from choice import predict,design
def inputs(groups):
    for pid,g in groups.items():
        line=None
        for a,x in g:
            if x.r.locus!=line:
                line=x.r.locus;last=['',''];hist=[]
            if x.prev and end(x.prev) in ('y','n','l','r'):
                z=end(x.prev);j=int(z!='y');guess=last[j] or HEADS[2*j]
                alt=HEADS[2*j+1] if last[j]==HEADS[2*j] else HEADS[2*j]
                yield x,a,z,j,guess,alt,tuple(last),hist[-1] if hist else ''
            last[int(a in HEADS[2:])]=a;hist.append(a)
def task(ds,target):
    out=[]
    for x,a,z,j,g,alt,last,prev in ds:
        feats={'context':{'s'+x.r.section:1,'h'+x.r.hand:1,'p'+x.pos:1},
               'end':{'end'+z:1},'one':{'prev'+prev:1},
               'own':{'own'+last[target]:1} if target<2 else {}}
        out.append((x.half,x.sheet,None,None,feats))
    return out
def run(streams,save=False):
    ds=list(inputs(streams['wide']))
    print('n',len(ds),'starts',Counter(a for x,a,*_ in ds))
    print('prior ending, eligible, family, fixed member, repeat if known, avoid if known')
    for key in ['all','y','n','l','r']:
        sub=[z for z in ds if key=='all' or z[2]==key]
        print(key,len(sub),np.sum([[int((a in HEADS[2:])==j),int(a==HEADS[2*j]),int(a==g),int(a==alt)] for x,a,z,j,g,alt,last,prev in sub],axis=0))
    y=np.array([HEADS.index(r[1]) for r in ds]);h=np.array([r[0].half for r in ds])
    detail={}
    # First choose a family. Then choose one of the two forms within it.
    for target in (2,0,1):
        parts=task(ds,target)
        for name in ('context','edge','recent','two','combined'):
            names=['context']+([] if name=='context' else ['end'])
            if name in ['recent','combined'] or (name=='two' and target==2):names+=['one']
            if target!=2 and name in ['two','combined']:names+=['own']
            z=design(parts,names)
            mask=np.ones(len(ds),bool) if target==2 else y//2==target
            answer=y//2 if target==2 else y%2
            probs=np.zeros(len(ds))
            for k in (0,1):
                ix=(h!=k)&mask
                use=np.count_nonzero(z[ix],axis=0)>=8
                # Fit only eligible rows and apply to every possible row of held-out half.
                keep=ix|(h==k)
                probs[h==k]=predict(z[keep][:,use],answer[keep],h[keep]==k)
            detail[name,target]=probs
    estimates={}
    for name in ('context','edge','recent','two','combined'):
        f,t,s=(detail[name,j] for j in (2,0,1))
        p=np.stack([(1-f)*(1-t),(1-f)*t,f*(1-s),f*s],axis=1)
        assert np.allclose(p.sum(1),1)
        estimates[name]=p
        loss=-np.log2(p[np.arange(len(y)),y]);correct=np.argmax(p,axis=1)==y
        if name=='recent':ref=loss
        print(name,'accuracy, bits and bits by half',round(100*correct.mean(),3),round(loss.mean(),5),*[round(loss[h==k].mean(),5) for k in (0,1)])
        if name=='combined':print('combined vs recent gain',round((ref-loss).mean(),5))
    if save:
        with (folder/'quick.csv').open('w',newline='',encoding='utf8') as f:
            wr=csv.writer(f);wr.writerow(['position','hand','half','before','prior_KT','prior_chsh','word','actual','fixed','reuse','avoid','P_k','P_t','P_ch','P_sh'])
            for (x,a,z,j,g,alt,last,prev),p in zip(ds,estimates['combined']):
                wr.writerow([where(x),x.r.hand,x.half,x.prev,*last,x.w,a,HEADS[2*j],g,alt,*p.round(6)])
if __name__=='__main__':
    run(build(),True)
    print('joined')
    run(build(True))
