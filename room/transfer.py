"""Candidate sets specified in TRANSFER.md."""
from position import *
def buildset(code):
    db=matches(code,False);w,ix=indices(code,False);out=[]
    for (p,l),line in db.items():
        s=sc[p];top=db.get((p,l-1),{})
        if len(top)<2:continue
        for b,prev in line.items():
            if prev['q']==-1:continue
            t=w[ix[p,str(l),b]+1];m=re.fullmatch('(y|l|ch|sh|cho|che|sho|she|cheo|sheo|)([lkt])(.*)',t.text)
            if not m:continue
            pre,z,rest=m.groups();j=b+1;uid=key(p,l,j)
            assert t.j==j and t.before=='plain' and t.page==p and t.locus==str(l)
            S=''.join(t.sheet);P=prev['x']+prev['w']
            x=P+s*(.28+.2*len(pre)-.1*int(pre.startswith(('ch','sh'))))
            def covered(f):return any(a['x']-.14*s-1e-7<=f<=a['x']+a['w']+.14*s+1e-7 for a in top.values())
            if not all(covered(x+q*s) for q in [-.24,0,.24]):continue
            e=obstacles(p,l-1,top,s,x)
            ref=obstacles(p,l-1,top,s,x,'ref')
            hit,block,*unused=flags(e)
            def side(v):
                le=flags(v,-.12)[0];ri=flags(v,.12)[0]
                return le if le!=ri else ''
            out.append(dict(id=uid,page=p,line=l,sheet=S,hand=str(t.hand),role=t.role,prev=prev['text'],text=t.text,
                            pre=pre,letter=z,rest=rest,s=s,x=tidy(x),hit=hit,blocked=block,side=side(e),
                            dx=tidy(e[0][0]) if e else '',kind=e[0][1] if e else '',
                            ref=side(ref) if not flags(e,rad=.24)[0] else ''))
    return out
def run():
    res=[]
    for code in ('ZL','IT','RF'):
        v=buildset(code)
        if code=='ZL':
            assert not set(r['id'] for r in v).intersection(r['id'] for r in read('sites'))
            save('new_sites',v)
        for label,r in [('all',v),('initial',[a for a in v if not a['pre']]),('inside',[a for a in v if a['pre']])]:
            for h in ['all','1','2','3','4','5']:
                z=[a for a in r if h in ('all',a['hand'])]
                for x in ['side','ref','hit','blocked']:
                    u=[dict(a,y=int(a['letter']==('k' if x in ('side','ref') else 'l'))) for a in z if a[x]!='' and
                       ((a['letter']!='l') if x in ('side','ref') else True) and (x!='blocked' or a['hit'])]
                    for keys in ['page pre role','page pre rest','sheet hand pre rest']:
                        t,b=effect(u,x,keys)
                        res.append(dict(code=code,part=label,hand=h,x=x,match=keys,**t))
    save('transfer',res)
if __name__=='__main__':run()
