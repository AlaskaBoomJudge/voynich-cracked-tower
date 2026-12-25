from lib import *; import lib,time
from practice import UN
T=tab(pairs(UN["Macer"]))[0]; t=time.time(); a=[alt(T)[0]/mi(T) for _ in range(30)]; print("alt",min(a),max(a),(time.time()-t)/30)
for vn in "123":
    T=tab(pairs(voy("zl/ZL3b-n.txt",vn)))[0]; ex=best(T)[0]; a=[alt(T)[0] for _ in range(50)]; print(T.shape,"exact",ex/mi(T),"alt worst",min(a)/ex, "theirs",groups(voy("zl/ZL3b-n.txt",vn))[0])
