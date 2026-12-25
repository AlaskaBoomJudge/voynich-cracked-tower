"""Locate final y heads and measure the parchment well below each start."""
from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'aim'))
from locations import inputs,head,by,scan,read,save,nd,np,Image,work,Counter
def get(f):return read('../tails/'+f)
def put(f,x):save('../tails/'+f,x)
def cases():
    src={a['case']:a for a in read('prediction')}
    return {src[a['case']]['upper']:dict(**a,upper=src[a['case']]['upper']) for a in read('curves') if a['cut']=='0.34'}
def extract(a,x,y,scale):
    # 2 samples per reference pixel. x=60,y=36 mark the head.
    yy,xx=np.mgrid[-36:110,-60:50]
    ys=((yy/2+y+.5)*scale-.5);xs=((xx/2+x+.5)*scale-.5)
    if a.ndim==2:return nd.map_coordinates(a,[ys,xs],order=1)
    return np.stack([nd.map_coordinates(c,[ys,xs],order=1) for c in a.transpose(2,0,1)],axis=-1)
def value(im):
    if im.ndim==3:im=im@np.array([.299,.587,.114])
    white=np.percentile(im,85);black=np.percentile(im[14:42,31:70],5)
    return (white-im.astype(float))/max(40,white-black)
def run():
    prev,b,w,_=inputs()
    pages=sorted({u['page'] for u in prev if u['hand'] in ('2','3')})
    old={r[k] for r in prev for k in ['upper','id']}|{r['id'] for r in read('donors')}
    eight=cases()
    pool=by([v for v in b.values() if w[v['id']]['text'].endswith('y') and w[v['id']]['hand'] in ('2','3')],'page')
    out=[]
    for p in pages:
        z=np.array(Image.open(work/'data/raw/beinecke_half'/(p+'.jpg')).convert('L'),dtype='f')
        raw=np.maximum(nd.uniform_filter(z,31)-z-3,0.)
        with Image.open(scan(p)) as im:
            s=im.width/1400
            gray=np.array(im.convert('L'))
        local=[]
        for box in pool[p]:
            i=box['id'];u=w[i];a=head(raw,box,'y',u['text'])
            if not a or a['uscore']<.60:continue
            x,y=a['ux'],a['uy']
            if x<32 or x>1399-26 or y<22 or y>z.shape[0]-57:continue
            g=extract(gray,x,y,s)
            ink=value(g)
            mask=(ink>.32)
            deep=mask[86:125,24:79]
            later=mask[96:133,24:79]
            # Exclude dark pixels belonging to bleed-through specks only in review.
            r=dict(id=i,page=p,hand=u['hand'],sheet=u['sheet'],text=u['text'],line=u['line'],role=u['role'],
                case=eight.get(i,{}).get('case',0),old=int(i in old),**a,scale=round(s,7),
                deep=int(deep.sum()),later=int(later.sum()),mid=int(mask[70:86,24:79].sum()),
                side=int(mask[86:125,:].sum()))
            local.append(r)
        keep=[]
        for r in sorted(local,key=lambda v:(-int(v['case']),-v['uscore'])):
            if any(abs(a['ux']-r['ux'])<6 and abs(a['uy']-r['uy'])<6 for a in keep):continue
            keep.append(r)
        out+=keep
        print(p,len(local),len(keep),sum(a['deep']<=43 for a in keep),flush=True)
    for j,r in enumerate(out):r['num']=j+1
    assert sum(bool(r['case']) for r in out)==8
    put('heads',out)
    print('distinct',len(out),Counter(r['hand'] for r in out if not r['old'] and r['deep']<=43))
if __name__=='__main__':run()
