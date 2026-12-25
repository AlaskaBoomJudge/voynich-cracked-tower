"""Does the angle of nearby straight writing also vary with y sweep?"""
from pairs import *
def load(k):
    if k=='y':return data()
    out=[]
    for a in rows(k):
        if a.get('ok')=='0':continue
        for v in ('line','j','order','para','seg'):a[v]=int(a[v])
        for v in ('ux','uy','sweep','width'):a[v]=float(a[v])
        out.append(a)
    return sorted(out,key=lambda a:(a['page'],a['order']))
def run():
    rng=np.random.default_rng(37645)
    out=[];raw=[]
    for k in ('q','posts','y','qq','two_posts'):
        x=load({'qq':'q','two_posts':'posts'}.get(k,'y'))
        z=x if k in ('qq','two_posts','y') else load(k)
        for a in x+z:a['key']=a['page']+a['hand']
        za=by(z,'key')
        for key,xx in by(x,'key').items():
            zz=za.get(key,[])
            if len(xx)<3 or len(zz)<3:continue
            ii,jj=np.indices((len(xx),len(zz))).reshape(2,-1)
            def pair(name):return arr(xx,name)[ii],arr(zz,name)[jj]
            def delta(name):
                a,b=pair(name);return b-a
            lag=delta('order');dy=delta('uy');L=delta('line');dx=delta('ux')
            row=(delta('seg')==0)&(abs(dy)<30)
            para=delta('para')==0
            u,v=pair('text');mask=(u!=v)&(np.hypot(dx,dy)>12)
            if x is z:mask&=(lag>0)&((L!=0)|(dx>12))
            a,b=pair('sweep')
            # Center each shape separately on its face.
            va=a-a.mean();vb=b-b.mean()
            shapes=dict(adjacent=row&(abs(lag)==1),following=row&(lag==1),preceding=row&(lag==-1),one_or_two=row&(abs(lag)<=2),
              skip1=row&(abs(lag)==2),far_row=row&(abs(lag)>=3),near=para&(abs(L)==1)&(abs(dx)<=xx[0]['width'])&(abs(dy)>=15)&(abs(dy)<=70),
              next=para&(abs(L)==1))
            if x is not z:
                shapes['same_word']=row&(lag==0)
                shapes['nearest']=row&(lag!=0)&(abs(dx)<=xx[0]['width'])
            for name,test in shapes.items():
                ok=(test&(np.hypot(dx,dy)>12)) if name=='same_word' else (mask&test)
                if not ok.any():continue
                raw.append(dict(shape=k,relation=name,page=xx[0]['page'],sheet=xx[0]['sheet'],hand=xx[0]['hand'],n=ok.sum(),
                    xy=(va[ok]@vb[ok]),xx=(va[ok]@va[ok]),yy=(vb[ok]@vb[ok])))
    put('slant_pages',raw)
    for k,first in by(raw,'shape').items():
        for key,g in by(first,'relation').items():
            for h,group in [('all',g),*sorted(by(g,'hand').items())]:
                pages=by(group,'sheet');m=len(pages)
                totals=np.array([[sum(r[v] for r in p) for v in ('n','xy','xx','yy')] for p in pages.values()])
                def score(t):return t[...,1]/np.maximum(np.sqrt(t[...,2]*t[...,3]),1e-9)
                lo,hi=np.quantile(score(rng.multinomial(m,[1/m]*m,size=5000)@totals),[.025,.975]) if m>=4 else (np.nan,np.nan)
                out.append(dict(shape=k,relation=key,hand=h,n=int(totals[:,0].sum()),sheets=m,alignment=fmt(score(totals.sum(0))),low=fmt(lo),high=fmt(hi)))
    put('slant',out)
if __name__=='__main__':run()
