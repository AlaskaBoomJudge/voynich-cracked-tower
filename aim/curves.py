"""How extreme is the leftward drift visible in the eight selected exceptions?"""
from geometry import *
def run():
    p=index('prediction')
    cases=[a for a in p.values() if a['clean']==a['firm']=='1' and a['kind']=='y' and a['zone']=='L' and a['side']=='R']
    picked=read('points')
    assert [a['case'] for a in cases]==[r['case'] for r in picked]
    out=[]
    for cut in [.34,.24,.46]:
        shapes=forms(cut)
        for j,(a,b) in enumerate(zip(cases,picked)):
            s=float(a['scale'])
            dx=(float(b['x'])-292*(j%4)-162)/3.6/s;dy=(float(b['y'])-279*(j//4)-79.2)/3.6/s
            ref=[u for u in shapes if u['sign']=='y' and u['hand']==a['hand']]
            dist=[];reached=[];available=[]
            for u in ref:
                y,x=np.where(u['mask']);x=(x-50)/2;y=(y-24)/2
                dist.append(np.sqrt((y-dy)**2+(x-dx)**2).min())
                if max(y)>=dy-1:
                    available.append(u['num'])
                    reached.append(float(np.min(x[abs(y-dy)<=1.25])) if np.any(abs(y-dy)<=1.25) else 999)
            z=int(np.argmin(dist))
            out.append(dict(case=a['case'],id=a['id'],hand=a['hand'],cut=cut,dx=number(dx),dy=number(dy),
                n=len(ref),reach=len(reached),as_left=sum(r<=dx for r in reached),within1=sum(v<=1 for v in dist),
                within2=sum(v<=2 for v in dist),within3=sum(v<=3 for v in dist),nearest=ref[z]['num'],source=ref[z]['id'],distance=number(dist[z])))
    save('curves',out)
if __name__=='__main__':run()
