"""Use the same Voynich paragraph and line lengths for the supplied control streams."""
from readers import *
from pulse import trails
import controls
def datasets():
    layout=paragraphs(records('ZL'))
    yield 'ZL',[[r.tokens for r in p] for p in layout]
    for name,data in [('Pliny',controls.naibbe_greshko()),
                      ('Caesar',sumlines(controls._eva_lines(controls._read('data__controls__naibbe__naibbe_caesar_ciphertext_lines.txt')))),
                      *[('cite'+str(j),sumlines(controls.self_citation(j))) for j in (1,2,3)]]:
        src=iter(data);yield name,[[[next(src) for t in r.tokens] for r in p] for p in layout]
def sumlines(lines):return [w for s in lines for w in s]
def analyze(name,layout,n=499):
    rng=np.random.default_rng(22);reps=np.zeros((2,n+1));eligible=0;N=0;pool=Counter();flow=defaultdict(Counter)
    for p in layout:
        words=[];ids=[]
        for k,ts in enumerate(p):
            N+=len(ts)
            for i,w in enumerate(ts):
                if not ok(w):continue
                h=parse(w)[1]
                if i>0 and ok(ts[i-1]) and ts[i-1]!='y':
                    last=end(ts[i-1])
                    if last in ('y','r','s'):
                        if w.startswith(('a','da')):flow['d',last=='y'][w[0]=='d']+=1
                        if h in HEADS:flow['kt',last=='y'][h in HEADS[:2]]+=1
                if h in HEADS:
                    words.append(HEADS.index(h));ids.append((k,i))
                    if h in HEADS[2:]:flow['sh',i<len(ts)/2][h=='sh']+=1
        if len(words)<2:continue
        a=np.array(words);ix=np.array([k for k,i in ids])
        for f in (0,1):
            m=a//2==f
            sub=a[m];j=ix[m]
            if len(sub)<2:continue
            freq=Counter(sub);expect=sum(c*(c-1) for c in freq.values())/(len(sub)*(len(sub)-1))
            for q in set(j):
                z=sub[j==q];c=Counter(z);pairs=len(z)*(len(z)-1)//2
                pool[f,'n']+=pairs
                pool[f,'actual']+=sum(t*(t-1)//2 for t in c.values())
                pool[f,'expected']+=pairs*expect
        ix4=[j for j in range(len(a)-3) if ids[j][0]==ids[j+3][0] and ids[j][1]+3==ids[j+3][1]]
        if not ix4:continue
        eligible+=len(ix4)
        t=trails(a,rng,n);s=np.tile(a,(n+1,1))
        for k,f in set(zip(ix,a//2)):
            mask=(ix==k)&(a//2==f)
            if mask.sum()>1:s[1:,mask]=rng.permuted(s[1:,mask],axis=1)
        w=np.array(ix4)
        for j,v in enumerate((t,s)):
            reps[j]+=((v[:,w]//2!=v[:,w+1]//2)&(v[:,w]==v[:,w+2])&(v[:,w+1]==v[:,w+3])).sum(1)
    print(name,N,'windows',eligible)
    for tag,z in zip(('adjacency','line counts'),reps):print(tag,'%d vs %.1f p+=%.4f'%(z[0],z[1:].mean(),np.mean(z>=z[0])))
    for f in (0,1):
        print(('kt','bench')[f],'same line pairs %d obs %.2f expected %.2f delta %+.2f'%(pool[f,'n'],*[100*pool[f,k]/pool[f,'n'] for k in ('actual','expected')],100*(pool[f,'actual']-pool[f,'expected'])/pool[f,'n']))
    for key in ('d','kt','sh'):
        print(key,'r/s vs y or later vs earlier',*['%.2f'%(100*flow[key,k][True]/flow[key,k].total()) for k in (False,True)])
if __name__=='__main__':
    for name,layout in datasets():analyze(name,layout)
