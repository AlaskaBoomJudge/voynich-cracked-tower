"""Export the measured positions and isolated ink masks for an offline viewer."""
from geometry import *
import json
def run():
    shapes=[]
    for a in forms():
        y,x=np.where(a['mask'])
        k=a['sign'];top=k in 'qy'
        shapes.append(dict(n=int(a['num']),id=a['id'],hand=int(a['hand']),k=k,
                           center=0 if top else float(lateral(a)),
                           points=np.stack([x-50,y-(24 if top else 74)],axis=1).flatten().tolist()))
    rows=[]
    tr=index('../touch/readings')
    rays=index('rays')
    for a in read('prediction'):
        if '1' not in (a['clean'],a['bands']):continue
        b=tr[a['id']];q=scan(a['page'])
        v={k:a[k] for k in 'id upper_word text page kind letter zone status'.split()}
        v.update({k:float(a[k]) for k in 'case hand clean bands agree dist gap scale width p R L B'.split()})
        s=v['scale']
        v.update(ox=int(b['x']),oy=int(b['y']),scan=b['scan'],file='../'+q.relative_to(work).as_posix(),
                 bx=number((float(a['bx'])+.5)*s-.5-int(b['x'])),by=number((float(a['by'])+.5)*s-.5-int(b['y'])))
        if a['id'] in rays:
            u=rays[a['id']]
            v['fits']=[[float(u[k+'s']),float(u[k+'x'])] for k in 'qlr']
        rows.append(v)
    out='const bank='+json.dumps(shapes,separators=(',',':'))+';\nconst sites='+json.dumps(rows,separators=(',',':'))+';\n'
    (here/'data.js').write_text(out,encoding='utf8')
    print(len(shapes),len(rows),len(out))
if __name__=='__main__':run()
