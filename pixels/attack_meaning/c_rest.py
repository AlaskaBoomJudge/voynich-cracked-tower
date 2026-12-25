from carry import *
for f in("texts/latin_clean","texts/italian_clean","texts/german_clean","texts/spanish_clean","texts/naibbe","texts/selfcopy_1","texts/selfcopy_2","texts3/F065_book","texts3/F137_magic","texts3/Vienna_2875","texts3/Salamanca_2709"):
    w=rd(f"recut/{f}.txt"); show(f+" | run on",[pour2(Q,w,None,int(len(w)*i/6)) for i in range(6)])
