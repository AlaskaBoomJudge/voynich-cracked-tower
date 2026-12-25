"""Exact necessary and sufficient feasibility of a fixed, repeatedly shuffled bag.
The initial offset, and even multiplicities, may vary between paragraphs.
"""
from tracks import *
def feasible(s,b,alphabet):
    if b<len(alphabet):return False
    # For any phase, one inventory must accommodate every full and partial
    # batch. Its minimum size is the sum of the per-symbol maximum counts.
    for phase in range(b):
        need=Counter({x:1 for x in alphabet})
        for i in range(-phase,len(s),b):
            for x,n in Counter(s[max(0,i):i+b]).items():need[x]=max(need[x],n)
            if sum(need.values())>b:break
        else:return True
    return False

def analyze(streams,save=None):
    print('name N repeat opportunities / repeats / shuffled expectation / 3+ runs / same-line 3+ runs / longest / distinct windows / all windows')
    for k in primary:
        groups=streams[k];ss=seq(groups);alphabet=set(sum(ss,[]));m=len(alphabet)
        reps=sum(sum(x==y for x,y in zip(s,s[1:])) for s in ss)
        expected=sum(sum(c*(c-1) for c in Counter(s).values())/len(s) for s in ss)
        rr=[list(z) for g in groups.values() for _,z in groupby(g,lambda row:row[0])]
        big=[r for r in rr if len(r)>=3]
        single=[r for r in big if len({x.r.locus for a,x in r})==1]
        longest=max(rr,key=len)
        distinct=sum(len(set(s[i:i+m]))==m for s in ss for i in range(len(s)-m+1))
        windows=sum(max(0,len(s)-m+1) for s in ss)
        print(k,sum(map(len,ss)),sum(len(s)-1 for s in ss),reps,round(expected,1),len(big),len(single),len(longest),distinct,windows)
        print('   example',longest[0][0],where(longest[0][1]),where(longest[-1][1]))
        if save:
            for r in big:save.writerow([k,r[0][0],len(r),where(r[0][1]),where(r[-1][1]),len({x.r.locus for a,x in r}),' '.join(x.w for a,x in r)])
        for b in sorted({m,2*m,3*m,12,24}):
            if b<m or b>48:continue
            subset=[s for s in ss if len(s)>=3*b]
            if not subset:continue
            print('  bag',b,'eligible blocks',len(subset),'possible',sum(feasible(s,b,alphabet) for s in subset))
        if m<=12:
            subset=[s for s in ss if len(s)>=72]
            if subset:print('  any size through 24, n>=72',len(subset),'possible',sum(any(feasible(s,b,alphabet) for b in range(m,25)) for s in subset))

def conditional(xs):
    print('SEPARATE BAGS by each ending or each head')
    for channel,k in [(1,0),(0,1)]:
        agg=defaultdict(list)
        for pid,g in xs['head'].items():
            for _,x in g:
                h,s=parse(x.w)[1:];agg[pid,(h,s)[channel]].append((h,s)[k])
        s=list(agg.values());m=len(HEADS if k==0 else ENDS)
        print('draw',('head','ending')[k],'given',('head','ending')[channel],
              'triples of identical symbols',sum(x==y==z for t in s for x,y,z in zip(t,t[1:],t[2:])),
              'eligible triples',sum(max(0,len(t)-2) for t in s),
              'complete sets / windows',sum(len(set(t[i:i+m]))==m for t in s for i in range(len(t)-m+1)),sum(max(0,len(t)-m+1) for t in s))

def check():
    # Deliberately hide the opening and closing draws of genuine shuffled bags.
    rng=random.Random(379)
    for bag in ('abcd','aaabbcdd','abcdefghijklm','abba'):
        for j in range(30):
            s=sum([rng.sample(bag,len(bag)) for _ in range(7)],[])
            assert feasible(s[rng.randrange(len(bag)):-rng.randrange(1,len(bag)+1)],len(bag),set(bag))
    assert not feasible('aaabcdbcd',4,set('abcd'))
if __name__=='__main__':
    check();xs=build()
    with (folder/'runs.csv').open('w',newline='',encoding='utf8') as f:
        wr=csv.writer(f);wr.writerow(['channel','symbol','length','first','last','line_count','source_words'])
        analyze(xs,wr)
    conditional(xs)
    print('LINE RESET')
    analyze(build(byline=True))
    print('MERGE SPACES')
    analyze(build(merge=True))
