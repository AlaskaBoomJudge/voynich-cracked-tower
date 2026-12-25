"""Second visual review. Windows stop eight pixels above the expected lower body center."""
from reach import *
def sample2():
    out=[]
    for k,n in [('q',210),('y',400)]:
        rows=[a for a in read('clearance.csv') if a['kind']==k and not a['rating'] and
              abs(float(a['off']))<10 and 25<=float(a['gap'])<=43]
        chosen=sorted(rows,key=lambda a:sortcode('floor2'+a['upper']))[:n]
        assert len(chosen)==n
        for j,r in enumerate(chosen):
            x=int(r['x']);y=int(r['y']);depth=round(float(r['gap'])-12)
            out.append(dict(label=k.upper()+str(j+1),kind=k,upper=r['upper'],page=r['page'],x=x,y=y,depth=depth,
                        left=x-(16 if k=='q' else 24),top=y-14,w=32,h=15+depth))
    return out
if __name__=='__main__':write('second.csv',sample2())
