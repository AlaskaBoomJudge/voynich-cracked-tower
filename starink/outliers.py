import sys,io,contextlib; sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()): exec(open('starink/run.py').read().split('print("\\nMAIN")')[0])
A=[(D[p]['star'][i]*D[p]['first'][i],p,i+1,D[p]['star'][i],D[p]['first'][i]) for p in FR for i in range(len(D[p]['star']))]; t=sum(a[0] for a in A)
for a in sorted(A,reverse=True)[:14]: print(f"{a[1]} star {a[2]} star {a[3]:+.2f} words {a[4]:+.2f} share of total {a[0]/t:.2f}")
