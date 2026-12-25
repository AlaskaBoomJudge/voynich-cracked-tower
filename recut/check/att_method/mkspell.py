import random,collections,sys
def spell(w,seed):
    r=random.Random(seed); c=[x for x,_ in collections.Counter("".join(w)).most_common(10)]; a=r.sample(c,3); new=dict(zip(a,"ABC")); o=[]
    for x in w:
        y=""
        for s in x:
            t=new[s] if s in new and r.random()<.5 else s; y+=t
            if r.random()<.1: y+=t
            if r.random()<.125: y+="N"
        o.append(y)
    return o
for l,k in(("latin",1),("latin",11)):
    L=[x.split() for x in open(f"s/{l}_clean.txt",encoding="utf8")]; w=spell([y for x in L for y in x],k); t="\n".join(" ".join(w[i:i+8]) for i in range(0,len(w),8))
    if k==1: print("rebuilds the project file:",t==open(sys.argv[1],encoding="utf8").read())
    else: open(f"s/{l}_spelling{k}.txt","w",encoding="utf8",newline="\n").write(t)
