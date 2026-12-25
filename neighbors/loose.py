"""Stress-test resumption and closing counts when a short mark gets its own space."""
from retouch import *
B=('ch','sh');M=('dch','dsh','sch','ssh','ych','ysh')
def alternatives(ts,i,loose):
    w=ts[i]
    if w.startswith(B):return 'plain'
    if w.startswith(M):return w[0]
    if loose and w in ('d','s','y') and i+1<len(ts) and ts[i+1].startswith(B):return w
    return ''
def sec(code,join,loose):
    ps=paragraphs(records(code));body=rawbody(code)
    pages={r.page for p in ps for r in p if '<->' in body[loc(r)]}
    c=defaultdict(Counter);pairs=defaultdict(Counter)
    for p in ps:
        if p[0].page not in pages:continue
        for n,r in enumerate(p):
            ss=segments(body[loc(r)],join)
            for j,ts in enumerate(ss):
                for i,w in enumerate(ts):
                    tag='mid' if i else 'resume' if j else 'opening' if n==0 else 'wrap'
                    if not ok(w):continue
                    z=alternatives(ts,i,loose)
                    if z:
                        if not (loose and i>0 and ts[i-1] in ('s','y','d') and z=='plain'):c[tag][z]+=1
                    role='mid' if i<len(ts)-1 else 'gap' if j<len(ss)-1 else 'wrap'
                    if w.endswith(('ry','sy','ly')):pairs[role][1]+=1
                    elif w.endswith(('r','l','s')):
                        if loose and i+1<len(ts) and ts[i+1]=='y':
                            t='mid' if i+2<len(ts) else 'gap' if j<len(ss)-1 else 'wrap'
                            pairs[t][1]+=1
                        else:pairs[role][0]+=1
    print(code,'join',join,'loose',loose)
    for tag in ('mid','resume','wrap'):
        cnt=c[tag];print(tag,dict(cnt),'prefixed %.2f%%'%(100*(1-cnt['plain']/cnt.total())))
    print('closing mid/gap/wrap + final',*['%d/%d'%(pairs[k][1],pairs[k].total()) for k in ('mid','gap','wrap')])
    ds=study(code,join);out=defaultdict(list)
    controls=defaultdict(list)
    for d in ds:
        if d['g']==0:controls[d['page'],d['slot']].append(d)
    for d in ds:
        if d['g']!=1:continue
        peers=[c for c in controls[d['page'],d['slot']] if abs(c['n']-d['n'])<=2]
        if not peers:continue
        a,b=segments(body[d['page'],d['locus']],join)
        v=alternatives(b,0,loose)
        P=[]
        for q in peers:
            ts=segments(body[q['page'],q['locus']],join)[0]
            Z={alternatives(ts,i,loose) for i in range(1,len(ts))}
            P.append([bool(Z&{'d','s','y'}),'d' in Z])
        out[d['page']].append(np.r_[[v in ('d','s','y'),v=='d'],np.mean(P,0)])
    E=np.array([np.r_[len(v),np.sum(v,0)] for v in out.values()])
    boot=E[np.random.default_rng(222).integers(0,len(E),(5000,len(E)))].sum(1)
    print('sites',int(sum(E[:,0])),'observed any/d, control maximum any/d %',np.round(100*E[:,1:].sum(0)/E[:,0].sum(),2))
    print('excess any and d pp intervals',np.round(np.percentile(100*(boot[:,1:3]-boot[:,3:])/boot[:,0,None],[2.5,97.5],0).T,2))
if __name__=='__main__':
    for code,join in [('ZL',False),('ZL',True),('IT',False),('RF',False)]:
        for loose in (False,True):sec(code,join,loose)
