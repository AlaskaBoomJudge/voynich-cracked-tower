from odds import *
for src in SRC:
    for sc in("1","2","3","23"):
        P=pr(rows(src,sc)); n=sum(p[2] for p in P)
        for mode in("raw","off","gaponly"):
            x,Z=fit(P,mode,1000); sh=Z[:,1]/np.maximum(Z[:,0],.05); print(f"{src} {sc:2s} n={n} {mode:8s} slope ordinary {x[0]:.2f} drawing {x[1]:.2f} ({np.percentile(Z[:,1],2.5):.2f} to {np.percentile(Z[:,1],97.5):.2f}) share {x[1]/x[0]:.2f} ({np.percentile(sh,2.5):.2f} to {np.percentile(sh,97.5):.2f}) P(share>.5)={np.mean(sh>.5):.3f}",flush=True)
