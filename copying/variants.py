"""Changed copies of Markelov's scribe. write() repeats his method line by line with places to hook in; with no hook used it gives his text exactly (checked in __main__)."""
import score
from score import *
fc=lambda w:"Q" if w[0]=="q" else "B" if w[0] in("ch","sh") else "G" if w[0] in vs.GALLOWS else w[0]
class SpaceMemory(vs.HabitMemory):
    """a sign pair over a space is remembered apart from the same pair inside a word"""
    def pairs(s,word,prev=None):
        q=((prev[-1]+"|") if prev else "#",)+word+("#",); return zip(q,q[1:])
    def remember(s,word,previous=None):
        for p in s.pairs(word,previous): s.pair_weight[p]=s.pair_weight.get(p,0.)+s.increment; s.preceding_weight[p[0]]=s.preceding_weight.get(p[0],0.)+s.increment
    def familiarity(s,word,previous=None):
        sm=.05*s.increment; t=0.
        for p in s.pairs(word,previous): t+=math.log((s.pair_weight.get(p,0.)+sm)/(s.preceding_weight.get(p[0],0.)+sm*s.ALPHABET_SIZE))
        n=len(word)+1; return t/n**s.length_power
class V(vs.Scribe):
    """options read from params: space (0/1), keep_joins (0/1), window (words), avoid (0-1), top (0-1), prefer (0/1), base_shift"""
    def __init__(s,ex,par,rng):
        super().__init__(ex,par,rng); s.o=par
        if par.get("space"):
            h=SpaceMemory(par["habit_half_life_lines"]); h.length_power=par["judge_power"]; s.habits=h; pv=None
            for w in ex: h.remember(w,pv); pv=w
        if par.get("keep_joins"):
            h=s.habits; old=h.shift_at_new_bifolio
            def shift(k,rng):
                b={p:v for p,v in h.pair_weight.items() if p[0][-1]=="|"}; old(k,rng); h.pair_weight.update(b); h.preceding_weight.clear()
                for p,v in h.pair_weight.items(): h.preceding_weight[p[0]]=h.preceding_weight.get(p[0],0.)+v
            h.shift_at_new_bifolio=shift
    def pick(s,c,prev,join):
        h=s.habits
        if not join: return s.rng.choices(c,s.softmax_weights([h.familiarity(w,prev) for w in c],s.habit_strength))[0]
        # by the join alone: how much oftener than usual this sign follows that one over a space, in the space-aware memory
        a=prev[-1]+"|"; W=h.pair_weight; T=h.preceding_weight; tot=sum(v for q,v in T.items() if q[-1]=="|") or 1.; sm=.5*h.increment; o=[]
        for w in c:
            m=sum(W.get((q,w[0]),0.) for q in T if q[-1]=="|"); o.append((W.get((a,w[0]),0.)+sm)/(T.get(a,0.)*m/tot+sm))
        return s.rng.choices(c,o)[0]
    def one(s,bw,prev):
        r,p=s.rng,s.params
        if r.random()<p["p_sample"]:
            k=s.o.get("pick"); j=s.o.get("pickjoin")
            if (k or j) and prev: src=s.pick([r.choice(s.exemplar) for _ in range(k or j)],prev,bool(j)) # k words of the model page looked at, one taken that suits the word before
            else: src=r.choice(s.exemplar)
        else:
            pool=bw if r.random()<p["p_local"] else s.written
            if s.o.get("window"): pool=pool[-int(s.o["window"]):]
            src=s.choose_familiar_word(pool,prev)
        return src if r.random()<p["p_unchanged"] else s.modify_chosen_word(src,prev)
    def decorate_line(s,line,ps):
        r=s.rng; sh=list(line)
        if ps and r.random()<s.params["p_par"]:
            m="p" if r.random()<.83 else "f"; f=sh[0]; sh[0]=(m,)+(f[1:] if f[0] in vs.GALLOWS and len(f)>1 else f)
        elif r.random()<s.params["p_first"]:
            g=r.choices(vs.Scribe.LINE_START_GLYPHS,vs.Scribe.LINE_START_WEIGHTS)[0]
            if s.o.get("prefer",0)==1 or (s.o.get("prefer") and r.random()<s.o["prefer"]): # an existing word that begins with this sign, looked for where the program looks for words
                for P in ((s.exemplar if r.random()<s.params["p_sample"] else s.bw),s.exemplar,s.written):
                    c=[w for w in P if w[0]==g and len(w)>1]
                    if c: sh[0]=r.choice(c); break
            else: sh[0]=(g,)+sh[0]
        if len(sh)>1 and len(sh[-1])>1 and r.random()<s.params["p_last"]: sh[-1]=sh[-1][:-1]+("m",)
        x=s.o.get("top")
        if x and ps:
            t={"k":"p","t":"p","ckh":"cph","cth":"cph"}; f={"p":"f","cph":"cfh"}
            for i in range(1,len(sh)): 
                if any(u in t for u in sh[i]) and r.random()<x: v=r.random()<.17; sh[i]=tuple((f[t[u]] if v else t[u]) if u in t else u for u in sh[i])
        return sh
    def write(s,layout):
        res=[]; p=s.params
        for b in layout:
            if p["bifolio_habit_shift"]>0: s.habits.shift_at_new_bifolio(p["bifolio_habit_shift"],s.rng)
            bw=s.bw=[s.choose_familiar_word(s.written) for _ in range(s.WORDS_AT_HAND)]; pages=[]
            for pg in b["pages"]:
                L=[]; above=None
                for ps,lay in pg["lines"]:
                    for _ in range(6 if s.o.get("avoid") else 1): # avoid: a line whose first sign repeats the line above is thought over again
                        line=[]; 
                        for _ in lay:
                            line.append(s.one(bw,line[-1] if line else None))
                            s.habits.remember(line[-1],line[-2] if len(line)>1 else None)
                        sh=s.decorate_line(line,ps)
                        if not s.o.get("avoid") or ps or above is None or fc(sh[0])!=above or s.rng.random()>=s.o["avoid"]: break
                        for i,w in enumerate(line): # forget the dropped line
                            for q in (s.habits.pairs if s.o.get("space") else s.habits.glyph_pairs)(w,line[i-1] if i else None): s.habits.pair_weight[q]-=s.habits.increment; s.habits.preceding_weight[q[0]]-=s.habits.increment
                    above=fc(sh[0]); L.append((ps,sh)); bw+=line; s.written+=line; s.habits.fade_by_one_line()
                pages.append(dict(name=pg["name"],lines=L))
            res.append(dict(key=b["key"],pages=pages))
        return res
score.CLS["V"]=V
if __name__=="__main__":
    h=sheets("home"); tr,te=h[0::2],h[1::2]; ex=T.words_of(tr[:1])
    print("same text as his program with no option on:",all(vs.Scribe(ex,HIS,random.Random(i)).write(te)==V(ex,HIS,random.Random(i)).write(te) for i in range(5)))
