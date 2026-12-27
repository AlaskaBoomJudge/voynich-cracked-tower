import sys; sys.path[:0]=["jumpslide/attack","jumpslide"]
import pickle,numpy as np; from collections import defaultdict
v,Q=pickle.load(open("jumpslide/attack/b.pkl","rb")); m=lambda f,q:np.nanmean([f(o) for o in q])
K=[k for k in v if isinstance(v[k],tuple)]
print("ZL:"," | ".join(f"{k} {v[k][0]:+.2f} p{v[k][1]:.3f}" for k in K)); print("ZL in",v["in"],"their page",v["C"]["page"],"curve",v["curve"],"steady",v["const"])
for l,q in Q.items():
    print(f"\n{l} (n {len(q)}) mine in {m(lambda o:o['in'],q):.1f} their page {m(lambda o:o['C']['page'],q):.2f} turn {m(lambda o:o['C']['turn'],q):.2f} far {m(lambda o:o['C']['far'],q):.2f} curve {np.mean([o['curve'] for o in q],0).round(2)} steady share 5/50/95% {np.nanquantile([o['const'] for o in q],[.05,.5,.95]).round(2)}")
    print("  fires p<=.05:"," | ".join(f"{k} {m(lambda o:o[k][1]<=.05,q):.2f} ({m(lambda o:o[k][0],q):+.2f})" for k in K))
    print(f"  as large a fade as ZL: theirs {m(lambda o:o['their fade'][0]>=v['their fade'][0],q):.2f}, relative to likeness {m(lambda o:o['their fade'][0]/o['C']['page']>=v['their fade'][0]/v['C']['page'],q):.2f}; mine {m(lambda o:o['my fade'][0]/o['in']>=v['my fade'][0]/v['in'],q):.2f}; stars jump as low as ZL: theirs {m(lambda o:o['their turn stars, s'][0]<=v['their turn stars, s'][0],q):.2f}; mine {m(lambda o:o['my turn stars, s'][0]<=v['my turn stars, s'][0],q):.2f}; bathing as high {m(lambda o:o['their turn bathing,'][0]>=v['their turn bathing,'][0],q):.2f}; plants A as high {m(lambda o:o['their turn plants A'][0]>=v['their turn plants A'][0],q):.2f}")
    print("  gap bathing minus stars as large as ZL %.2f, plants A minus stars %.2f"%tuple(m(lambda o:o['their turn '+a][0]-o['their turn stars, s'][0]>=v['their turn '+a][0]-v['their turn stars, s'][0],q) for a in("bathing,","plants A")))
