"""Do upper tails predict a tall start farther to the right after a prefix?
Use the same lower positions at each offset in the horizontal scan."""
from reach import *
def prepare():
    db=matches()
    S=scale()
    out=[]
    def flag(x,s,cs):
        return int(any(abs(x-z)<=.12000001*s for z in cs))
    for a in read('rows.csv'):
        p=a['page'];l=int(a['line']);s=S[p];j=int(a['id'].split('.')[2])
        low=db[p,l];t=a['text'];prev=low[j-1]
        left=prev['x']+prev['w']+.10*s;actual=low[j]['x'] if j in low else None
        for place,anchor in [('prior',left),('actual',actual)]:
            if anchor==None:continue
            x=anchor+.18*s
            top=db[p,l-1]
            cs=[]
            for b in top.values():
                if b['text'].startswith('q'):cs.append(b['x']+.10*s)
                if b['text'].endswith('y'):cs.append(b['x']+b['w']-.12*s)
            ends=[(b['x']-.14*s,b['x']+b['w']+.14*s) for b in top.values()]
            # Require coverage across the whole central interval allowing for small word gaps.
            if not all(any(u<=x+.10*dx*s<=v for u,v in ends) for dx in range(-3,8)):continue
            f=[flag(x+.05*dx*s,s,cs) for dx in range(-10,21)]
            out.append(dict(**a,place=place,band=str(int(float(a['up'])//5)),values=f))
    return out
def subset(rows,k):
    for a in rows:
        t=a['text'];answer=None
        if k in ('ch','sh','tall'):answer=a['opening']==k
        if k=='marked' and t.startswith(('ch','sh')):answer=t.startswith('sh')
        if k in ('qo','o','ch+','sh+'):
            pre=k.rstrip('+')
            if t.startswith(pre):answer=bool(re.match('^c?[ktpf]',t[len(pre):]))
        if k in ['any','all_later']:
            if k=='any' or a['opening']!='tall':answer=bool(re.search('[ktpf]',t))
        if answer!=None:yield dict(a,opening='yes' if answer else 'no')
def run():
    rows=prepare();out=[];checks=[]
    for place in ['prior','actual']:
        base0=[a for a in rows if a['place']==place]
        for k in ['ch','sh','marked','tall','o','qo','ch+','sh+','any','all_later']:
            vs=list(subset(base0,k))
            for i in range(-10,21):
                f=lambda r:r['values'][i+10]
                a=fit(vs,f,'yes','page role rowtype',B=3000)
                out.append(dict(place=place,task=k,offset=round(.05*i,2),flagged=sum(f(v) for v in vs),**a))
            print(place,k,len(vs),[(r['offset'],r['points']) for r in out[-31:] if round(r['offset']*20)%3==0],flush=True)
            # Weighted center of the expected area is only approximate.
            initial={'o':4,'qo':8,'ch+':6,'sh+':6}
            if k not in initial:continue
            d=initial[k];g=lambda r:r['values'][10+d]
            for key in ['page role rowtype','page role band','page role prior','page line','page role rowtype hit']:
                a=fit(vs,g,'yes',key)
                checks.append(dict(place=place,task=k,offset=d*.05,**{'match':key},**a))
    write('scan.csv',out);write('prefix_tests.csv',checks)
if __name__=='__main__':run()
