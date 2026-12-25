from carry import *
if __name__=="__main__":
    show("VOYNICH 2+3",[Q]); show("Voynich, lines swapped in section",[shuf(Q) for _ in range(6)])
    for f in RX:
        w,st=book(f); n=len(w); at=[int(n*i/6) for i in range(6)]; s=f.split("_",1)[0][:7]+" "+f.split("_",1)[1][:16]
        show(s+" | run on",[pour2(Q,w,None,a) for a in at]); show(s+" | page=next chapter",[pour2(Q,w,st,a) for a in at])
        if sum(np.diff(st)>=250)>=35: show(s+" | one chapter a page",[pour1(Q,w,st,int(len(st)*i/6)) for i in range(6)])
    for f in("texts/latin_clean","texts/italian_clean","texts/german_clean","texts/spanish_clean","texts/naibbe","texts/selfcopy_1","texts/selfcopy_2","texts3/F065_book","texts3/F137_magic","texts3/Vienna_2875","texts3/Salamanca_2709"):
        w=[x for x in rd(f"recut/{f}.txt")]; show(f+" | run on",[pour2(Q,w,None,int(len(w)*i/6)) for i in range(6)])
