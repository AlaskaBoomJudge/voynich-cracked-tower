"""A second descender and the lean of the uprights as checks on local slant."""
from ruler import *
from pairs import *
def run():
    _,boxes,wd,_=inputs()
    order={tag(a):(i,a) for i,a in enumerate(stream())}
    records=[];imdata=[]
    for p,bs in by([b for i,b in boxes.items() if wd[i]['text'].startswith('q') and b['page'] not in ('f103r','f116r')],'page').items():
        z=np.array(Image.open(work/'data/raw/beinecke_half'/(p+'.jpg')).convert('L'))
        v=z.astype('f');raw=np.maximum(nd.uniform_filter(v,31)-v-3,0.)
        sample=[]
        for b in bs:
            i=b['id'];w=wd[i];a=head(raw,b,'q',w['text'])
            if not a or a['uscore']<.66:continue
            x=a['ux'];y=a['uy'];j,t=order[i]
            sample.append(dict(id=i,page=p,hand=w['hand'],sheet=w['sheet'],line=int(w['line']),j=t.j,role=t.role,order=j,para=t.para,
              seg=t.segment,before=t.before,text=t.text,prior=t.text[1:2] or '_',ux=x,uy=y,score=a['uscore'],size=a['size'],width=b['width']))
        add=[]
        for r in sorted(sample,key=lambda a:-a['score']):
            if not any(abs(a['ux']-r['ux'])<6 and abs(a['uy']-r['uy'])<6 for a in add):add.append(r)
        for a in sorted(add,key=lambda a:a['order']):
            imdata.append(patch(z,a['ux'],a['uy'],1))
            records.append(a)
    u=track(np.array(imdata))
    for j,a in enumerate(records):a.update({k:v[j] for k,v in u.items()})
    put('q',records)
    results=[];stats=[]
    for a in read('../fit/registered'):
        i=a['id'];w=wd[i];j,t=order[i]
        if a['page'] in ('f103r','f116r','f115v'):continue
        if min(float(a['oscore']),float(a['pscore']))<.60:continue
        x=float(a['stem']);y=float(a['oy'])
        stats.append(dict(id=i,page=a['page'],hand=w['hand'],sheet=w['sheet'],line=int(w['line']),j=t.j,role=t.role,order=j,para=t.para,
              seg=t.segment,before=t.before,text=t.text,prior=t.text.lstrip('q')[1],ux=x,uy=y,score=a['pscore'],width=float(a['width']),
              sweep=float(a['lean'])*6/9))
    put('posts',stats)
    print('q',Counter(a['hand'] for a in records if a['ok']),'posts',Counter(a['hand'] for a in stats))
if __name__=='__main__':run()
