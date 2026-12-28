"""Turn the polygons read off the look pictures (key folder, poly.txt) into page pixels: artist/regions.txt, sorted by page name."""
import sys,common as M
K=sys.argv[1];o=M.order(K);L=[]
for l in open(K+'/poly.txt'):
    q=l.split(None,2)
    if not q:continue
    i=int(q[0]);v=[tuple(map(float,x.split(','))) for x in q[2].split()]
    L.append((M.PAGES.index(o[i]),f"{o[i]} {q[1]} "+','.join(f'{2*(x-710*(i%3)):.0f},{2*y:.0f}' for x,y in v)))
open(M.H+'/regions.txt','w').write('\n'.join(x for _,x in sorted(L,key=lambda t:t[0]))+'\n');print(len(L),len({a for a,_ in L}))
