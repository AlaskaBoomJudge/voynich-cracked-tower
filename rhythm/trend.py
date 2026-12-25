"""Refit the smooth page trend after permuting residuals within each face."""
from pairs import *
def run():
    g=data()
    i,j,F,z=edges(g)
    keys=['adjacent','skip1','skip2','wrap','near','next','near2','across','far_word']
    sets={}
    for k in keys:
        for h in ['all','2','3']:
            ix=np.flatnonzero(F[k]&z['different']&((arr(g,'hand')[i]==h) if h!='all' else True))
            if len(ix)>=30:sets[k,h]=(i[ix],j[ix])
    rng=np.random.default_rng(8791);S=3000;out=[]
    for adjusted in [0,1]:
        y=residual(g,'sweep',adjusted)
        fit=[];r=np.zeros(len(y))
        for p,idx in groups(arr(g,'page')).items():
            x=arr(g,'ux')[idx]/600-1;h=arr(g,'uy')[idx]/800-1
            X=np.stack([x,h,x*x,x*h,h*h],axis=1);X-=X.mean(0)
            B=np.linalg.solve(X.T@X+np.eye(5),X.T)
            r[idx]=y[idx]-X@(B@y[idx])
            fit.append((idx,X,B))
        sim={k:[] for k in sets}
        for run in range(S//100):
            T=np.zeros((len(g),100))
            for idx,X,B in fit:
                val=(y[idx]-r[idx])[:,None]+r[idx][rng.random((len(idx),100)).argsort(axis=0)]
                T[idx,:]=val-X@(B@val)
            for k,(l,m) in sets.items():sim[k].extend(np.mean(abs(T[l]-T[m]),axis=0))
        for k,(l,m) in sets.items():
            ss=np.array(sim[k]);o=np.mean(abs(r[l]-r[m]));e=ss.mean()
            out.append(dict(adjust=adjusted,relation=k[0],hand=k[1],n=len(l),obs=fmt(o),exp=fmt(e),closer=fmt(100*(1-o/e)),
                            p=fmt((1+(abs(ss-e)>=abs(o-e)).sum())/(1+S))))
    put('trend',out)
if __name__=='__main__':run()
