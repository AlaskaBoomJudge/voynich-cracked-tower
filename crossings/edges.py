"""Match the location of an upper word edge, varying its transcription.
Exclude overlapping q/y predictions. Evaluate q among beginnings and y among endings.
"""
from prior import generate, precision
from overhead import *

def edge_rows(code='ZL',join=False):
    data=matches(code,join)
    scales={p:float(np.median([b[3] for b in v])) for p,v in coords.items()}
    for r in generate(code,join):
        p=r['page'];s=scales[p];x=r['right']+.28*s
        words=[a for a in data[p,r['line']-1].values() if a['x']-.10*s-1e-8<=x<=a['x']+a['w']+.10*s+1e-8]
        for typ in ['q','y']:
            def dist(b):
                center=b['x']+.10*s if typ=='q' else b['x']+b['w']-.12*s
                return (center-x)/s
            near=[a for a in words if abs(dist(a))<=.12000001]
            if len(near)!=1:continue
            a=near[0]
            symbol=a['text'][0 if typ=='q' else -1]
            other=r['upper_y' if typ=='q' else 'upper_q']
            assert int(symbol==typ)==r['upper_'+typ]
            yield dict(r,edge=typ,symbol=symbol,hit=int(symbol==typ),other=other,bin=int(np.clip(np.floor((dist(a)+.12000001)/.06),0,3)),
                       upper=a['text'],uj=a['j'])

def run():
    rows=list(edge_rows())
    out=[]
    for typ in ('q','y'):
        for control in ('all','o' if typ=='q' else 'n'):
            for match in ('position','bin','prev','bin_prev'):
                for target in ('ch','bench','sh','contrast','tall'):
                    if target in ('tall','sh','bench') and match not in ('bin','prev'):continue
                    rs=[]
                    for a in rows:
                        if a['edge']!=typ or a['other']:continue
                        if control!='all' and a['symbol'] not in (typ,control):continue
                        if target=='contrast' and a['typ'] not in ('ch','sh'):continue
                        key=(a['prev'] if 'prev' in match else '',a['bin'] if 'bin' in match else '')
                        event={'bench':a['typ'] in ('ch','sh'),'contrast':a['typ']=='sh'}.get(target,a['typ']==target)
                        rs.append(dict(a,tail=key,sh=int(event)))
                    val=compare(rs,'word')
                    score=precision(rs,'word') if target=='ch' and control=='all' else {}
                    obj=dict(edge=typ,control=control,match=match,target=target,n=len(rs),**val,lo=score.get('lo',''),hi=score.get('hi',''))
                    if target=='ch' or target=='contrast' and match=='bin':print(*obj.values())
                    out.append(obj)
    writecsv('edges.csv',out)
if __name__=='__main__':run()
