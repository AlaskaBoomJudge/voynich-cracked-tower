"""Study's own 40 tests on the IT reading (second reading of the same pages): counts only"""
from own import *; sys.path.insert(0,str(ROOT/"copying"))
from score import *
if __name__=="__main__":
    import own
    h=own.sheets(raw=T.load(ROOT/"replication/IT2a-n.txt")); tr,te=h[0::2],h[1::2]; ex=T.words_of(tr[:1]); ref=reference(tr); r,e=jk(te,ref); X=[both(vs.Scribe(ex,HIS,random.Random(9000+i)).write(te),ref,i) for i in range(50)]; t=table(r,e,X); print(len(h),"sheets"); print(summary(t)); print({k:round(float(v[4]),1) for k,v in t.items() if abs(v[4])>=1.5})
