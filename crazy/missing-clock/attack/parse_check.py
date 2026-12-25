import re,collections,sys
sys.path.insert(0,'crazy/missing-clock');sys.dont_write_bytecode=True
import vparse as V
for s in V.F:
    c=collections.Counter();prev=None;ends=collections.Counter()
    for l in open(V.F[s],encoding='utf8',errors='replace'):
        m=re.match(r"<(f\w+)\.(\w+),(.)(\w\w)>\s*(.*)",l)
        if not m: continue
        c[m[4],m[3]]+=1
        if m[4][0]=='P': ends[m[4],'<%>' in m[5],'<$>' in m[5]]+=1
    print(s,{k:v for k,v in c.items() if k[0][0] in 'CR'},{k:v for k,v in c.items() if k[0][0]=='P'}); print(ends)
    print('starred pages',[p['name'] for p in V.load(s) if p['I']=='S'])
    # paragraphs lacking a marked end, or started without mark
    bad=0;tot=0;open_=False
    for p in V.load(s):
        open_=False
        for t,w,b,e,cut,f in p['loci']:
            if t[0]!='P': continue
            if b: tot+=1; bad+=open_
            elif not open_: bad+=1
            open_=not e
    print('par starts',tot,'irregular',bad)
