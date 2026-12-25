"""Compare physical interruption effects and existing local cipher controls."""
from boundaries import *
from layout import edges
from rules import matched
import controls
def draw():
    d=list(edges())
    pos={(v.r.page,v.r.locus,j) for v,j,a,b,g,s in d if g}
    has={t[:2] for t in pos}
    for p in ['G','q','d']:
        data=[]
        for v,j,a,b,g,s in d:
            if (v.r.page,v.r.locus) not in has or s!='.':continue
            if p=='G':
                tag=next((x for x in ['qo','o','y',''] if b.startswith(x) and len(b)>len(x) and b[len(x)] in 'ktpf'),None)
                if tag is None:continue
                val=bool(tag)
            else:
                val=b.startswith(p)
                if not b[int(val):].startswith('o' if p=='q' else 'a'):continue
            distance=next((k for k in (0,1,-1,2,-2) if (v.r.page,v.r.locus,j-k) in pos),9)
            data.append((v,j,a,b,distance,val))
        print(p,'offset from gap, successes, total, percent. Only interrupted lines.')
        for k in (-2,-1,0,1,2,9):
            r=[z for *_,x,z in data if x==k]
            if r:print(k,sum(r),len(r),round(100*np.mean(r),2))
        print('matched on same line')
        with np.errstate(invalid='ignore'):
            matched((v,(v.r.page,v.r.locus),x==0,z) for v,j,a,b,x,z in data)
        if p=='G':
            print('bare exceptions',[(v.r.page,v.r.locus,j+1,a,b) for v,j,a,b,x,z in data if not z and x==0])
            print(Counter(next(pre for pre in ['qo','o','y',''] if b.startswith(pre)) for v,j,a,b,x,z in data if x==0))
def test(lines):
    data=[(a,b) for t in lines for a,b in zip(t,t[1:-1]) if ok(a) and ok(b)]
    print('edges',len(data))
    for p,x in [('d','a'),('q','o')]:
        vals=[(a.endswith('y'),b.startswith(p)) for a,b in data if a!='y' and end(a) in ('r','s','y') and b.startswith((x,p+x))]
        print(p,'prefixed/total after r or s, then y',[(sum(b for a,b in vals if a==z),sum(a==z for a,b in vals)) for z in (False,True)])
        if not vals:continue
        print('rule correct / majority / n',sum(a==b for a,b in vals),max(sum(b for a,b in vals),sum(not b for a,b in vals)),len(vals))
if __name__=='__main__':
    draw()
    print('ZL main');test([v.t for v in rows()])
    print('ZL paragraphs');test([r.tokens for p in allparas() for r in p])
    print('Greshko Pliny continuous');test([controls.naibbe_greshko()])
    print('Naibbe Caesar');test(controls._eva_lines(controls._read('data__controls__naibbe__naibbe_caesar_ciphertext_lines.txt')))
    for i in (1,2):
        print('self citation',i);test(controls.self_citation(i))
