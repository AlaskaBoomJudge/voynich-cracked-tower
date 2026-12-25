from prof import *
def cut(L,c): return [[y for w in x for y in re.split(f"(?<=.)(?={c})",w) if y] for x in L]
F={"a_true":V,"b_true_cut":cut(V,"e")}
for k in(1,2,3): X=permute(V,40+k,500,K0)[0]; F[f"a_sh{k}"]=X; F[f"b_shthencut{k}"]=cut(X,"e"); F[f"b_cutthensh{k}"]=permute(cut(V,"e"),40+k,500,K0)[0]
d=tempfile.mkdtemp(dir=W); fs=[]
for n,L in F.items(): f=f"{d}/{n}.txt"; open(f,"w",encoding="utf-8",newline="\n").write("\n".join(" ".join(x) for x in L)); fs.append(f)
R={q[0]:float(q[2])*int(q[1])/21700 for l in subprocess.run([W+"/cost.exe","3"]+fs,capture_output=True,text=True).stdout.split("\n") if len(q:=l.split())==3}; shutil_rm(d)
m=lambda p:np.mean([R[p+str(k)] for k in(1,2,3)])
s=f"Voynich ZL 2+3, order bits per ORIGINAL word: uncut {m('a_sh')-R['a_true']:.3f} | cut before e, whole words shuffled {m('b_shthencut')-R['b_true_cut']:.3f} | cut before e, pieces shuffled {m('b_cutthensh')-R['b_true_cut']:.3f}"; print(s); open(W+"/j7.txt","w").write(s)
