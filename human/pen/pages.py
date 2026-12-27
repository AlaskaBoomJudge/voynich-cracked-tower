from angle import *
def one(p): x=page(load(D1+p+".jpg")); return p,x
if __name__=="__main__":
    P=sorted(f[:-4] for f in os.listdir(D1) if f.endswith(".jpg"))
    with ProcessPoolExecutor(8) as q: R=dict(q.map(one,P))
    json.dump(R,open("human/pen/pages.json","w")); print(len(P),"pages, measured",sum(x is not None for x in R.values()))
