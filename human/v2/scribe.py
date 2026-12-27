"""Repaired 2026-12-26: habit 2 has its own key (it shared one with the second sign of a word). Not the frozen program.
A human-style scribe. usage: scribe.py LEARN LAYOUT OUT count seed [key=value ...]   Reads only these two files.
Writes sign by sign. HABIT: odds of the next sign after the last three signs of the word, and at a word's start after the last sign of the word before;
own habits for places (paragraph start, top line, line start, second word, line end). PULL: a word it sees (near on the page) or remembers (just written)
multiplies the odds of its own next sign. RUTS: what was written lately on this page gets easier, some of it carries over to the next page.
TASTE: may strike a word before writing it: same start as the line above, same word twice running."""
import sys,random,math; from collections import Counter,defaultdict
sys.path[:0]=["pen"]
from pen import read,dump
TW={"ch":"sh","sh":"ch","k":"t","t":"k","cth":"ckh","ckh":"cth","p":"f","f":"p","cph":"cfh","cfh":"cph"}; PF={"p":"k","f":"t","cph":"cth","cfh":"ckh"}
D=dict(look=.45,eye=.5,sx=6.,sy=1.5,tau=8.,pull=40.,twin=6.,other=.02,rut=.6,half=60.,carry=.3,above=.4,twice=.0,flow=1.,para=1,top=1,first=1,last=1,room=0.,tire=0.,slip=.0,k0=3.,kp=6.,start=.3,size=1.,order=3)
class Scribe:
    def __init__(s,T,**o):
        s.o={**D,**o}; s.C=defaultdict(Counter); s.P={p:defaultdict(Counter) for p in("para","top","first","second","last")}; s.J=defaultdict(Counter); s.JP=defaultdict(Counter); s.LN=Counter(); ok=lambda w:all(x[0] not in"@{?*" for x in w)
        for _,P in T:
            for _,L in P:
                for top,l in L:
                    for i,w in enumerate(l):
                        if not ok(w): continue
                        pl=s.place(top,i,len(l)); prev=l[i-1][-1] if i and ok(l[i-1]) else None
                        for c,x in s.steps(w,prev):
                            for q in c: s.C[q][x]+=1
                            if pl:
                                for q in c: s.P[pl][q][x]+=1
        s.V=list({x for c in s.C.values() for x in c}); s.size=sum(len(c) for c in s.C.values())+sum(len(c) for p in s.P.values() for c in p.values()); s.memo={}
    def place(s,top,i,n):
        p="para" if top and i==0 else "first" if i==0 else "last" if i==n-1 else "top" if top else "second" if i==1 else None
        return p if p and s.o.get("first" if p=="second" else p,1) else None
    def steps(s,w,prev):
        """context keys, widest first, for each sign and the end mark"""
        q=("^",)+w; n=int(s.o["order"])
        for i,x in enumerate(w+("#",)):
            yield s.ctx(q[:i+1],prev),x
    def ctx(s,q,prev):
        i=len(q)-1; n=int(s.o["order"]); c=[("z",)]
        if s.o["size"]: c.append(("len",min(i,8)))
        for k in range(1,n+1):
            if k<=len(q): c.append(q[-k:])
        if i==0 and s.o["flow"]: c.append(("prev",prev))
        return c
    def base(s,c,pl):
        """odds of the next sign by habit: narrow contexts trusted more the more often they were seen"""
        key=(tuple(c),pl); m=s.memo.get(key); o_kp=s.o['kp']
        if m is None:
            m={x:1e-6 for x in s.V}; k=s.o["k0"]
            def mix(t,m,k):
                for q in c:
                    r=t.get(q)
                    if r:
                        n=sum(r.values()); u=len(r)*k/3; m={x:(r.get(x,0)+u*m[x])/(n+u) for x in m}
                return m
            m=mix(s.C,m,k)
            if pl: m=mix({q:v for q,v in s.P[pl].items() if q in c},m,o_kp)
            s.memo[key]=m
        return m
    def word(s,model,prev,pl,room,tired,r):
        o=s.o; q=("^",); w=[]; j=0; h=s.rut; hn=s.rn
        while True:
            c=s.ctx(q,prev); b=s.base(c,pl); a=c[-1] if len(w) or not o["flow"] else c[-1]
            rc=h.get(a) if o["rut"] else None; m=None if model is None else (model[j] if j<len(model) else "#")
            if not w and m is not None and pl in("para",): m=None
            if rc:
                n=sum(rc.values()); f=o["rut"]*n/(n+6.); p={x:(1-f)*v+f*rc.get(x,0)/n for x,v in b.items()}
            else: p=dict(b)
            if m is not None:
                g=o["start"] if not w else 1.
                for x in p:
                    if x==m: p[x]*=1+g*o["pull"]
                    elif TW.get(m)==x: p[x]*=1+g*o["twin"]
            if not w: p.pop("#",None)
            elif (o["room"] or o["tire"]) : p["#"]=p.get("#",0)*(1+o["room"]*room+o["tire"]*tired)
            if len(w)>11: x="#"
            elif r.random()<o["slip"]: x=r.choice([y for y in s.common if y!="#"])
            else: ks=list(p); x=r.choices(ks,[p[k] for k in ks])[0]
            if x=="#": return tuple(w)
            if m is not None:
                if x in model[j:j+3]: j=j+1+model[j:j+3].index(x)
                else: j+=1 if j<len(model) else 0
            w.append(x); q=q+(x,)
    def learn(s,w,prev):
        """a rut deepens; old ruts fade"""
        s.t+=1; g=2**(s.t/s.o["half"])
        for c,x in s.steps(w,prev): s.rut[c[-1]][x]+=g
    def pick(s,past,line,x,r):
        """one word seen or remembered. past: (word, line, middle)"""
        o=s.o
        if not past: return None
        if r.random()<o["eye"]:
            ws=[math.exp(-abs(m-x)/o["sx"]-(line-l)/o["sy"]) if (l<line or x-m>0) else 0 for _,l,m in past[-90:]]; P=past[-90:]
        else: P=past[-60:]; n=len(P); ws=[math.exp(-(n-1-i)/o["tau"]) for i in range(n)]
        return r.choices(P,ws)[0][0] if sum(ws)>1e-30 else None
    def write(s,lay,r):
        o=s.o; out=[]; s.common=[x for x,_ in s.C[("z",)].most_common(14)]; s.rut=defaultdict(Counter); s.t=0; s.rn=0; old=[]
        for sh,P in lay:
            Q=[]
            for pn,L in P:
                past=[]; X=[]; tot=len(L); keep=o["carry"]; nr=defaultdict(Counter)
                if keep:
                    for c,v in s.rut.items():
                        for x,y in v.items(): nr[c][x]=y*keep/2**(s.t/o["half"])
                s.rut=nr; s.t=0
                for li,(top,l) in enumerate(L):
                    t=[]; x=0; n=len(l)
                    for i in range(n):
                        pl=s.place(top,i,n); prev=t[-1][-1] if t else None
                        for k in range(6):
                            u=r.random(); m=None
                            if u<o["look"]: m=s.pick(past,li,x+2.5,r)
                            elif u<o["look"]+o["other"] and old: m=r.choice(old)
                            if m and pl!="top": m=tuple(PF.get(z,z) for z in m)
                            w=s.word(m,prev,pl,1. if i>=n-2 else 0.,li/max(1,tot-1),r)
                            if i==0 and X and not top and w[0]==X[-1][1][0][0] and r.random()<o["above"]: continue
                            if t and w==t[-1] and r.random()<o["twice"]: continue
                            break
                        t.append(w); past.append((w,li,x+len(w)/2)); x+=len(w)+1; s.learn(w,prev)
                    X.append((top,t))
                old=(old+[w for w,_,_ in past])[-600:]; Q.append((pn,X))
            out.append((sh,Q))
        return out
if __name__=="__main__":
    a=sys.argv; o={k:float(v) for k,v in(x.split("=") for x in a[6:])}; b=Scribe(read(a[1]),**o); lay=read(a[2])
    open(a[3],"w",encoding="utf8").write("# human scribe\n"+"".join(dump(b.write(lay,random.Random(int(a[5])+i)),i) for i in range(int(a[4])))); print("habit table",b.size)
