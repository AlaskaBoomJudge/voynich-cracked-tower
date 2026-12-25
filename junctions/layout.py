"""Recover drawing interruptions separately from spaces. Check illustration-sensitive choices."""
from boundaries import *
import json
from rules import matched
def edges():
    source={(r.page,r.locus):r for p in allparas() for r in p}
    for raw in voynich.DEFAULT_PATH.read_text(encoding='latin1').splitlines():
        m=voynich._LOCUS.match(raw)
        if not m:continue
        pg,loc,_,_,_,body=m.groups()
        if (pg,loc) not in source:continue
        r=source[pg,loc]
        parts=[voynich._split(voynich._clean(s)[0])[0] for s in body.split('<->')]
        if sum(parts,[])!=r.tokens:continue
        gaps=set(np.cumsum(list(map(len,parts)))[:-1])
        v=Row(r,r.tokens,pg,0,0,'')
        for j in range(1,len(r.tokens)-1):
            a,b=r.tokens[j-1:j+1]
            if ok(a) and ok(b):yield v,j,a,b,j in gaps,r.joins[j-1]
def layout():
    d=list(edges())
    print('all, gap, gap pages',len(d),sum(z[4] for z in d),len({v.r.page for v,j,a,b,g,s in d if g}))
    # restrict ordinary boundaries to the same illustrated pages
    pages={v.r.page for v,j,a,b,g,s in d if g}
    d=[z for z in d if z[0].r.page in pages and z[-1]=='.']
    with (dest/'drawings.csv').open('w',encoding='utf8',newline='') as f:
        wr=csv.writer(f);wr.writerow(['page','locus','hand','right_position','before','after','drawing'])
        for v,j,a,b,g,s in d:wr.writerow([v.r.page,v.r.locus,v.r.hand,j+1,a,b,int(g)])
    for p in ('G','q','d','ch/sh'):
        out=[]
        for v,j,a,b,g,s in d:
            if p=='G':
                k=next((t for t in ['qo','o','y',''] if b.startswith(t) and len(b)>len(t) and b[len(t)] in 'ktpf'),None)
                if k is None:continue
                z=bool(k);base=b[len(k):]
            elif p=='ch/sh':z=B(b);base='any'
            else:
                z=b.startswith(p);base=b[int(z):]
                if not base.startswith('o' if p=='q' else 'a'):continue
            out.append((v,j,a,base,g,z))
        print(p,'ordinary then gap: positive/total')
        for h in ('all','1','2','3'):
            print(h,[(sum(r[-1] for r in l),len(l)) for x in (False,True) for l in [[r for r in out if r[-2]==x and (h=='all' or r[0].r.hand==h)]]])
        with np.errstate(invalid='ignore'):
            for name,key in [('same page and previous ending',lambda v,j,a,b:(v.r.page,end(a))),
                ('same hand, previous ending and base',lambda v,j,a,b:(v.r.hand,end(a),b))]:
                print(name,end=' ')
                matched((v,key(v,j,a,b),g,z) for v,j,a,b,g,z in out)

def ink():
    lines=json.loads((dest.parent/'results'/'ink'/'aligned.json').read_text())
    ds=[]
    for line in lines:
        ws=sorted(line['words'],key=lambda w:w['index'])
        for a,b in zip(ws,ws[1:]):
            if a['index']+1!=b['index'] or max(a['fit'],b['fit'])>.25:continue
            if not (ok(a['text']) and ok(b['text'])):continue
            ds.append((line['folio'],a['density'],b['density'],a['text'],b['text']))
    print('aligned lines, eligible pairs and pages',len(lines),len(ds),len({r[0] for r in ds}))
    for p in ('d','q'):
        for x in (False,True):
            t=[abs(a-b) for pg,a,b,u,w in ds if end(u) in ('r','s','y') and u!='y' and w[int(w.startswith(p)):].startswith('a' if p=='d' else 'o') and ((end(u)=='y')==w.startswith(p))==x]
            print('rule',p,'agrees',x,len(t),'median absolute ink difference',round(np.median(t),5) if t else None)
if __name__=='__main__':layout();ink()
