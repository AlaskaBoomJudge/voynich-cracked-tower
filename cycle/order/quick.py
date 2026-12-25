import sys; from pages_practice import *
if __name__=="__main__":
    with Pool(3) as P:
        for k in sys.argv[2:]:
            r=P.map(job,[(k,s) for s in range(int(sys.argv[1]))]); q=np.array([x[1] for x in r]); print(k,"p<=.05 %.2f"%np.mean(q<=.05),"p<=.01 %.2f"%np.mean(q<=.01),Counter(x[2].split("/")[0]+x[2][-2:] for x in r).most_common(6),flush=True)
