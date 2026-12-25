"""Index a deterministic check of estimated positions. Sample identities are independent of upper letters."""
from positions import *
def run():
    items=read('lower');out=[]
    for accept,hands in [(1,'1235'),(0,'1235')]:
        for h in hands:
            rows=sorted([a for a in items if a['hand']==h and good(a)==accept],key=lambda a:hashid('o-post'+a['id']))
            for v in rows[:30 if accept else 5]:
                out.append(v)
    out.sort(key=lambda a:hashid('review2'+a['id']))
    save('sample',[dict(idx=j+1,**a,usable=int(good(a))) for j,a in enumerate(out)])
    print('Sample',len(out))
    if '--pixels' in sys.argv:
        # Extract the native RGB measurements in small arrays for the diagnostic display.
        windows=np.zeros((len(out),44,80,3),dtype='uint8')
        for p in sorted(set(a['page'] for a in out)):
            with Image.open(scans/(p+'.jpg')) as f:im=np.asarray(f.convert('RGB'))
            for j,v in enumerate(out):
                if v['page']!=p:continue
                x=round(float(v['ox']))-38;y=int(v['oy'])-32
                windows[j]=im[y:y+44,x:x+80]
        windows.tofile(base/'sample.rgb')
if __name__=='__main__':run()
