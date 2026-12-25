"""Markelov's program with every learning sheet in turn as its one word sheet (battle: always the first). Rounds A1 and B1, 6 texts each."""
from lib import *
def one(a):
    r,i,s=a; learn,judged=halves(*ROUNDS[r]); par,lsw,_=ring.settings(r); vs.Scribe.LINE_START_WEIGHTS=lsw or OLD_LSW
    t=normal(vs.Scribe(T.words_of(learn[i:i+1]),par,random.Random(s)).write(judged)); return r,i,measure(t,ref(judged),set(T.words_of(learn)),s)
if __name__=="__main__":
    D=json.load(open(B/"results.json",encoding="utf8")); M=defaultdict(list)
    J=[(r,i,300+s) for r in ("A1","B1") for i in range(len(halves(*ROUNDS[r])[0])) for s in range(6)]
    with ProcessPoolExecutor(3) as pool:
        for r,i,m in pool.map(one,J): M[r,i].append(m)
    for r in ("A1","B1"):
        L=halves(*ROUNDS[r])[0]; print(r,"score by word sheet:",[(len(T.words_of(L[i:i+1])),round(board(D["ruler"][r],M[r,i])["total"],1)) for i in range(len(L))],"(words on it, score); drift %.1f echo %.1f in the battle"%tuple(D["rounds"][r][n]["total"] for n in ("Drift wheel","Echo wheel")))
