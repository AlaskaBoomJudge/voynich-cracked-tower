"""Shared corpus and whole-sheet folds. Only reads the existing project."""
import sys
from pathlib import Path
from collections import Counter,defaultdict
from functools import lru_cache
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'review'))
from sheets import partition
from check import tournament, line_initials, bifolio, multiword
import corpus, voynich, generators
from fingerprint import within_one_edit
meta=bifolio.page_meta()
rows=tournament.rows()
a,b=partition(rows)
fold={r.page:i for i,side in enumerate((a,b)) for r in side}
paras=line_initials.paragraphs_of_rows(rows)
def group(p): return meta[p[0].page]['group']
def sheet(p): return meta[p[0].page]['sheet']
def split(p): return fold[p[0].page]
@lru_cache(None)
def units(w): return tuple(u for _,u in generators.wheel_parse(w))
def opening(r):return units(r.tokens[0])[0]
def clean_paras():
    # Keep lines in place. Never promote a later word to replace a missing opening.
    return line_initials.paragraphs_of_rows(corpus.primary_lines())
def show(ps):
    labels='oyqd s'.replace(' ','')+'BT.'
    cluster=lambda x: 'B' if x in ('ch','sh') else 'T' if x in ('k','p','f','t') else x if x in labels else '.'
    seq=[[cluster(opening(r)) for r in p] for p in ps]
    c=Counter((a,b) for s in seq for a,b in zip(s,s[1:]))
    e=Counter()
    for s in seq:
        for i,x in enumerate(s):
            for j,y in enumerate(s):
                if i!=j:e[x,y]+=1/len(s)
    print('  ',*(k.rjust(8) for k in labels))
    for x in labels:
        print(x,' ',*('%4d/%3d'%(c[x,y],round(e[x,y])) for y in labels))
if __name__=='__main__':
    for name,ps in [('all',paras)]+[(k,[p for p in paras if group(p)[2]==k]) for k in '123']:
        print(name,len(ps))
        show(ps)
