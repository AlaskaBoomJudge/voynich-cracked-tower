"""are the leaf's al-words ordinary al-words, only more of them? distance of leaf al-words to each group's al-words, against same-size runs of that group's own al-words (left out of the reference)"""
from base import *
rng=np.random.default_rng(2)
for f in("ZL","IT"):
    b=Bk(f); G={g:[(w,n) for n in b.pg if grp(n)==g for w in b.pg[n] if "al" in w] for g in("A1","S3","B2bath","B2herb")}
    G["zodiac/ring labels"]=[(w,n) for n,L in b.O if grp(n)=="H4" for w in flat(L) if "al" in w]
    for g,v in G.items():
        ws=[w for w,_ in v]; o=[]
        for s in range(2):
            x=[w for w in b.pg[LEAF[s]] if "al" in w]; m=len(x); R=[]
            for i in range(0,len(ws)-m+1,max(1,m//2)): R.append(js(pairs(ws[i:i+m]),pairs(ws[:i]+ws[i+m:])))
            d=[js(pairs(x),pairs(ws[:i]+ws[i+m:])) for i in range(0,len(ws)-m+1,max(1,m//2))]; o.append("%.3f v own runs median %.3f max %.3f"%(np.mean(d),np.median(R),max(R)))
        e=lambda q:"ly end %.0f%% 2+units %.0f%% qo %.0f%%"%tuple(100*np.mean([c(w) for w in q]) for c in(lambda w:w[-2:]=="ly",lambda w:len(re.findall("[ao][lr]",w))>1,lambda w:w[0]=="q"))
        print(f,g,len(ws),"front",o[0],"| back",o[1],"|",e(ws))
    x=[w for n in LEAF for w in b.pg[n] if "al" in w]; print(" leaf",len(x),e(x))
