import sys; sys.path.insert(0,"switch116"); from run import *
P=Z(); L=P["f116r"][0]; W=lambda a,b:[w for l in L[a:b] for w in l]
print("-- looked at after the scan --")
fr=lambda ws,c:(lambda a:(sum(x for x,_ in a),sum(y for _,y in a)))([SG[c](w) for w in ws])
for nm,(a,b) in {"par1-6":(0,30),"star part, long par":(17,30),"lower par 7":(30,45),"last par 8":(45,50)}.items():
    ws=W(a,b); print(nm,"words",len(ws),"k,t",fr(ws,"k/t"),"edy,ey",fr(ws,"edy/ey")," k,t in words not -edy",fr([w for w in ws if not w.endswith("edy")],"k/t"),"in -ey",fr([w for w in ws if w.endswith("ey")],"k/t")," edy,ey without k/t words",fr([w for w in ws if not re.search("[ktKT]",w)],"edy/ey"),"edy,ey in k words",fr([w for w in ws if re.search("[kK]",w)],"edy/ey"))
for nm,s in(("above",(0,30)),("below",(30,50))): print(nm,Counter(W(*s)).most_common(22))
r=[]
for p,(Lp,_) in P.items():
    a=fr([w for l in Lp for w in l],"k/t")
    if sum(a)>=60: r.append((a[0]/sum(a),p,a,M.get(p,{}).get("L"),M.get(p,{}).get("H")))
r.sort(reverse=True); print("k share by page, top",[(p,round(x,2),h) for x,p,_,_,h in r[:12]],"middle",round(r[len(r)//2][0],2)); print("stars",[(p,round(x,2)) for x,p,*_ in sorted(r,key=lambda z:z[1]) if p[:4] in("f103","f104","f105","f106","f107","f108","f111","f112","f113","f114","f115","f116")])
# every paragraph / 15 line window in the book: how rare is 60+k and <=12% t
hi=[]
for p,(Lp,_) in P.items():
    T=tab(Lp,SG["k/t"])
    for i in range(0,len(T)-19):
        s=T[i:i+20].sum(0)
        if s.sum()>=70: hi.append((s[0]/s.sum(),p,i+1))
print("20-line windows",len(hi),"at least as k-rich as the lower part (.894): pages",Counter(p for x,p,i in hi if x>=76/85))
for p,c in(("f84v",42),("f114v",25),("f114r",38)):
    print("\n",p); 
    for i,l in enumerate(P[p][0],1):
        if abs(i-c)<=5: print("  ",i,"|" if i<=c else ">"," ".join(l))
