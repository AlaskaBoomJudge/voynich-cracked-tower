import re
s=open("run.py",encoding="utf-8").read()
s=s.replace('def glue(s):\n','MILD=set("e y et de la el los las lo en a".split())\ndef glue(s,GLU=GLU):\n')
s=s.replace('    if f[0]=="HebSplit"','    if f[0]=="ChGlue": return cut(glue(book("castilian_chirino_espejo_menor_dano_medicina"),MILD),21700)\n    if f[0]=="HebSplit"')
open("run.py","w",encoding="utf-8").write(s)
b=open("big.py",encoding="utf-8").read()
b=b.replace('Q+=[(h,"mixed 300k, 2nd draw+seed",sample(mix(h),300000,2),2) for h in("Livy","Columella","Jerome")]+','Q+=')
b=b.replace('for h,gn,g,sd in Q:','for h,gn,g,sd in Q:\n            if (h,gn)==("Michael Scot","mixed 300k"): continue')
open("big.py","w",encoding="utf-8").write(b)
