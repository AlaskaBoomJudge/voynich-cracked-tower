"""The Voynich and its look-alikes on the ruler. Run only if exam 1 passed and the controls separate (MATCH_PROTOCOL.md)."""
from ruler import *
sys.path[:0]=[os.path.join(G_,"..",x) for x in("alphabets","units","fillers","spellings","assumptions","oddwords","lists")]
def vtext(ed,hs,seam=0):
    from fill import voy,seambook
    f={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[ed]; out=[]
    for h in hs:
        t=voy(f,h)
        if seam: t=seambook(t,np.random.default_rng(seam*10+int(h)))
        cur=None
        for i in range(len(t.words)):
            key=(h,str(t.page[i]))
            if key!=cur: out.append((key,[])); cur=key
            out[-1][1].append(str(t.words[i]))
    return out
def made(f,n):
    import families as F; return lines(F.mods().controls.words(f)[:n],250)
def texts(hs,n):
    T={f"Voynich ZL scribes {hs}":vtext("ZL",hs),f"Voynich IT scribes {hs}":vtext("IT",hs)}
    for i in(1,2,3): T[f"seam book {i} of scribes {hs}"]=vtext("ZL",hs,i)
    T["self-copying 1"]=made("data__controls__selfcitation__selfcite_seed1.txt",n); T["self-copying 2"]=made("data__controls__selfcitation__selfcite_seed2.txt",n); T["Naibbe cipher"]=made("data__controls__naibbe__greshko_nathist_output_ciphertext.txt",n); T["Voynich ZL, words shuffled in pages"]=shuf(vtext("ZL",hs)); return T
GU={"Latin nature":lambda:pl()+P("celsus*.tess")+ISI(),**{l+" Bible":(lambda l=l:old(l)) for l in("Latin","Italian","German","English","Hungarian","Turkish","Hebrew","Korean")}}
if __name__=="__main__":
    hs=sys.argv[2]; n=20000 if hs=="23" else 9000
    if len(sys.argv)>3:
        for k,s in texts(hs,n).items(): c=collections.Counter(w for _,x in s for w in x); print(k,"words",sum(c.values()),"kinds",len(c),"130th word",c.most_common(130)[-1][1],"sections",len(s))
        sys.exit()
    TT={k:hide(s) for k,s in texts(hs,n).items()}
    with Pool(int(sys.argv[1])) as p:
        for g,f in GU.items():
            G=S(f(),220); print(f"\n== guide {g}",flush=True)
            for k,s in TT.items(): print(f"{k:38s}",fmt(ruler(s,G,p)),flush=True)
