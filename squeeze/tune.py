"""Choose how to read a gap, using ONLY places with known answer (b, c, d, d2). Group a is not looked at."""
from eye_scores import *; from align import runs; from groups import *
from scipy import stats
K=json.load(open("squeeze/eye_keys.json")); A,P=load(); D={(d["p"],d["loc"],d["j"]):d for d in P}
W=[tuple(k) for k in K["where"]]; bad={W[60*(s-1)+n-1] for s,v in BAD.items() for n in v}; b=[tuple(k) for k in K["blind"]]; eye=dict(zip(b,BLIND)); bad|={k for k in b if eye[k]=="X"}
S={(r["p"],r["line"]):r["G"] for r in pickle.load(open("squeeze/strips.pkl","rb"))}
def gapof(G,o,j,sg,bn,th,mr,way):
    x0=int((o["st"][j]+o["en"][j])/2); x1=int((o["st"][j+1]+o["en"][j+1])/2)+1; a=max(0,x0-8); g=G[UP-bn-4:UP+bn+5,a:x1+8]; g=ni.gaussian_filter(g,sg) if sg else g; m=(g/o["hi"]>th)
    if way[0]=="c":   # keep only ink pieces of some size
        l,n=ni.label(m,np.ones((3,3)))
        if n: s=np.bincount(l.ravel()); m=m&(s[l]>=12)
    c=m[4:-4].sum(0)>=mr; c=c[x0-a:x1-a]
    if way[1]=="s": return (~c).sum()/U
    r=runs(c); 
    if way[1]=="j":   # bridge a thin crossing stroke (up to 3 columns)
        c2=c.copy(); l,n=ni.label(c); 
        for i in range(1,n+1):
            q=np.where(l==i)[0]
            if len(q)<=3 and q[0]>0 and q[-1]<len(c)-1: c2[q]=False
        r=runs(c2)
    return r[0]/U
if __name__=="__main__":
    ok=[k for k in W if k not in bad and D[k]["grp"]!="a"]; res=[]
    import itertools
    for v in itertools.product((0,.8,1.2),(6,8),(.35,.45,.55),(1,2,4),("cr","-r","cj","cs")):
        g={k:gapof(S[D[k]["p"],A[D[k]["li"]]["line"]],A[D[k]["li"]],D[k]["j"],*v) for k in ok}; hi=[g[k] for k in ok if D[k]["grp"] in "bc"]; lo=[g[k] for k in ok if D[k]["grp"] in("d","d2")]; auc=stats.mannwhitneyu(hi,lo)[0]/len(hi)/len(lo); q=[k for k in ok if k in eye]; rr=stats.spearmanr([g[k] for k in q],[int(eye[k]) for k in q])[0]; res.append((auc+rr,auc,rr,v))
    res.sort(reverse=True); [print(np.round(r[:3],3),r[3]) for r in res[:12]]; print(len(res),"ways tried; middle",np.round(res[len(res)//2][:3],3))
