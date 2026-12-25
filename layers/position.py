"""Check whether a putative cycle is really a paragraph-opening effect."""
from rhythm import *
def run():
    for mode in ['one','four','four-only']:
        for trim in [0,1,2]:
            if trim==0:pages=series(mode)
            else:
                pages=defaultdict(list)
                for p in ps:
                    t=[token(r) for r in p[trim:]]
                    z=[]
                    for w in t:
                        if not w:
                            if z:pages[p[0].page].append(z)
                            z=[];continue
                        if mode=='one':z.append(units(w)[0])
                        else:
                            base=strip(w,'four')
                            if base!=w:z.append(w[0])
                            elif mode=='four':z.append('-')
                    if z:pages[p[0].page].append(z)
            a,m,p=scanner(pages)
            print(mode,'trim',trim,'strongest',a[0],'adjusted',p)
    for hand in ('all','1','2','3'):
        sub=[p for p in ps if hand=='all' or p[0].hand==hand]
        for f in ['all',0,1]:
            sample=[p for p in sub if f=='all' or split(p)==f]
            tbl=Counter()
            for p in sample:
                s=[token(r) for r in p]
                if not all(s[:3]):continue
                x=[units(w)[0] if w else '?' for w in s]
                for i,k in enumerate(x[:3]):tbl[i,k]+=1
                tbl['n']+=1
            print(hand,f,tbl['n'],[(x,[tbl[i,x] for i in range(3)]) for x in 'dqoy'])
    for trim in [0,1,2]:
        # Re-run local o/qo rule after excluding the first eligible lines.
        from switch import examples
        data=list(examples([p[trim:] for p in ps]))
        print('trim',trim,'switch',sum(a!=b for _,a,b,_,_ in data),'of',len(data))
if __name__=='__main__':run()
