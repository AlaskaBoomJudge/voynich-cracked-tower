"""Reversible changes between adjacent EVA readings. No phonetic values assigned."""
from pathlib import Path
from dataclasses import dataclass
import sys
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parent/'recitation'))
from test_order import *
from scaling import start,end
from functools import lru_cache
from itertools import combinations,groupby
from collections import namedtuple
from bisect import bisect_left
@dataclass(frozen=True)
class Word:
    page:str
    locus:str
    j:int
    hand:str
    text:str
    role:str
    before:str
    line:int
    para:int
    segment:int
    @property
    def sheet(self):return meta[self.page]['sheet']
    @property
    def half(self):return fold[self.page]
    def where(self):return f'{self.page}.{self.locus}#{self.j}'
@lru_cache(None)
def stream(code='ZL',join=False):
    raw=rawbody(code);words=[];line=0;seg=0
    for pid,p in enumerate(paragraphs(records(code))):
        prev=False
        for i,r in enumerate(p):
            line+=1;ss=segments(raw[loc(r)],join);idx=0
            if r.hand not in ('1','2','3','4','5') or not all(ss) or not all(map(ok,sum(ss,[]))):prev=False;continue
            for h,s in enumerate(ss):
                seg+=1
                for k,w in enumerate(s):
                    idx+=1
                    b='plain' if k else 'gap' if h else 'wrap' if prev else 'break'
                    role=('open' if not i else 'line') if idx==1 else 'resume' if not k else ('stop' if h<len(ss)-1 else 'end') if k==len(s)-1 else 'second' if idx==2 else 'inside'
                    words.append(Word(r.page,r.locus,idx,r.hand,w,role,b,line,pid,seg))
            prev=True
    return words
def groups(ws,kind='segment'):
    return [list(g) for _,g in groupby(ws,lambda w:getattr(w,kind))]
def cut(a,b):
    i=0;j=0;m=min(len(a),len(b))
    while i<m and a[i]==b[i]:i+=1
    while i+j<m and a[-j-1]==b[-j-1]:j+=1
    return i,j
# R keeps a nonempty left portion, L keeps a nonempty right portion.
# I keeps i units on the left and a nonempty right portion. X replaces the entire source.
Move=namedtuple('Move','side i old new')
@lru_cache(250000)
def edit(x,y):
    a=units(x);b=units(y)
    if x==y:return Move('=',0,(),())
    i,j=cut(a,b)
    side='I' if i and j else 'R' if i else 'L' if j else 'X'
    return Move(side,i if side=='I' else 0,a[i:len(a)-j],b[i:len(b)-j])
def codeof(e):
    if e.side=='=':return 'same'
    return e.side+(str(e.i) if e.i else '')+'['+('.'.join(e.old) or '-')+'>'+('.'.join(e.new) or '-')+']'
def replay(x,e):
    a=units(x);n=len(e.old)
    if e.side=='=':return x
    if e.side=='X':return ''.join(e.new) if a==e.old else None
    i=len(a)-n if e.side=='R' else e.i
    if i<0 or (not i and e.side!='L') or (i+n>=len(a) and e.side!='R') or a[i:i+n]!=e.old:return None
    return ''.join((*a[:i],*e.new,*a[i+n:]))
def small(e):return e.side in ('L','R','I') and max(len(e.old),len(e.new))==1
def coverage(seq):
    c=Counter(seq);v=np.cumsum(sorted(c.values(),reverse=True))
    return [int(len(c)),sum(t==1 for t in c.values()),*[int(np.searchsorted(v,v[-1]*q)+1) for q in (.5,.9)]]
def census(code='ZL',join=False,save=False):
    ws=stream(code,join);es=[(a,b) for a,b in zip(ws,ws[1:]) if b.before=='plain']
    print(code,join,'words',len(ws),'ordinary joins',len(es),'wrap and gap',Counter(w.before for w in ws))
    for name,f in [('literal',str),('reduced',core)]:
        pairs=[(f(a.text),f(b.text)) for a,b in es]
        movements=[edit(a,b) for a,b in pairs]
        assert all(replay(a,m)==b for (a,b),m in zip(pairs,movements))
        print(name,'types once cover50 cover90')
        print('target words',coverage(b for a,b in pairs),'pairs',coverage(pairs),'named edits',coverage(movements))
        relaxed=[('write',b) if e.side=='X' else (e.side,e.i,len(e.old),e.new) for (a,b),e in zip(pairs,movements)]
        print('deletion size + inserted units, X uses target',coverage(relaxed))
        print('kinds',Counter(e.side for e in movements),'single edit',sum(map(small,movements)))
        lib=[defaultdict(set),defaultdict(set)];counts=Counter()
        for (x,y),(a,b),e in zip(es,pairs,movements):
            lib[x.half][e].add(a);counts[e]+=1
        seen=Counter()
        for (x,y),(a,b),e in zip(es,pairs,movements):
            if e.side in ('X','='):continue
            t=lib[1-x.half].get(e,set())
            if len(t)>int(a in t):seen['portable']+=1
            if a in t:seen['samepair']+=1
            elif t:seen['newpair']+=1
        print('other sheets',seen)
        print('frequent edits',[(codeof(e),n,len(lib[0].get(e,set())|lib[1].get(e,set()))) for e,n in counts.most_common(80) if e.side in 'LRI'][:15])
        if save:
            with (out/('catalog_'+name+'.csv')).open('w',newline='') as file:
                w=csv.writer(file);w.writerow(['operation','count','distinct_sources','sample_input','sample_output'])
                for e,n in counts.most_common():
                    src=lib[0].get(e,set())|lib[1].get(e,set());a=min(src,key=lambda s:(len(s),s))
                    w.writerow([codeof(e),n,len(src),a,replay(a,e)])
    if save:
        with (out/'transitions.csv').open('w',newline='') as file:
            w=csv.writer(file);w.writerow(['start','finish','hand','crossing','a','b','operation','a_reduced','b_reduced','reduced_operation'])
            for a,b in zip(ws,ws[1:]):
                if b.before=='break':continue
                vals=[]
                for f in (str,core):
                    x,y=f(a.text),f(b.text);e=edit(x,y);assert replay(x,e)==y;vals.extend([x,y,codeof(e)])
                w.writerow([a.where(),b.where(),a.hand,b.before,*vals])
if __name__=='__main__':
    census(save=True)
    for code,join in [('IT',False),('RF',False),('ZL',True)]:census(code,join)
