"""Independent rebuild: own ZL/IT reader, own aligner, own ink measure (green channel, whole box, Otsu), own cleaning."""
import re,json,gzip,csv,os,sys,pickle,difflib
import numpy as np
from PIL import Image
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')+'/'
bx=json.loads(gzip.open(R+'interruptions/boxes.json.gz').read())
mp={r['page']:r for r in csv.DictReader(open(R+'crossings/maps.csv'))}
F={'ZL':'data/raw/zl/ZL3b-n.txt','IT':'replication/IT2a-n.txt'}
def otsu(v):
    h,e=np.histogram(v,64); c=(e[1:]+e[:-1])/2; w=h.cumsum(); m=(h*c).cumsum(); W=w[-1]; M=m[-1]
    with np.errstate(all='ignore'): s=(M*w/W-m)**2/(w*(W-w))
    return c[np.nanargmax(s)]
def ink():
    O={}
    for p in bx:
        f=R+f'data/raw/beinecke_half/{p}.jpg'
        if p not in mp or not os.path.exists(f): continue
        g=np.asarray(Image.open(f).convert('RGB'),float)[:,:,1]; m={k:float(v) for k,v in mp[p].items() if k!='page'}; o=[]
        for w,x,y,ww,h in bx[p]:
            a=m['x0']+x*m['sx'];b=a+ww*m['sx'];c=m['y0']+y*m['sy'];d=c+h*m['sy']
            q=g[max(0,int(c)):int(d)+1,max(0,int(a)):int(b)+1]
            if q.size<200: o.append((a,b,(c+d)/2,None,None)); continue
            t=otsu(q.ravel()); k=q[q<t]; s=np.median(q[q>=t]); core=np.median(k) if k.size>=30 else None
            o.append((a,b,(c+d)/2,None if core is None else float(np.log(s/max(core,1))),float(s)))
        O[p]=o
    return O
C=os.path.join(os.path.dirname(os.path.abspath(__file__)),'own_ink.pkl')
if not os.path.exists(C): pickle.dump(ink(),open(C,'wb'))
INK=pickle.load(open(C,'rb'))
def read(code):
    pages={};cur=None
    for l in open(R+F[code],encoding='utf8',errors='replace'):
        m=re.match(r'<(f\w+)>\s+<!([^>]*)>',l)
        if m:
            v=dict(re.findall(r'\$(\w)=(\S)',m[2])); cur=m[1]; pages[cur]=dict(h=v.get('H','0'),sh=v.get('Q','')+v.get('B',''),sec=v.get('I'),rows=[]); continue
        m=re.match(r'<(f\w+)\.\w+,.(P)\w>\s+(.*)',l) or re.match(r'<(f\w+)\.\w+,.(\w)\w>\s+(.*)',l)
        if not m or m[1] not in pages: continue
        s=m[3]; new='<%>' in s; end='<$>' in s
        s=re.sub(r'<->',' | ',s); s=re.sub(r'<.*?>','',s); s=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',s); s=re.sub(r"[{}']",'',s); s=re.sub(r'@\d+;?','?',s)
        seg=[[w for w in re.split(r'[.,\s]+',t) if w] for t in s.split('|')]
        pages[m[1]]['rows'].append(dict(P=m[2]=='P',new=new,end=end,seg=seg))
    for p in list(pages):
        if p not in INK: del pages[p]; continue
        v=pages[p]; T=[w for r in v['rows'] for s in r['seg'] for w in s]; idx=[None]*len(T)
        for a,b,n in difflib.SequenceMatcher(None,T,[b[0] for b in bx[p]],autojunk=False).get_matching_blocks():
            for i in range(n): idx[a+i]=b+i
        # fill one- to four-word gaps with equal length
        i=0
        while i<len(T):
            if idx[i] is None:
                j=i
                while j<len(T) and idx[j] is None: j+=1
                if i and j<len(T) and j-i<=4 and idx[j]-idx[i-1]==j-i+1:
                    for k in range(i,j): idx[k]=idx[i-1]+k-i+1
                i=j
            else: i+=1
        it=iter(zip(T,idx))
        for r in v['rows']: r['cell']=[[next(it) for _ in s] for s in r['seg']]
    return pages
G='o e a i n y d l r s c h k t p f m g q'.split()
def clean(P,deg=2,pos=False,skin=False,which=3):
    """returns z on each cell: r['z'][segment][word]"""
    X=[];y=[];pg=[];xy=[];ref=[];S=[]
    for p,v in P.items():
        k=0
        for i,r in enumerate(v['rows']):
            k=0 if r['new'] else k+1; nseg=len(r['seg']); L=sum(map(len,r['seg'])); r['k']=k
            r['z']=[[None]*len(s) for s in r['cell']]
            last=i+1==len(v['rows']) or v['rows'][i+1]['new'] or not v['rows'][i+1]['P']
            for a,s in enumerate(r['cell']):
                for b,(w,j) in enumerate(s):
                    if j is None or INK[p][j][which] is None: continue
                    q=INK[p][j]; f=[w.count(c) for c in G]+[len(w),len(w)**2,w[0]=='q',w[-1]=='y']
                    if pos: f+=[k==0,k==1,last,a==0 and b==0,a==nseg-1 and b==len(s)-1,b==0 and a>0,b==len(s)-1 and a<nseg-1,k==0 and a==0 and b==0,(k==0)*(a>0)*(b==0),(k==0)*(a<nseg-1)*(b==len(s)-1)]
                    X.append(f);y.append(q[which]);S.append(q[4]);pg.append(p);xy.append(((q[0]+q[1])/2,q[2]));ref.append((r['z'][a],b))
    X=np.array(X,float);y=np.array(y);pg=np.array(pg);xy=np.array(xy);S=np.array(S)
    if skin: X=np.c_[X,S]
    ps=sorted(set(pg)); B={}
    for p in ps:
        m=np.where(pg==p)[0]
        if len(m)<30: continue
        u=(xy[m]-xy[m].mean(0))/xy[m].std(0); T=np.stack([u[:,0]**i*u[:,1]**j for i in range(deg+1) for j in range(deg+1-i)],1); Q=np.linalg.qr(T)[0]
        X[m]-=Q@(Q.T@X[m]); y[m]-=Q@(Q.T@y[m]); B[p]=m
    al=np.concatenate(list(B.values())); c=np.linalg.lstsq(X[al],y[al],rcond=None)[0]
    for p,m in B.items():
        e=y[m]-X[m]@c; e/=e.std()
        for i,x in zip(m,np.clip(e,-3,3)): ref[i][0][ref[i][1]]=float(x)
    return P
def cor(x):
    x=np.array([t for t in x if None not in t],float); return np.corrcoef(x.T)[0,1] if len(x)>9 else np.nan
def units(P,sec=('H',),hand=None):
    U=[]
    for p,v in P.items():
        if sec and v['sec'] not in sec or hand and v['h'] not in hand: continue
        for i,(r,q) in enumerate(zip(v['rows'],v['rows'][1:])):
            if not(r['P'] and q['P']) or q['new']: continue
            n=len(r['seg'])
            if n<2 or len(q['seg'])!=n: continue          # stricter than the original: same number of pieces
            for s in range(n-1):
                A=(r['z'][s],r['z'][s+1],q['z'][s],q['z'][s+1])
                if all(A): U.append((v['sh'],p,A,n,r['k'],s))
    return U
def sc(U):
    a=[u[2] for u in U]
    gap=cor([(x[0][-1],x[1][0]) for x in a]); turn=cor([(x[1][-1],x[2][0]) for x in a if 1])
    L=cor([(x[0][-1],x[2][0]) for x in a if len(x[0])>1 and len(x[2])>1]); Rr=cor([(x[1][-1],x[3][0]) for x in a if len(x[1])>1 and len(x[3])>1])
    off=cor([(x[0][-1],x[3][0]) for x in a]+[(x[2][-1],x[1][0]) for x in a])
    ends=cor([(x[0][0],x[1][-1]) for x in a if len(x[0])>1 and len(x[1])>1])  # same height, far apart in time; also the right-piece-first link
    return np.array([(gap+turn-L-Rr)/2,gap,turn,L,Rr,off,ends])
def boot(U,n=1500,seed=0):
    g=np.random.default_rng(seed); by={}
    for u in U: by.setdefault(u[0],[]).append(u)
    k=list(by); return np.nanquantile([sc([u for i in g.integers(len(k),size=len(k)) for u in by[k[i]]]) for _ in range(n)],[.025,.975],axis=0)
N='S gap turn left right off ends'.split()
def show(t,U,b=True):
    s=sc(U); q=boot(U) if b else None
    print(f'{t:42s} n{len(U):4d} '+' '.join(f'{n} {x:+.2f}'+(f'[{l:+.2f},{h:+.2f}]' if b else '') for n,x,l,h in zip(N,s,*(q if b else (s,s)))),flush=True)
