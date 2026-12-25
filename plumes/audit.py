"""Check the aligned sample, the two masked readings, and same-page and ink controls."""
from collections import Counter,defaultdict
from verify import table
from sample import root,work,write,read,ink,code
from scipy.stats import hypergeom
import numpy as np
from PIL import Image

def outcome(rows):
    ans=[]
    for method in ['scan','transcription']:
        for h in ['all','2','3']:
            z=[r for r in rows if r['opening']=='sh' and r['mark'] in 'DC' and
                r['q']!='' and h in ('all',r['hand'])]
            for r in z:r['pos']=int(r['scan']=='Q') if method=='scan' else int(r['q'])
            def cnt(m):return [sum(r['pos']==q and r['mark']==m for r in z) for q in (1,0)]
            pmf=np.array([1.]);ex=0.;obs=0;npages=0
            for p in sorted({r['page'] for r in z}):
                a=[r for r in z if r['page']==p]
                b=[r for r in a if r['mark']=='D']
                n=len(a);d=len(b);q=sum(r['pos'] for r in a)
                if d in (0,n) or q in (0,n):continue
                npages+=1
                pmf=np.convolve(pmf,hypergeom.pmf(np.arange(d+1),n,q,d))
                ex+=q*d/n
                obs+=sum(r['pos'] for r in b)
            assert abs(pmf.sum()-1)<1e-6
            two=pmf[np.abs(np.arange(len(pmf))-ex)>=abs(obs-ex)-1.e-9].sum()
            dq,do=cnt('D');cq,co=cnt('C')
            ans.append(dict(method=method,hand=h,dq=dq,dn=dq+do,cq=cq,cn=cq+co,variable_pages=npages,observed=obs,expected=round(ex,3),p=round(two,4)))
    write('within_page.csv',ans)
    for a in ans:print(*a.values())

def pairs():
    ps=table(root/'same_row.csv')
    def remove_bg(ps):
        x=np.array([[float(r[k]) for k in ['plume','base','plume_bg','base_bg']] for r in ps])
        z=np.c_[np.ones(len(ps)),x[:,2:]]
        y=x[:,:2]-z@np.linalg.lstsq(z,x[:,:2],rcond=None)[0]
        return np.corrcoef(y.T)[0,1]
    for n,s in [('all',ps),('both clear',[r for r in ps if r['both_clear']=='1']),('contains gap',[r for r in ps if r['gap']=='1'])]:
        x=np.array([[float(r[k]) for k in ['plume','base']] for r in s])
        p=sorted({r['page'] for r in s})
        counts=Counter((r['page'],float(r['plume'])*float(r['base'])>0) for r in s)
        a=np.array([[counts[t,True],counts[t,True]+counts[t,False]] for t in p])
        boot=a[np.random.default_rng(87).integers(len(a),size=(20000,len(a)))].sum(axis=1)
        print(n,'rows',len(s),'same',sum(x[:,0]*x[:,1]>0),'by page resampling',np.round(np.quantile(boot[:,0]/boot[:,1],[.025,.975]),3),
              'corr',round(np.corrcoef(x.T)[0,1],3),'after linear background adjustment',round(remove_bg(s),3))

def audit():
    rows=table(root/'review.csv');checks=table(root/'continuity.csv')
    assert len(rows)==len(set(r['tag'] for r in rows))==300
    assert all(int(r['id'])==i for i,r in enumerate(rows,1))
    src=read(ink/'aligned.json')
    n=[w for line in src for w in line['words']]
    print('Aligned',len(n),'eligible openings',sum(w['text'].startswith(('ch','sh')) for w in n))
    assert len({(r['page'],r['x'],r['y']) for r in rows})==len(rows)
    for p in set(r['page'] for r in rows):
        with Image.open(work/'data/raw/beinecke'/f'{p}.jpg') as im:
            assert list(im.size)==read(ink/(p+'.json'))['size']
            for r in rows:
                if r['page']==p:assert 12<=int(r['x'])<=im.width-86 and 57<=int(r['y'])<=im.height-28
    assert len(set(code('rightlet'+r['id']+'secondary') for r in rows))==300
    assert len([r for r in checks if r['mark']=='D' and float(r['d15'])>=4])==23
    assert sum(r['agree']=='1' for r in rows)==202
    assert [r['id'] for r in rows if r['agree']=='0']==['36','42','55']
    assert all(r['agree']=='1' for r in rows if r['mark']=='D' and r['q']!='')
    assert [(r['text'],r['following']) for r in rows[99:101]]==[('chees','aiiin'),('shees','qopdaiin')]
    assert rows[100]['row']==rows[99]['row']
    assert all(rows[i-1]['text']=='sheol' for i in (76,77,78))
    assert {r['hand'] for r in rows if r['mark']=='D'}=={'2','3'}
    print('Distinct pages with gaps',len({r['page'] for r in rows if r['mark']=='D'}))
    outcome(rows);pairs()
if __name__=='__main__':audit()
