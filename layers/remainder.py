"""Separate the effect of a shorter word from that of a removable opening."""
from peel import *
from switch import allparas
def bench_examples():
    for pool,lines in [('main',[r for p in ps for r in p]),('short',[r for p in allparas() if len(p)<4 for r in p[1:]])]:
        for j in (0,1):
            t=[(r,token(r,j),strip(token(r,j),'bench')) for r in lines if len(r.tokens)>j+1 and token(r,j)]
            print(pool,j+1)
            for hand in ('all','1','2','3'):
                a=[(r,w,z) for r,w,z in t if r.hand==hand or hand=='all']
                row=[]
                for key in [('ch','sh'),'che','cho','she','sho']:
                    b=[(r,w,z) for r,w,z in a if z.startswith(key)]
                    row.append((key,sum(w!=z for r,w,z in b),len(b)))
                    if hand=='1' and pool=='main' and key=='che' and j==0:
                        print('Hand 1 exceptions',[(r.page,r.locus,w) for r,w,z in b if w==z])
                        print('by section and fold',Counter((r.section,fold[r.page],w!=z) for r,w,z in b))
                print(hand,row)
def compare(merge=False):
    print('merge',merge)
    ref=tables(merge)
    for policy in ['bench','four','q','one']:
        for j in [0,1]:
            data=[]
            for r,w in candidates(j,merge):
                z=strip(w,policy)
                if z==w or not z:continue
                c=ref[fold[r.page]]
                data.append((r,w,z,c[w],c[z],c[w[:-len(units(w)[-1])]]))
            print(policy,'position',j+1,'N',len(data),'original, front removed, last group removed')
            for subset in [data]+[[x for x in data if fold[x[0].page]==f] for f in (0,1)]:
                print(' ',len(subset),[sum(row[i]>0 for row in subset) for i in (3,4,5)])
            if j==0 and not merge:
                print('newly found examples',Counter((w,z) for r,w,z,b,a,l in data if not b and a).most_common(6))
    # For each affected first word try the same operation on non-edge words of
    # identical initial unit and unit count, same hand and held-out sheet fold.
    for policy in ['four','one']:
        mids=defaultdict(list)
        starts=defaultdict(list)
        for r in (r for p in ps for r in p):
            t=words(r,merge)
            for i,w in enumerate(t[:-1]):
                if not ok(w):continue
                z=strip(w,policy)
                if not z or w==z:continue
                c=ref[fold[r.page]]
                key=fold[r.page],r.hand,units(w)[0],len(units(w))
                (starts if i==0 else mids)[key].append(int(c[z]>0)-int(c[w]>0))
        common=sorted(set(mids)&set(starts))
        weights=[len(starts[k]) for k in common]
        print(policy,'matched first words',sum(weights),'strata',len(common),'mean changes',
              [round(np.average([np.mean(a[k]) for k in common],weights=weights),4) for a in (starts,mids)])
if __name__=='__main__':
    bench_examples();compare();compare(True)
