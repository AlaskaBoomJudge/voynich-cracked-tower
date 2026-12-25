"""Measure each word's writing height and ink darkness on the scan. Word rectangles only say where to look."""
import re,json,gzip,csv,difflib,sys,os
import numpy as np
from PIL import Image
from scipy.ndimage import percentile_filter,gaussian_filter,gaussian_filter1d
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(H,'..','..')
F={'ZL':'data/raw/zl/ZL3b-n.txt','IT':'replication/IT2a-n.txt'}
boxes=json.loads(gzip.decompress(open(W+'/interruptions/boxes.json.gz','rb').read()))
maps={r['page']:{k:float(v) for k,v in r.items() if k!='page'} for r in csv.DictReader(open(W+'/crossings/maps.csv'))}
def parse(code):
    """page -> meta, lines: (locus, newparagraph, [words], [segment number of each word])"""
    P={}
    for l in open(os.path.join(W,F[code]),encoding='utf8',errors='replace'):
        if m:=re.match(r'<(f\w+)>\s*<!(.*)>',l):
            g=lambda k:(re.search(r'\$%s=(\S)'%k,m[2]) or [0,'0'])[1]
            P[m[1]]=dict(hand=g('H'),sheet=g('Q')+g('B'),sec=g('I'),lines=[]); continue
        m=re.match(r'<(f\w+)\.(\w+),(.)(..)>\s*(.*)',l)
        if not m or m[1] not in P: continue
        s=m[5]; beg='<%>' in s
        s=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',s); s=re.sub(r'@\d+;?','?',s); s=s.replace('<->','.|.'); s=re.sub(r"<[^>]*>|[{}']",'',s)
        w=[];g=[];k=0
        for x in re.split(r'[.,\s]+',s):
            if x=='|': k+=1
            elif x: w.append(x);g.append(k)
        P[m[1]]['lines'].append(dict(loc=m[2],text=m[4][0]=='P',beg=beg,w=w,g=g))
    return P
def match(lines,bx):
    """box number for every word, by order on the page; same-length mismatched stretches of up to 4 words accepted"""
    t=[x for l in lines for x in l['w']]; o=[-1]*len(t)
    sm=difflib.SequenceMatcher(None,t,[b[0] for b in bx],autojunk=False)
    for tag,a,b,c,d in sm.get_opcodes():
        if tag=='equal' or (tag=='replace' and b-a==d-c<=4):
            for i in range(b-a):o[a+i]=c+i
    it=iter(o)
    return [[next(it) for _ in l['w']] for l in lines]
def page(p):
    """For every box: x0,x1, box centre y, ink height y (centre of the small-letter band), sharpness, darkness"""
    im=np.asarray(Image.open(f'{W}/data/raw/beinecke_half/{p}.jpg').convert('RGB'),dtype=np.float32); lum=im@np.array([.299,.587,.114],np.float32)
    small=np.asarray(Image.fromarray(lum).resize((lum.shape[1]//6,lum.shape[0]//6),Image.BOX))
    bg=gaussian_filter(percentile_filter(small,80,size=9),2); bg=np.asarray(Image.fromarray(bg).resize(lum.shape[::-1],Image.BILINEAR))
    n=lum/np.maximum(bg,1); ink=np.clip(1-n-.12,0,.5)
    m=maps[p]; out=[]
    for w,x,y,ww,h in boxes[p]:
        x0=m['x0']+x*m['sx'];x1=x0+ww*m['sx'];yc=m['y0']+(y+h/2)*m['sy']; hh=h*m['sy']
        r=[x0,x1,yc,hh,None,0,None,0]
        a,b=int(max(x0,0)),int(min(x1,lum.shape[1])); g=yc+hh/2-9-(9 if set(w)&set('ygmq') else 0); g=max(g,yc-8) if hh<45 else g; c,d=int(g-34),int(g+35)  # expected middle of small letters
        if b-a>=8 and c>=0 and d<=lum.shape[0]:
            q=ink[c:d,a:b]; prof=np.minimum(q,.25).mean(1); band=gaussian_filter1d(prof,1.0)
            # band score: ink inside an 13-px band minus the flanks above and below
            k=np.r_[-np.ones(7)*.5,np.ones(13),-np.ones(7)*.5]/13; s=np.convolve(band,k[::-1],'same')
            lo,hi=max(19,int(yc-hh/2+4)-c),min(50,int(yc+hh/2-4)-c+1); lo=min(lo,33); hi=max(hi,36); i=lo+int(s[lo:hi].argmax()); 
            if 0<i<len(s)-1 and (s[i]>s[i-1] or s[i]>s[i+1]):
                e=s[i-1]-2*s[i]+s[i+1]; f=i+(.5*(s[i-1]-s[i+1])/e if e else 0); r[4]=c+f; r[5]=float(s[i])
                nb=n[max(0,c+i-9):c+i+10,a:b]; dk=nb[nb<.80]
                if dk.size>=25: r[6]=float(np.mean(np.sort(dk)[:max(10,int(dk.size*.5))])); r[7]=int(dk.size)
        out.append(r)
    return out
if __name__=='__main__':
    ps=sys.argv[1:] or [p for p in boxes if p in maps and os.path.exists(f'{W}/data/raw/beinecke_half/{p}.jpg')]
    D={}
    for p in ps: D[p]=page(p)
    json.dump(D,gzip.open(H+'/words.json.gz','wt')); print(len(D),sum(map(len,D.values())))
