"""Run the same tests on three IVTFF files. RF uses ZL paragraph markers by locus."""
from pathlib import Path
import sys, itertools, hashlib
home=Path(__file__).resolve().parent
for p in ('sequences','labels'):sys.path.insert(0,str(home.parent/p))
from tracks import *
from panels import clean,counts,score,exact
import bursts, motifs
sources={'ZL':voynich.DEFAULT_PATH,'IT':home/'IT2a-n.txt','RF':home/'RF1b-er.txt'}
def loc(r):return (r.page,r.locus)
def records(code):
    rows=voynich.load(sources[code])
    if code=='RF':
        source={loc(r):r for r in voynich.load()}
        for r in rows:
            if loc(r) in source:r.para_start=source[loc(r)].para_start
    return rows
def paragraphs(rows):
    ps=[]
    for r in rows:
        if r.kind!='P' or r.subkind not in ('0','1'):continue
        if not ps or r.para_start or r.page!=ps[-1][0].page:ps.append([])
        ps[-1].append(r)
    return ps
def rawbody(code):
    return {m.groups()[:2]:m.groups()[-1] for x in sources[code].read_text(encoding='latin1').splitlines() if (m:=voynich._LOCUS.match(x))}
def segments(text,join=False):
    parts=[]
    for part in text.split('<->'):
        line=voynich._clean(part)[0]
        parts.append(voynich._split(line.replace(',','') if join else line)[0])
    return parts
def spelling(b):
    return next((p or 'bare' for p in ('qo','o','y','') if b.startswith(p) and len(b)>len(p) and b[len(p)] in 'ktpf'),None)
def detect(code,ps,joined=False):
    raw=rawbody(code)
    restarts=defaultdict(Counter);ds=defaultdict(lambda:[[],[]]);op=Counter()
    wide=defaultdict(list);gaplog=[];tokens=0
    for i,para in enumerate(ps):
        for r in para:
            ts=r.words(not joined)
            for k,w in enumerate(ts):
                if not ok(w):continue
                tokens+=1;a=parse(w)[1]
                if a in HEADS:wide[i].append((a,Event(r,k,ts)))
            blocks=segments(raw[loc(r)],joined)
            for j,block in enumerate(blocks[1:],1):
                if not block or not ok(block[0]):continue
                b=block[0];p=spelling(b)
                if not p:continue
                restarts[r.para_start][p]+=1
                gaplog.append([code,*loc(r),j,int(r.para_start),blocks[j-1][-1] if blocks[j-1] else '',b,p])
            for a,b in zip(ts,ts[1:]):
                if not ok(a) or not ok(b) or a=='y' or end(a) not in ('r','s','y'):continue
                flag=int(end(a)=='y')
                if b.startswith(('da','a')):
                    ds[i,b.removeprefix('d')][flag].append((int(b[0]=='d'),r,a,b))
        for r,s in zip(para,para[1:]):
            u,v=r.words(not joined)[0],s.words(not joined)[0]
            if all(ok(w) and w.startswith(('o','qo')) for w in (u,v)):op[u[0]+v[0]]+=1
    print('join',joined,'lines',sum(map(len,ps)),'paragraphs',len(ps),'words',tokens)
    print('tall restarts later then opening',restarts[False],restarts[True])
    for row in gaplog:
        if row[-1]=='bare':print('bare',*row)
    print('consecutive o/qo',op,round((op['qo']+op['oq'])/op.total(),4))
    direct=Counter((k,b[0]) for rec in ds.values() for k,L in enumerate(rec) for b in L)
    pairs=Counter(b[0]-a[0] for l,r in ds.values() for a in l for b in r)
    print('d after r/s or long y',direct,round((direct[0,0]+direct[1,1])/direct.total(),4),'paired',pairs)
    for l,r in ds.values():
        for a,b in itertools.product(l,r):
            if a[0]>b[0]:print('reverse',*loc(a[1]),*a[2:],*loc(b[1]),*b[2:])
    return wide,gaplog
def labeltest(rows):
    G=defaultdict(list);lab=[];ring=[]
    for p,rr in itertools.groupby(rows,lambda r:r.page):
        rr=list(rr)
        if rr[0].section not in ('P','Z'):continue
        l=[r for r in rr if r.kind=='L']
        if rr[0].section=='P':
            c=[r for r in rr if r.kind=='P' and r.subkind in ('0','1')]
            if l and c:G[rr[0].quire].append((l,c))
        else:
            lab.append(list(clean(l,'concat')));ring.append(list(clean([r for r in rr if r.kind=='C'])))
    a=np.array([score(v).mean() for v in lab]);b=np.array([score(v).mean() for v in ring])
    print('Z labels L/C/paired cuts and p',*[tuple(map(float,exact(x))) for x in (a,b,a-b)])
    print('Z labels early/late N,a,e',*[list(map(int,counts(sum(u,[]))[:3])) for u in (lab[:7],lab[7:])])
    print('pharma',list(map(len,G.values())))
    motifs.detail(list(G.values()),'all','joined')
    motifs.detail(list(G.values()),'all','unique')
if __name__=='__main__':
    with (home/'gaps.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['file','page','locus','gap','para_start','before','word','prefix'])
        for code,path in sources.items():
            print(code,path.name,hashlib.sha256(path.read_bytes()).hexdigest())
            rows=records(code);ps=paragraphs(rows)
            wide,gaplog=detect(code,ps);wr.writerows(gaplog)
            if any(',' in r.joins for para in ps for r in para):detect(code,ps,True)
            labeltest(rows)
            bursts.run(wide,499)
