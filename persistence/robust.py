"""Repeat the page-inventory control on other readings. Compare to a control with exact neighboring pairs."""
from inventory import *
from paths import draw
from tempfile import TemporaryFile
def analysis(c,j):
    ws=corpus(c,j)
    print(c,j,len(ws),flush=True)
    cells,edges,mat=data(ws)
    a,b,w,x=comparisons(ws,cells,edges,mat)
    f=np.array([v.half for v in ws])
    params=[]
    for test in (0,1):
        train=f[a]!=test
        params.append(estimate(x[train],w[train],[0,1]).tolist())
    model=dict(cells=cells,edges=edges,tokens=mat.tolist(),params={'parts':params},fold=f.tolist())
    seg=encode([u.segment for u in ws]);t=np.flatnonzero(seg[:-2]==seg[2:])
    raw=[core(v.text) for v in ws];vocab=list(dict.fromkeys(raw));ids=encode(raw)
    h=encode([units(c)[0] for c in vocab]);tail=encode([units(c)[-1] for c in vocab])
    lib={};n=len(vocab);table={}
    def ids_of(p,q):
        same=((h[p]==h[q])|(tail[p]==tail[q]))&(p!=q)
        result=np.zeros(len(p),int)
        keys=(p[same]*n+q[same]).tolist()
        vals=[]
        for z in keys:
            if z not in table:
                i,j=divmod(z,n)
                e=edit(vocab[i],vocab[j])
                table[z]=lib.setdefault(e,len(lib)+1)
            vals.append(table[z])
        result[same]=vals
        return result
    def triplets(v):return ids_of(v[t],v[t+1]),ids_of(v[t+1],v[t+2])
    def tally(p,q,a,d):
        valid=(p!=0)&(q!=0)
        code=(p[valid]<<32)+q[valid];A=a[valid];D=d[valid]
        z=np.lexsort((A,code));k=code[z];u=A[z]
        multi=np.unique(k[1:][(k[1:]==k[:-1])&(u[1:]!=u[:-1])])
        loops=np.intersect1d(multi,code[A==D])
        return [len(multi),len(multi)-len(loops),len(loops)]
    p,q=triplets(ids)
    obs=tally(p,q,ids[t],ids[t+2]);print('observed total, open, loop',obs)
    report=[]
    def show(name,z):
        sim=np.array(z)
        for i in range(3):
            print(name,i,int(obs[i]),'vs %.2f [%.2f,%.2f], >= %d/%d'%(sim[:,i].mean(),*np.percentile(sim[:,i],[5,95]),sum(sim[:,i]>=obs[i]),len(sim)))
        for r,row in enumerate(z):report.append([c,j,name,r,*row])
    for control in ['centre','centre_role']:
        perm=draw([(ws[i+1].page,ids[i+1],ws[i+1].role if control=='centre_role' else None) for i in t],np.random.default_rng(754))
        z=[]
        for _ in range(999):
            k=perm()
            z.append(tally(p,q[k],ids[t],ids[t+2][k]))
        show(control,z)
    m=48;z=[]
    with TemporaryFile() as file:
        file.write(pack(model).encode());file.seek(0)
        proc=subprocess.Popen(['node','sampling.cjs',str(m),'32','8','--stdin'],cwd=ROOT,stdin=file,stdout=subprocess.PIPE,text=True)
        for row in proc.stdout:
            name,k,r,idx=json.loads(row);v=ids[idx];p,q=triplets(v)
            z.append(tally(p,q,v[t],v[t+2]))
        assert proc.wait()==0 and len(z)==m
    show('parts',z)
    return report
if __name__=='__main__':
    with (ROOT/'sensitivity.csv').open('w',newline='') as fi:
        wr=csv.writer(fi);wr.writerow('reading join method draw total open loop'.split())
        for c,j in [('ZL',False),('ZL',True),('IT',False),('RF',False)]:
            wr.writerows(analysis(c,j));fi.flush()
