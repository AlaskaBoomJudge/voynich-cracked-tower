"""Can an independent dictionary tell which side of s/l/r was its real neighbour?"""
from atlas import *
from moves import records,segments,ok,loc,rawbody
def stat(w,t,mode,vocab,arm,k):
    d=defaultdict(list)
    for i in t:
        y=w[i+k]
        if mode=='by_page':key=(w[i].page,)
        if mode=='role':key=(w[i].page,w[i].role)
        if mode=='edge':key=(w[i].page,units(y.text)[0 if k==1 else -1])
        if mode=='other_edge':key=(w[i].page,units(w[i-k].text)[-1 if k==1 else 0])
        if mode=='by_hand':key=(w[i].hand,)
        d[key].append(i)
    actual=mean=var=variable=0
    for indices in d.values():
        n=len(indices);voc=vocab[w[indices[0]].hand]
        letters=[w[i].text for i in indices]
        C=Counter(letters);cnt=np.array(list(C.values()))
        def match(t,s):return (t+s if k==-1 else s+t) in voc
        a=np.array([[int(match(w[i+k].text,s)) for s in C] for i in indices])
        z=sum(match(w[i+k].text,s) for i,s in zip(indices,letters))
        actual+=z;mean+=(a@cnt).mean()
        if n<2:continue
        residual=a-a.mean(axis=0)
        residual-=((residual@cnt)/n)[:,None]
        ss=((residual**2)@cnt).sum()/(n-1);var+=ss
        if ss>1e-8:variable+=n
    return [arm,mode,len(t),variable,actual,round(mean,3),round(np.sqrt(var),4)]
def run(c,j):
    w=stream(c,j);e,t=sets(w);centers=[i for i in t if w[i].text in ('s','l','r')]
    vocab={h:{a.text for a in w if a.hand!=h} for h in '12345'}
    rows=[]
    for h in ['all',*'12345']:
        z=centers if h=='all' else [i for i in centers if w[i].hand==h]
        for mode in ['by_hand','by_page','role','other_edge','edge']:
            for k,arm in [(-1,'left'),(1,'right')]:
                q=stat(w,z,mode,vocab,arm,k);rows.append([c,j,h,*q])
                if h=='all' and (mode=='by_page' or (c=='ZL' and not j)):print(c,j,*q)
    return rows
def investigate(c,j):
    w=stream(c,j);t=sets(w)[1]
    def hit(x,y,z):
        return clipped(x,y)[2]=='I change' and clipped(y,z)[2]=='L add'
    xs=[i for i in t if hit(*(q.text for q in w[i-1:i+2]))]
    raw=rawbody(c);n=m=0;findings=[]
    for r in records(c):
        if r.kind!='P' or r.subkind not in ('0','1'):continue
        for words in segments(raw[loc(r)],j):
            for a,b,d in zip(words,words[1:],words[2:]):
                if not all(ok(q) for q in (a,b,d)):continue
                n+=1
                if not r.hand:m+=1
                if hit(a,b,d):findings.append((r.page,r.locus,r.hand,a,b,d))
    print(c,j,'I change then L add. Assigned complete',len(xs),len(t),'incl unassigned and partial',len(findings),n,'unassigned n',m,findings)
if __name__=='__main__':
    with (base/'attachments.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('reading joined hand arm control centres variable_centres observed expected sd'.split())
        for c,j in [('ZL',False),('ZL',True),('IT',False),('RF',False),('RF',True)]:
            wr.writerows(run(c,j));investigate(c,j)
