"""Native scan ink paths in a bounded strip between the rows, separate from visual scoring."""
from windows import *
from scipy import ndimage as nd
def pixels():
    return np.memmap(base/'review.rgb',mode='r',dtype='uint8',shape=(407,H,W,3))
def tone(im):
    v=im[:,:,0]*.299+im[:,:,1]*.587+im[:,:,2]*.114
    paper=np.percentile(v,85)
    dark=np.percentile(v,2)
    return (paper-v)/max(40,paper-dark)
def autobox(r,z):
    s=float(r['scale']);pr=float(r['projected_x'])
    raw=115-float(r['pitch'])*s
    # Estimate the centers of the rows, favoring the prior and horizontal ink bands.
    v=nd.gaussian_filter1d(np.minimum(1,np.maximum(0,z-.19)).mean(1),3)
    def peak(y):
        i=np.arange(H)
        return int(np.argmax(v-.045*((i-y)/12)**2))
    b=peak(116);t=peak(raw)
    m=87
    if r['stem'] and float(r['quality'])>=.53 and abs(float(r['stem'])-87)<40 and abs(float(r['base_y'])-b)<17:
        m=round(float(r['stem']));b=round(float(r['base_y']))
    # Upper tip of the head and lower mid-body. Separated by at least 24 pixels.
    t=min(t,b-36)
    return round(pr),t,m,b
def score(z,points,man=False):
    px,py,qx,qy=points
    if man:
        lx=max(0,min(px,qx)-32);rx=min(W,max(px,qx)+33)
    else:
        lx=max(0,min(px,qx)-27);rx=min(W,max(px,qx)+28)
    sy=max(0,py-6);ey=min(H,qy+7)
    crop=z[sy:ey,lx:rx];y,x=np.mgrid[sy:ey,lx:rx]
    if man:
        a=(x-px)**2+(y-py)**2<=4**2;b=(x-qx)**2+(y-qy)**2<=4**2
    else:
        a=(abs(x-px)<=17)&(abs(y-py)<=5);b=(abs(x-qx)<=19)&(abs(y-qy)<=6)
    def bridge(val,cross=False):
        ids=nd.label(crop>=val,nd.generate_binary_structure(2,1 if cross else 2))[0]
        return bool(set(ids[a]).intersection(ids[b])-{0})
    low=0;high=25
    while low<high-1:
        j=(low+high)//2
        if bridge(j*.05):low=j
        else:high=j
    return dict(link=round(.05*low,2),edge=int(bridge(.4,True)),a_ink=round(float(crop[a].max()),2),b_ink=round(float(crop[b].max()),2))
def run():
    imgs=pixels();out=[]
    for a,img in zip(read('windows'),imgs):
        z=tone(img);u=autobox(a,z)
        out.append(dict(case=a['case'],id=a['id'],upperx=u[0],uppery=u[1],lowerx=u[2],lowery=u[3],**score(z,u)))
    save('paths',out)
    for h in [.25,.40,.55]:print(h,sum(a['link']>=h for a in out))
if __name__=='__main__':run()
