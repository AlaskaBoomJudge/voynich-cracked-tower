"""Build the three coded decks: one strip per sheet, its four plants in random order. python build.py KEYDIR   The key goes to KEYDIR only."""
import sys,os,json,random,shutil,pickle
import common as M,numpy as np
from PIL import Image
K=sys.argv[1];OUT=M.H+'/decks';HT=900;g=70;W=1990;rng=random.SystemRandom()
R=pickle.load(open(K+'/pages.pkl','rb'));T=max(sum(R[p]['line'].shape[1] for p in s['pages'] if R[p])+g*5 for s in M.SH);Z=min(1,W/T)
def strip(vs):
    """all strips have one size and one scale; the free width is shared out between the plants"""
    gap=(T-sum(v.shape[1] for v in vs))/(len(vs)+1);a=np.full((HT+80,T),255,np.uint8);x=gap
    for v in vs:a[40:40+HT,round(x):round(x)+v.shape[1]]=v;x+=v.shape[1]+gap
    return np.asarray(Image.fromarray(a).resize((round(T*Z),round((HT+80)*Z)),Image.LANCZOS))
def tiles(vs,q=HT//12):
    o=[]
    for v in vs:
        w=np.full((HT,-(-v.shape[1]//q)*q),255,np.uint8);d=(-v.shape[1]%q)//2;w[:,d:d+v.shape[1]]=v
        o+=[t for y in range(0,HT,q) for x in range(0,w.shape[1],q) if ((t:=w[y:y+q,x:x+q])<128).sum()>30]
    return o
def chop(t,rows,cols=26,q=HT//12):
    a=np.full((rows*q,cols*q),255,np.uint8)
    for v,c in zip(t,rng.sample(range(rows*cols),len(t))):y,x=divmod(c,cols);a[y*q:y*q+q,x*q:x*q+q]=np.rot90(v,rng.randrange(4))
    return np.pad(a,20,constant_values=255)
def save(a,f):Image.fromarray(a).save(f,optimize=True)
shutil.rmtree(OUT,ignore_errors=True);key={};extra={};names=rng.sample([a+str(n) for a in 'KMPRTW' for n in range(100,1000)],3*len(M.SH))
get=lambda s,t:[R[p][t] for p in s['pages'] if R[p]]
rows=-(-max(len(tiles(get(s,'line'))) for s in M.SH)*5//4//26)
for d in('lines','shadows','chopped'):
    os.makedirs(f'{OUT}/{d}');key[d]={};extra[d]={}
    for s in rng.sample(M.SH,len(M.SH)):
        c=names.pop();P=[p for p in s['pages'] if R[p]];rng.shuffle(P);key[d][c]=s['k'];v=[R[p]['shape' if d=='shadows' else 'line'] for p in P]
        extra[d][c]=dict(order=P)
        if d=='chopped':t=tiles(v);extra[d][c]['squares']=len(t);a=chop(t,rows)
        else:a=strip(v)
        save(a,f'{OUT}/{d}/{c}.png')
    for f in os.listdir(f'{OUT}/{d}'):os.utime(f'{OUT}/{d}/{f}',(1.7e9,1.7e9))
json.dump(key,open(K+'/key.json','w'),indent=1);json.dump(extra,open(K+'/extra.json','w'),indent=1)
print('scale',round(Z,3),'rows',rows)
for d in key:print(d,' '.join(sorted(key[d])),{Image.open(f'{OUT}/{d}/{c}.png').size for c in key[d]})
