"""Face by exact spelling fixed effects. Resample entire sheets, separately for each contrast."""
from measure import *
def group(rows,key):
    g=defaultdict(list)
    for a in rows:g[tuple(a[k] for k in key.split())].append(a)
    return g
def matrix(rows,side,task):
    arr=[]
    for a in rows:
        n=int(a[side+'n']);d=a[side+'dx']
        if task=='pitch':
            x=[float(a['up'])/5]
        elif task=='below':
            if not a['down']:continue
            x=[float(a['down'])/5]
        elif task=='near':
            if n>1 or (n==1 and abs(float(d))>.12):continue
            x=[n]
        else:
            if n>1 or (n==1 and float(d)==0):continue
            if task=='direct':
                if not n:continue
                x=[int(float(d)<0)]
            elif task=='three':
                x=[int(n and float(d)<0),int(n and float(d)>0)]
            else:raise ValueError(task)
        arr.append((a,x))
    return arr
def estimates(lst,fields,task,keys,B=3000):
    g=defaultdict(list)
    m=2 if task=='three' else 1;cnt=[0,0,0];f=len(fields)
    for a,x in lst:
        if any(a[k]=='' for k in fields):continue
        g[tuple(a[k] for k in keys.split())].append((a,x))
    ng=n=0;blocks=defaultdict(lambda:np.zeros((m,m+f)));pages=set()
    for vals in g.values():
        if len(vals)<2 or all(x==vals[0][1] for a,x in vals):continue
        A=np.array([x+[float(a[k]) for k in fields] for a,x in vals],float)
        if task in ['direct','three','near']:
            cnt[0]+=int(sum(A[:,0]));cnt[1]+=int(sum(A[:,1])) if m==2 else 0
        A-=A.mean(0)
        if (A[:,:m]**2).sum()<1.e-10:continue
        v=vals[0][0]
        pages.add(v['page']);ng+=1;n+=len(vals);blocks[v['sheet']]+=A[:,:m].T@A
    if len(blocks)<2:return []
    Z=np.stack(list(blocks.values()));M=Z.sum(0)
    def calculate(M):
        if m==1:
            den=M[...,0,:1]
            return M[...,0,1:]/np.where(den>1.e-9,den,np.nan)
        aa=M[...,0,0:1];ab=M[...,0,1:2];bb=M[...,1,1:2]
        den=aa*bb-ab**2;den=np.where(den>1.e-8,den,np.nan)
        l=(M[...,0,2:]*bb-M[...,1,2:]*ab)/den
        r=(M[...,1,2:]*aa-M[...,0,2:]*ab)/den
        return np.concatenate([l-r,l,r],axis=-1)
    val=calculate(M)
    if np.isnan(val).any():return []
    omit=calculate(M-Z)
    rng=np.random.default_rng(380)
    weights=rng.multinomial(len(Z),[1/len(Z)]*len(Z),size=B)
    boot=calculate((weights@Z.reshape(len(Z),-1)).reshape(B,m,-1))
    lo,hi=np.nanquantile(boot,[.025,.975],axis=0)
    rows=[]
    for j,t in enumerate(val):
        effect=(['lr','left','right'][j//f] if m==2 else task)
        valid=omit[:,j][np.isfinite(omit[:,j])]
        rows.append(dict(effect=effect,outcome=fields[j%f],groups=ng,n=n,first=cnt[0],second=cnt[1] if m==2 else n-cnt[0],
            faces=len(pages),sheets=len(Z),diff=norm(t),lo=norm(lo[j]),hi=norm(hi[j]),
            omit_low=norm(min(valid)) if len(valid) else '',omit_high=norm(max(valid)) if len(valid) else ''))
    return rows
def use(rows,quality):
    if quality=='box':return rows
    if quality=='loose':return [a for a in rows if int(a['usable'])]
    if quality=='review':return [a for a in rows if a.get('review')=='G']
    return [a for a in rows if float(a['quality'])>=float(quality)]
def run(corrected=False):
    sites=read('aligned_sites' if corrected else 'sites');positions=read('positions');out=[]
    box=['gap','word','end']
    ink=['location','roundpos','span','open_space','feet','odiam','lean','high','front','rear','oset']
    def add(v,q,h,side,task,keys,extra=''):
        lst=matrix(v,side,task)
        for fields in [box+([] if q=='box' else ink),['follow']]+([['qpos','q_to_o']] if q!='box' else []):
            est=estimates(lst,fields,task,keys)
            for r in est:out.append(dict(quality=q,hand=h,source=side,task=task,match=keys,subset=extra,**r))
    key='page text'
    for q in ['box','.65','loose','.60','.70']:
        v=use(positions if q=='box' else sites,q)
        for h in ('all','1','2','3','5'):
            z=[a for a in v if h=='all' or a['hand']==h]
            for task in ('direct','three','near','pitch'):
                add(z,q,h,'a_',task,key)
        if q not in ('box','.65','loose'):continue
        for side in ('ref_','far_','plus_','minus_','tip_','o_'):
            if side=='o_' and q=='box':continue
            if side=='tip_' and corrected:continue  # uses earlier photo placement
            for task in (('direct','near') if side=='ref_' else ('direct','three','near')):
                add(v,q,'all',side,task,key)
        for keys in ['page text role','page text rowtype','page text prior','page text col','page text a_kind']:
            for task in ['direct','three','near','pitch'] if 'a_kind' not in keys else ['direct']:
                add(v,q,'all','a_',task,keys)
        for group,fn in [('o',lambda a:a['pre']=='o'),('qo',lambda a:a['pre']=='qo'),
            ('inner',lambda a:a['role']=='inside' and a['rowtype']=='line'),
            ('q',lambda a:a['a_kind']!='y'),('y',lambda a:a['a_kind']!='q'),
            ('tight',lambda a:float(a['up'])<32),('wide',lambda a:float(a['up'])>=32),
            ('paired',lambda a:bool(a['down']))]:
            z=[a for a in v if fn(a)]
            for task in (('pitch','below') if group=='paired' else ('direct','three','near')):
                add(z,q,'all','a_',task,key,group)
    save('aligned_tests' if corrected else 'tests',out)
if __name__=='__main__':run('--corrected' in sys.argv)
