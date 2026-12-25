"""Diagnostic controls on the opening rule and the ability to tell direction."""
from wheel import *
def check():
    rules={i:fit([p for p in paras if split(p)!=i]) for i in (0,1)}
    tests=defaultdict(list)
    positions=['start','next unit','word 2','word 3','last start','last unit']
    for p in clean_paras():
        w=rules[split(p)]['table']
        for j in range(len(p)-3):
            q=p[j:j+4]
            if any(not voynich.is_clean(r.tokens[0]) for r in q): continue
            s=seq(q)
            delta=difference(s,w)
            for key in ['clean','hand '+str(group(p)[2]),'variety '+str(group(p)[1])]:
                tests[key].append((sheet(p),[delta]))
            if len(set(s))==4:tests['all distinct'].append((sheet(p),[delta]))
            if 2 not in s:tests['no q'].append((sheet(p),[delta]))
            if j%4==0:tests['disjoint'].append((sheet(p),[delta]))
            if j+4<len(p):tests['no last line'].append((sheet(p),[delta]))
            if all(len(r.tokens)>4 and len(units(r.tokens[0]))>=2 and all(voynich.is_clean(t) for t in r.tokens) for r in q):
                tests['first glyph only'].append((sheet(p),[delta,difference([code(r.tokens[0][0]) for r in q],w)]))
    for k,v in tests.items():
        if len(v)<50: continue
        print(k);summarize(v,['table','raw char'][:len(v[0][1])])
    for k in positions:
        def feature(r):
            x=r.tokens
            return {'start':opening(r),'next unit':(units(x[0])+('?',))[1],
                'word 2':opening(r._replace(tokens=x[1:])),'word 3':units(x[2])[0],
                'last start':units(x[-1])[0],'last unit':units(x[-1])[-1]}[k]
        # Same windows for every position. Learn the full transition table for that
        # position, retaining the 18 most common symbols in the training fold.
        records=[]
        for f in (0,1):
            train=[p for p in paras if split(p)!=f]
            alphabet={sym:i for i,(sym,_) in enumerate(Counter(feature(r) for p in train for r in p if len(r.tokens)>=4).most_common(18))}
            def represent(p):return [alphabet.get(feature(r),18) if len(r.tokens)>=4 else 19 for r in p]
            seen=np.zeros((20,20)); exp=seen.copy()
            for p in train:
                s=represent(p)
                u=np.bincount(s,minlength=20)
                exp+=(np.outer(u,u)-np.diag(u))/len(s)
                np.add.at(seen,(s[:-1],s[1:]),1)
            w=np.log((seen+5)/(exp+5))
            for p in paras:
                if split(p)!=f:continue
                s=represent(p)
                for i in range(len(p)-3):
                    q=s[i:i+4]
                    if 19 not in q:
                        records.append((sheet(p),[difference(q,w)]))
        summarize(records,[k])
    # Score paragraph direction with and without closing the circuit.
    records=[]
    for p in paras:
        s=seq(p);w=rules[split(p)]['table']
        value=sum(w[i,j]-w[j,i] for i,j in zip(s,s[1:]))
        records.append((sheet(p),[value,value+w[s[-1],s[0]]-w[s[0],s[-1]]]))
    summarize(records,['forward','closed'])
if __name__=='__main__':check()
