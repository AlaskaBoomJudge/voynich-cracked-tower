"""Assign a reproducible sample for checking ink continuation at a fixed depth."""
from locate import *
DEPTH={'q':18,'y':14,'l':8}
def sample():
    out=[]
    for k,n in [('q',300),('y',300),('l',150)]:
        cand=[r for r in read('heads.csv') if r['kind']==k and int(r['near']) and r['side']==('start' if k=='q' else 'end')]
        # Keep head quality out of selection to check the cost of filtering later.
        keep=sorted(cand,key=lambda a:sortcode('check1'+a['id']))[:n]
        assert len(keep)==n
        for i,r in enumerate(keep):
            x=int(r['x']);y=int(r['y'])
            out.append(dict(label=k+str(i+1),kind=k,upper=r['id'],page=r['page'],x=x,y=y,depth=DEPTH[k],
                            left=x-(16 if k=='q' else 22),top=y-14,w=31,h=15+DEPTH[k]))
    return out
if __name__=='__main__':write('windows.csv',sample())
