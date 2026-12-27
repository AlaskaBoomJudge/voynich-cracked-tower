"""Build the four coded decks. python build.py KEYDIR lines|decks   Key, page results and views go to KEYDIR (outside the project) only."""
import sys,os,json,random,shutil,pickle
import draw as D,numpy as np
from PIL import Image
from multiprocessing import Pool
C=D.C;K=sys.argv[1];OUT=D.H+'/decks';HT=D.HT;g=90;rng=random.SystemRandom()
def go(p):
    d=D.lines(p)
    if d is None:return p,None
    return p,dict(line=D.paper(d),shape=D.shade(d),meas=D.meas(d),view=np.asarray(D.view(p,d)))
def leaf(vs):
    vs=[v for v in vs if v is not None];W=np.full((HT+80,sum(v.shape[1] for v in vs)+g*(len(vs)+1)),255,np.uint8);x=g
    for v in vs:W[40:40+HT,x:x+v.shape[1]]=v;x+=v.shape[1]+g
    return W
def chop(vs,q=HT//12,cols=22,rows=16):
    """squares with some line in them, dealt to random places of a field of one size, each turned at random"""
    T=[]
    for v in vs:
        if v is None:continue
        o=(-v.shape[1]%q)//2;w=np.full((HT,-(-v.shape[1]//q)*q),255,np.uint8);w[:,o:o+v.shape[1]]=v
        T+=[t for y in range(0,HT,q) for x in range(0,w.shape[1],q) if ((t:=w[y:y+q,x:x+q])<128).sum()>30]
    assert len(T)<=cols*rows,len(T)
    W=np.full((rows*q,cols*q),255,np.uint8)
    for t,c in zip(T,rng.sample(range(rows*cols),len(T))):y,x=divmod(c,cols);W[y*q:y*q+q,x*q:x*q+q]=np.rot90(t,rng.randrange(4))
    return np.pad(W,40,constant_values=255),len(T)
def save(a,f): Image.fromarray(a).save(f,optimize=True);os.utime(f,(1.7e9,1.7e9))
if __name__=='__main__':
    if sys.argv[2]=='lines':
        with Pool(6) as P:R=dict(P.imap_unordered(go,C.PAGES))
        pickle.dump(R,open(K+'/pages.pkl','wb'));sys.exit()
    R=pickle.load(open(K+'/pages.pkl','rb'));shutil.rmtree(OUT,ignore_errors=True);key={};B=sorted({s['k'][0] for s in C.SH})
    names=rng.sample(range(100,1000),4*len(B));pic=lambda p,t:R[p][t] if R[p] else None
    for d in('lines','shadows','chopped','frontback'):
        for b in rng.sample(B,len(B)):
            nm=f'B{names.pop()}';o=f'{OUT}/{d}/{nm}';os.makedirs(o);sh=[s for s in C.SH if s['k'][0]==b];Q={}
            it=[(h,s['k'],s['fol'][h]) for s in sh for h in(0,1)]
            if d=='frontback':it=[(h,s,f) for _,s,f in it for h in(0,1) if R[f'f{f}r'] and R[f'f{f}v']]
            rng.shuffle(it);cx=rng.sample(range(10,100),len(it))
            for h,s,f in it:
                c='XY'[h]+str(cx.pop());Q[c]=dict(sheet=s,leaf=f);P=[f'f{f}{z}' for z in 'rv']
                if d=='lines':a=leaf([pic(p,'line') for p in P])
                elif d=='shadows':a=leaf([pic(p,'shape') for p in P])
                elif d=='chopped':a,Q[c]['squares']=chop([pic(p,'line') for p in P])
                else:Q[c]['side']='rv'[h];a=leaf([pic(P[h],'line')])
                save(a,f'{o}/{c}.png')
            key.setdefault(d,{})[nm]=dict(booklet=b,codes=Q)
    json.dump(key,open(K+'/key.json','w'),indent=1)
