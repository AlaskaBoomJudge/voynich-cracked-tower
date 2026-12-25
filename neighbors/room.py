"""Is m favored when the right margin is tight? Analyze width before the candidate ending."""
from closing import *
import re,json
ink=root.parent/'results'/'ink'
cal=json.loads((ink/'glyph_widths.json').read_text())
def sizes(ts):
    words=[re.findall('c[ktpf]h|[cs]h|.',w) for w in ts]
    return np.array([sum(map(len,words))+.85*(len(ts)-1),
                     (sum(cal['widths'].get(g,32.) for w in words for g in w)+cal['gap']*(len(ts)-1))/32,
                     sum(map(len,ts))+len(ts)-1],float)
def suffix(w):
    for last in ('ly','ry','m','r','l'):
        if w.endswith(last):
            t=w[:-len(last)]
            if t.endswith(('o','a')):return t,('long' if last[-1]=='y' else 'm' if last=='m' else 'plain')
    return None,None
def inspect(groups,func,k,tag):
    # Average paired difference in available line taken before the last glyph.
    T=defaultdict(lambda:defaultdict(list))
    for x in groups:T[func(x)][x['kind']].append(x)
    for A,B in [('m','plain'),('long','plain'),('m','long')]:
        stats=defaultdict(list)
        for d in T.values():
            if not d[A] or not d[B]:continue
            for a in d[A]:
                c=np.array([b[k] for b in d[B]])
                delta=a[k]-c.mean(0);weight=len(d[B])/(len(d[A])+len(d[B]))
                stats[a['page']].append(np.r_[weight,delta*weight])
        if not stats:continue
        z=np.array([np.sum(g,0) for g in stats.values()])
        boot=z[np.random.default_rng(58).integers(0,len(z),(5000,len(z)))].sum(1)
        vals=boot[:,1:]/boot[:,0,None]
        if len(z)==0:continue
        print(tag,A,'minus',B,'pages',len(z),'mean',np.round(z[:,1:].sum(0)/z[:,0].sum(),3),'first metric 95%',np.round(np.percentile(vals[:,0],[2.5,97.5]),3))
def analyze(code='ZL',join=False):
    raw=rawbody(code);ps=paragraphs(records(code));edges=[];pages=defaultdict(list)
    for para in ps:
        for j,r in enumerate(para):
            if j==0 or '<->' in raw[loc(r)]:continue
            ts=r.words(not join)
            if len(ts)<2 or not ok(ts[-1]):continue
            if j<len(para)-1:pages[r.page].append(sizes(ts))
            base,kind=suffix(ts[-1])
            if not base:continue
            edges.append(dict(page=r.page,locus=r.locus,base=base,kind=kind,hand=r.hand,section=r.section,
                              w=ts[-1],last=j==len(para)-1,n=len(ts),size=sizes(ts[:-1]+[base])))
    # Common per-page reference only. Variables never use the actual ending in the numerator.
    edges=[e for e in edges if len(pages[e['page']])>=4]
    for e in edges:e['relative']=100*e['size']/np.median(pages[e['page']],axis=0)
    print(code,join,'length as percent of typical line on page')
    for k in ('m','plain','long'):
        print(k,'line/paragraph',[(len(z),np.round(np.median(z,axis=0),1)) for last in (False,True) for z in [[e['relative'] for e in edges if e['last']==last and e['kind']==k]]])
    cont=[e for e in edges if not e['last']]
    inspect(cont,lambda e:(e['page'],e['base'][-1]),'relative','continuation page + a/o')
    inspect(cont,lambda e:(e['page'],e['base']),'relative','continuation page + entire remainder')
    if code=='ZL' and not join:
        inspect(cont,lambda e:(e['page'],e['n'],e['base'][-1]),'relative','also count')
        inspect([e for e in edges if e['last']],lambda e:(e['page'],e['base'][-1]),'relative','paragraph end page + a/o')
        for h in '123':
            inspect([e for e in cont if e['hand']==h],lambda e:(e['page'],e['base'][-1]),'relative','hand '+h)
        with (root/'widths.csv').open('w',newline='') as f:
            w=csv.writer(f);w.writerow(['page','locus','hand','paragraph_end','word','base','class','words','estimated_fill_pct','calibrated_fill_pct','EVA_fill_pct'])
            for e in edges:w.writerow([e['page'],e['locus'],e['hand'],int(e['last']),e['w'],e['base'],e['kind'],e['n'],*e['relative'].round(4)])
def actual():
    # ink_align.py uses joined uncertain spaces. Require the final aligned
    # word to be the rightmost detected image word, too.
    d={(x.page,x.r.locus):x for x in taildata('ZL',True) if x.pos=='wrap'}
    xs=[];old=[];images={}
    for row in json.loads((ink/'aligned.json').read_text()):
        v=d.get((row['folio'],row['locus']))
        if not v:continue
        for w in row['words']:
            if w['index']!=row['n_text_words']-1:continue
            assert w['text']==v.w
            base,k=suffix(v.w)
            if not k:continue
            if v.page not in images:images[v.page]=json.loads((ink/(v.page+'.json')).read_text())['lines']
            line=next(l for l in images[v.page] if l['y']==row['y'])
            x=dict(page=v.page,locus=v.r.locus,first=v.r.para_start,kind=k,base=base,coords=np.array([w['x0'],w['x1']]))
            old.append(x)
            if line['words'][-1]['x1']==w['x1']:xs.append(x)
    for tag,rows in [('all',old),('rightmost',xs),('rightmost non-opening',[e for e in xs if not e['first']])]:
        print(tag,'aligned final words, counts, x0 and x1 in pixels',Counter(e['kind'] for e in rows))
        inspect(rows,lambda e:e['page'],'coords','image by page')
if __name__=='__main__':
    for code in sources:analyze(code)
    analyze(join=True)
    actual()
