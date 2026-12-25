from odd import *
import texts, unicodedata
D=os.path.join(ROOT,"data/raw/rt2026/"); N=8000
cl=lambda w:"".join(c for c in unicodedata.normalize("NFC",w.lower()) if c.isalpha() or 0xE000<=ord(c)<0xF000)
def words(f):
    t=open(D+f,encoding="utf-8",errors="replace").read()
    if f.endswith(".tess"): t=re.sub(r"<.*?>"," ",t)
    if "26166" in f:
        a=re.search(r"\*\*\* ?START[^\n]*\n",t); b=re.search(r"\*\*\* ?END",t); t=t[a.end() if a else 0:b.start() if b else None]
    return [w for w in map(cl,re.findall(r"[^\W\d_]+",t)) if w]
def halves(w): return w[:N],w[-N:]
def ms(m): return [cl(w) for u in texts.manuscript(m).values() for _,r in u for w,_ in r if cl(w)][:N]
def sets():
    S={}
    S["Pliny, two halves"]=halves(words("data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"))
    S["Italian"]=halves(words("data__voynich-units__italian__26166.txt")); S["German"]=halves(words("lm_german.txt"))
    sz={m:len(ms(m)) for m in texts.MSS}; big=sorted(sz,key=lambda m:-sz[m])[:4]; print("recipe books used",[(m,sz[m]) for m in big])
    S["recipe books %s, %s"%(big[0],big[1])]=(ms(big[0]),ms(big[1])); S["recipe books %s, %s"%(big[2],big[3])]=(ms(big[2]),ms(big[3]))
    S["Naibbe cipher, Pliny Latin"]=halves([sq(w) for w in words("data__controls__naibbe__greshko_nathist_output_ciphertext.txt")])
    S["Naibbe cipher, Caesar"]=halves([sq(w) for w in words("data__controls__naibbe__naibbe_caesar_ciphertext_lines.txt")])
    s=[[sq(w) for w in words(f"data__controls__selfcitation__selfcite_seed{i}.txt")] for i in (1,2,3)]
    S["self-copying, seeds 1 and 2"]=(s[0][:N],s[1][:N]); S["self-copying, seeds 2 and 3"]=(s[1][:N],s[2][:N]); S["self-copying, one book's halves"]=halves(s[0])
    return S
if __name__=="__main__":
    for n,(X,Y) in sets().items():
        print(f"{n:34s} {len(X)},{len(Y)} words",end="")
        for k in (1,2,3,4):
            o,l=excess(X,Y,k,random.Random(k)); print(f" | {k} back: odd {o[0]:+5.1f} ({o[1]} v {o[2]:.0f}) likely {l[0]:+5.1f}",end="",flush=True)
        print(flush=True)
