"""Compare prefix order with a positive control from a medieval acrostic.
Fetch the three transcribed poems, keep no copies. The dated printed edition
and the historic date of composition are distinct. Parsing checks fail closed.
"""
from peel import *
import urllib.request, re, html, json, unicodedata, hashlib, random
import controls

def sonnets():
    out=[]
    for roman in ['I','II','III']:
        url='https://it.wikisource.org/wiki/Amorosa_visione/Sonetto_'+roman
        x=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'VoynichStatisticalStudy/1.0 (literary comparison)'}),timeout=20).read().decode()
        blocks=re.findall(r"""class="poem".*?data-mw='([^']*)'""",x)
        txt='\n'.join(json.loads(html.unescape(q))['body']['extsrc'] for q in blocks)
        txt=re.sub(r'<ref>.*?</ref>','',txt,flags=re.S)
        txt=re.sub(r'\{\{[xX]xx-larger\|(\w)\}\}',r'\1',txt)
        txt=re.sub(r'\{\{R\|\d+\}\}','',txt)
        assert '{{' not in txt and '<' not in txt and txt
        s=''.join(re.findall('[a-z]',unicodedata.normalize('NFD',txt.lower())))
        print(roman,len(s),hashlib.sha256(s.encode()).hexdigest())
        out.append(s)
    return ''.join(out)

def get_stream(policy):
    result=[]
    for p in ps:
        seq=[]
        for r in p:
            w=token(r)
            if not w:
                if seq:result.append((split(p),r.page,seq))
                seq=[];continue
            z=strip(w,'four' if policy=='four-only' else policy)
            msg=w[:len(w)-len(z)]
            if msg or policy!='four-only':seq.append(msg or '-')
        if seq:result.append((split(p),p[0].page,seq))
    return result

def scores(data):
    # Evaluate symbol probabilities on complementary sets of physical sheets.
    # Back off to shorter contexts. Same held-out symbols for all orders.
    scores=[[],[]]
    syms=set(c for k,page,seq in data for c in seq)
    for f in (0,1):
        ctx=defaultdict(Counter)
        for k,page,seq in data:
            if k==f:continue
            for i,y in enumerate(seq):
                for h in range(min(4,i)+1):ctx[tuple(seq[i-h:i])][y]+=1
        for k,page,seq in data:
            if k!=f:continue
            for i,y in enumerate(seq):
                if i==0:continue
                row=[];prob=1/len(syms)
                for h in range(5):
                    if h<=i:
                        counter=ctx[tuple(seq[i-h:i])]
                        weight=1 if h==0 else 8
                        prob=(counter[y]+weight*prob)/(sum(counter.values())+weight)
                    row.append(-np.log2(prob))
                scores[k].append(row)
    return np.array(scores[0]+scores[1])
def pagewise(data):
    pages=defaultdict(list)
    for k,page,seq in data:pages[k,page].extend(seq)
    return [(k,page,seq) for (k,page),seq in pages.items()]
def crop(data,n):
    # Take a proportion of every paragraph block by sampling whole blocks.
    rng=random.Random(107);x=data.copy();rng.shuffle(x)
    out=[]
    for k,page,seq in x:
        if not n:break
        out.append((k,page,seq[:n]));n-=len(seq[:n])
    return out
def display(name,data):
    x=scores(data);a=x.mean(axis=0)
    print(name,len(x),'loss 0..4',np.round(a,4),'gain lag1 %.4f higher %.4f'%(a[0]-a[1],a[1]-a[-1]))
def remap(text,k,rng):
    # Balanced in number of letter types per output, no optimization for a signal.
    chars=sorted(set(text));rng.shuffle(chars)
    m={c:i%k for i,c in enumerate(chars)}
    return [m[c] for c in text]
def fill(data,text):
    out=[];i=0
    for k,page,seq in data:
        out.append((k,page,text[i:i+len(seq)]));i+=len(seq)
    assert i==len(text)
    return out
def run():
    text=sonnets()
    print('length and alphabet',len(text),len(set(text)))
    for policy in ['one','four','four-only']:
        data=get_stream(policy)
        print(policy,Counter(x for _,_,s in data for x in s))
        display('full',data)
        display('joined within pages',pagewise(data))
        sub=crop(data,min(len(text),sum(len(s) for _,_,s in data)))
        display('matched length',sub)
        t=text[:sum(len(s) for _,_,s in sub)]
        display('Boccaccio, raw',fill(sub,t))
        display('Pliny, raw',fill(sub,''.join(controls.pliny())[:len(t)]))
        rng=random.Random(83)
        for k in ([5,8,16] if policy=='four' else [len(set(x for _,_,s in data for x in s))]):
            g=[]
            for _ in range(60):
                a=scores(fill(sub,remap(t,k,rng))).mean(axis=0)
                g.append((a[0]-a[1],a[1]-a[-1]))
            print('Boccaccio folded to',k,'first and higher gains [5%,median,95%]',np.round(np.quantile(g,[.05,.5,.95],axis=0),4))
if __name__=='__main__':run()
