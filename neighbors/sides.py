"""Ask what the neighbors predict about a masked choice inside a word."""
import sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'replication'))
from readers import *
from scipy.optimize import minimize
from scipy.sparse import csr_matrix
from scipy.special import expit
def choices(w):
    if w.startswith(('da','a')):yield 'd',w.removeprefix('d'),int(w[0]=='d')
    if w.startswith(('qo','o')):yield 'q',w.removeprefix('q'),int(w[0]=='q')
    if w.startswith(('ch','sh')):yield 'sh',w[2:],int(w[0]=='s')
    pre,h,tail=parse(w)
    if h in ('k','t'):
        yield 't',pre+'_'+tail,int(h=='t')
        if pre in ('o','y'):yield 'y',h+tail,int(pre=='y')
        if pre in ('o','-'):yield 'o',h+tail,int(pre=='o')
    if w.endswith(('r','l')):yield 'r',w[:-1],int(w[-1]=='r')
@dataclass
class Choice:
    page:str
    hand:str
    section:str
    line:str
    pos:int
    length:int
    prev:str
    word:str
    nxt:str
    root:str
    outcome:int
    @property
    def half(self):return fold[self.page]
    @property
    def sheet(self):return meta[self.page]['sheet']
def data(code='ZL',join=False):
    raw=rawbody(code);ds=defaultdict(list)
    for p in paragraphs(records(code)):
        for row in p:
            offset=0
            for s in segments(raw[loc(row)],join):
                for i in range(1,len(s)-1):
                    a,w,b=s[i-1:i+2]
                    if not all(map(ok,(a,w,b))):continue
                    for mode,r,y in choices(w):
                        ds[mode].append(Choice(row.page,row.hand,row.section,row.locus,i+offset,len(row.words(not join)),a,w,b,r,y))
                offset+=len(s)
    return ds
def features(e,k):
    r=e.root;u=units(r) if r else ()
    # Nothing in this baseline reveals the masked character.
    yield 'intercept',1
    yield 'hand',e.hand
    yield 'section',e.section
    yield 'region',e.hand,e.section
    yield 'position',min(e.pos,7)
    yield 'fraction',int(6*e.pos/e.length)
    yield 'remaining',min(e.length-e.pos,5)
    yield 'root',r
    yield 'len',min(8,len(u))
    yield 'first',u[:1]
    yield 'head',u[:2]
    yield 'end',u[-1:]
    yield 'tail',u[-2:]
    yield 'hr',e.hand,r
    codes={'A':end(e.prev),'B':start(e.prev),'C':start(e.nxt),'D':end(e.nxt)}
    for ch,v in codes.items():
        if ch not in k:continue
        yield ch,v
        yield ch+'H',v,e.hand
        yield ch+'edge',v,(u[:1] if ch in 'AB' else u[-1:])
    if 'A' in k and 'B' in k:yield 'AB',codes['A'],codes['B']
    if 'C' in k and 'D' in k:yield 'CD',codes['C'],codes['D']
    if 'E' in k:yield 'prev_word',e.prev
    if 'F' in k:yield 'next_word',e.nxt
def design(ds,k):
    vocab={};I=[];J=[]
    for i,e in enumerate(ds):
        for v in features(e,k):
            I.append(i);J.append(vocab.setdefault(v,len(vocab)))
    return csr_matrix((np.ones(len(I)),(I,J)),shape=(len(ds),len(vocab)))
def predict(ds,k):
    X=design(ds,k);Y=np.array([e.outcome for e in ds],float);H=np.array([e.half for e in ds])
    loss=np.zeros(len(ds));pred=loss.copy()
    for h in (0,1):
        x=X[H!=h];y=Y[H!=h]
        def obj(w):
            z=x@w
            return np.logaddexp(0,z).sum()-y@z+2*w@w,x.T@(expit(z)-y)+4*w
        fit=minimize(obj,np.zeros(X.shape[1]),jac=True,method='L-BFGS-B',options={'maxiter':300,'ftol':1e-10})
        assert fit.success
        z=X[H==h]@fit.x
        loss[H==h]=(np.logaddexp(0,z)-Y[H==h]*z)/math.log(2)
        pred[H==h]=expit(z)
    return loss,pred
def interval(ds,diff):
    sums=defaultdict(list)
    for e,v in zip(ds,diff):sums[e.sheet].append(v)
    v=np.array([[len(a),sum(a)] for a in sums.values()])
    boot=v[np.random.default_rng(943).integers(0,len(v),(3000,len(v)))].sum(1)
    return np.quantile(boot[:,1]/boot[:,0],[.025,.975])
def run(code='ZL',join=False):
    ds=data(code,join)
    print(code,'joined',join)
    for mode in ['d','q','sh','t','y','o','r']:
        sub=ds[mode]
        pairs=[('A',''),('AB','A'),('C',''),('CD','C'),('ABC','AB'),('ABCD','ABC'),('ABCD','CD'),('ABEFCD','ABE')]
        if code!='ZL' or join:pairs=[('AB',''),('ABC','AB'),('ABCD','ABC')]
        scores={k:predict(sub,k)[0] for k in sorted(set(sum(pairs,())))}
        print(mode,len(sub),'gains')
        for k,b in pairs:
            diff=scores[b]-scores[k]
            print(' %-11s %.5f (%.5f, %.5f)'%(k+' vs '+(b or 'base'),np.mean(diff),*interval(sub,diff)))
if __name__=='__main__':
    for code in sources:run(code)
    run(join=True)
