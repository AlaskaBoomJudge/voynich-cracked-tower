from fakes import *
m=json.load(open("tinyai/zl.json",encoding="utf8"))["meta"]
for n,k in(("opA","slots, leaning"),("opB","chain1 of Latin"),("opC","Naibbe")):
    json.dump(dict(PG=[[p[0],[[list(l),bool(t),bool(e)] for l,t,e in p[5]]] for p in MK[k]()],meta=m),open(O+n+".json","w")); print(n,k)
