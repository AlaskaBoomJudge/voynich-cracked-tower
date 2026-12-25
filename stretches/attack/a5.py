"""Same work in the guide under other spellings? Words boiled down (y=i, v=u, doubled letters and vowels after the first letter dropped), 5-word runs, hidden stretch against every other book of its language."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from st_run import *
def sk(w):
    w=w.replace("y","i").replace("v","u").replace("j","i").replace("ph","f").replace("h","").replace("ç","z") or w; w=w[:1]+re.sub("[aeiou]","",w[1:]); return re.sub(r"(.)\1+",r"\1",w)
flat=lambda s:[sk(w) for _,x in s for w in x]; N=5
runs=lambda W:{t for t in(tuple(W[i:i+N]) for i in range(len(W)-N+1)) if sum(map(len,t))>=11}
R={k:runs(flat(tx()[k])) for k in tx() if not k.startswith(("gospel","old"))}
for k in EXAM+DEV:
    if k.startswith("gospel"): continue
    h=runs(flat(cut(tup(k),9907))); v=sorted(((round(100*len(h&R[b])/max(1,len(h)),2),b[:45]) for b in R if b!=k and TONGUE(b)==TONGUE(k)),reverse=True)[:2]; print(k[:45],v)
