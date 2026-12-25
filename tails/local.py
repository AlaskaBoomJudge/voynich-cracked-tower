"""Extra within-page check on the two Hand 3 pages identified after the first test."""
from trace import value,get,put,base,extract,by,Image,scan,np,trace
import json
def candidates():
    # Keep the new numbers in their own range. The first pass has no overlap at all.
    prior={a['id'] for a in get('windows')}
    rows=[a for a in get('heads') if a['page'] in ('f103r','f116r') and a['old']=='0' and a['id'] not in prior]
    out=np.zeros((len(rows),146,110,3),'uint8')
    rows.sort(key=lambda a:(a['page'],int(a['line']),int(a['ux'])))
    for j,a in enumerate(rows):a.update(n=501+j,group='local')
    put('local',rows)
    for p,g in by(rows,'page').items():
        with Image.open(scan(p)) as im:rgb=np.array(im.convert('RGB'))
        for a in g:out[a['n']-501]=extract(rgb,int(a['ux']),int(a['uy']),float(a['scale']))
    out.tofile(base/'local.rgb')
    print(len(rows))
def loadlocal():
    rows=get('local');raw=np.memmap(base/'local.rgb','uint8','r',shape=(len(rows),146,110,3))
    for a,g in zip(rows,raw):yield a,value(g)
def sheets():
    o={}
    for a,z in loadlocal():
        p,m=trace(z,.30,14)
        o[a['n']]=dict(path=p.tolist())
    (base/'local.json').write_text(json.dumps(o))
if __name__=='__main__':candidates();sheets()
