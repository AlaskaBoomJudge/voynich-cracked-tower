"""Regenerate in an empty folder holding only pen.py, learn, layout; compare bytes. Then count lists, whole words, draws."""
import subprocess,sys,shutil,tempfile,hashlib,random,json; from pathlib import Path; from collections import Counter
sys.path.insert(0,"pen"); import pen
for r in("A1","A2","B1","B2"):
    d=Path(tempfile.mkdtemp())
    for a,b in((f"battle/give/{r}.learn.txt","l"),(f"battle/give/{r}.layout.txt","y"),("pen/pen.py","pen.py")): shutil.copy(a,d/b)
    subprocess.run([sys.executable,"-I","-X","utf8","-B","pen.py","l","y","o","40","700"],cwd=d,capture_output=True)
    h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()[:12]; same=h(d/"o")==h(f"battle/round2/texts/pen.{r}.txt")
    b=pen.Book(pen.read(f"battle/give/{r}.learn.txt")); L=("F","F1","F2","C","E","EL","S","SL","S1","op")
    n1=sum(1 for x in L for v in getattr(b,x).values() if v==1); n=sum(len(getattr(b,x)) for x in L)
    cf=sum(len(v) for v in b.CF.values()); ec=sum(len(v) for v in b.EC.values())
    cnt=Counter(); 
    class R(random.Random):
        def random(s): cnt["rand"]+=1; return super().random()
    class Bk(pen.Book):
        def make(s,*a):
            cnt["make"]+=1; return super().make(*a)
    b2=Bk(pen.read(f"battle/give/{r}.learn.txt")); lay=pen.read(f"battle/give/{r}.layout.txt"); T=[b2.write(lay,R(700+i)) for i in range(5)]
    W=[w for t in T for _,P in t for _,X in P for _,l in X for w in l]; nw=len(W); pages=sum(len(P) for _,P in lay)*5
    learned=[w for _,P in pen.read(f"battle/give/{r}.learn.txt") for _,X in P for _,l in X for w in l]; k=Counter(learned)
    small=set(b.S)|set(b.SL)|set(b.S1)
    J=[w for _,P in pen.read(f"battle/give/{r}.learn.txt") for _,X in P for _,l in X for w in l]
    print(r,"bytes same",same,"| size",b.size,"list entries",n,"seen once",n1,"%.0f%%"%(100*n1/n),"sign-pair notes",b.size-n,"| front-middle and middle-ending pair tallies NOT counted",cf+ec,"| small whole words listed",len(small),"| words written that are listed whole words %.0f%%"%(100*sum(w in small for w in W)/nw),"; any learned word %.0f%%"%(100*sum(w in k for w in W)/nw),"; learned once %.0f%%"%(100*sum(k[w]==1 for w in W)/nw),"| random numbers per written word %.0f"%(cnt["rand"]/nw),"; words per page %.0f"%(nw/pages))
