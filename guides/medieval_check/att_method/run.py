from base import *
import json,time
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"res.jsonl")
_c={}
def LG(k,h=""):
    key=(k,h)
    if key not in _c:
        if k in("LM","CA","IT"): v=S([x for a,b in lang({"LM":"latin","CA":"castilian","IT":"italianmed"}[k]).items() if a!=h for x in b],220)
        _c[key]=v
    return _c[key]
HP={"ו","ה","ב","ל","מ","כ","ש"}
def hebsplit(s):
    V=collections.Counter(w for _,x in s for w in x); o=[]
    for a,x in s:
        y=[]
        for w in x:
            while len(w)>3 and w[0] in HP and V[w[1:]]>0 or (len(w)>3 and w[0]=="ו"): y.append(w[0]+"-"); w=w[1:]
            y.append(w)
        o.append((a,y))
    return o
GLU=set("y de que el a los la en las lo un una por con del al su se le no".split())
MILD=set("e y et de la el los las lo en a".split())
def glue(s,GLU=GLU):
    o=[]
    for a,x in s:
        y=[];buf=""
        for w in x:
            if w in GLU and len(buf)<7: buf+=w
            else: y.append(buf+w); buf=""
        if buf: y.append(buf)
        o.append((a,y))
    return o
def text(n):
    f=n.split(":")
    if f[0]=="V": return vtext(f[1],f[2])
    if f[0]=="G": return gospel(f[1],21700)
    if f[0]=="H": return cut(book(f[1]),21700)
    if f[0]=="ChGlue": return cut(glue(book("castilian_chirino_espejo_menor_dano_medicina"),MILD),21700)
    if f[0]=="HebSplit": return cut(hebsplit(gospel("Hebrew",21700)),21700)
    if f[0]=="SpGlue": return cut(glue(gospel("Spanish",32000)),21700)
def go(a): return a[0],island(a[1])
if __name__=="__main__":
    J=[]
    def add(g,n,seeds,h=""): J.extend((g,n,s,h) for s in seeds)
    exec(open(sys.argv[2],encoding="utf-8").read())
    done=set()
    if os.path.exists(OUT):
        for l in open(OUT,encoding="utf-8"): d=json.loads(l); done.add((d["g"],d["n"],d["seed"]))
    with Pool(int(sys.argv[1])) as p:
        for g,n,sd,h in J:
            if (g,n,sd) in done: continue
            t0=time.time(); G=LG(g,h); H,K=disguise(text(n),7); T=[S(q,130) for q in halves(H,500)]
            r=p.map(go,[(k,(T[k],G,(sd*10+k+1)*1000+s,40,((40,60),(80,130),(130,220)))) for k in(0,1) for s in range(8)],chunksize=1)
            sol=[sorted([(v,[int(z) for z in c]) for kk,(v,c) in r if kk==k],key=lambda z:-z[0]) for k in(0,1)]
            d=dict(g=g,n=n,seed=sd,names=[[K[w] for w in t.names] for t in T],guide=G.names,sol=sol); open(OUT,"a",encoding="utf-8").write(json.dumps(d,ensure_ascii=False)+"\n")
            a,b=[{w:G.names[j] for w,j in zip(d["names"][k],sol[k][0][1])} for k in(0,1)]; W=[w for w in list(a)[:110] if w in b]; ag=[w for w in W if a[w]==b[w]]
            print(f"{g} {n[:40]:40s} seed {sd}: {len(ag)} of {len(W)} = {100*len(ag)/len(W):.0f}%  {time.time()-t0:.0f}s | {[(w,a[w]) for w in ag]}",flush=True)
