"""Same literal lines, groups and whole-sheet folds as the layer experiments."""
import sys
from pathlib import Path
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent/'layers'))
from peel import *
from switch import allparas
from dataclasses import dataclass

@dataclass
class Row:
    r:object
    t:list
    pid:str
    pos:int
    n:int
    prev:str
    @property
    def half(self):return fold[self.r.page]
    @property
    def sheet(self):return meta[self.r.page]['sheet']

def rows(merge=False,minimum=6,clean=5,group='main',certain=False):
    source=allparas()
    result=[]
    for p in source:
        if group=='main' and len(p)<4:continue
        if group=='short' and len(p)>=4:continue
        for i,r in enumerate(p):
            if (group=='first') != (i==0):continue
            v=words(r,merge)
            if len(v)<minimum or not all(map(ok,v[:clean])):continue
            if certain and ',' in r.joins[:clean]:continue
            prev=token(p[i-1],0,merge) if i else ''
            result.append(Row(r,v,r.page+'.'+p[0].locus,i,len(p),prev))
    return result

def B(w):return w.startswith(('ch','sh'))
def start(w):return units(w)[0] if w else '-'
def end(w):return units(w)[-1] if w else '-'
def shape(w):
    g=any(x in w for x in 'ktpf')
    b='ch' in w or 'sh' in w
    return ('X' if g else 'B') if b else ('G' if g else '-')
def stats(words):
    h=Counter(start(w) for w in words)
    return [round(100*h[k]/len(words)) for k in ('ch','sh','q','o','a')]
def positions(xs,key,minimum=25,offsets=(0,1,2,3)):
    print('initial ch/sh/q/o/a by previous word')
    for x,n in Counter(key(v.t[0]) for v in xs).most_common(25):
        if n<minimum:break
        print(str(x).ljust(10),end=' ')
        for i in offsets:
            s=[v.t[i+1] for v in xs if key(v.t[i])==x]
            print('%4d'%len(s),*(stats(s) if s else []),end=' | ')
        print()
if __name__=='__main__':
    xs=rows()
    print(len(xs))
    for key in [end,shape,start,lambda w:w,lambda w:len(units(w)),lambda w:(shape(w),end(w))]:positions(xs,key,minimum=23,offsets=(0,1,3))
