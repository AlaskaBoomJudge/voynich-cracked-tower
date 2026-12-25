from dress import *
A={"Voynich_ZL_23":T4("Voynich_ZL_23"),"Voynich_IT_23":T4("Voynich_IT_23"),"Voynich_ZL_1":T4("Voynich_ZL_1"),"Voynich_IT_1":T4("Voynich_IT_1"),"naibbe":T1_("naibbe"),"selfcopy_1":T4("selfcopy_1")}
for i in range(1,9): A[f"seam_ZL_23_{i}"]=T1_(f"seam_ZL_23_{i}")
for i in range(1,7): A[f"seam_ZL_1_{i}"]=T1_(f"seam_ZL_1_{i}")
measure(A,"A")
