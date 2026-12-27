"""Made-up pages with known pen angle through both rulers. Pages come from the made-up-page drawer of attack_pen_ruler/made2.py (drawing only; no measuring code used)."""
import sys; sys.path[:0]=["human/attack_sheet_ruler","human/attack_pen_ruler","human/pen"]
from ruler import *; import made2
C=dict(plain={},**{"label-2-like letter mix":dict(mix=dict(eight=1.6,tail=1.4,arch=1.5,minim=.7)),"3x minims":dict(mix=dict(minim=3)),"3x loops":dict(mix=dict(loop=3)),"slant +10":dict(slant=10),"slant -10":dict(slant=-10),"size 80%":dict(size=.8),"blur 1.2":dict(blur=1.2),"downstrokes 15% heavier":dict(press=.15),"hold wobbles 10":dict(wob=10)})
def run(j):
    c,al,W,t,s=j; a=made2.made(al,W,t,s,**C[c])[:700,:700]; b=np.full((700,700),-1,np.int32)
    for y in range(40,660,30): b[y-14:y+16,20:690]=0
    r=measure(a,b,1); np.savez_compressed("human/attack_sheet_ruler/made_cache/made_"+"_".join(map(str,j)).replace("%","").replace(" ","-"),**r); e=edge_angle(r["eth"],r["ew"]); return j,(chord_angle(r["H"])[0],chord_angle(r["H"],mode="iqr")[0],e[0] if e else np.nan)
if __name__=="__main__":
    J=[(c,al,W,t,s) for c in C for al in ((10,25,35,45,55,70) if c=="plain" else (30,40,55)) for W,t in ((3.2,1.),(2.4,1.1)) for s in (1,2)]; g=lambda a,b:(a-b+90)%180-90
    with ProcessPoolExecutor(4) as e: R=dict(e.map(run,J,chunksize=2))
    for c in C:
        print(c)
        for al in sorted({j[1] for j in J if j[0]==c}):
            print(f"   true {al:3d}  "+"   ".join(f"nib {W}: chord-sd {np.mean([g(R[c,al,W,t,s][0],al) for s in (1,2)]):+5.1f} chord-iqr {np.mean([g(R[c,al,W,t,s][1],al) for s in (1,2)]):+5.1f} edges {np.mean([g(R[c,al,W,t,s][2],al) for s in (1,2)]):+5.1f}" for W,t in ((3.2,1.),(2.4,1.1))))
