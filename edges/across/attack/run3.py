"""Ink-free clue: when a paragraph's rows are cut by a drawing and its LAST row has a left piece only, does that piece stop short of the drawing?
Blocks with text running on from left block to right block: the left block's last row should be as full as its other rows."""
from own import *
for code in ('IT','ZL'):
    a=[];b=[];names=[]
    for p,v in read(code).items():
        if v['sec']!='H': continue
        par=[]
        for r in v['rows']+[dict(new=True,P=False)]:
            if r['new'] and par:
                br=[q for q in par[:-1] if len(q['seg'])>1 and q['cell'][0] and q['cell'][0][-1][1] is not None]
                L=par[-1]
                if len(br)>=2 and L['cell'][0]:
                    W=np.median([x[1]-x[0] for x in INK[p]]); e=[INK[p][q['cell'][0][-1][1]][1] for q in br]
                    b+=[(np.median(e)-x)/W for x in e]
                    if len(L['seg'])==1 and L['cell'][0][-1][1] is not None: s=(np.median(e)-INK[p][L['cell'][0][-1][1]][1])/W; a.append(s); names.append((p,round(s,1)))
                    else: a.append(None)
                par=[]
            if r['P']: par.append(r)
    x=[t for t in a if t is not None]
    print(code,'paragraphs',len(a),'last row with left piece only',len(x),'of these over 1 word width short',sum(t>1 for t in x),'reaching or passing the drawing edge',sum(t<-1 for t in x),'| other left pieces over 1 word short',np.mean(np.array(b)>1).round(2),names)
