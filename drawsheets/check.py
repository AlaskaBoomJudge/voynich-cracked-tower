"""After the fact: how fragile are the results of measure.py? No pass marks here."""
import measure as m, warnings;from measure import *
warnings.simplefilter('ignore')
def job(q):
    p,mode=q
    if mode=='plain':m.region=0;import cut;old=cut.region;cut.region=lambda p,t,s:old(p,t,s) if t=='A' else np.zeros(s,bool)   # no hand repairs at all
    try:r=m.page(p)
    finally:
        if mode=='plain':cut.region=old
    return r
if __name__=='__main__':
    with Pool(8) as P:M2=dict(P.map(job,[(p,'plain') for p in PAGES]))
    M=json.load(open(H+'/measures.json'));out=[]
    def say(*x):out.append(' '.join(map(str,x)))
    def leafv(M,kind,idx=None):
        G=[]
        for s in SH:
            for l in s['fol']:
                for z in 'rv':
                    o=M[f'f{l}{z}'];d=o.get('draw');w=o['writing']
                    G.append(nm(o['skin']) if kind=='skin' else (np.concatenate([nm(x) for x in o['paint']]) if 'paint' in o else np.full(24,np.nan)) if kind=='paint' else
                             (np.array([np.log(d[0]),np.mean(d[1:4])]) if d else np.full(2,np.nan)) if kind=='line' else (np.array([np.log(w[0]),np.mean(w[1:4])]) if w else np.full(2,np.nan)))
        return zs(np.nanmean(np.array(G).reshape(42,2,-1),1)).reshape(21,2,-1)
    def free(Y,S):
        y=Y.reshape(42,-1).copy();x=np.c_[np.ones(42),S.reshape(42,-1)]
        for j in range(y.shape[1]):
            g=~np.isnan(y[:,j])&~np.isnan(x).any(1)
            y[g,j]-=x[g]@np.linalg.lstsq(x[g],y[g,j],rcond=None)[0]
        return zs(y).reshape(21,2,-1)
    V={'paint':leafv(M,'paint'),'outline':leafv(M,'line'),'writing (width, darkness)':leafv(M,'write'),'skin':leafv(M,'skin')}
    V['paint, no hand repairs']=leafv(M2,'paint');V['outline, no hand repairs']=leafv(M2,'line')
    V['outline, skin and writing taken out']=free(V['outline'],np.concatenate([V['skin'],V['writing (width, darkness)']],2))
    V['outline, writing taken out']=free(V['outline'],V['writing (width, darkness)'])
    V['paint, skin and pen darkness taken out']=free(V['paint'],np.concatenate([V['skin'],V['outline']],2))
    for k,v in V.items():
        a=test(v[:,0],v[:,1]);say(f"{k:40} diff {a['diff']:6.3f} p {a['p']:.4f}")
    bk=np.array([s['k'][0] for s in SH]);ks=np.array([s['k'] for s in SH])
    for k in ('paint','outline','skin'):
        v=V[k];say(f'\n{k}: by booklet (true minus other):',' '.join(f"{b} {test(v[:,0],v[:,1],N=50,use=bk==b)['diff']:.2f}" for b in 'ABCDEFG'))
        say('  leave one booklet out, p:',' '.join(f"{b} {test(v[:,0],v[:,1],use=bk!=b)['p']:.3f}" for b in 'ABCDEFG'))
        q=[(test(v[:,0],v[:,1],use=ks!=s)['p'],s) for s in ks];say('  leave one sheet out, worst three p:',', '.join(f'{s} {p:.3f}' for p,s in sorted(q)[-3:][::-1]))
        a=test(v[:,0],v[:,1],use=np.char.find(ks,'1')<0);say(f"  without the outermost sheets: diff {a['diff']:.3f} p {a['p']:.3f} ({a['sheets']} sheets)")
        n=np.array([int(x[1]) for x in ks]);a=test(v[:,0],v[:,1],use=n!=4);say(f"  without the innermost sheets (4): diff {a['diff']:.3f} p {a['p']:.3f} ({a['sheets']} sheets)")
    sh=np.array([[np.exp(x[0])-.003 for x in M[p]['paint']] for p in PAGES if 'paint' in M[p]]);say('\nmean share of the plant by color (green brown blue red):',sh.mean(0).round(2),' pages above 1%:',(sh>.01).sum(0))
    md=np.array([[x[1:4] if x[1] is not None else [np.nan]*3 for x in M[p]['paint']] for p in PAGES if 'paint' in M[p]],float);say('median light, r-g, b-g by color:',np.nanmedian(md,0).round(2).tolist())
    open(H+'/check.txt','w',encoding='utf8').write('\n'.join(out)+'\n');print('\n'.join(out))
