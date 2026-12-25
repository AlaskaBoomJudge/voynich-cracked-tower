import re,sys
for f in sys.argv[1:]:
    b=None
    for l in open(f,encoding="utf8"):
        l=l.rstrip()
        if l.startswith("==") : print(l,"| pull p, borders true/random p, leaf p, n (copier), lean (copier), kin (copier), best=name, lean of names")
        elif not l.startswith("  "): b=l[:34]; d={}
        else:
            k=l[6:27].strip() if not l[6:].startswith("best word") else "best"; d[k]=l[27:].strip()
            if k=="more":
                p=re.findall(r"[-\d.]+",d["pull"].replace("float64","")); g=lambda x:re.sub(r"['()]","",d[x]).split(",")
                print(f" {b} pull {p[-1]} | {d['borders']} | {d['leaf']} | n {float(g('n')[0]):.2f} ({g('n')[1][8:]}) | lean {g('lean')[0]} ({g('lean')[1][8:]}) | kin {g('kin')[0]} ({g('kin')[1][8:]})",end=""); print()
            if k=="best": print("        ",l.strip())
