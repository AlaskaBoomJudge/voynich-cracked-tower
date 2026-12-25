"""Extract local ink silhouettes, in half reference-pixel units."""
from locations import *
def samples():return np.memmap(here/'donors.rgb',dtype='uint8',mode='r',shape=(400,96,100,3))
def isolate(v,a,d,cut=.34):
    k=a['sign'];upper=k in 'qy'
    y,x=np.mgrid[:96,:100];x-=50;y-=24 if upper else 74
    if upper:
        corridor=(y>=2)&(y<=d)
        if k=='q':corridor&=(abs(x+.055*y)<5+.17*y)
        else:corridor&=(x>-(6+.53*y+.009*y**2))&(x<5+.18*y)
        seed=(abs(x)<=4)&(y>=2)&(y<=7)
    else:
        corridor=(y>=-64)&(y<=1)&(x>=(-22 if k=='k' else -35))&(x<37)
        corridor&=(y<-13)|((x>-18)&(x<19))
        seed=(abs(x)<=15)&(y<-1)&(y>=-10)
    mask=(v>=cut)&corridor
    lab,c=nd.label(nd.binary_closing(mask,structure=np.ones((3,3))),np.ones((3,3)))
    selected=set(lab[seed&mask])-{0}
    main=mask&np.isin(lab,list(selected))
    if not upper:
        # Keep the two main stems and cap, suppress disconnected specks.
        candidates=sorted(selected,key=lambda i:-np.sum(lab==i))
        main=mask&np.isin(lab,candidates[:2])
    return main
def forms(cut=.34,include_rejected=False):
    ends=read('ends');v=samples()
    reject=set()
    if (here/'reject.txt').exists() and not include_rejected:
        reject={int(i) for i in (here/'reject.txt').read_text().split()}
    rows=[]
    for a,r,im in zip(read('donors'),ends,v):
        j=int(a['num']);assert a['id']==r['id'] and j==int(r['num'])
        d=int(r['end'])
        if not d or j in reject:continue
        m=isolate(tone(im),a,d,cut)
        if not m.any():continue
        y,x=np.where(m);k=a['sign'];upper=k in 'qy'
        rows.append(dict(**a,end=d,area=len(y),height=(max(y)-24 if upper else 74-min(y))/2,
                         left=(min(x)-50)/2,right=(max(x)-50)/2,mask=m))
    return rows
def check():
    out=np.array(samples()).copy()
    z=forms()
    for a in z:
        m=a['mask'];j=int(a['num'])-1;out[j,m,0]=255;out[j,m,1]=65;out[j,m,2]=70
    out.tofile(here/'masks.rgb')
    save('forms',[{k:v for k,v in a.items() if k!='mask'} for a in z])
    for k,g in by(z,'hand').items():
        for s,t in by(g,'sign').items():
            print(k,s,len(t),np.round(np.quantile([a['height'] for a in t],[0,.25,.5,.75,1]),1))
if __name__=='__main__':check()
