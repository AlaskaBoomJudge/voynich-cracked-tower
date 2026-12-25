"""paragraph first lines out"""
def drop(U,L,lo):
    X=[]
    for u,z in zip(U,L):
        z2=z+[(len(u),0)]; X.append([w for (a,t),(b,_) in zip(z2,z2[1:]) if not t for w in u[a:b]])
    return [x for x in X if len(x)>=lo]
