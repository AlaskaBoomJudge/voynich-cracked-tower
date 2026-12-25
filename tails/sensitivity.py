"""Move the early measurement boundaries and compare a lower segment of the curve."""
from measurements import *
from local import loadlocal
def run():
    a={int(b['n']):p for b,p,_ in profiles()}
    a.update({int(b['n']):trace(z,.30,14)[0] for b,z in loadlocal()})
    out=[]
    for i,v in by([r for r in get('timing') if r['cut']=='0.3'],'case').items():
        t=next(r for r in get('windows') if r['case']==i)
        p=a[int(t['n'])]
        for g,rows in by(v,'group').items():
            for start,e in [(1,0),(1,-1),(1,1),(2,0),(2,1)]:
                end=float(v[0]['y'])-3+e
                own=at(p,end)-at(p,start)
                vals=[]
                for b in rows:
                    q=a[int(b['n'])]
                    x=at(q,end)-at(q,start)
                    if np.isfinite(x):vals.append((x,b['id']))
                vals.sort(reverse=True)
                out.append(dict(case=i,group=g,start=start,stop=rnd(end),target=rnd(own),n=len(vals),
                    as_far=sum(x>=own for x,_ in vals),maximum=rnd(vals[0][0]),example=vals[0][1]))
    put('sensitivity',out)
if __name__=='__main__':run()
