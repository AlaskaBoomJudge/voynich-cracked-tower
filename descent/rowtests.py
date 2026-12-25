"""Check direction, locality, and variation in the available space between rows."""
from reach import *
def run():
    data=read('rows.csv')
    out=[];bins=[]
    def measure(sample,v,cue,keys,targets):
        for outcome in targets:
            rec=dict(sample=sample,cue=cue,match=keys,target=outcome,**fit(v,lambda a:float(a[cue])/5 if a[cue] else None,outcome,keys))
            if outcome=='ch' or sample=='all' and keys=='page role rowtype':print(*rec.values(),flush=True)
            out.append(rec)
    common=['ch','marked','sh','tall','benches']
    measure('all',data,'up','page role rowtype',common+['d','o','q','l','a','r','s','y'])
    for key in ['page','page role rowtype hit','page role prev','page line','page role tail']:
        measure('all',data,'up',key,common if 'tail' not in key else ['marked'])
    for label,g in [('no_qy',[a for a in data if a['hit']=='0']),('qy',[a for a in data if a['hit']=='1']),('ordinary',[a for a in data if a['rowtype']=='line' and a['role']=='inside']),*[(h,[a for a in data if a['hand']==h]) for h in '123']]:
        measure(label,g,'up','page role rowtype',common)
    for col in ['earlier','down','up_box','up_left','up_right']:
        v=[r for r in data if r[col]]
        for m in ['up',col]:
            measure('paired_'+col,v,m,'page role rowtype',common)
    for s,v in [('all',data),('interior',[r for r in data if r['rowtype']=='line' and r['role']=='inside']),('no_qy',[r for r in data if r['hit']=='0'])]:
        for x,y in [(0,27),(27,30),(30,33),(33,36),(36,39),(39,45),(45,100),(0,30),(30,35),(35,100)]:
            z=[r for r in v if x<=float(r['up'])<y]
            bins.append(dict(sample=s,minimum=x,stop=y,n=len(z),**{k:sum(r['opening']==k for r in z) for k in ['ch','sh','tall','d','o','q','l','a','r','s','y']}))
    write('rowtests.csv',out);write('rowbins.csv',bins)
if __name__=='__main__':run()
