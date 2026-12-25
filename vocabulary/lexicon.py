"""Vocabulary under nested, reversible groupings of EVA word starts."""
import sys,math,random
from pathlib import Path
dest=Path(__file__).resolve().parent
sys.path.insert(0,str(dest.parent/'pair'))
from common import *
from functools import lru_cache
from dataclasses import dataclass

@dataclass
class Event:
    r:object
    i:int
    tokens:list
    @property
    def w(self):return self.tokens[self.i]
    @property
    def half(self):return fold[self.r.page]
    @property
    def sheet(self):return meta[self.r.page]['sheet']
    @property
    def prev(self):return self.tokens[self.i-1] if self.i and ok(self.tokens[self.i-1]) else ''
    @property
    def pos(self):return ('paragraph' if self.r.para_start else 'first') if self.i==0 else 'final' if self.i==len(self.tokens)-1 else 'second' if self.i==1 else 'body'
def sample(merge=False,full=False):
    ls=voynich.load() if full else [r for p in allparas() for r in p]
    return [Event(r,i,t) for r in ls for t in [words(r,merge)] for i,w in enumerate(t) if ok(w)]
stages=('raw','D','DQ','DQG','DQGB')
@lru_cache(None)
def cut(w,k=3):
    if k>=1 and w.startswith('da'):return 1
    if k>=3:
        for prefix in ('qo','o','y'):
            if w.startswith(prefix) and len(w)>len(prefix) and w[len(prefix)] in 'ktpf':return len(prefix)
    if k>=2 and w.startswith('qo'):return 1
    if k>=4 and w.startswith(('dch','dsh','ych','ysh','sch','ssh')):return 1
    return 0
@lru_cache(None)
def norm(w,k=3):return w[cut(w,k):]
def byhalf(xs,k):
    ref=[Counter(),Counter()]
    for x in xs:ref[x.half][norm(x.w,k)]+=1
    return ref
def measures(c):
    n=sum(c.values());freq=sorted(c.values(),reverse=True)
    p=np.array(freq)/n;cum=np.cumsum(freq)
    return [n,len(c),sum(v==1 for v in freq),sum(v>=10 for v in freq),
            *[round(100*sum(freq[:i])/n,2) for i in (10,50,100,200,500)],
            *(int(np.searchsorted(cum,n*q)+1) for q in (.5,.75,.9)),round(2**(-np.sum(p*np.log2(p))),1)]
def report(xs,label,full=False):
    print(label,'N types once 10+ top10/50/100/200/500% n50 n75 n90 perplexity changed')
    for k,name in enumerate(stages):
        c=Counter(norm(x.w,k) for x in xs)
        print(name,*measures(c),sum(cut(x.w,k)>0 for x in xs))
        if full:continue
        a,b=byhalf(xs,k)
        print('cross shared types, shared token %, OOV by half, >=10x in other half %',
              len(a.keys()&b.keys()),round(100*sum(c[w] for w in a.keys()&b.keys())/len(xs),2),
              sum(a[w] for w in a.keys()-b.keys()),sum(b[w] for w in b.keys()-a.keys()),
              round(100*sum(a[w]*(b[w]>=10)+b[w]*(a[w]>=10) for w in c)/len(xs),2))
def save(xs):
    groups=defaultdict(Counter);pages=defaultdict(set);sheets=defaultdict(set);both=byhalf(xs,3)
    for x in xs:
        n=norm(x.w);groups[n][x.w]+=1;pages[n].add(x.r.page);sheets[n].add(x.sheet)
    print('main merged groups, variants in them, tokens, bare observed groups')
    multi={k:c for k,c in groups.items() if len(c)>1}
    print(len(multi),sum(map(len,multi.values())),sum(c.total() for c in multi.values()),sum(k in c for k,c in multi.items()))
    print('one spelling groups renamed only',sum(k not in c and len(c)==1 for k,c in groups.items()))
    print('singletons rescued into groups with 2+, 10+, 100+ tokens',
          *[sum(n==1 and c.total()>=m for c in multi.values() for n in c.values()) for m in (2,10,100)])
    print('types with at least one variant but no bare form, total tokens',
          sum(k not in c for k,c in groups.items()),sum(c.total() for k,c in groups.items() if k not in c))
    with (dest/'families.csv').open('w',newline='',encoding='utf8') as f:
        wr=csv.writer(f);wr.writerow(['rank','remainder','tokens','cumulative_percent','pages','sheets','forms','bare_count','half_0','half_1','spellings_by_count'])
        cum=0
        for j,n in enumerate(sorted(groups,key=lambda t:(-groups[t].total(),t)),1):
            c=groups[n];cum+=c.total()
            wr.writerow([j,n,c.total(),round(cum*100/len(xs),4),len(pages[n]),len(sheets[n]),len(c),c[n],both[0][n],both[1][n],' | '.join('%s (%d)'%a for a in c.most_common())])
    with (dest/'tokens.csv').open('w',newline='',encoding='utf8') as f:
        wr=csv.writer(f);wr.writerow(['page','locus','position','slot','hand','half','word','prefix','remainder','family_size','spellings','tokens_other_half','original_other_half'])
        raw=byhalf(xs,0)
        for x in xs:
            w=x.w;n=norm(w);t=w[:cut(w)]
            assert t+n==w and n and norm(n)==n
            wr.writerow([x.r.page,x.r.locus,x.i+1,x.pos,x.r.hand,x.half,w,t,n,groups[n].total(),len(groups[n]),both[1-x.half][n],raw[1-x.half][w]])
    with (dest/'underneath.txt').open('w',encoding='utf8') as f:
        f.write('ZL3b paragraph lines in EVA. * and ? readings remain in place. Prefixes use a dot where nothing was removed.\n')
        for p in allparas():
            for r in p:
                v=r.tokens
                f.write('\n%s.%s\n'%(r.page,r.locus))
                f.write('source    '+' '.join(v)+'\n')
                f.write('prefixes  '+' '.join((w[:cut(w)] or '.') if ok(w) else '.' for w in v)+'\n')
                f.write('remaining '+' '.join(norm(w) if ok(w) else w for w in v)+'\n')

if __name__=='__main__':
    xs=sample()
    report(xs,'main');save(xs)
    report(sample(True),'joined')
    report([x for x in xs if x.pos in ('body','second')],'nonedge')
    report(sample(full=True),'all parsed loci including labels',True)
    for h in '123':
        sub=[x for x in xs if x.r.hand==h]
        print('hand',h,*[measures(Counter(norm(x.w,k) for x in sub)) for k in (0,3)])
