from gen_e_side import *
T=learn("B1",Code()); print(" / ".join(" ".join("".join(w) for w in l) for l in T[0][:3])); L=T
ge=G.BEST[:1]+(0.,)+G.BEST[2:]
print("no glue, ours == his generate():",[write(shape(T),G.tables(T),random.Random(s),*ge)==G.generate(T,random.Random(s),*ge) for s in range(6)])
a=[G.unit_tests(G.generate(T,random.Random(s),*G.BEST)) for s in range(20)];b=[G.unit_tests(write(shape(T),G.tables(T),random.Random(s),*G.BEST)) for s in range(20)]
f=lambda x:" ".join("%.3f"%(sum(c)/len(c)) for c in zip(*x)); print("real ",f([G.unit_tests(T)])); print("his  ",f(a)); print("ours ",f(b))
print(texts("best","B2",[1])[0][:800]); W=[w for x in texts("best","B2",range(9))[1] for p in x for l in p for w in l]
print("glyph loss",sum(glyphs("".join(w))!=w for w in W),"not short",sum(short("".join(w))!="".join(w) for w in W),len(W), {"".join(w) for w in W if glyphs("".join(w))!=w or short("".join(w))!="".join(w)})
