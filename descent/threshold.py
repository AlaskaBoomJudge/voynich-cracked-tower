"""Final diagnostic. Compare the fitted length and archive bottom at a single depth,
flagging a meeting with other ink separately. This check follows the automated results."""
from reach import *
def create():
    qs=[a for a in read('locations.csv') if a['kind']=='q' and float(a['shape'])>=.65]
    assert len(qs)==440
    out=[]
    for n,r in enumerate(sorted(qs,key=lambda a:sortcode('contact22'+a['upper'])),1):
        x=int(r['x']);y=int(r['y'])
        out.append(dict(label='T'+str(n),page=r['page'],upper=r['upper'],x=x,y=y,left=x-15,top=y-12,w=29,h=35))
    write('contact_windows.csv',out)
if __name__=='__main__':create()
