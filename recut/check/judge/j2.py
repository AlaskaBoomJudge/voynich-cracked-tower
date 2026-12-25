from prof import *
T={n:T4(n) for n in("Voynich_ZL_23","Voynich_IT_23","Voynich_ZL_1","Voynich_IT_1","Vienna_4135_Latin")}
for k in(1,2,3): T[f"seam_of_Vienna_{k}"]=sbook(T4("Vienna_4135_Latin"),700+k)
for k in(1,2,3,4): T[f"vienna_in_Voynich_clothes_{k}"]=strict(src("vienna4135"),V,1000+k)
for k in(1,2): T[f"seam_of_dressed_vienna_{k}"]=sbook(T[f"vienna_in_Voynich_clothes_{k}"],720+k)
profile(T,"j2.txt",nd=8)
