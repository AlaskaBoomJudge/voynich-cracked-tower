"""Build left and right pieces of rows, real drawing breaks and artificial cuts."""
import json,gzip
import numpy as np
from measure import *
D=json.load(gzip.open(H+'/words.json.gz'))
def load(code):
    """page -> hand, sheet, rows; row = list of measured words (x0,x1,y,dark,segment) or None"""
    out={}
    for p,v in parse(code).items():
        if p not in D: continue
        mm=match(v['lines'],boxes[p]); X=[];Y=[];rows=[]
        par=0
        for l,m in zip(v['lines'],mm):
            if l['beg']: par+=1
            r=[(D[p][j][0],D[p][j][1],D[p][j][4],D[p][j][6],g,w) if j>=0 else None for w,j,g in zip(l['w'],m,l['g'])]
            rows.append(dict(w=r,text=l['text'],par=par,loc=l['loc'],n=max(l['g'],default=0)))
        out[p]=dict(hand=v['hand'],sheet=v['sheet'],sec=v['sec'],rows=rows)
    return out
def height(ws,left):
    """height near the gap: the up to four nearest words; mean of the nearest two that agree within 5 px. Uses one side only."""
    ws=[w[2] for w in (ws[::-1][:4] if left else ws[:4]) if w and w[2]]
    c=[(i+j,(ws[i]+ws[j])/2) for i in range(len(ws)) for j in range(i) if abs(ws[i]-ws[j])<=5]
    return min(c)[1] if c else (ws[0] if len(ws)==1 else None)
def piece(p,k,r,i0,i1):
    """left = words up to i0, right = words from i1 on"""
    A,B=r['w'][:i0],r['w'][i1:]
    if not A or not B or not A[-1] or not B[0]: return None
    a,b=A[-1],B[0]
    if not 8<b[0]-a[1]<900: return None
    return dict(page=p,row=k,par=r['par'],xl=a[1],xr=b[0],gap=b[0]-a[1],yl=height(A,1),yr=height(B,0),first=A[0],last=a,right=b,end=B[-1],nl=len(A),nr=len(B),A=A,B=B)
def broken(P):
    out=[]
    for p,v in P.items():
        for k,r in enumerate(v['rows']):
            if not r['text']: continue
            g=[w[4] if w else None for w in r['w']]
            for s in range(r['n']):
                idx=[i for i in range(1,len(g)) if g[i-1]==s and g[i]==s+1]
                if idx:
                    q=piece(p,k,r,idx[0],idx[0])
                    if q: q['s']=s; q['single']=r['n']==1; out.append(q)
    return out
def cuts(P,rng,want):
    """unbroken rows; one cut x per page, a gap of about the wanted width made by dropping words"""
    out=[]
    for p,v in P.items():
        R=[(k,r) for k,r in enumerate(v['rows']) if r['text'] and r['n']==0 and len([w for w in r['w'] if w])>=4]
        if len(R)<3: continue
        xs=[w[0] for k,r in R for w in r['w'] if w]; x=rng.uniform(np.quantile(xs,.35),np.quantile(xs,.65)); g=rng.choice(want)
        for k,r in R:
            i0=max([i+1 for i,w in enumerate(r['w']) if w and w[1]<=x-g/2+20],default=0); i1=min([i for i,w in enumerate(r['w']) if w and w[0]>=x+g/2-20 and i>=i0],default=0)
            if i0 and i1:
                q=piece(p,k,r,i0,i1)
                if q: q['s']=0; q['single']=True; out.append(q)
    return out
def pairs(Q):
    """next row on the same page, same paragraph, same gap (openings overlap)"""
    by={}
    for q in Q: by.setdefault((q['page'],q['row']),[]).append(q)
    out=[]
    for q in Q:
        for u in by.get((q['page'],q['row']+1),[]):
            if u['par']==q['par'] and min(u['xr'],q['xr'])-max(u['xl'],q['xl'])>0: out.append((q,u)); break
    return out
def runs(Q,least=4):
    """stretches of consecutive rows in one paragraph with one shared gap"""
    V=pairs(Q); nxt={id(a):b for a,b in V}; has={id(b) for a,b in V}; out=[]
    for q in Q:
        if id(q) in has: continue
        r=[q]
        while id(r[-1]) in nxt: r.append(nxt[id(r[-1])])
        r=[u for u in r if u['yl'] and u['yr']]
        if len(r)>=least: out.append(r)
    return out
