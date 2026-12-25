"""Analyze the second masked sample separately."""
from reach import *
def run():
    r=read('second.csv');notes=''.join((base/'second.txt').read_text().split())
    assert len(r)==len(notes)==610
    results=[];vals=[];out=[]
    info={(a['upper'],a['kind']):a for a in read('clearance.csv')}
    for a,m in zip(r,notes):
        b=info[a['upper'],a['kind']]
        assert not b['rating']
        v=dict(**a,mark=m,auto=int(int(b['drop'])>=int(a['depth'])),**{k:b[k] for k in ['id','sheet','hand','role','word','text','opening','gap','drop','slot']})
        results.append(v)
    write('check2.csv',results)
    for k in ['q','y','both']:
        z=[a for a in results if k=='both' or a['kind']==k]
        ok=[a for a in z if a['mark'] in 'RS']
        print(k,len(z),Counter(r['mark'] for r in z),len(ok),Counter((a['mark'],a['auto']) for a in ok))
        for code in 'RS':
            subset=[r for r in ok if r['mark']==code]
            stat=dict(kind=k,mark=code,n=len(subset),auto_agree=sum(r['auto']==int(code=='R') for r in subset),
                      **{o:sum(a['opening']==o for a in subset) for o in ['ch','sh','tall']})
            vals.append(stat);print(*stat.values())
        for vname,v in [('clear',ok),('all',z)]:
            for target in ['ch','marked','sh','tall']:
                for key in ['page kind','page kind slot','page kind role']:
                    for ex in ['mark','auto']:
                        if vname=='all' and ex=='mark':continue
                        obj=dict(kind=k,sample=vname,target=target,measure=ex,match=key,
                              **fit(v,lambda a:int(a['mark']=='R') if ex=='mark' else a['auto'],target,key))
                        out.append(obj)
                        if target=='ch' and ex=='mark':print(*obj.values())
    write('second_counts.csv',vals);write('second_tests.csv',out)
if __name__=='__main__':run()
