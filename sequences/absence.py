"""Soft depletion: is the next choice biased toward items missing from recent draws?"""
from tracks import *
def check(streams,save=None):
    for k in ['head','ending','prefix','wide','tall','kt','bench','d','q','margin']:
        series=seq(streams[k]);size=len(set(sum(series,[])))
        print(k,'test next item missing among prior draws, lag n observed% paragraph expected% difference pp 95%')
        for length in sorted({1,2,3,size,2*size}):
            sheet=defaultdict(lambda:np.zeros(3))
            for pid,g in streams[k].items():
                s=[z[0] for z in g]
                n=len(s)
                if n<length+1:continue
                # Under a random ordering with these multiplicities, condition on
                # each possible next symbol, then draw length earlier symbols.
                exp=sum(m/n*math.comb(n-m,length)/math.comb(n-1,length) for m in Counter(s).values())
                obs=sum(s[i] not in s[i-length:i] for i in range(length,n))
                sheet[g[0][1].sheet]+=np.array([n-length,obs,(n-length)*exp])
            if not sheet:continue
            t=np.array(list(sheet.values()));n,o,e=t.sum(0)
            if n<50:continue
            z=np.random.default_rng(446).multinomial(len(t),[1/len(t)]*len(t),3000)@t
            ci=np.percentile((z[:,1]-z[:,2])/z[:,0]*100,[2.5,97.5])
            print(length,int(n),*[round(v,2) for v in (100*o/n,100*e/n,100*(o-e)/n,*ci)])
def audit():
    g=build()
    with (folder/'alternations.csv').open('w',encoding='utf8',newline='') as f:
        wr=csv.writer(f);wr.writerow(['page','locus','position','hand','half','starts','raw_words','removed','endings'])
        for pid,seq0 in g['wide'].items():
            for i in range(len(seq0)-3):
                ab=seq0[i:i+4];hs=[a for a,x in ab]
                x=ab[0][1];y=ab[-1][1]
                if x.r.locus!=y.r.locus or y.i!=x.i+3 or hs[:2]!=hs[2:] or (hs[0] in HEADS[:2])==(hs[1] in HEADS[:2]):continue
                wr.writerow([x.r.page,x.r.locus,x.i+1,x.r.hand,x.half,' '.join(hs),' '.join(v.w for _,v in ab),
                    ' '.join(parse(v.w)[0] for _,v in ab),' '.join(parse(v.w)[2] or '-' for _,v in ab)])
    with (folder/'lines.txt').open('w',encoding='utf8') as f:
        f.write('Parsed EVA, one column per literal word. A dot leaves a position open. A dash means no prefix.\n')
        for p in allparas():
            for r in p:
                fields=[]
                for w in r.tokens:
                    if not ok(w):fields.append([w]+['.']*5);continue
                    z,h,s=parse(w)
                    fields.append([w,z,h if h in HEADS else '.',h if h in HEADS[:2] else '.',h if h in HEADS[2:] else '.',s if h in HEADS and s else '.'])
                f.write('\n'+r.page+'.'+r.locus+'\n')
                for j,name in enumerate(('EVA','prefix','start','k / t','ch / sh','rest')):
                    f.write(name.ljust(10)+''.join(field[j].ljust(len(field[0])+2) for field in fields).rstrip()+'\n')
if __name__=='__main__':
    check(build());print('merged');check(build(True));audit()
