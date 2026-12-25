"""Page registration from spaces. Estimate on odd numbered lines and evaluate on even lines.
No word identity, upper letter, or measured stem position enters the objective."""
from measure import *
from scipy.fft import rfft2, irfft2, next_fast_len
from scipy.optimize import minimize
def reference(p):
    with Image.open(scans/(p+'.jpg')) as f:z=np.array(f.convert('L'),dtype='f')
    ink=np.clip((nd.uniform_filter(z,31)-z-7)/43,0,1)
    ink=nd.gaussian_filter(ink,(4,2.7))
    body=nd.uniform_filter(ink,(1,67))
    near=nd.uniform_filter(ink,(1,13))
    # On each side of the putative gap expect a band of dark writing.
    sides=(body*67-near*13)/54
    return .55*(body-nd.uniform_filter(body,(36,1)))+1.8*(sides-ink)
def anchors(bs):
    a=[];d={(r['line'],int(r['j'])):r for r in bs}
    for b in bs:
        l=b['line'];j=int(b['j']);v=d.get((l,j-1))
        if not v:continue
        r=float(v['right']);x=float(b['left']);y=(float(b['center'])+float(v['center']))*.5
        if x-r>30 or x-r<0 or abs(float(b['center'])-float(v['center']))>20:continue
        a.append([.5*(r+x),y,int(l)%2])
    return np.array(a).T
def register(p,bs):
    x,y,k=anchors(bs);u=k>0
    if min(sum(u),sum(~u))<16:return
    z=reference(p);H,W=z.shape
    xx=(x-700)/650;yy=(y-950)/860
    def values(v):
        a,b,c,d,e,f=v
        return nd.map_coordinates(z,[y+b+e*xx+f*yy,x+a+c*xx+d*yy],order=1,mode='constant',cval=-.11)
    def loss(v):
        return -values(v)[u].mean()+.000001*(v[2:]@v[2:])
    # Coarse scale search. No wrapped ink is used for final selection.
    k=4;h,w=H//k,W//k
    s=z[:h*k,:w*k].reshape(h,k,w,k).mean((1,3))
    H0,W0=next_fast_len(h+55),next_fast_len(w+90)
    S=rfft2(s,s=(H0,W0))
    grid=np.zeros((H0,W0),dtype='f')
    yi=np.arange(-23,24);xi=np.arange(-76,77);sub=np.ix_(yi,xi)
    trial=[]
    for ds in [0,-.02,.02,-.04,.04,-.06,.06,-.08,.08]:
        X=(x[u]-1.5+ds*(x[u]-700))/k;Y=(y[u]-1.5+ds*(y[u]-950))/k
        grid.fill(0);np.add.at(grid,(np.rint(Y).astype(int)%H0,np.rint(X).astype(int)%W0),1)
        v=irfft2(S*np.conj(rfft2(grid)),s=grid.shape)[sub]
        for it in range(3):
            a,b=np.unravel_index(v.argmax(),v.shape)
            trial.append([xi[b]*k,yi[a]*k,650*ds,0,0,860*ds])
            v[max(0,a-3):a+4,max(0,b-3):b+4]=-np.inf
    zero=np.zeros(6)
    opts=[zero]+sorted([np.array(t,float) for t in trial],key=loss)[:4]
    results=[]
    for v in opts:
        direction=[(-11,11),(-11,11),(-14,14),(-18,18),(-18,18),(-18,18)]
        fit=minimize(loss,v,method='Powell',bounds=[(a+b,a+c) for a,(b,c) in zip(v,direction)],options={'maxiter':6,'xtol':.05,'ftol':.0001})
        results.append(fit.x)
    win=min(results+[zero],key=loss);before=values(zero);after=values(win)
    tr=float((after-before)[u].mean());test=float((after-before)[~u].mean())
    use=int(tr>.008 and test>.006 and after[~u].mean()>.024)
    return dict(page=p,train=sum(u),test=sum(~u),old=norm(before[~u].mean()),new=norm(after[~u].mean()),training_gain=norm(tr),held_gain=norm(test),use=use,
                **{c:norm(v) for c,v in zip(['dx','dy','xx','xy','yx','yy'],win)})
def apply(b,a):
    if not a or int(a['use'])==0:return b
    x=(.5*(float(b['left'])+float(b['right']))-700)/650;y=(float(b['center'])-950)/860
    dx,dy,xx,xy,yx,yy=[float(a[c]) for c in ('dx','dy','xx','xy','yx','yy')]
    z=dict(b)
    for c in ['left','right']:
        z[c]=round(float(b[c])+dx+xx*(float(b[c])-700)/650+xy*y,3)
    z['width']=round(float(b['width'])*(1+xx/650),3)
    z['center']=round(float(b['center'])+dy+yx*x+yy*y,3)
    return z
def main(pilot):
    pages=defaultdict(list)
    for b in read('boxes',last):pages[b['page']].append(b)
    res=[]
    targets=Counter(a['page'] for a in read('positions'))
    for p,n in targets.most_common():
        if pilot and p not in ['f103r','f108v','f116r','f111v','f78r','f105r','f112v','f104v','f84v','f79v']:continue
        if n<4:continue
        a=register(p,pages[p])
        if a:res.append(a)
        if a and (pilot or len(res)%10==0):print(*a.values(),flush=True)
    save('gap_pilot' if pilot else 'gaps',res)
if __name__=='__main__':main('--pilot' in sys.argv)
