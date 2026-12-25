"""Check fit / sampler parity, energy changes, source isolation, exported counts and links."""
from engine import *
from bench import prepare,collect,rawreps,compute
from inventory import comparisons,data
from cuts import components
from pathlib import Path
import re,subprocess
def load(name):
    with (ROOT/name).open() as f:return list(csv.DictReader(f))
def verify():
    ws,edges,indices,lex=prepare();jobs=json.loads((ROOT/'jobs.json').read_text())
    doc={}
    for k,ix in indices.items():
        tr=[w for w in ws if w.hand==k[0] and str(w.half)!=k[1]]
        assert not {w.sheet for w in tr}&{ws[i].sheet for i in ix}
        assert jobs[k]['model']==json.loads(pack(build(tr)['raw']))
        assert list(jobs[k]['params'])==list(MODES)
        doc[k]=[[ws[i].where(),ws[i].text,core(ws[i].text),ws[i].role,ws[i].before] for i in ix]
        assert set(jobs[k])=={'params','model','layout'}
    print('All six generator profiles match the disjoint training sheets.')
    res=subprocess.run(['node','validate.cjs'],input=pack(doc),text=True,cwd=ROOT,capture_output=True,check=True)
    q=json.loads(res.stdout);rows=load('gains.csv')
    assert len(q)==len(rows)==21937
    err=max(abs(q[r['where']][i]-float(r[k])) for r in rows for i,k in enumerate(MODES))
    print('Python and JS log gains on',len(rows),'observations for',len(MODES),'modes, max error',err)
    assert err<1e-7
    sim=load('simulation.csv')
    assert len(sim)==193
    current=[x.text for x in ws]
    first=None;start=np.array([i for i,x in enumerate(ws) if x.before!='plain'])
    for item in [None,*rawreps(1,MODES)]:
        mode='real' if item is None else item['mode']
        x=current if item is None else collect(item,indices,len(ws))
        row=next(s for s in sim if s['name']==mode and s['draw']=='0')
        stats=compute(ws,edges,indices,lex,x)
        assert all(abs(float(v)-float(row[k]))<1e-6 for k,v in stats.items())
        if mode!='real':
            init=[x[i] for i in start]
            if first is None:first=init
            assert first==init
    print('First draw reproduces all summary counts for every setting. All starting slots match across settings.')
    fixed=load('fixed.csv');rich=load('rich.csv')
    assert len(fixed)==257 and len(rich)==129
    for s in fixed+rich:
        for k in ['core_types','literal_types','raw_size','unseen','new_types']:
            assert abs(float(s[k])-float(sim[0][k]))<1e-6
    print('Vocabulary, mean length and novel-form counts invariant in 384 rearrangements.')
    cells,neighbors,x=data(ws);i,j,_,z=comparisons(ws,cells,neighbors,x)
    def contribution(a,b,d):
        res=np.zeros(9)
        res[d::3]=(x[a]==x[b])&(x[a]!=-1)
        return res
    rng=random.Random(359)
    for t in rng.sample(range(len(i)),450):
        a,b=i[t],j[t];alt={a:b,b:a}
        pairs={(min(r,s),max(r,s),d) for r in (a,b) for s,d in neighbors[r]};diff=np.zeros(9)
        for u,v,d in pairs:
            diff+=contribution(u,v,d)-contribution(alt.get(u,u),alt.get(v,v),d)
        assert (diff==z[t]).all()
    print('Independently re-summed feature differences on 450 proposed swaps.')
    # Reconcile both count tables in the report with the actual run files.
    tables=(ROOT/'FINDINGS.md').read_text(encoding='utf8')
    for start,src,groups0,names in [
        ('| Count across',sim,['real','plain','word','remainder','parts'],['same_core','changed_head','triple','four','head_ABA','head_ABAB','two_templates']),
        ('| Count | Manuscript',fixed,['real','shuffle','parts'],['same_core','changed_head','triple','head_ABA','head_ABAB','two_templates'])]:
        rows=tables[tables.index(start):].splitlines()[2:2+len(names)]
        for line,key in zip(rows,names):
            vals=line.replace('*','').replace(',','').split('|')[2:-1]
            assert len(vals)==len(groups0)
            for val,name in zip(vals,groups0):
                y=np.mean([float(r[key]) for r in src if r['name']==name])
                assert abs(y-float(val))<(.05001 if '.' in val else .50001),(key,name,val,y)
    assert len(load('unfamiliar.csv'))==2054
    print('Both manuscript count tables match the saved simulations.')
    for doc in [ROOT/'FINDINGS.md',ROOT/'METHODS.md',ROOT.parent/'START_HERE.md']:
        for target in re.findall(r'\]\(([^)]+)\)',doc.read_text(encoding='utf8')):
            if doc.parent!=ROOT and not target.startswith('persistence/'):continue
            assert (doc.parent/target).exists(),target
    html=(ROOT/'line-lab.html').read_text(encoding='utf-8')
    assert '@@' not in html and (ROOT/'machine.js').read_text().strip() in html
    print('Report links and embedded engine verified.')
if __name__=='__main__':verify()
