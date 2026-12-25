"""Manual reading of lower landmarks with a separate upper-ink check.
Group means per face and spelling receive equal weight. Units are native 1,400-wide scan pixels."""
from contrast import *
import json
def join():
    raw=read('windows');cor=read('corrected')
    pos={a['id']:a for a in read('positions')}
    ink={a['id']:a for a in read('registered')}
    marks=(base/'rulers.txt').read_text().splitlines()
    redo={int(t.split()[0]):t.split()[1:] for t in (base/'revisions.txt').read_text().splitlines()}
    top=(base/'upper.txt').read_text().split()
    assert len(marks)==len(raw)==len(top)==len(cor)==141 and len(redo)==42
    out=[]
    for i,(b,c,v,t) in enumerate(zip(raw,cor,marks,top),1):
        assert b['id']==c['id']
        a=pos[b['id']];m=ink[b['id']]
        left=int(c['x'] if i in redo else b['x'])
        p,l,o,k=[int(z)+left for z in redo.get(i,v.split())]
        assert p<l<o<k and ((o-l>15)==(a['pre']=='qo'))
        # Roundoff in the transform can put an exact tie just to one side.
        d=float(a['a_dx']);s=float(c['s']);E=float(c['last'])+s*(.68 if a['pre']=='qo' else .48)
        obs=None if t=='X' else int(c['x'])+min(map(int,t.split('/')),key=lambda x:abs(int(c['x'])+x-(E+s*d)))
        quality=min(float(m['oscore']),float(m['pscore']))
        r=dict(case=i,**{key:a[key] for key in ['page','sheet','hand','id','text','role','rowtype','prior','prev','pre','letter','a_id','a_kind','a_dx']},
            rerated=int(i in redo),score=quality,expected=norm(E),prior_x=float(c['last']),scale=s,upper_x=obs if obs else '',ambiguous=int('/' in t),
            p=p,l=l,o=o,k=k,y=int(c['y'])+33 if i!=26 else 455,delta=norm(d*s),side='left' if d<0 else 'right',
            ink_delta=norm(obs-E if obs else None),ink_p=norm(obs-p-s*(.68 if a['pre']=='qo' else .48) if obs else None),
            gap=l-p,lead=o-l,span=k-o,location=k-p,roundpos=o-p,internal=k-l,
            auto_o=norm(float(m['ox'])-o),auto_k=norm(float(m['stem'])-k),archive_gap=norm(float(a['gap'])*s/100),
            archive_word=norm(float(a['word'])*s/100))
        out.append(r)
    return out
metrics=['location','gap','lead','span','roundpos','internal','archive_gap','archive_word']
def contrasts(rows,feature='delta',margin=.01,keys='page text',rescale=False):
    res=[]
    for key,vals in group(rows,keys).items():
        left=[a for a in vals if a[feature]!='' and float(a[feature]) < -margin]
        right=[a for a in vals if a[feature]!='' and float(a[feature]) > margin]
        if not left or not right:continue
        def avg(v,k):return sum(r[k]*(100/r['scale'] if rescale else 1) for r in v)/len(v)
        a=left[0]
        res.append(dict(**{k:a[k] for k in ('page','hand','sheet','text')},
            left=' '.join(str(r['case']) for r in left),right=' '.join(str(r['case']) for r in right),n=len(left)+len(right),
            **{k:avg(left,k)-avg(right,k) for k in metrics}))
    return res
def stats(z,tag,hand,B=16000):
    if not z:return [],None
    X=np.array([[r[k] for k in metrics] for r in z])
    s=np.array([a['sheet'] for a in z]);units=np.unique(s);n=len(units)
    bl=np.array([np.r_[X[s==v].sum(0),sum(s==v)] for v in units])
    mean=X.mean(0);med=np.median(X,axis=0);bounds=np.full((2,X.shape[1]),np.nan);draw=None
    pos=(X>1e-7).sum(0);neg=(X< -1.e-7).sum(0)
    if n>=3:
        W=np.random.default_rng(918+int(hand if hand!='all' else 0)).multinomial(n,[1/n]*n,size=B)
        bb=W@bl;draw=bb[:,:-1]/bb[:,[-1]];bounds=np.quantile(draw,[.025,.975],0)
    out=[]
    for i,m in enumerate(metrics):
        out.append(dict(sample=tag,hand=hand,field=m,groups=len(z),n=sum(r['n'] for r in z),sheets=n,
            positive=pos[i],negative=neg[i],ties=len(z)-pos[i]-neg[i],mean=norm(mean[i]),median=norm(med[i]),
            lo=norm(bounds[0,i]) if n>=3 else '',hi=norm(bounds[1,i]) if n>=3 else ''))
    return out,draw
def main():
    rows=join();save('ruler',rows);tests=[];diff=[]
    print('Reviewed',len(rows),'readable upper',sum(a['upper_x']!='' for a in rows),'sides agree',sum(a['upper_x']!='' and a['ink_delta']*a['delta']>0 for a in rows))
    print('Reliable match',[(k,sum(r['score']>=.65 and abs(r[k])<=4 for r in rows),sum(r['score']>=.65 for r in rows)) for k in ['auto_o','auto_k']])
    sets={'main':contrasts(rows),'including_tie':contrasts(rows,margin=0),'measured':contrasts(rows,'ink_delta'),
          'sure_upper':contrasts([a for a in rows if not a['ambiguous']],'ink_delta',4),
          'ink_previous':contrasts(rows,'ink_p'),'outside4':contrasts(rows,margin=4),
          'same_upper':contrasts(rows,keys='page text a_kind'),'same_role':contrasts(rows,keys='page text role'),
          'same_prior':contrasts(rows,keys='page text prior'),'same_line':contrasts([dict(r,line=r['id'].split('.')[1]) for r in rows],keys='page text line'),
          'qo':contrasts([a for a in rows if a['pre']=='qo']),'o':contrasts([a for a in rows if a['pre']=='o']),
          'unchanged':contrasts([a for a in rows if not a['rerated']]),'strict_fit':contrasts([a for a in rows if a['score']>=.65]),
          'scaled':contrasts(rows,rescale=True),'no_f75v':contrasts([a for a in rows if a['page']!='f75v']),
          'off_center':contrasts(rows,margin=2)}
    save('groups',sets['main'])
    for name,z in sets.items():
        draws={}
        for h in ['all','1','2','3']:
            sel=[a for a in z if h in ('all',a['hand'])]
            o,b=stats(sel,name,h)
            if o:
                tests+=o
                if h in ('2','3') and b is not None:draws[h]=b,np.array([a['mean'] for a in o]),set(r['sheet'] for r in sel)
        if len(draws)==2:
            x,y=draws['2'],draws['3']
            # If the hands have a sheet in common draw it once with a joint weight.
            all_sheets=sorted(x[2]|y[2])
            rs=np.random.default_rng(207);B=16000
            W=rs.multinomial(len(all_sheets),[1/len(all_sheets)]*len(all_sheets),size=B)
            cols=[]
            for h in ['2','3']:
                vals=[a for a in z if a['hand']==h]
                u=np.array([[r[k] for k in metrics] for r in vals])
                weights=W[:,[all_sheets.index(r['sheet']) for r in vals]]
                cols.append(weights@u/np.maximum(1,weights.sum(1)[:,None]))
            valid=np.logical_and.reduce([W[:,[all_sheets.index(v) for v in g[2]]].sum(1)>0 for g in [x,y]])
            lo,hi=np.quantile((cols[0]-cols[1])[valid],[.025,.975],axis=0)
            for j,k in enumerate(metrics):diff.append(dict(sample=name,field=k,hand2_minus_3=norm(x[1][j]-y[1][j]),lo=norm(lo[j]),hi=norm(hi[j])))
    save('ruler_tests',tests);save('hands',diff)
    for a in tests:
        if a['field'] in metrics[:4] and a['sample']=='main':print(*a.values())
    catalog=dict(rows=rows,groups=sets['main'])
    (base/'catalog.js').write_text('const data='+json.dumps(catalog,separators=(',',':'))+';\n',encoding='utf8')
if __name__=='__main__':main()
