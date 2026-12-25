"""Test possible final y after r, l and s at physical breaks."""
from sides import *
@dataclass
class Tail:
    r:object
    i:int
    pos:str
    w:str
    base:str
    sign:int
    before:str
    after:str
    @property
    def page(self):return self.r.page
def taildata(code,join=False):
    raw=rawbody(code)
    for para in paragraphs(records(code)):
        for k,r in enumerate(para):
            segs=segments(raw[loc(r)],join);ts=sum(segs,[]);offset=0
            for j,ls in enumerate(segs):
                for i,w in enumerate(ls):
                    if not ok(w):continue
                    post='plain' if i<len(ls)-1 else 'gap' if j<len(segs)-1 else 'wrap' if k<len(para)-1 else 'final'
                    index=i+offset
                    yield Tail(r,index+1,post,w,w.removesuffix('y'),int(w.endswith('y')),ts[index-1] if index else '',ts[index+1] if index+1<len(ts) else '')
                offset+=len(ls)
def same(sub,role,key):
    table=defaultdict(lambda:[[],[]])
    for v in sub:
        if v.pos in ('plain',role):table[key(v)][v.pos==role].append(v)
    num=np.zeros(3);rows=[];N=0;plus=minus=0;pages=set()
    for a,b in table.values():
        if not a or not b:continue
        n,m=len(a),len(b);u=sum(z.sign for z in a);v=sum(z.sign for z in b)
        wt=n*m/(n+m);num+=[wt,wt*u/n,wt*v/m];N+=m
        plus+=(n-u)*v;minus+=u*(m-v);pages.update(z.page for z in b)
        for z in b:
            for t in a:
                if z.sign!=t.sign:rows.append((t,z))
    if N:print('  matched',role,'targets',N,'pages',len(pages),'weighted %.2f %.2f pp %+.2f'%(100*num[1]/num[0],100*num[2]/num[0],100*(num[2]-num[1])/num[0]),'pairs',plus,minus)
    return rows
def main(code,join=False):
    ds=list(taildata(code,join));gaps={v.page for v in ds if v.pos=='gap'}
    print(code,join,len(gaps),'gap pages. plain/gap/wrap/para-final')
    on=[v for v in ds if v.page in gaps]
    f=lambda v:v.base.endswith(('r','l','s'))
    def counts(vs):
        t=Counter((v.pos,v.sign) for v in vs)
        return ' '.join('%d/%d'%(t[k,1],t[k,1]+t[k,0]) for k in ('plain','gap','wrap','final'))
    for end0 in ['r','l','s','d','n','k','t','o']:
        print(end0,counts(v for v in on if v.base.endswith(end0)))
    sub=[v for v in on if f(v)]
    print('all rls',counts(sub),'manuscript',counts(v for v in ds if f(v)))
    for hand in ('1','2','3','4','5'):
        print('hand',hand,counts(v for v in sub if v.r.hand==hand))
    for h in (0,1):print('fold',h,counts(v for v in sub if fold[v.page]==h))
    for sign in ('r','l','s'):print('multi',sign,counts(v for v in sub if len(units(v.base))>1 and v.base.endswith(sign)))
    print('multi pooled',counts(v for v in sub if len(units(v.base))>1))
    print('exact base and hand');same(sub,'gap',lambda v:(v.r.hand,v.base))
    print('exact base and page');pairs=same(sub,'gap',lambda v:(v.page,v.base))
    same(sub,'wrap',lambda v:(v.page,v.base))
    print('exact base and line');same(sub,'gap',lambda v:(loc(v.r),v.base))
    if code=='ZL' and not join:
        for word,n in Counter(v.base for v in sub if v.pos=='gap' and v.sign).most_common(14):print(word,counts(v for v in sub if v.base==word))
        with (root/'before.csv').open('w',newline='') as f0,(root/'contrasts.csv').open('w',newline='') as f1:
            wr=csv.writer(f0);wr.writerow(['page','locus','word_no','position','word','base','has_y','previous','next'])
            for v in sub:wr.writerow([*loc(v.r),v.i,v.pos,v.w,v.base,v.sign,v.before,v.after])
            w=csv.writer(f1);w.writerow(['page','ordinary_locus','ordinary_pos','ordinary_word','gap_locus','gap_pos','before_drawing','restart'])
            for a,b in pairs:w.writerow([a.page,a.r.locus,a.i,a.w,b.r.locus,b.i,b.w,b.after])
        print('same line',[(t.page,t.r.locus,t.w,z.w) for t,z in pairs if t.r.locus==z.r.locus])
        print('pages with positive examples',len({v.page for v in sub if v.sign and v.pos=='gap'}))
if __name__=='__main__':
    for code in sources:main(code)
    main('ZL',True)
