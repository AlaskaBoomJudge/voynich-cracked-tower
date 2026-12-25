"""An alternative y at the same spelling or same ending, holding the first stroke fixed."""
from pairs import *
def run():
    g=data();i,j,f,z=edges(g);words=stream()
    mid=arr(g,'order')[i]+1
    no_y=np.array(['y' not in w.text for w in words])[mid]
    f['skip_clean']=f['skip1']&no_y
    d=abs(arr(g,'sweep')[i]-arr(g,'sweep')[j]);tst=[]
    sets={k:groups([(a['page'],a['hand'],a[k]) for a in g]) for k in ['text','prior']}
    for name in ['adjacent','skip1','near','next','skip_clean']:
        for k in ['text','prior']:
            for kind in ['any','other']:
                out=[];egs=[]
                for e in np.flatnonzero(f[name]&z['different']):
                    u,v=i[e],j[e]
                    a,b=g[u],g[v]
                    if kind=='other' and a['prior']==b['prior']:continue
                    dif=[]
                    for src,alt in [(a,b),(b,a)]:
                        refs=sets[k][(alt['page'],alt['hand'],alt[k])]
                        ref=[g[q] for q in refs if g[q]['text']!=src['text'] and g[q]['id']!=alt['id'] and
                             (abs(g[q]['line']-src['line'])>=3 or (g[q]['line']==src['line'] and abs(g[q]['j']-src['j'])>=4))]
                        if ref:dif.append(np.mean([abs(c['sweep']-src['sweep']) for c in ref]))
                    if dif:egs.append(dict(page=a['page'],sheet=a['sheet'],hand=a['hand'],a=a['id'],b=b['id'],obs=d[e],exp=np.mean(dif)))
                for p,s in by(egs,'page').items():
                    out.append(dict(mode='repeat',variant=k,condition=kind,adjust=0,relation=name,page=p,sheet=s[0]['sheet'],hand=s[0]['hand'],
                      n=len(s),obs=sum(a['obs'] for a in s),exp=sum(a['exp'] for a in s)))
                tst+=summary(out)
    put('same_word',tst)
    selected=[]
    for p,ix in groups(arr(g,'page')[i]).items():
        v=ix[z['different'][ix]]
        good=v[f['skip_clean'][v]]
        if len(good):
            a=g[i[v[0]]]
            selected.append(dict(mode='main',variant='sweep',condition='different',adjust=0,relation='skip_clean',page=p,sheet=a['sheet'],hand=a['hand'],
                  n=len(good),obs=d[good].sum(),exp=len(good)*d[v].mean()))
    put('no_y',summary(selected))
if __name__=='__main__':run()
