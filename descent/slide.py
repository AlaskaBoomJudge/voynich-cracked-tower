"""Does the space before the word widen when the upper stroke is just left of the predicted tall letter?"""
from locate import *
def build():
    words=read('words.csv')
    db={a['id']:a for a in words}
    lines=defaultdict(list)
    for a in words:lines[a['page'],int(a['line'])].append(a)
    out=[]
    for v in read('prefix_sites.csv'):
        if v['place']!='prior' or v['pre'] not in ['o','qo'] or v['id'] not in db:continue
        b=db[v['id']];p=b['page'];l=int(b['line']);s=float(b['s'])
        left=float(db[tag(p,l,int(b['j'])-1)]['x2']);gap=(float(b['x'])-left)/s
        if not -.05<=gap<=.40:continue
        pos=left+s*(.28+float(v['dx']))
        by=defaultdict(list)
        for z in lines[p,l-1]:
            for k,x,allow in [(z['text'][0],float(z['x'])+.1*s,'qo'),(z['text'][-1],float(z['x2'])-.12*s,'yn')]:
                d=(x-pos)/s
                if k in allow and abs(d)<=.2000001:by['tail' if k in 'qy' else 'control'].append((d,k,z['id']))
        group='tail' if by['tail'] else 'control'
        if len(by[group])!=1:continue
        d,k,uid=by[group][0]
        if abs(d)<1.e-7:continue
        out.append(dict(**{key:v[key] for key in ['page','sheet','pre','role','id','text','prior','tall','letter']},
               gap=round(gap,6),group=group,kind=k,upper=uid,delta=round(d,6),left=int(d<0)))
    return out
def measure(rows,fields):
    g=defaultdict(list)
    for r in rows:g[tuple(r[k] for k in fields.split())].append(r)
    by=defaultdict(lambda:np.zeros(2));n=0
    for vals in g.values():
        a=[r['gap'] for r in vals if r['left']];b=[r['gap'] for r in vals if not r['left']]
        if not a or not b:continue
        w=len(a)*len(b)/len(vals)
        n+=len(vals);by[vals[0]['sheet']]+=w*np.array([np.mean(a)-np.mean(b),1])
    if len(by)<2:return dict(n=len(rows),used=n,sheets=len(by),estimate='',lo='',hi='')
    block=np.array(list(by.values()))
    draw=block[np.random.default_rng(511).integers(len(block),size=(8000,len(block)))].sum(1)
    lo,hi=np.quantile(draw[:,0]/draw[:,1],[.025,.975])
    return dict(n=len(rows),used=n,sheets=len(by),estimate=round(block[:,0].sum()/block[:,1].sum(),5),lo=round(lo,5),hi=round(hi,5))
if __name__=='__main__':
    a=build()
    write('slide.csv',a);tot=[]
    for t in ['1','0']:
        for c in ['tail','control','q','y']:
            z=[r for r in a if r['tall']==t and c in [r['group'],r['kind']]]
            for f in ['page pre kind role','page pre kind prior','page kind text']:
                rec=dict(tall=t,source=c,match=f,**measure(z,f));tot.append(rec)
                if f=='page pre kind role':print(*rec.values())
    write('slide_tests.csv',tot)
