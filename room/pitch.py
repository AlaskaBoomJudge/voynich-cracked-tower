"""Repeat the photographic row-spacing estimate with the revised page transformations."""
from assemble import *
sys.path.insert(0,str(work/'fit'))
from align import apply,register
sys.path.insert(0,str(work/'descent'))
from spacing import predict,read_ink
from scipy.ndimage import uniform_filter
from PIL import Image
def image(p):
    with Image.open(work/'data'/'raw'/'beinecke_half'/(p+'.jpg')) as im:
        v=np.asarray(im.convert('L'),dtype='f')
    return np.maximum(uniform_filter(v,31)-v-3,0.)
def alignment():
    adjustments={a['page']:a for a in read('gaps',work/'fit')}
    # f115v is outside the original scale and vertical search. Initialize from
    # the first and last rows. Refine on odd lines and check even lines.
    sample=[]
    for b in read('boxes',work/'descent'):
        if b['page']!='f115v':continue
        y=float(b['center'])
        b['center']=1.15*y+87
        for k in ['left','right']:b[k]=1.15*float(b[k])+65-.045*y
        sample.append(b)
    out=register('f115v',sample)
    assert int(out['use'])
    seed=np.array([[1.15,-.045],[0,1.15]])
    refine=np.eye(2)+np.array([[out['xx'],out['xy']],[out['yx'],out['yy']]])/[650,860]
    offset=refine@np.array([127.25,229.5])+[out['dx'],out['dy']]
    change=(refine@seed-np.eye(2))*[650,860]
    for f,v in zip(['dx','dy','xx','xy','yx','yy'],[*offset,*change.ravel()]):out[f]=tidy(v)
    adjustments['f115v']=out
    save('page_fix',[out])
    return adjustments
def run():
    adjustments=alignment()
    lines=defaultdict(list);boxes={}
    for raw in read('boxes',work/'descent'):
        r=apply(raw,adjustments.get(raw['page']))
        for f in ['left','right','width','center']:r[f]=float(r[f])
        boxes[r['id']]=r;lines[r['page'],int(r['line'])].append(r)
    out=[];page=''
    for v in read('sites'):
        p=v['page'];l=int(v['line']);j=int(v['j']);pr=boxes.get(key(p,l,j-1))
        if not pr:continue
        if p!=page:ink=image(p);page=p
        s=pr['width'];x=pr['right']+.28*s
        r=dict(id=v['id'],page=p,x=tidy(x),s=tidy(s),target=tidy(x+(.2 if v['pre']=='o' else .4)*s))
        for field,offset in [('above',-1),('below',0)]:
            for post in ['','_left','_right','_model','_row']:r[field+post]=''
            xs=[];ys=[];ls=[]
            for rel in [0,1]:
                for b in lines[p,l+offset+rel]:
                    ax=(b['left']+b['right'])*.5;d=(ax-x)/s
                    if b['id']==v['id'] or abs(d) >3.5 or abs(d)<.38:continue
                    xs.append(d);ys.append(b['center']);ls.append(rel)
            if len(xs)<4:continue
            fit=predict(xs,ys,ls)
            if not fit:continue
            high,slope,pitch,error=fit
            if not (18<=pitch<=80 and abs(slope)<.27*s and error<=9):continue
            r[field+'_model']=tidy(pitch)
            r[field+'_row']=tidy(high+slope*(r['target']-x)/s+(pitch if offset==-1 else 0))
            r[field],r[field+'_left'],r[field+'_right']=read_ink(ink,x,s,high,slope,pitch,True)
        out.append(r)
    print(len(out),sum(r['above']!='' for r in out));save('pitch',out)
if __name__=='__main__':run()
