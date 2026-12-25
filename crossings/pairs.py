"""Contrast upper qo-/o- keeping the rest identical, plus lower-shape checks."""
from edges import *
def run():
    out=[];saved=[];alternatives=[]
    for code,join in [('ZL',False),('ZL',True),('IT',False),('RF',False)]:
        name=code+('_join' if join else '')
        rows=[a for a in edge_rows(code,join) if not a['other']]
        allrows=list(generate(code,join))
        for typ in ['q','y']:
            base=[]
            for a in rows:
                if a['edge']!=typ:continue
                u=a['upper']
                if typ=='q':
                    if not u.startswith(('qo','o')):continue
                    root=u.removeprefix('q')
                else:
                    if u.endswith('yy'):continue
                    root=u.removesuffix('y')
                if len(root)<2:continue
                base.append(dict(a,root=root,sh=int(a['typ']=='ch')))
            for match in ['page','page_bin','page_no_role','hand','hand_bin']:
                vals=[]
                for r in base:
                    cond=r['bin'] if match.endswith('_bin') else None
                    vals.append(dict(r,tail=(r['root'],cond),page=r['hand'] if match.startswith('hand') else r['page'],
                               role='' if match.endswith('no_role') else r['role'],original_page=r['page']))
                stat=compare(vals,'word')
                if match.startswith('hand'):stat.update(sheets='',cluster='')
                if match.startswith('page') and not match.endswith('bin'):
                    spread=precision(vals,'word')
                    if spread.get('hi',0)>1e6:spread['hi']='unbounded'
                else:spread={}
                out.append(dict(reading=name,edge=typ,match=match,n=len(vals),**stat,lo=spread.get('lo',''),hi=spread.get('hi','')))
                if name=='ZL' or match=='page':print(*out[-1].values(),flush=True)
                if name=='ZL' and match=='page':
                    gs=defaultdict(list)
                    for a in vals:gs[groupkey(a,'word')].append(a)
                    for g in gs.values():
                        if len({r['hit'] for r in g})!=2:continue
                        for r in g:saved.append({k:r[k] for k in ('edge','page','hand','role','root','line','uj','upper','j','prev','text','bin','hit','typ')})
        for label,pattern in [('two','^[aeoinry]{2}'),('round','^(?:ee|oe|oo|eo|och|oai|ai|oi|or|ar)'),('all_low','^[aeoinry]+$')]:
            for typ in ['q','y','both']:
                v=[dict(a,tail=a['prev'],sh=int(a['typ']=='ch')) for a in (rows if typ!='both' else allrows) if
                    (typ=='both' or a['edge']==typ) and ((a['typ']=='ch' and (label!='all_low' or re.fullmatch('ch[aeoinry]*',a['text']))) or re.match(pattern,a['text']))]
                for mode in ['page','word']:
                    st=compare(v,mode)
                    alternatives.append(dict(reading=name,lower=label,edge=typ,match=mode,n=len(v),**st))
                    if name=='ZL' and label=='two':print(*alternatives[-1].values(),flush=True)
    writecsv('upper_tests.csv',out);writecsv('upper_pairs.csv',saved);writecsv('low.csv',alternatives)
if __name__=='__main__':run()
