"""Re-read the same locations using the improved placement in the photo.
The exposure classification from the source rectangles is frozen."""
from positions import *
from align import apply
def prep():
    transforms={a['page']:a for a in read('gaps')}
    boxes={a['id']:apply(a,transforms.get(a['page'])) for a in read('boxes',last)}
    by=defaultdict(list)
    for a in read('positions'):
        b=boxes[a['id']];prev=boxes[other(b,-1)]
        by[a['page']].append((a,b,prev))
    return by,boxes
def crops():
    by,boxes=prep()
    rows=[]
    for a in read('windows'):
        b=boxes[a['id']];p=boxes[other(b,-1)]
        x=round(float(p['right']))-20;y=round(float(b['center']))-33
        rows.append(dict(case=a['case'],id=b['id'],page=b['page'],x=x,y=y,left=b['left'],right=b['right'],last=p['right'],s=b['width']))
    save('corrected',rows)
    pixels=np.zeros((len(rows),110,135,3),dtype='uint8')
    for p in sorted(set(a['page'] for a in rows)):
        with Image.open(scans/(p+'.jpg')) as f:im=np.asarray(f.convert('RGB'))
        for j,r in enumerate(rows):
            if r['page']!=p:continue
            x=r['x'];y=r['y']-43
            patch=im[y:y+110,x:x+135]
            pixels[j,:len(patch),:patch.shape[1]]=patch
    pixels.tofile(base/'both.rgb')
def rerun():
    by,boxes=prep()
    out=[];sites=[]
    for page,items in by.items():
        im=image(page)
        for a,b,prev in items:
            v=fit(im,b,a['text'])
            if v is None:continue
            out.append(dict(**b,**v))
            P=float(prev['right']);s=float(b['width']);u=100/s;L=float(b['left']);R=float(b['right'])
            O=v['ox'];M=v['stem'];qgood=v['qx'] and v['qscore']>=.58
            es=[]
            for i in range(1,40):
                r=boxes.get(page+'.'+str(int(b['line'])-1)+'.'+str(i))
                if not r:continue
                w=words[r['id']]
                for k,x in [('q',float(r['left'])+.10*s),('y',float(r['right'])-.12*s)]:
                    if not (w.startswith(k) if k=='q' else w.endswith(k)):continue
                    dx=(x-O)/s-.22
                    if abs(dx)<=.2000001:es.append((dx,k,r['id']))
            d,k,i=min(es,key=lambda z:abs(z[0])) if es else (None,'','')
            sites.append(dict(**a,usable=int(good(v)),quality=min(v['pscore'],v['oscore']),o_dx=norm(d),o_kind=k,o_n=len(es),
                o_id=i,location=norm((M-P)*u),roundpos=norm((O-P)*u),span=norm((M-O)*u),front=norm((M-L)*u),
                rear=norm((R-M)*u),oset=norm((O-L)*u),high=norm((v['stem9']-P)*u),
                **{key:norm(v[key]*u) for key in ['lean','open_space','odiam','feet']},
                qpos=norm((v['qx']-P)*u if qgood else None),q_to_o=norm((O-v['qx'])*u if qgood else None)))
    save('registered',out);save('aligned_sites',sites)
    print('Repositioned',len(out),Counter(r['hand'] for r in sites if r['quality']>=.65))
if __name__=='__main__':
    if '--crops' in sys.argv:crops()
    else:
        words={r['id']:r['text'] for r in read('words',last)}
        rerun()
