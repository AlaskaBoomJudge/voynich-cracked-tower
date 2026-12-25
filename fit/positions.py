"""Make predictors from the previous word and upper row before reading the lower geometry."""
from measure import *
def other(a,dj):
    return a['page']+'.'+a['line']+'.'+str(int(a['j'])+dj)
def good(a):
    return float(a['oscore'])>=.55 and float(a['pscore'])>=.52 and float(a['strength'])>=1.10
def upperdata():
    boxes={a['id']:a for a in read('boxes',last)}
    words={a['id']:a for a in read('words',last)}
    cand=defaultdict(list)
    for i,b in boxes.items():
        for k in ('left','right','center','width','height'):b[k]=float(b[k])
        b['text']=words[i]['text']
        cand[b['page'],int(b['line'])].append(b)
    traces={}
    for a in read('traces',last)+read('additional',last):
        k=a['kind']
        if k=='q' or (k=='y' and a['side']=='end'):
            if float(a['shape'])<.60:continue
            # A fixed shallow depth. Avoid using the measured length to select on contact.
            dx=float(a['path'].split()[9])
            traces[a['id'],k]=float(a['x'])+dx
    return words,boxes,cand,traces
def exposures():
    words,boxes,lines,traces=upperdata()
    positions={a['id']:a for a in read('rows',last)}
    out=[]
    for i,r in positions.items():
        b=boxes.get(i)
        if not b or not re.match('^q?o[kt]',r['text']):continue
        w=words[i]
        assert w['text']==r['text']
        before=boxes[other(w,-1)];after=boxes.get(other(w,1))
        s=b['width'];gap=(b['left']-before['right'])/s
        if not -.05<=gap<=.40:continue
        pre='qo' if r['text'][0]=='q' else 'o'
        p=b['page'];l=int(b['line']);target=before['right']+s*(.68 if pre=='qo' else .48)
        above=lines[p,l-1]
        def covers(x):
            return any(a['left']-.14*s<=x<=a['right']+.14*s for a in above)
        if not all(covers(target+d*s) for d in [-.2,0,.2]):continue
        def edges(rows):
            first=[];ends=[]
            for a in rows:
                if a['text'][0] in 'qo':first.append((a['left']+.10*s,a['text'][0],a['id']))
                if a['text'][-1] in 'yn':ends.append((a['right']-.12*s,a['text'][-1],a['id']))
            return first+ends
        def near(es,x,span=.20,allow='qy'):
            return sorted([(round((t-x)/s,5),k,u) for t,k,u in es if k in allow and abs(t-x)<=span*s+1.e-6],key=lambda z:abs(z[0]))
        def fields(h,name):
            d,k,u=h[0] if h else ('','','')
            return {name+'dx':d,name+'kind':k,name+'id':u,name+'n':len(h)}
        es=edges(above);tails=near(es,target)
        # Unexposed comparison positions must have a clear interval around the target.
        alts=near(es,target,allow='on') if not tails else []
        tops=[(traces[u,k],k,u) for t,k,u in es if (u,k) in traces]
        measured=near(tops,target)
        rows=lines[p,l-2];earlier=near(edges(rows),target) if len(rows)>1 else []
        vals={**fields(tails,'a_'),**fields(alts,'ref_'),**fields(measured,'tip_'),**fields(earlier,'far_'),
              **fields(near(es,target+.5*s),'plus_'),**fields(near(es,target-.5*s),'minus_')}
        nextgap=(after['left']-b['right'])/s if after and int(w['nextq'])>=0 else None
        if nextgap is not None and not -.05<=nextgap<=.4:nextgap=None
        width=(b['right']-b['left'])/s
        out.append(dict(**{k:r[k] for k in ('id','page','line','sheet','hand','role','text','rowtype','prev','prior','up','down','up_left','up_right')},
          pre=pre,letter=r['text'][len(pre)],target=norm(target),s=norm(s),last=norm(before['right']),gap=norm(gap*100),word=norm(width*100),
          end=norm((b['right']-before['right'])/s*100),follow=norm(None if nextgap is None else nextgap*100),
          after=after['text'][0] if nextgap is not None else '',col=int(target//300),**vals))
    save('positions',out)
    print('Positions',len(out),Counter(a['hand'] for a in out))
def attach():
    ms={a['id']:a for a in read('lower')}
    _,_,lines,traces=upperdata()
    out=[]
    for a in read('positions'):
        v=ms.get(a['id'])
        if not v:continue
        s=float(a['s']);u=100/s;L=float(v['left']);R=float(v['right']);P=float(a['last']);M=float(v['stem']);O=float(v['ox'])
        # Alternative positioning using the round letter as origin. This cannot test translation.
        es=[]
        for b in lines[a['page'],int(a['line'])-1]:
            for k,x in [('q',b['left']+.10*s),('y',b['right']-.12*s)]:
                if not (b['text'].startswith(k) if k=='q' else b['text'].endswith(k)):continue
                dx=(x-O)/s-.22
                if abs(dx)<=.2000001:es.append((dx,k,b['id']))
        d,k,i=min(es,key=lambda z:abs(z[0])) if es else (None,'','')
        qgood=v['qx'] and float(v['qscore'])>=.58
        z=dict(**a,usable=int(good(v)),quality=min(float(v['pscore']),float(v['oscore'])),o_dx=norm(d),o_kind=k,o_n=len(es),
               o_id=i,location=norm((M-P)*u),roundpos=norm((O-P)*u),span=norm((M-O)*u),front=norm((M-L)*u),
               rear=norm((R-M)*u),oset=norm((O-L)*u),high=norm((float(v['stem9'])-P)*u),
               **{key:norm(float(v[key])*u) for key in ['lean','open_space','odiam','feet']},
               qpos=norm((float(v['qx'])-P)*u if qgood else None),q_to_o=norm((O-float(v['qx']))*u if qgood else None))
        out.append(z)
    save('sites',out)
    print('Sites',len(out),Counter(a['hand'] for a in out if a['usable']))
if __name__=='__main__':
    if '--attach' in sys.argv:attach()
    else:exposures()
