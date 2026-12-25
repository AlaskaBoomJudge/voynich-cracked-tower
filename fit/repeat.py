"""All cases of the same word on the same face with a tail on both sides of the expected point."""
from positions import *
def cases():
    g=defaultdict(list);out=[]
    for a in read('positions'):
        if a['a_n']=='1' and float(a['a_dx'])!=0:g[a['page'],a['text']].append(a)
    for z in g.values():
        if len(set(float(a['a_dx'])<0 for a in z))==2:out.extend(z)
    return sorted(out,key=lambda a:hashid('same-word-windows'+a['id']))
def run():
    v=cases();measure={r['id']:r for r in read('boxes',last)}
    print(len(v),len(set((a['page'],a['text']) for a in v)))
    assert all(a['id'] in measure for a in v)
    rows=[]
    for j,a in enumerate(v):
        b=measure[a['id']]
        # X = 0 at the previous right edge. Native window runs -20..99.
        x=round(float(a['last']))-20;y=round(float(b['center']))-33
        rows.append(dict(case=j+1,id=a['id'],page=a['page'],x=x,y=y,left=b['left'],right=b['right'],last=a['last']))
    save('windows',rows)
    if '--pixels' not in sys.argv:return
    pixels=np.zeros((len(rows),64,120,3),dtype='uint8')
    for p in sorted(set(a['page'] for a in rows)):
        with Image.open(scans/(p+'.jpg')) as f:im=np.asarray(f.convert('RGB'))
        for j,r in enumerate(rows):
            if r['page']!=p:continue
            x=r['x'];y=r['y']
            pixels[j]=im[y:y+64,x:x+120]
    pixels.tofile(base/'repeat.rgb')
if __name__=='__main__':run()
