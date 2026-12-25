"""Trace a thin descending ridge, using head and flank contrast in native scan pixels."""
from heads import image, blur
from windows import *
def ridge(ink,kind,x,y):
    # Reference contrast is the 95th percentile of the upward head window.
    peak=float(np.quantile(ink[y-10:y+2,x-12:x+4],.95))
    # Follow the strongest plausible continuation of the upper stroke. 
    center={'q':0,'y':0,'l':-3}[kind]
    dx={'q':-.06,'y':-.16,'l':-1.0}[kind]
    trail=[];a=ink[y:y+34,x-42:x+19]
    for j in range(1, min(len(a),{'q':33,'y':30,'l':21}[kind]+1)):
        exp={'q':-.07,'y':-min(1.38,.12+.069*j),'l':-1.04}[kind]
        x0=center+.52*dx+.48*exp
        best=-1e6;v=a[j]
        for col in range(max(-36,round(x0)-2),min(10,round(x0)+2)+1):
            i=col+42
            fg=float(v[i])
            radius=3 if kind=='q' else 4
            l=float(v[i-radius]);r=float(v[i+radius])
            diff=fg-.5*(l+r)
            # A horizontal stroke across both flanks is not counted as downward continuation.
            evidence=min(diff,fg-.82*min(l,r))
            value=min(evidence/(peak+1),.65)+.08*min(fg/(peak+1),.8)-(.075 if kind=='q' else .061)*(col-x0)**2
            if value>best:best=value;choice=(col,evidence,fg,l,r)
        col,diff,fg,ls,rs=choice
        point=col
        if diff<max(4,.095*peak):point=.8*x0+.2*point
        dx=.52*dx+.48*(point-center);center=point
        trail.append((col,diff,fg,ls,rs))
    def length(lim,gap):
        last=0;miss=0
        for j,(col,diff,fg,l,r) in enumerate(trail,1):
            if diff>=max(4.0,lim*peak):
                last=j;miss=0
            else:miss+=1
            if miss>gap and j>=4:break
        return last
    lens=[length(lim,g) for lim,g in [(.09,2),(.14,1),(.22,1),(.14,0)]]
    drop=lens[1]
    W=DEPTH[kind]
    return dict(peak=round(peak,2),weak=lens[0],drop=drop,strong=lens[2],strict=lens[3],
             reaches=int(drop>=W),xend=x+trail[max(0,drop-1)][0],yend=y+drop,
             path=' '.join(str(col) for col,*rest in trail),contrast=' '.join(str(round(diff)) for col,diff,*rest in trail))
def run():
    rows=read('heads.csv')
    out=[];p=None
    for a in rows:
        if a['page']!=p:
            p=a['page'];ink=np.pad(blur(image(p),.52),44)
        t=ridge(ink,a['kind'],int(a['x'])+44,int(a['y'])+44)
        t['xend']-=44;t['yend']-=44
        out.append(dict(**a,**t))
    write('traces.csv',out)
    for k in ('q','y','l'):
        rs=[a for a in out if a['kind']==k and int(a['near']) and float(a['shape'])>=.65]
        print(k,len(rs),np.round(np.quantile([[a['weak'],a['drop'],a['strong'],a['strict']] for a in rs],[.1,.25,.5,.75,.9],axis=0),1),flush=True)
if __name__=='__main__':run()
