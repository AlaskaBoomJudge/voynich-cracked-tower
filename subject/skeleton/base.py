"""Loading, function-word labels, fakes, per-word behaviour. Voynich is only loaded by voy()."""
import re,sys,glob,os,numpy as np
from collections import Counter,defaultdict
B="data/raw/medieval_books/"
T12={"egerton":("latin_herbarium_egerton747","LA","H"),"macerLA":("latin_macer_floridus","LA","H"),"macerCA":("castilian_macer_herbolario_ms","CA","H"),"crescenzi":("italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento","IT","H"),
"viterbo":("latin_viterbo_de_balneis","LA","B"),"pozzuoli":("italianmed_bagni_di_pozzuoli_trattato_napoletano_sec15","IT","B"),"scot":("latin_michael_scot_liber_introductorius","LA","S"),"torrella":("latin_torrella_imaginibus_astrologicis","LA","S"),"astronomia":("castilian_libros_saber_astronomia","CA","S"),
"trotula":("latin_trotula","LA","R"),"platearius":("latin_platearius_practica","LA","R"),"tratados":("castilian_medicina_tratados_menores","CA","R")}
def tok(f):
    s=open(B+f+".txt",encoding="utf8",errors="replace").read().lower()
    s=re.sub(r"\[[^\]]{0,40}\d[^\]]*\]"," ",s); s=re.sub(r"[\[\]<>‹›]","",s); s=re.sub(r"[-¬]\s*\n\s*","",s)
    return re.findall(r"&|[^\W\d_]+",s)
LANG={"latin":"LA","castilian":"CA","italianmed":"IT"}
def devbooks():
    used={v[0] for v in T12.values()}|{"castilian_macer_herbolario_1518"}; o={}
    for p in sorted(glob.glob(B+"*_*.txt")):
        n=os.path.basename(p)[:-4]
        if n.startswith("MANIFEST") or n in used: continue
        w=tok(n)
        if len(w)>=2400: o[n]=(w,LANG[n.split("_")[0]])
    return o
F={"LA":"""& et in cum ex ad non quae que aut item ut contra quoque quod quam si a e uel vel nec sed ac qui uero vero etiam hoc autem per ab se his enim ea haec hec id atque de quoniam tantum eo ita nisi inter qua sine quidam quo eorum sic ne iis ante aduersus apud neque ob hanc ergo post quibus quis cuius cujus propter circa hic nam at quem pro cui supra sicut satis tamen quidem ideo quid donec sub deinde unde super idque ubi quasi dum simul uti itaque an quos igitur tum eas eos eum ibi adhuc eam ei earum eius ejus huius hujus suo suis sui sua suum suam ii praeterea illa ipsa ipsum iam jam nunc inde usque ille illud illum illam illis illius horum quorum huic mox nos nobis te tibi me michi mihi tu ego est sunt esse sit erit fuit erat sint fuerit esset fuerint erant esto istud ista iste isto istis isti istam ipsius ipse ipsam ipso ipsi eodem eadem eiusdem idem quia quando ubi licet scilicet videlicet uidelicet idest tam cumque quas quosdam quedam quaedam quoddam aliquis aliquid aliqua seu sive siue velut ueluti veluti vt vbi vnde vel tunc ipsis ipsorum hac hoc hunc hos has illo ille ille qualiter quomodo unus unum una unde igitur sibi idcirco preter praeter extra infra intra juxta iuxta secundum erga versus eis ipsa absque hinc ideoque prout i nihil nichil nullus nulla omnis""",
"CA":"""& e et y o u de del dela delos delas della dellas dello dellos desta deste desto destos destas la el lo las los le les en enel enla enlos enlas ella ellas ello ellos a al ala alos alas con por para que qui quien si sy no non nin njn ni mas pero es son era sea ser fue fuere fuer sera seran sean esta este esto estos estas esa ese eso aquel aquella aquellos aquellas se su sus so sin syn como commo cuemo assi asi ansi ansy asy ca pues porque quando onde do donde ante antes sobre entre fasta desde yo tu te me mi tus nos vos ge gelo lle ende ay y hi un vn una vna unos vnos unas vnas otro otra otros otras otrosi otrosy tan cada qual quales cual cuyo todo toda todos todas algun algunas algunos alguna ningun ninguna muy segund segunt según sinon sino maguer tal tales mesmo mesma avn aun aunque contra della porende por ende e∫ l d ella eles ela eno ena delos dende ya fueron eran quier ella alli aqui aquj dello desu asu ensu conel conla conlos conlas porel porla quela quelos quelas quel quelo elos elas elo seer seyendo tanto tanta commo ny sobrel dell all""",
"IT":"""& e et ed o od di de del dello della dei degli delle delli dela de' d da dal dallo dalla dai dagli dalle a ad al allo alla ai agli alle alli ala in nel nello nella nei negli nelle nelli ne nela con co col collo colla coi cogli colle cum per pe pel il lo la i gli le li l el un uno una un' che chi cui quale quali ch se si s sì non né nè ne ma però ma' è é ee èy ey sono era sia sie essere fu fue fosse sarà sieno siano esser son eran erano sera questo questa questi queste quello quella quelli quelle quel quell quest quei quegli esso essa essi esse egli elli ella ello ellino lui lei loro suo sua suoi sue ci vi ti mi te tu tuo io noi voi come com sì così cosi poi quando dove onde ove anche ancora anco anchora sopra sotto tra fra infra intra infino insino contra contro sanza senza sença sencza secondo perché perchè imperciocchè imperocchè perciocchè acciocchè però perocchè percioe ciò cio ogni ogne ciascuno ciascuna alcuno alcuna alcuni alcune altro altra altri altre tutto tutta tutti tutte tucte tucti tucto più piu molto tanto tale tali qui quivi ivi medesimo medesima dopo dinanzi quisto quista quisti queste quillo quilla quilli so ' mo jn j n c v m sua cioè cioe overo ovvero o' dello dele deli ali ale vero ha quanto pero imperò impercio perciò ka ke""" }
F["LA"]+=" quum hiis eciam les des omnes omnia omnibus alia alii aliis aliam nisi an"
F["CA"]+=" vno vnos esso essa como estonces quanto quantos desi jten"
F["IT"]+=" dell all nell dall coll sull contr centra acciocché imperocché imperciocché perciocché conciossiacosaché su kelli kello kella ssi inper como perche dì all ce"
FW={k:set(v.split()) for k,v in F.items()}
# ---------- shapes: list of pages; page = list of lines; line=(words,top,end)
def pour(shape,src):
    o=[];i=0
    for P in shape:
        q=[]
        for L in P:
            w=src[i:i+len(L[0])]; i+=len(L[0])
            if len(w): q.append((list(w),)+tuple(L[1:]))
        if q:o.append(q)
        if i>=len(src):break
    return o
def shape_of(P): return [[([None]*len(l[0]),l[1],l[2]) for l in p] for p in P]
def nw(P): return sum(len(l[0]) for p in P for l in p)
def flat(P): return [w for p in P for l in p for w in l[0]]
SEC={"1A plants":("1","A","H"),"2B baths":("2","B","B"),"2B plants":("2","B","H"),"3B stars":("3","B","S")}
def voy():
    a=sys.argv; sys.path.insert(0,"pixels"); from dig import PG,meta
    return {k:[L for n,L in PG if (meta[n].get("H"),meta[n].get("L"),meta[n].get("I"))==t] for k,t in SEC.items()}
# ---------- fakes: all learn only from the text P they imitate
def deal(P,r):
    s=np.array(flat(P),object); return pour(shape_of(P),list(s[r.permutation(len(s))]))
def copychange(P,r,pc=.6,pm=.25):
    """words copied from the last 60 or fresh from the text's frequencies; a copied word has one sign swapped/dropped/added with chance pm"""
    s=flat(P); al=list("".join(s)); o=[]
    for i in range(len(s)):
        if o and r.random()<pc:
            w=o[max(0,len(o)-1-int(r.exponential(25)))]
            if r.random()<pm:
                j=r.integers(len(w)); k=r.random(); c=al[r.integers(len(al))]
                w=w[:j]+c+w[j+1:] if k<.6 else (w[:j]+w[j+1:] or w) if k<.8 else w[:j]+c+w[j:]
        else: w=s[r.integers(len(s))]
        o.append(w)
    return pour(shape_of(P),o)
def chain(P,r,k=3):
    """letter chain running through spaces and line breaks"""
    M=defaultdict(list); 
    for p in P:
        h="\n"*k
        for l in p:
            t=("¶" if l[1] else "")+" ".join(l[0])+"\n"
            for c in t: M[h[-k:]].append(c); h+=c
    h="\n"*k; o=[]; out=[]; n=nw(P); cur=""; buf=[]
    lines=[l for p in P for l in p]; words=0; o=[]
    # generate enough lines, then keep the shape by words
    while words<n:
        if not M.get(h): h="\n"*k
        m=M[h]; c=m[r.integers(len(m))]; h=(h+c)[-k:]
        if c in " \n":
            if cur: o.append(cur); words+=1; cur=""
        elif c!="¶": cur+=c
    return pour(shape_of(P),o)
def pc(j,n,top): return (0 if j==0 else 2 if j==n-1 else 1)+(3 if top else 0)
def seam(P,r,page=.0):
    """each next word drawn from the text's own words, given the last 2 signs before and the place in the line; with chance `page` drawn from the same page's words instead"""
    A=defaultdict(list);W=defaultdict(list);Pw=[]
    for p in P:
        for l in p:
            pv="^"
            for j,w in enumerate(l[0]): c=pc(j,len(l[0]),l[1]); A[pv[-2:],c].append(w[:2]); W[w[:2],c].append(w); pv=w
    o=[]
    for p in P:
        D=defaultdict(list)
        for l in p:
            for w in l[0]: D[w[:2]].append(w)
        q=[]
        for l in p:
            pv="^";z=[]
            for j in range(len(l[0])):
                c=pc(j,len(l[0]),l[1]); a=A[pv[-2:],c] or A["^",0]; s=a[r.integers(len(a))]
                b=D[s] if page and D[s] and r.random()<page else W[s,c] or D[s] or [s]; w=b[r.integers(len(b))]; z.append(w); pv=w
            q.append((z,)+l[1:])
        o.append(q)
    return o
def loose(P,r,k=3,share=.5):
    """half of all words get k equal spellings; returns text and map spelling->word"""
    V={};back={};s=flat(P);al=list("".join(s));o=[]
    for w in s:
        if w not in V:
            v=[w]
            if r.random()<share:
                for _ in range(k-1):
                    j=r.integers(len(w)); c=al[r.integers(len(al))]; v.append(w[:j]+c+w[j+1:] if r.random()<.6 else w[:j]+c+w[j:])
            V[w]=v
            for x in v: back.setdefault(x,w)
        v=V[w]; o.append(v[r.integers(len(v))])
    return pour(shape_of(P),o),back
def messy(P,r,k=3,share=1.,join=.08,split=.05):
    """loose spelling of every word plus wrong word breaks; a joined word keeps the label of its first part"""
    Q,back=loose(P,r,k,share);o=[];b=dict(back)
    for w in flat(Q):
        if o and r.random()<join: x=o[-1]+w; b.setdefault(x,b[o[-1]]); o[-1]=x
        elif len(w)>3 and r.random()<split: j=int(r.integers(1,len(w))); b.setdefault(w[:j],b[w]);b.setdefault(w[j:],b[w]);o+=[w[:j],w[j:]]
        else: o.append(w)
    return pour(shape_of(P),o),b
# ---------- behaviour
def behave(P,N,r,K=100,perm=True):
    W=[];pg=[];cls=[];nxt=[]
    for a,p in enumerate(P):
        for l in p:
            n=len(l[0])
            for j,w in enumerate(l[0]): W.append(w);pg.append(a);cls.append(pc(j,n,l[1]));nxt.append(j<n-1)
    n=len(W);C=Counter(W);top=[w for w,_ in sorted(C.items(),key=lambda x:(-x[1],x[0]))[:N]];ix={w:i for i,w in enumerate(top)}
    t=np.array([ix.get(w,N) for w in W]);pg=np.array(pg);cls=np.array(cls);nxt=np.array(nxt);bl=(t==N).astype(float)
    cnt=np.bincount(t,minlength=N+1)[:N].astype(float)
    fi=[w[0] for w in W];la=[w[-1] for w in W]
    # expected blank after/before, given the edge sign and place of the neighbour, learned from OTHER words
    def expb(side):
        idx=np.where(nxt)[0]; me=idx if side else idx+1; ot=idx+1 if side else idx
        key=[((la if side else fi)[i],cls[j]) for i,j in zip(me,ot)]
        S=Counter();M=Counter();sw=Counter();mw=Counter();Sc=Counter();Mc=Counter()
        for k,i,j in zip(key,me,ot): S[k]+=bl[j];M[k]+=1;sw[k,t[i]]+=bl[j];mw[k,t[i]]+=1;Sc[k[1]]+=bl[j];Mc[k[1]]+=1
        O=np.zeros(N+1);E=np.zeros(N+1);m=np.zeros(N+1)
        for k,i,j in zip(key,me,ot):
            a=t[i]; b=0 if a==N else 1
            base=Sc[k[1]]/Mc[k[1]]; e=(S[k]-b*sw[k,a]+5*base)/(M[k]-b*mw[k,a]+5)
            O[a]+=bl[j];E[a]+=e;m[a]+=1
        return ((O-E)/(m+5))[:N]
    nb,pb=expb(1),expb(0)
    def disp(g):
        G=g.max()+1;sz=np.bincount(g,minlength=G);T=np.zeros((N+1,G));np.add.at(T,(t,g),1);T=T[:N];E=cnt[:,None]*sz/n
        return np.log(((T-E)**2/E).sum(1)/(G-1)+.1)
    d1=disp(pg);d2=disp(np.arange(n)*8//n)
    rep=np.zeros((N,2));vr=np.zeros((N,2));gap=np.zeros(N);p=np.array(list(C.values()))/n;ln=np.array([len(w) for w in top],float)
    pos=[np.where(t==i)[0] for i in range(N)]; wid={w:i for i,w in enumerate(C)};wi=np.array([wid[w] for w in W])
    for i in range(N):
        q=pos[i];f=cnt[i]/n;g=np.diff(q)
        rep[i,0]=np.log(((g==1).sum()+.5)/(cnt[i]*f+.5));rep[i,1]=np.log((((g>1)&(g<=6)).sum()+.5)/(cnt[i]*5*f+.5))
        gap[i]=np.log(g.std()/g.mean()+.1) if len(g)>1 else 0
        for s in(0,1):
            a=q+(1 if s else -1);a=a[(a>=0)&(a<n)];m=len(a);vr[i,s]=np.log(len(set(wi[a]))/(1-(1-p)**m).sum())
    X=np.c_[d1,d2,rep,gap,nb,pb,vr[:,1],vr[:,0],np.log(cnt/cnt.mean()),ln-np.mean([len(w) for w in W])]
    out=dict(top=top,cnt=cnt,X=X,cover=cnt.sum()/n,n=n)
    if perm: # swap words only between slots with same first sign, last sign, place in line, quarter of the text
      for e in(1,2): # e = number of edge signs held fixed
        ids={};g=np.array([ids.setdefault((W[i][:e],W[i][-e:],cls[i],i*4//n),len(ids)) for i in range(n)]);so=np.argsort(g,kind="stable")
        a=np.where(nxt)[0]
        def stat(t):
            b=(t==N); return np.bincount(t[a],b[a+1],minlength=N+1)[:N],np.bincount(t[a+1],b[a],minlength=N+1)[:N]
        o=stat(t);R=[]
        for _ in range(K):
            u=t.copy();u[so]=t[np.lexsort((r.random(n),g))]
            R.append(stat(u))
        R=np.array(R,float); sd=np.maximum(R.std(0),.5); z=(np.array(o)-R.mean(0))/sd; out[f"zn{e}"],out[f"zp{e}"]=z
        out[f"free{e}"]=np.mean(np.bincount(g)[g]>1)
    return out
NAMES="page-clump block-clump rep1 rep2-6 gapcv next-blank prev-blank next-variety prev-variety freq length".split()
def auc(s,y):
    from scipy.stats import rankdata
    y=np.asarray(y,bool); a=y.sum(); b=len(y)-a
    return np.nan if a==0 or b==0 else (rankdata(s)[y].sum()-a*(a+1)/2)/(a*b)
def auc_f(s,y,c,mx=1.5): # only pairs of like frequency
    y=np.asarray(y,bool);i,j=np.where(y)[0],np.where(~y)[0]; r=np.abs(np.log(c[i])[:,None]-np.log(c[j])[None])<np.log(mx); d=s[i][:,None]-s[j][None]
    return ((d>0)+.5*(d==0))[r].mean() if r.sum()>=10 else np.nan
