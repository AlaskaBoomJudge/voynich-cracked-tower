"""Build the earlier image-supported set and a larger set from the same annotated corpus."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
from pathlib import Path
from collections import Counter,defaultdict
import sys,csv,re,math
import numpy as np
root=Path(__file__).resolve().parent
work=root.parent
sys.path.insert(0,str(work/'crossings'))
from overhead import matches,indices,coords
def read(name,src=root):
    with (src/(name+'.csv')).open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
def save(name,rows):
    with (root/(name+'.csv')).open('w',encoding='utf8',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=rows[0].keys());wr.writeheader();wr.writerows(rows)
def tidy(x):
    return round(float(x),6) if x is not None else ''
def key(p,l,j):return f'{p}.{l}.{j}'
def split(t):return re.fullmatch('(qo|o)([lkt])(.*)',t)
def group(rows,fields):
    g=defaultdict(list)
    for a in rows:g[tuple(a[k] for k in fields.split())].append(a)
    return g
sc={p:float(np.median([z[3] for z in arr])) for p,arr in coords.items()}
def predicted_width(rows):
    # A hypothetical tall form, with k and t pooled. Only other sheets in training.
    train=[]
    for a in read('words',work/'descent'):
        m=split(a['text'])
        if not m or m[2]=='l':continue
        y=(float(a['x2'])-float(a['x']))/float(a['s'])
        if .22<=y<=2.8:train.append(dict(pre=m[1],rest=m[3],role=a['role'],hand=a['hand'],sheet=a['sheet'],y=y))
    def feats(a):
        pre=a['pre'];r=a['rest'];h=str(a['hand'])
        v=Counter(r);v['constant']=1;v['prefix_'+pre]=1;v['end_'+r[-1:]]=1
        v['role_'+a['role']]=1;v['first_'+r[:1]]=1
        v['len']=len(r);v['ch']=r.count('ch')+r.count('sh')
        for f,w in list(v.items()):v['H'+h+'_'+f]=w*.38
        return v
    tr=[feats(a) for a in train];fields=sorted(set().union(*(v.keys() for v in tr)))
    X=np.array([[v[f] for f in fields] for v in tr],float)
    Y=np.array([a['y'] for a in train]);sheets=np.array([a['sheet'] for a in train])
    U=np.array([[v[f] for f in fields] for v in map(feats,rows)],float)
    for (s,),idx in group_indices(rows,'sheet').items():
        ok=sheets!=s;Z=X[ok]
        b=np.linalg.solve(Z.T@Z+np.eye(len(fields))*1.5,Z.T@Y[ok])
        for i,p in zip(idx,U[idx]@b):
            a=rows[i];a['expected']=tidy(p)
            slot=a['slot']
            # Requiring a plausible external span uses no target edges.
            room=slot-p if slot!='' and -.45<=slot-p<=.85 else None
            a['room']=tidy(room);a['tight']=int(room<.2) if room is not None else ''
def group_indices(rows,fields):
    g=defaultdict(list)
    for j,a in enumerate(rows):g[tuple(a[k] for k in fields.split())].append(j)
    return g
def training_places():
    # Positions of tall posts on apparently unobstructed words, relative to previous right.
    return [(r['sheet'],r['pre'],float(r['location'])/100) for r in read('aligned_sites',work/'fit') if
             r['page']!='f115v' and r['a_n']=='0' and float(r['quality'])>=.65 and .2<float(r['location'])/100<1.1]
def obstacles(p,l,top,s,x,side='tail'):
    es=[]
    for z,u in top.items():
        for f,k in [(u['x']+.10*s,u['text'][0]),(u['x']+u['w']-.12*s,u['text'][-1])]:
            valid=(f==u['x']+.10*s and k==('q' if side=='tail' else 'o')) or (f==u['x']+u['w']-.12*s and k==('y' if side=='tail' else 'n'))
            if valid and abs(f-x)<1.2*s:es.append((round((f-x)/s,7),k,key(p,l,z)))
    return sorted(es,key=lambda u:abs(u[0]))
def flags(e,d=0,step=.08,rad=.12):
    def near(x):return any(abs(t-x)<=rad+1e-7 for t,_,_ in e)
    h=near(d);le=near(d-step);ri=near(d+step)
    return int(h),int(h and le and ri),int(h and not ri),int(h and not le)
def build(code='ZL',join=False):
    db=matches(code,join);w,idx=indices(code,join);rows=[]
    ref={a['id']:a for a in read('prefix_sites',work/'descent') if a['place']=='prior' and split(a['text'])}
    gate=code=='ZL' and not join
    training=training_places();ranges={}
    for (p,l),line in db.items():
        top=db.get((p,l-1),{})
        if len(top)<2:continue
        s=sc[p]
        for b,prev in line.items():
            if prev['q']==-1:continue
            i=idx[p,str(l),b]+1;t=w[i];m=split(t.text)
            if not m:continue
            pre,z,rest=m.groups();j=b+1;u=key(p,l,j)
            assert t.j==j and t.before=='plain' and t.page==p and t.locus==str(l)
            S=''.join(t.sheet);P=prev['x']+prev['w'];opening=P+.28*s
            x=P+s*(.48 if pre=='o' else .68)
            def covered(test,pad=.14):
                return any(a['x']-pad*s-1e-9<=test<=a['x']+a['w']+pad*s+1e-9 for a in top.values())
            broad=covered(x) and covered(x+.2*s) and covered(x-.2*s)
            original=covered(opening,.10) and all(covered(opening+d*.10*s) for d in range(-3,8))
            if not (broad or original):continue
            a=ref.get(u) if gate else None
            upper=obstacles(p,l-1,top,s,x);alt=obstacles(p,l-1,top,s,x,'alt')
            d,k,uid=upper[0] if upper else (None,'','')
            hit,block,right,left=flags(upper)
            if a:assert a['text']==t.text and hit==int(a['hit']) and original
            plus=flags(upper,.45);minus=flags(upper,-.45);ctrl=flags(alt)
            # Leave the current physical sheet out when estimating the normal position range.
            if (S,pre) not in ranges:
                ranges[S,pre]=np.array([c-(.48 if pre=='o' else .68) for sh,pr,c in training if sh!=S and pr==pre])
            usual=ranges[S,pre]
            losses=np.zeros(len(usual),bool)
            for dx,_,_ in upper:losses|=abs(usual-dx)<=.12
            # The opening and two trial points are all calculated without target width or gap.
            near2=any(abs(v[0])<=.20+1e-7 for v in upper[1:])
            prior_gaps=[]
            for r in [b,b-1,b-2]:
                if r not in line or r-1 not in line or line[r-1]['q']==-1:break
                gap=(line[r]['x']-line[r-1]['x']-line[r-1]['w'])/s
                if not -.08<=gap<=.48:break
                prior_gaps.append(gap)
            incoming=float(np.mean(prior_gaps)) if len(prior_gaps)>=2 else None
            nextword=line.get(j+1)
            after=w[i+1] if i+1<len(w) and w[i+1].before=='plain' else None
            slot=(nextword['x']-P)/s if nextword and after is not None and nextword['text']==after.text else None
            target=line.get(j)
            actual=(target['x']-P)/s if target else None
            rowtype=w[idx[p,str(l),1]].role if (p,str(l),1) in idx else ''
            rec=dict(id=u,page=p,line=l,j=j,sheet=S,hand=str(t.hand),role=t.role,rowtype=rowtype,prev=prev['text'],prior=prev['text'][-1],
                     text=t.text,pre=pre,letter=z,rest=rest,y=int(z=='l'),after=after.text if after else '',main=int(bool(a)),full=int(original),broad=int(broad),
                     up=a['up'] if a else '',down=a['down'] if a else '',s=s,P=P,x=tidy(x),upper=uid,kind=k,dx=tidy(d),
                     hit=hit,blocked=block,free=int(hit and not block),right=right,left=left,other=int(near2),
                     state='blocked' if block else 'one' if hit else 'nearby' if d is not None and abs(d)<=.20+1e-7 else 'clear',
                     **{f'b{int(round(h*100))}':flags(upper,step=h)[1] for h in [.04,.06,.10]},
                     center=int(d is not None and abs(d)<=.04+1e-7),loss=tidy(losses.mean()),
                     plus=plus[0],plusblock=plus[1],minus=minus[0],minusblock=minus[1],control=ctrl[0],controlblock=ctrl[1],
                     slot=tidy(slot),width=tidy(target['w']/s if target else None),before=tidy(actual),
                     incoming=tidy(incoming),packed=int(incoming<.1) if incoming is not None else '',
                     close=int(float(a['up'])<32) if a else '',tightbelow=int(float(a['down'])<32) if a and a['down'] else '',
                     room='',tight='',expected='')
            rows.append(rec)
    if gate:
        assert {r['id'] for r in rows if r['main']}==set(ref)
    predicted_width(rows)
    print(code,join,len(rows),sum(a['main'] for a in rows),Counter(r['hand'] for r in rows),flush=True)
    return rows
if __name__=='__main__':
    for code,join in [('ZL',False),('ZL',True),('IT',False),('RF',False)]:
        save('sites' if code=='ZL' and not join else code+('_join' if join else ''),build(code,join))
        if '--main' in sys.argv:break
