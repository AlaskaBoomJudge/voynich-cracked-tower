from hmm import *
def book(p,frame):
    w=[x for l in C.plain(p) for s in l[2] for x in s];o=[];i=0
    for l in frame: o.append(dict(l,w=[w[(i+k)%len(w)] for k in range(len(l["w"]))]));i+=len(l["w"])
    return o
s1,s23=flat(load(Z,"1")),flat(load(Z,"23"));f=load(Z,"23");g=load(Z,"1")
H1=set(np.random.default_rng(3).permutation(sorted(set(s1)))[:len(set(s1))//2]);A=[x for x in s1 if x in H1];B=[x for x in s1 if x not in H1]
H2=set(np.random.default_rng(3).permutation(sorted(set(s23)))[:len(set(s23))//2]);A2=[x for x in s23 if x in H2];B2=[x for x in s23 if x not in H2]
run("plant 23 random halves carry quarter lapse",plant(f,A2,B2,lapse=.25,restart=False))
run("plant 1 random halves carry quarter lapse",plant(g,A,B,lapse=.25,restart=False))
run("fake 23 no 1",book("recut/texts/seam_ZL_23_1.txt",f))
run("selfcopy 1",book("recut/texts/selfcopy_1.txt",f))
run("latin prose",book("recut/texts/latin_clean.txt",f))
run("german prose",book("recut/texts/german_clean.txt",f))
