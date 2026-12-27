import sys; sys.path.insert(0,"human/attack_pen_ruler"); import numpy as np; from PIL import Image
T=[]
for p in sys.argv[1:]:
    z=np.load(f"human/attack_pen_ruler/cache/{p}.npz"); a=np.asarray(Image.open(f"data/raw/beinecke_half/{p}.jpg").convert("L").convert("RGB")).copy(); a=(a*.5+127).astype(np.uint8)
    yi,xi=np.round(z["y"]).astype(int),np.round(z["x"]).astype(int); i=z["inb"]>.5
    for dy in (0,1):
        for dx in (0,1): a[np.clip(yi[i]+dy,0,a.shape[0]-1),np.clip(xi[i]+dx,0,1399)]=(0,60,220); a[np.clip(yi[~i]+dy,0,a.shape[0]-1),np.clip(xi[~i]+dx,0,1399)]=(230,0,0)
    T.append(np.asarray(Image.fromarray(a).resize((900,1200))))
Image.fromarray(np.hstack(T)).save("human/attack_pen_ruler/overlay.png")
