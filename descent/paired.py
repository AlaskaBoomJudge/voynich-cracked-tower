"""Predict which otherwise identical form has the plume or a tall stroke.
No picking pairs by available space. Distinct pages, line role and spelling are fixed."""
from reach import *
def decompose(r):
    t=r['text']
    m=re.match('^(c[ktpf]h|ch|sh|[ktpf])',t)
    if not m:return
    a=m[0];r['form']=a if a in ['ch','sh'] else ('inserted' if a.startswith('c') else 'bare')
    r['rest']=t[len(a):]
    r['suffix']=r['rest']
    r['bound']='yes' if r['hit']=='1' else 'no'
    r['glyph']=a
    return r
def group(rows,keys):
    g=defaultdict(list)
    for r in rows:g[tuple(r[k] for k in keys.split())].append(r)
    return list(g.values())
def pair(g):
    # First occurrence of each type in reading order. Outcome differences only.
    a=next((r for r in g if r['high']),None);b=next((r for r in g if not r['high']),None)
    if not a or not b:return
    cue=lambda k:float(a[k])-float(b[k]) if a[k] and b[k] else ''
    return dict(sheet=a['sheet'],hand=a['hand'],page=a['page'],role=a['role'],suffix=a['suffix'],high=a['id'],low=b['id'],high_word=a['text'],low_word=b['text'],
          high_space=a['up'],low_space=b['up'],high_hit=a['hit'],low_hit=b['hit'],high_prev=a['prev'],low_prev=b['prev'],
          **{k:cue(k) for k in ['up','up_box','up_left','up_right','down','earlier']})
def summary(pairs,k,stat):
    ps=[r for r in pairs if r[k]!='']
    if stat=='large':ps=[r for r in ps if abs(r[k])>=5]
    w=sum(r[k]>0 for r in ps);l=sum(r[k]<0 for r in ps)
    blocks=defaultdict(lambda:np.zeros(2))
    for r in ps:
        if r[k]!=0:blocks[r['sheet']]+=[int(r[k]>0),1]
    lo=hi=pc=''
    if w+l>0:
        pc=round(w*100/(w+l),2)
        g=np.array(list(blocks.values()));n=len(g)
        boot=g[np.random.default_rng(112).integers(n,size=(12000,n))].sum(axis=1)
        lo,hi=np.round(np.quantile(100*boot[:,0]/boot[:,1],[.025,.975]),2)
    return dict(n=len(ps),tied=len(ps)-w-l,wins=w,losses=l,sheets=len(blocks),accuracy=pc,lo=lo,hi=hi)
def run():
    data=read('rows.csv')
    rows=[r for r in data if decompose(r)]
    pairs=[];results=[];reg=[]
    for name,high,low in [('plume',('sh',),('ch',)),('insert',('inserted',),('ch',)),('bare',('bare',),('ch',)),
                          ('tall',('bare','inserted'),('ch',)),('tall_vs_sh',('bare','inserted'),('sh',)),('either',('sh','bare','inserted'),('ch',))]:
        v=[dict(r,high=int(r['form'] in high),opening='yes' if r['form'] in high else 'no') for r in rows if r['form'] in high+low]
        for match in ['page role suffix','page role suffix rowtype','page role suffix rowtype hit','page role suffix hit nextq','page line suffix']:
            for k in ['up','up_left','up_right','up_box','down','earlier']:
                f=fit(v,lambda a:float(a[k])/5 if a[k] else None,'yes',match)
                reg.append(dict(task=name,match=match,cue=k,**f))
            ps=[z for g in group(v,match) if (z:=pair(g))]
            if match=='page role suffix':pairs.extend([dict(task=name,**a) for a in ps])
            for sample in ['all','large']:
                for k in ['up','up_left','up_right','up_box','down','earlier'] if match=='page role suffix' and sample=='all' else ['up']:
                    rec=dict(task=name,match=match,sample=sample,cue=k,**summary(ps,k,sample))
                    results.append(rec)
                    if k=='up' and match in ['page role suffix','page role suffix rowtype hit'] and name!='either':print(*rec.values())
    write('pairs.csv',pairs);write('choices.csv',results);write('pair_models.csv',reg)
    tests=[]
    for name,pat in [('bare_k','^k'),('bare_t','^t'),('bare_pf','^[pf]'),('in_k','^ckh'),('in_t','^cth'),('in_pf','^c[pf]h'),
                     ('first_tall','^c?[ktpf]'),('any_tall','[ktpf]'),('after_o','^oc?[ktpf]'),('after_qo','^qoc?[ktpf]'),('after_ch','^chc?[ktpf]'),
                     ('after_sh','^shc?[ktpf]'),('after_first','^(?!c?[ktpf]).+[ktpf]'),('internal_sh','^.+sh'),('internal_ch','^.+ch')]:
        v=[dict(r,opening='yes' if re.search(pat,r['text']) else 'no') for r in data]
        if name.startswith('after_') and name!='after_first':v=[r for r in v if r['text'].startswith(name[6:])]
        for key in ['page role rowtype','page line','page role rowtype prior']:
            for m in ['up','down','up_left','up_right']:
                f=fit(v,lambda r:float(r[m])/5 if r[m] else None,'yes',key)
                tests.append(dict(test=name,pattern=pat,count=sum(r['opening']=='yes' for r in v),match=key,cue=m,**f))
                if key=='page role rowtype' and m=='up':print(*tests[-1].values())
    write('otherforms.csv',tests)
if __name__=='__main__':run()
