"""All handicaps fixed from the text statistics (stats2.txt, tune.txt) BEFORE any score. All rows are printed. Same solver settings and seeds as mixvoy.row."""
from hcap import *; import time
ST=((40,60),(80,130),(130,220))
def jobs():
    B={l:lang(l) for l in("castilian","latin")}; hc,hl=HID["castilian"][0],HID["latin"][0]
    mk=lambda l,*h:S([x for a,v in B[l].items() if a not in h for x in v],220)
    CA,CAh,LM,LMh=mk("castilian"),mk("castilian",hc),mk("latin"),mk("latin",hl); LMb=mk("latin",hl,HID["latin"][4]); CAl=mk("castilian",hc,HID["castilian"][1])
    c,s,e,en=CH(),SP(),EG(),EN(); V=vtext("ZL","23"); J=[]
    both=lambda n,t,G:J.append((n,"both",t,G)); selfg=lambda n,t:J.append((n,"self",t,None))
    both("Voynich ZL 23 on CA (repeat)",V,CA); both("Chirino plain (repeat)",c,CAh)
    selfg("Voynich ZL 23",V); selfg("Voynich IT 23",vtext("IT","23")); selfg("Chirino",c); selfg("Egerton",e)
    both("Chirino 2 spellings",spell(c,2),CAh); both("Spanish 2 spellings",spell(s,2),CA); both("English 2 spellings",spell(en,2),LM); both("Egerton 2 spellings",spell(e,2),LMh)
    both("Chirino MATCHED 2sp+blur.45",spell(blur(c,.45),2),CAh); both("Spanish MATCHED 2sp+blur.45",spell(blur(s,.45),2),CA)
    selfg("Chirino MATCHED",spell(blur(c,.45),2)); selfg("Spanish MATCHED",spell(blur(s,.45),2)); selfg("seam book 1",vtext("ZL","23",1))
    both("Chirino split/join .2",cut(sj(c,.2),N),CAh); both("Spanish split/join .2",cut(sj(s,.2),N),CA); both("English split/join .2",cut(sj(en,.2),N),LM); both("Egerton split/join .1",cut(sj(e,.1),N),LMh)
    both("Chirino 70/15/15",spellm(c),CAh); both("Spanish 70/15/15",spellm(s),CA); both("Egerton 70/15/15",spellm(e),LMh)
    both("Chirino combo mild",sj(spellm(c),.1),CAh); both("Spanish combo mild",sj(spellm(s),.1),CA); both("Egerton combo mild",sj(spellm(e),.1),LMh); both("English combo mild",sj(spellm(en),.1),LM)
    both("Chirino+Spanish mix",mixbook(c,s,N),CAh); both("Chirino+Crescenzi mix",mixbook(c,book(HID["italianmed"][0]),N),CAh); both("Egerton+Bacon mix",mixbook(e,book(HID["latin"][4]),N),LMb)
    both("Chirino 5 spellings",spell(c,5),CAh); both("Chirino 3 spellings",spell(c,3),CAh); both("Chirino blur .5",blur(c,.5),CAh); both("Chirino blur .8",blur(c,.8),CAh); both("Egerton blur .5",blur(e,.5),LMh); both("Spanish blur .5",blur(s,.5),CA)
    both("Chirino combo 10481",sj(spellm(CH(10481)),.1),CAh); both("Egerton combo 10481",sj(spellm(EG(10481)),.1),LMh)
    both("Chirino 5000 words",CH(5000),CAh); both("Egerton 5000 words",EG(5000),LMh); both("Spanish 10481 words",SP(10481),CA); both("Spanish 5000 words",SP(5000),CA)
    selfg("Chirino 5 spellings",spell(c,5)); selfg("English gospels",en); selfg("Turkish gospels",gospel("Turkish",N)); selfg("Naibbe",made("data__controls__naibbe__greshko_nathist_output_ciphertext.txt",21700))
    J.append(("guide Voynich scribe 3, target scribe 2 (ZL)","both",vtext("ZL","2"),S(vtext("ZL","3"),220))); J.append(("guide Voynich scribe 2, target scribe 3 (ZL)","both",vtext("ZL","3"),S(vtext("ZL","2"),220)))
    J.append(("guide Lapidario 10953w, target Chirino 10800w","both",CH(10800),S(cut(book(HID["castilian"][1]),10953),220)))
    both("Chirino split/join .3",cut(sj(c,.3),N),CAh); both("Spanish 5 spellings",spell(s,5),CA); both("Egerton 3 spellings",spell(e,3),LMh)
    return J
base_=lambda w:w.split("~")[0]
def prep(J):
    P=[]
    for n,kind,s,G in J:
        h,K=disguise(s,7); H=halves(h,500)
        if kind=="both": P.append((n,kind,K,[(S(H[k],130),G,k+1) for k in(0,1)]))
        else:
            G=S(H[0],220); P.append((n,kind,None,[(S(H[1],130),G,1)]))
    return P
def f(a): j,k,t=a; return j,k,island(t)
def fin(n,kind,K,parts,R):
    o=[]
    for (T,G,_),r in zip(parts,R): r=sorted(r,key=lambda z:-z[0]); o.append({w:G.names[j] for w,j in zip(T.names,r[0][1])})
    if kind=="both":
        a,b=o; W=[w for w in list(a)[:110] if w in b]; m=len(W); r=np.random.default_rng(0); g=lambda q:np.mean([a[W[x]]==b[W[q[x]]] for x in range(m)]); z=[g(np.concatenate([r.permutation(np.arange(k,min(k+12,m))) for k in range(0,m,12)])) for _ in range(1000)]; ag=[w for w in W if a[w]==b[w]]
        gs=set(parts[0][1].names); sh=[w for w in list(a)[:100] if base_(K[w]) in gs]; rt=[sum(base_(K[w])==d[w] for w in sh if w in d) for d in o]
        print(f"{n:46s} {m} words | SAME IN BOTH {100*g(range(m)):.0f}% (luck {100*np.mean(z):.0f}, 99th {100*np.quantile(z,.99):.0f}) | {len(ag)} agreed, right {sum(base_(K[w])==a[w] for w in ag)} | right per half {rt} of {len(sh)}",flush=True)
    else:
        T,G,_=parts[0]; gs=set(G.names); sh=[w for w in T.names[:100] if w in gs]; rt=sum(o[0][w]==w for w in sh)
        ci,fv,c=truth(T,G); best=sorted(R[0],key=lambda z:-z[0])[0]; print(f"SELF-GUIDE {n:35s} right {rt} of {len(sh)} = {100*rt/len(sh):.0f}% | score of truth {fv(c):.0f}, of found on same words {fv(best[1]):.0f}",flush=True)
if __name__=="__main__":
    P=prep(jobs()); print(len(P),"rows",flush=True); t0=time.time()
    tasks=((j,k,(T,G,sd*1000+i,40,ST)) for j,(n,kind,K,parts) in enumerate(P) for k,(T,G,sd) in enumerate(parts) for i in range(8))
    got=collections.defaultdict(lambda:collections.defaultdict(list))
    with Pool(4) as p:
        for j,k,r in p.imap(f,tasks,chunksize=1):
            got[j][k].append(r); n,kind,K,parts=P[j]
            if sum(len(v) for v in got[j].values())==8*len(parts): print(f"[{(time.time()-t0)/60:.0f}m] ",end=""); fin(n,kind,K,parts,[got[j][k] for k in range(len(parts))])
