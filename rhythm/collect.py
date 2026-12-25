"""Prepare small aligned luminance samples from the previous project scans."""
from pathlib import Path
import sys
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent/'tails'))
from sample import work,get,inputs,head,by,scan,read,save,nd,np,Image,Counter
from moves import stream
def rows(name):return read('../rhythm/'+name)
def put(name,rs):return save('../rhythm/'+name,rs)
def tag(a):return f'{a.page}.{a.locus}.{a.j}'
def patch(gray,x,y,scale):
    yy,xx=np.mgrid[-28:36,-40:40]
    return nd.map_coordinates(gray,[((y+.5+yy/2)*scale-.5),((x+.5+xx/2)*scale-.5)],order=1)
def run():
    prev,boxes,wd,_=inputs()
    old={a['id']:a for a in get('heads')}
    done={a['page'] for a in old.values()}
    words=stream()
    seq={tag(w):(j,w) for j,w in enumerate(words)}
    pool=by([b for i,b in boxes.items() if wd[i]['text'].endswith('y')],'page')
    results=[];small=[];large=[];info=[]
    for p in sorted(pool):
        z=np.array(Image.open(work/'data/raw/beinecke_half'/(p+'.jpg')).convert('L'))
        assert z.shape[1]==1400
        raw=z.astype('f');raw=np.maximum(nd.uniform_filter(raw,31)-raw-3,0.)
        candidates=[]
        for b in pool[p]:
            i=b['id'];u=wd[i];order,t=seq[i]
            assert t.text==u['text'] and t.hand==u['hand']
            if p in done:
                if i not in old:continue
                a={k:float(old[i][k]) for k in ('ux','uy','uscore','size','upred','ypred')}
            else:
                a=head(raw,b,'y',u['text'])
                if not a or a['uscore']<.60:continue
            x=int(a['ux']);y=int(a['uy'])
            if x<32 or x>1399-26 or y<22 or y>z.shape[0]-57:continue
            out=dict(id=i,page=p,hand=u['hand'],sheet=u['sheet'],line=int(u['line']),j=t.j,role=u['role'],order=order,para=t.para,
              seg=t.segment,before=t.before,text=t.text,prior=t.text[-2:-1] or '_',ux=x,uy=y,score=a['uscore'],size=a['size'],
              xmiss=round(x-a['upred'],3),ymiss=round(y-a['ypred'],3),width=b['width'],old=int(i in old))
            candidates.append(out)
        keep=[]
        for a in sorted(candidates,key=lambda r:-r['score']):
            if not any(abs(a['ux']-b['ux'])<6 and abs(a['uy']-b['uy'])<6 for b in keep):keep.append(a)
        try:file=scan(p)
        except FileNotFoundError:file=None
        full=None
        if file and keep:
            with Image.open(file) as im:full=np.array(im.convert('L'))
        for a in sorted(keep,key=lambda r:r['order']):
            a['native']=int(full is not None);a['index']=len(results)
            small.append(patch(z,a['ux'],a['uy'],1))
            large.append(patch(full,a['ux'],a['uy'],full.shape[1]/1400) if full is not None else np.zeros_like(small[-1]))
            results.append(a)
        info.append(dict(page=p,words=len(pool[p]),detected=len(keep),file=(file or work/'data/raw/beinecke_half'/(p+'.jpg')).relative_to(work).as_posix()))
        if len(info)%20==0:print(len(info),len(results),flush=True)
    put('locations',results);put('scans',info)
    np.savez_compressed(folder/'patches.npz',small=np.asarray(small),large=np.asarray(large))
    print('Previous',sum(a['old'] for a in results),len(old))
    print(Counter(a['hand'] for a in results))
if __name__=='__main__':run()
