"""Two folds of whole sheets. Infer memory odds on interior known forms only."""
import sys,json,math,random,csv
from pathlib import Path
from functools import lru_cache
from collections import Counter,defaultdict
import numpy as np
from scipy.optimize import minimize
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'changes'))
from moves import stream,core,groups,units,norm,edit,small,codeof
HANDS=('1','2','3')
MODES=dict(plain=[],word=[2],opening=[0],remainder=[1],parts=[0,1],combined=[0,1,2])
R=('open','line','resume','second','inside','stop','end')
E=('-','y','r','l','s','n','o','other','single_y')
def corpus(c='ZL',j=False):
    return [w for w in stream(c,j) if w.hand in HANDS]
def final(w):
    return '-' if not w else 'single_y' if w=='y' else w[-1] if w[-1] in E else 'other'
@lru_cache(None)
def split(c):
    h=units(c)[0]
    return h,c[len(h):],c
def hist(p):
    return 1 if p==1 else 2 if p==2 else 3
def pack(x):return json.dumps(x,separators=(',',':'),ensure_ascii=True)
def common(h):
    return 'G' if h in ('k','t','p','f') else 'B' if h in ('ch','sh') else h if h in ('a','o') else '-'
def build(ws):
    """Factor the base probability into opening, remainder and surface."""
    assert len({w.hand for w in ws})==1
    cts=Counter(core(w.text) for w in ws);forms=sorted(cts);N=len(forms)
    heads,rests,_=zip(*[split(c) for c in forms])
    A=defaultdict(Counter)
    B=defaultdict(Counter)
    surface=defaultdict(Counter);char=defaultdict(Counter)
    for i,w in enumerate(ws):
        role=w.role
        prev=final(ws[i-1].text) if w.before=='plain' else '-'
        raw=w.text;c=core(raw);h,r,_=split(c)
        tail=role if role in ('end','stop') else 'normal'
        for context in ['*',role,role+'/'+prev]:A[context][h]+=1
        B[tail][c]+=1
        add=raw[:len(raw)-len(norm(raw,4))]
        drop='y' if norm(raw,4)!=c else ''
        assert add+c+drop==raw
        f=common(h)
        if f!='-':
            for key in [f,f+'/'+role,f+'/'+role+'/'+prev]:surface[key][add]+=1
        if c.endswith(('r','l','s')):
            for key in ['Y','Y/'+tail,'Y/'+tail+'/'+c[-1]]:surface[key][drop]+=1
        seq=units(c)
        for a,b,d in zip(('~',*seq),seq,(*seq[1:],'$')):
            char[b][d]+=1;char[a+'/'+b][d]+=1
    # Reduce each side to conditional frequencies. The exported counts use the same formula in JS.
    ih={x:i for i,x in enumerate(sorted(set(heads)))}
    hi=np.array([ih[h] for h in heads]);nh=len(ih)
    total=np.array([cts[c] for c in forms],float)
    base=total/np.bincount(hi,weights=total)[hi]
    def shrink(cnt,prior,mass):
        a=np.array([cnt[k] for k in ih])
        return (a+mass*prior)/(a.sum()+mass)
    ah=np.array([A['*'][k] for k in ih])/len(ws)
    rb={}
    for tail in ('end','stop','normal'):
        b=np.array([B[tail][c] for c in forms])
        rb[tail]=(b+10*base)/(np.bincount(hi,weights=b)[hi]+10)
    table={}
    for role in R:
        tail=role if role in ('end','stop') else 'normal'
        pa=shrink(A[role],ah,18)
        for last in E:
            key=role+'/'+last
            table[key]=shrink(A[key],pa,24)[hi]*rb[tail]
            assert abs(table[key].sum()-1)<1.e-9
    def simple(dicts):return {k:sorted(q.items()) for k,q in dicts.items()}
    raw=dict(forms=[[c,h,cts[c],B['end'][c],B['stop'][c]] for c,h in zip(forms,heads)],heads=simple(A),
             surface=simple(surface),char=simple(char),escape=sum(q==1 for q in cts.values())/len(ws))
    return dict(raw=raw,table=table,idx={c:i for i,c in enumerate(forms)},forms=forms,
                parts=[np.unique(x,return_inverse=True) for x in (heads,rests,forms)])
def assignments(windows,model,source='local'):
    """A code of i + 4*j + 16*k is the last matching distance of each component."""
    ix=[{s:i for i,s in enumerate(names)} for names,rows in model['parts']]
    reverse=[ids for names,ids in model['parts']]
    scratch=[np.zeros(len(names),np.int16) for names,ids in model['parts']]
    for window in windows:
        for pos,w in enumerate(window):
            if w.before!='plain':continue
            actual=model['idx'].get(core(w.text))
            if actual is None:continue
            key=w.role+'/'+final(window[pos-1].text)
            base=model['table'][key]
            for s in scratch:s.fill(0)
            back=pos-1;age=0
            while back>=0:
                v=window[back]
                if source=='local' and v.segment!=w.segment:break
                if source=='older' and v.line==w.line:back-=1;continue
                if source=='older' and age>=8:break
                age+=1
                for j,name in enumerate(split(core(v.text))):
                    if not name:continue
                    n=ix[j].get(name)
                    if n is not None and not scratch[j][n]:scratch[j][n]=hist(age)
                back-=1
            if not age:continue
            code=scratch[0][reverse[0]]+4*scratch[1][reverse[1]]+16*scratch[2][reverse[2]]
            yield w,code[actual],np.bincount(code,weights=base,minlength=64)
def arrays(ws,model,source='local'):
    windows=groups(ws,'segment' if source=='local' else 'page')
    w,obs,P=zip(*assignments(windows,model,source))
    return list(w),np.array(obs),np.stack(P)
def design():
    a=np.arange(64)
    return np.column_stack([((a//(4**j))%4==i).astype(float) for j in range(3) for i in (1,2,3)])
D=design()
def fit(obs,P,modes=MODES):
    result={}
    for name,feat in modes.items():
        keep=[j*3+k for j in feat for k in range(3)]
        z=D[:,keep];target=z.T@np.bincount(obs,minlength=64)
        def loss(b):
            a=np.exp(z@b);m=P@a
            return np.log(m).sum()-target@b+2*b@b,z.T@(a*(P.T@(1/m)))-target+4*b
        v=np.zeros(9)
        if keep:
            opt=minimize(loss,np.zeros(len(keep)),method='L-BFGS-B',jac=True,options={'ftol':1.e-12})
            assert opt.success
            v[keep]=opt.x
        result[name]=v
    return result
def data_by_hand(ws):
    return {h:[w for w in ws if w.hand==h] for h in HANDS}
def internal(ws,source='local'):
    lst=[]
    for h,subset in data_by_hand(ws).items():
        sheets=list(dict.fromkeys(w.sheet for w in subset))
        random.Random(245).shuffle(sheets)
        fold={p:i%min(4,len(sheets)) for i,p in enumerate(sheets)}
        for k in sorted(set(fold.values())):
            tr=[w for w in subset if fold[w.sheet]!=k];val=[w for w in subset if fold[w.sheet]==k]
            assert tr and val
            lst.append(arrays(val,build(tr),source))
    return sum([x[0] for x in lst],[]),np.concatenate([x[1] for x in lst]),np.vstack([x[2] for x in lst])
def gain(obs,P,weights):
    z=D@np.stack(list(weights.values())).T
    return (z[obs]-np.log(P@np.exp(z)))/math.log(2)
def intervals(w,g,titles):
    index={};sid=np.array([index.setdefault(x.sheet,len(index)) for x in w])
    n=len(index);wt=np.random.default_rng(2475).multinomial(n,np.full(n,1/n),size=4999)
    den=wt@np.bincount(sid)
    for i,title in enumerate(titles):
        z=g[:,i]*1000
        ci=np.percentile(wt@np.bincount(sid,weights=z)/den,[2.5,97.5])
        hand=[round(float(z[[x.hand==h for x in w]].mean()),2) for h in HANDS]
        print('%-22s %7.3f [%7.3f,%7.3f]'%(title,z.mean(),*ci),hand)
def train(c='ZL',j=False,source='local',export=False):
    ws=corpus(c,j)
    jobs={};records=[];observed=[]
    print(c,j,source,'words',len(ws),'ordinary',sum(w.before=='plain' for w in ws),flush=True)
    for test in (0,1):
        tr=[w for w in ws if w.half!=test];te=[w for w in ws if w.half==test]
        assert not {w.sheet for w in tr}&{w.sheet for w in te}
        iw,io,iP=internal(tr,source)
        weights=fit(io,iP)
        print('test half',test,'internal n',len(iw),'multipliers at distance 1, 2, 3+')
        for name,b in weights.items():
            if name in ('word','parts','combined'):print(name,np.exp(b).round(3))
        for h,ts in data_by_hand(te).items():
            base=build([w for w in tr if w.hand==h])
            w,o,P=arrays(ts,base,source)
            z=gain(o,P,weights)
            observed+=list(zip(w,z))
            # The transfer control excludes even the remaining sheets of this hand.
            other=np.array([u.hand!=h for u in iw])
            transfer=gain(o,P,fit(io[other],iP[other],{'combined':[0,1,2]}))
            records+=list(zip(w,np.column_stack([z,transfer,z[:,4]-z[:,1],z[:,5]-z[:,4],z[:,5]-z[:,1]])))
            if export:
                tag=h+str(test)
                jobs[tag]=dict(model=base['raw'],params={k:v.tolist() for k,v in weights.items()},
                   layout=[[x.role for x in row] for row in groups(ts,'line')])
                print(tag,'escape %.3f unknown %.3f'%(base['raw']['escape'],np.mean([core(x.text) not in base['idx'] for x in ts])))
    titles=list(MODES)+['transfer','parts-word','combined-parts','combined-word']
    w,g=zip(*records);g=np.stack(g)
    print('eligible',len(w))
    intervals(w,g,titles)
    if export:
        (ROOT/'jobs.json').write_text(pack(jobs),encoding='ascii')
        with (ROOT/'gains.csv').open('w',newline='') as f:
            wr=csv.writer(f);wr.writerow(['where','hand','half',*titles])
            for x,v in records:wr.writerow([x.where(),x.hand,x.half,*v.round(8)])
    return records
if __name__=='__main__':
    train(export=True)
    for c,j in [('ZL',True),('IT',False),('RF',False)]:train(c,j)
