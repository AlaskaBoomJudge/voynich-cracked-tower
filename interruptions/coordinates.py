"""Get the Voynichese word rectangles from a pinned copy, never execute the data."""
from multiple import *
import gzip,zipfile,json,difflib,subprocess
commit='956a7c4fc39981f4d116fa3f4edfccce6d065571'
url='https://codeload.github.com/lrozanova/voynich-units/zip/'+commit
file=out/'boxes.json.gz'
def extract():
    cache=out/'units.zip'
    if not cache.exists():
        subprocess.run(['curl.exe' if sys.platform=='win32' else 'curl','-fsSL','--max-time','90','-o',str(cache),url],check=True)
    boxes={}
    with zipfile.ZipFile(cache) as z:
        for path in z.namelist():
            if '/voynichese_boxes/' not in path or not path.endswith('.js'):continue
            words,coords=json.loads(z.read(path))
            boxes[Path(path).stem]=[[words[k][0],x,y,w,h] for k,x,y,w,h in coords]
    serial=json.dumps(boxes,sort_keys=True,separators=(',',':')).encode()
    assert len(boxes)==223
    print(len(boxes),sum(map(len,boxes.values())),hashlib.sha256(serial).hexdigest())
    file.write_bytes(gzip.compress(serial,mtime=0))
def get():
    if not file.exists():extract()
    return json.loads(gzip.decompress(file.read_bytes()))
def mapping(tokens,boxes):
    # Exact word matching. Require neighboring box indices on both sides of a proposed space.
    sm=difflib.SequenceMatcher(None,tokens,[v[0] for v in boxes],autojunk=False)
    return {i+k:(j+k,n) for i,j,n in sm.get_matching_blocks() for k in range(n)}
def dataset(code='ZL',join=False):
    raw=rawbody(code);source=get()
    for page,rs in itertools.groupby(records(code),lambda r:r.page):
        if page not in source:continue
        rs=list(rs);boxes=source[page];ts=[w for r in rs for w in r.words(not join)]
        mp=mapping(ts,boxes);offset=0
        scale=float(np.median([w for _,x,y,w,h in boxes]))
        if scale<=0:continue
        for r in rs:
            ss=segments(raw[loc(r)],join)
            words=r.words(not join);idx=offset;offset+=len(words)
            if r.kind!='P' or r.subkind not in ('0','1'):continue
            assert sum(ss,[])==words
            gaps=set(np.cumsum(list(map(len,ss)))[:-1])
            for k,(a,b) in enumerate(zip(words,words[1:]),1):
                if not ok(a) or not ok(b):continue
                j,n=mp.get(idx+k-1,(-1,0));j2,n2=mp.get(idx+k,(-1,0))
                if j<0 or j2!=j+1:continue
                w1,x,y,w,h=boxes[j];w2,x2,y2,w3,h3=boxes[j2]
                assert (a,b)==(w1,w2)
                if x2<=x or abs((y2+.5*h3)-(y+.5*h))>1.5*scale or min(w,w3,h,h3)<=0:continue
                yield dict(page=page,locus=r.locus,pos=k,a=a,b=b,marked=int(k in gaps),left_box=j,right_box=j2,
                           x=x,y=y,w=w,h=h,x2=x2,y2=y2,w2=w3,h2=h3,run=n,scale=scale,distance=(x2-x-w)/scale)
if __name__=='__main__':
    if not file.exists():extract()
    for code,join in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:
        rows=list(dataset(code,join))
        if code=='ZL' and not join:
            with (out/'measured.csv').open('w',newline='') as f:
                w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
        print(code,join,'matched spaces',len(rows))
        for tag in (0,1):
            xs=[r for r in rows if r['marked']==tag];ds=[r['distance'] for r in xs]
            print('marked',tag,'n',len(xs),'pages',len({r['page'] for r in xs}),'match run>=4',sum(r['run']>=4 for r in xs),'quantiles',np.round(np.quantile(ds,[0,.01,.05,.1,.25,.5,.75,.9,.95,.99,1]),2))
            if code=='ZL' and not join:
                print('extremes',[(r['page'],r['locus'],r['pos'],round(r['distance'],2)) for r in sorted(xs,key=lambda r:(1 if tag else -1)*r['distance'])[:12]])
