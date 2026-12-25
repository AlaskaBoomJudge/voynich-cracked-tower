import re,sys,numpy as np
from functools import lru_cache
from collections import defaultdict
F=sys.argv[1]
def parse(comma='split',keepall=False,merge=False):
    out=[];page=None;H={}
    for l in open(F,encoding='utf8'):
        m=re.match(r'<(f\w+)>\s*(.*)',l)
        if m:
            page=m[1];H=dict(re.findall(r'\$(\w)=(\S)',m[2]));continue
        m=re.match(r'<(f\w+)\.(\w+),(.)(..)>\s*(.*)',l)
        if not m or m[4][0]!='P':continue
        t=m[5].strip()
        h=re.search(r'<@H=(.)>',t)
        if h:H['H']=h[1]
        t=re.sub(r'<![^>]*>','',t);t=re.sub(r'<@[^>]*>','',t)
        t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t)
        t=t.replace('<%>','').replace('<$>','').replace('{','').replace('}','').replace("'",'')
        t=re.sub(r'@(\d+);',lambda k:chr(0x4000+int(k[1])),t)
        t=re.sub(r'<[-~]>','|',t)
        t=t.replace(',','.' if comma=='split' else '')
        W=[];G=[];E=[]
        segs=t.split('|')
        for si,s in enumerate(segs):
            ws=[w for w in s.split('.') if w]
            for wi,w in enumerate(ws):
                b=(si>0 and wi==0) or (si<len(segs)-1 and wi==len(ws)-1)
                if merge:
                    for a,c in (('cth','T'),('ckh','K'),('cph','P'),('cfh','F'),('ch','C'),('sh','S'),('iiin','M'),('iin','N'),('in','I'),('ee','E')):w=w.replace(a,c)
                W.append(w);G.append(si);E.append(not b)
        if not W:continue
        E[0]=E[-1]=False
        if keepall:E=[True]*len(W)
        E=[e and '?' not in w for e,w in zip(E,W)]
        out.append(dict(page=page,no=m[2],W=W,G=G,E=E,L=H.get('L','-'),H=H.get('H','-'),I=H.get('I','-')))
    return out
@lru_cache(None)
def lik(a,b):
    if a==b:return 1.
    if a>b:return lik(b,a)
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1):q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return 1-p[-1]/max(len(a),len(b))
def pairs(lines,f=lik,pf=None,seg=False,close=False):
    """rows: page idx, line idx, distance, value, dev from line mean"""
    R=[];pg={}
    for li,L in enumerate(lines):
        ix=[i for i,e in enumerate(L['E']) if e]
        r=[];W=L['W'];pi=pg.setdefault(L['page'],len(pg))
        for x in range(len(ix)):
            for y in range(x+1,len(ix)):
                i,j=ix[x],ix[y]
                if seg and L['G'][i]!=L['G'][j]:continue
                if pf and not pf(W[i],W[j]):continue
                r.append((y-x if close else j-i,f(W[i],W[j])))
        if len(r)<2:continue
        m=sum(v for _,v in r)/len(r)
        R+=[(pi,li,d,v,v-m) for d,v in r]
    return np.array(R)
rng=np.random.default_rng(1)
def summ(R,B=2000,ds=range(1,7)):
    P=int(R[:,0].max())+1;w=rng.multinomial(P,[1/P]*P,size=B);o=[]
    for d in ds:
        k=R[:,2]==d;p=R[k,0].astype(int)
        s=np.bincount(p,R[k,4],P);n=np.bincount(p,minlength=P)
        b=(w@s)/np.maximum(w@n,1)*100
        o.append((s.sum()/n.sum()*100 if n.sum() else np.nan,*np.percentile(b,[2.5,97.5]),b.std(),int(n.sum())))
    return o
def show(name,R,ds=range(1,7)):
    print(f'{name:34s}','  '.join(f'd{d}:{m:+.2f}[{a:+.2f},{b:+.2f}]' for d,(m,a,b,s,n) in zip(ds,summ(R,ds=ds))),' n12=',int((R[:,2]==1).sum()),int((R[:,2]==2).sum()),' mean',round(R[:,3].mean()*100,2),flush=True)
