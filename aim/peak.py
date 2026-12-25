"""Does a small horizontal shift reduce overlaps more than it would by chance?"""
from results import *
def run(v,name):
    a=[r for r in v if r[name]]
    modes=['face','type']
    opts=arrangements(a,name)
    new=defaultdict(list)
    for j,g in opts.items():
        for m,d in g:
            if m=='real' or m in modes:
                new[j].append((m,d))
                for t in [2,4,6]:
                    for offset in [-t,t]:new[j].append((m+str(t),d+offset))
    e=simulations(a,new,.34)
    look={(r['case'],r['placement']):r for r in e}
    out=[]
    for h,grp in byhand(a):
        for m in modes:
            g=[r for r in grp if (r['case'],m) in look]
            for t in [2,4,6]:
                for k in ['p','B','R','L']:
                    def peak(j,method):
                        return look[j,method][k]-look[j,method+str(t)][k]
                    out.append(dict(sample=name,hand=h,pair=m,shift=t,where=k,**summary(g,lambda r:peak(r['case'],'real'),lambda r:peak(r['case'],m))))
    return out
if __name__=='__main__':
    v=candidates(True)
    save('peak',run(v,'clean')+run(v,'bands'))
