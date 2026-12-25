"""Inspect arrangements with the vocabulary and the raw edge glyphs on each page fixed."""
from bench import *
def run(n=64,rich=False):
    ws,edges,indices,lex=prepare()
    proc=subprocess.Popen(['node','rich.cjs' if rich else 'sampling.cjs',str(n)],cwd=ROOT,stdout=subprocess.PIPE,text=True)
    data=[];x0=[w.text for w in ws]
    actual=compute(ws,edges,indices,lex,x0)
    e=encode([(w.page,w.role,units(w.text)[0],units(w.text)[-1]) for w in ws])
    for row in proc.stdout:
        name,k,j,idx=json.loads(row)
        assert np.array_equal(e[idx],e) and len(set(idx))==len(ws)
        x=[x0[q] for q in idx]
        vals=compute(ws,edges,indices,lex,x)
        data.append((name,k,j,vals))
        if j==0 and k==0:print(name,flush=True)
    assert proc.wait()==0 and len(data)==(2 if rich else 4)*n
    with (ROOT/('rich.csv' if rich else 'fixed.csv')).open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['name','chain','draw',*actual.keys()])
        wr.writerow(['real',0,0,*actual.values()])
        for name,k,j,c in data:wr.writerow([name,k,j,*[c[s] for s in actual]])
    for key in ['same_core','same_raw','adjacent_heads','changed_head','remainder_pair','triple','four','head_ABA','head_ABAB','repeat_two_back','remainder_two_back','long_remainder','long_head','two_templates']:
        print(key,actual[key])
        for tag in (('many','instructions') if rich else ('shuffle','word','parts','combined')):
            q=np.array([v[key] for t,k,j,v in data if t==tag])
            print(' ',tag,'%.2f [%.1f,%.1f] >= %d/%d'%(q.mean(),*np.percentile(q,[5,95]),sum(q>=actual[key]),len(q)),q.reshape(4,-1).mean(1).round(1))
if __name__=='__main__':
    rich='--rich' in sys.argv
    run(64,rich)
