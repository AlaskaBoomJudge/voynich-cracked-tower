from prof import *
T={}; ex=0
for n in SRC:
    for k in(1,2):
        for nm,wt in(("one",[1]),("3forms_60_30_10",[.6,.3,.1]),("2forms_even",[1,1]),("3forms_even",[1,1,1])):
            if k==2 and nm=="one": continue
            t,m=twins(src(n),V,2000+k,wt); T[f"{n}_{nm}_{k}"]=t
            if ex<3 and nm!="one": print(n,nm,list(m.items())[:8]); ex+=1
profile(T,"j3.txt",nd=4)
