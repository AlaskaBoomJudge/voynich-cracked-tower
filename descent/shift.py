"""Where could a gallows fit? Select locations first, then measure additional heads."""
from inside import *
from heads import selection, detect, image, blur
from trace import ridge
def extra(need):
    cache={(a['id'],a['side']):a for a in read('traces.csv')}
    pending=need-cache.keys()
    p='';ex=[]
    for a in selection():
        key=a['id'],a['side']
        if key not in pending:continue
        if p!=a['page']:
            p=a['page'];ink=image(p);soft=np.pad(blur(ink,.52),44)
        res=detect(ink,a['kind'],a['ax'],a['ay'],a['width'],a['height'])
        if res is None:continue
        score,shape,sz,skew,x,y=res
        trace=ridge(soft,a['kind'],x+44,y+44)
        trace['xend']-=44;trace['yend']-=44
        r=dict(**a,score=round(score,4),shape=round(shape,4),sz=sz,skew=skew,x=x,y=y,**trace)
        cache[key]=r;ex.append(r)
    if ex:write('additional.csv',ex)
    print('Additional traces',len(ex),flush=True)
    return cache
def sites():
    d=matches();s=scale();out=[];possible=[]
    for a in prepare():
        m=re.match('^(qo|o|ch|sh)(.*)$',a['text'])
        if not m:continue
        pre,rem=m.groups()
        dx={'o':.2,'qo':.4,'ch':.3,'sh':.3}[pre]
        p=a['page'];l=int(a['line']);j=int(a['id'].split('.')[2]);prev=d[p,l][j-1]
        startx=prev['x']+prev['w']+.10*s[p] if a['place']=='prior' else d[p,l][j]['x']
        x=startx+(.18+dx)*s[p]
        align=[]
        for i,z in d[p,l-1].items():
            for kind,side,loc,ok in [('q','start',z['x']+.1*s[p],z['text'].startswith('q')),('y','end',z['x']+z['w']-.12*s[p],z['text'].endswith('y'))]:
                if ok and abs(loc-x)<=.12000001*s[p]:align.append((tag(p,l-1,i),side,kind,round((loc-x)/s[p],4)))
        hit=int(bool(align))
        assert hit==a['values'][10+round(dx*20)]
        gallows=re.match('^c?([ktpf])',rem)
        letter=gallows[1] if gallows else rem[:1]
        mark=int(bool(gallows))
        main={k:a[k] for k in ('id','page','line','hand','sheet','role','rowtype','prev','prior','text','up','up_left','up_right','down','band','place')}
        rec=dict(**main,pre=pre,remainder=rem,letter=letter,tall=mark,opening='yes' if mark else 'no',hit=hit,dx=dx,
              on_q=int(any(t[2]=='q' for t in align)),on_y=int(any(t[2]=='y' for t in align)),
              **{'s'+str(j):a['values'][10+j] for j in range(-6,15)})
        out.append(rec)
        if a['place']=='prior' and len(align)==1:possible.append((rec,*align[0]))
    write('prefix_sites.csv',out)
    print('Required',len(possible),flush=True)
    cache=extra({(i,s) for a,i,s,k,d in possible})
    rows=[]
    for a,i,side,k,dx in possible:
        tr=cache.get((i,side))
        if not tr:continue
        flds={f:tr[f] for f in ['x','y','xend','yend','shape','sz','peak','weak','drop','strong','strict','reaches']}
        rows.append(dict(**{ki:v for ki,v in a.items() if not re.fullmatch('s-?[0-9]+',ki)},upper=i,kind=k,dist=dx,**flds))
    write('landing.csv',rows)
if __name__=='__main__':sites()
