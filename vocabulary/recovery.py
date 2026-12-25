"""Which prefixes can be supplied by a short lookup after hiding the real spelling?"""
from lexicon import *
def family(u):
    if u[0] in 'ktpf':return 'G'
    if u[0]=='a':return 'a'
    if u[0]=='o':return 'o'
    return ''
def run(xs,save=True):
    choices={'G':['','o','qo','y'],'a':['','d'],'o':['','q']}
    # The last unit is unaffected by any of the three edits.
    rows=[]
    for x in xs:
        n=norm(x.w);g=family(n)
        if not g:continue
        p=x.w[:cut(x.w)]
        # A bare 'o' family excludes oG which has already been parsed as G.
        assert p in choices[g]
        rows.append((x,g,p,n,end(x.prev)))
    tests=[]
    for h in (0,1):
        f=defaultdict(Counter)
        for x,g,p,n,e in rows:
            if x.half==h:continue
            for key in [(g,),(g,x.pos),(g,x.pos,e),(g,x.pos,e,x.r.hand)]:f[key][p]+=1
        for x,g,p,n,e in rows:
            if x.half!=h:continue
            opts=choices[g]
            def update(base,key,s):
                c=f[key];return [(c[z]+s*b)/(c.total()+s) for z,b in zip(opts,base)]
            b=update([1/len(opts)]*len(opts),(g,),1)
            base=opts[np.argmax(b)]
            b=update(b,(g,x.pos),20)
            b=update(b,(g,x.pos,e),20)
            b=update(b,(g,x.pos,e,x.r.hand),20)
            guess=opts[np.argmax(b)]
            tests.append((x,g,p,n,e,base,guess,max(b)))
    print('predict prefix given class only vs position + previous end + hand, without remainder identity')
    for g in ['a','o','G','all']:
        t=[z for z in tests if z[1]==g or g=='all']
        print(g,'n, baseline correct, contextual correct, changed forms, nonempty restored',len(t),sum(z[2]==z[5] for z in t),sum(z[2]==z[6] for z in t),sum(bool(z[2]) for z in t),sum(bool(z[2]) and z[2]==z[6] for z in t))
    for prob in (0,.7,.8,.9):
        valid=[z for z in tests if z[7]>=prob]
        confident={id(z[0]) for z in valid if z[2]==z[6] and z[2]}
        c=Counter(norm(x.w) if id(x) in confident else x.w for x in xs)
        print('threshold',prob,'attempted/correct/nonempty restored',len(valid),sum(z[2]==z[6] for z in valid),len(confident),'types, n50',len(c),measures(c)[9])
    if save:
        # Preserve every original position. Only accept nonempty edits where the
        # most likely prefix inferred from opposite sheets agrees with the text.
        accept={(x.r.page,x.r.locus,x.i):p for x,g,p,n,e,base,guess,s in tests if p and p==guess}
        with (dest/'predictable.txt').open('w',encoding='utf8') as f:
            f.write('Only correctly forecast nonempty prefixes were removed. A dot means no edit.\n')
            for para in allparas():
                for r in para:
                    flags=[accept.get((r.page,r.locus,i),'') for i in range(len(r.tokens))]
                    basewords=[w[len(z):] for w,z in zip(r.tokens,flags)]
                    assert all(z+t==w for w,z,t in zip(r.tokens,flags,basewords))
                    f.write('\n%s.%s\n'%(r.page,r.locus))
                    for label,seq in [('source',r.tokens),('prefixes',[z or '.' for z in flags]),('remaining',basewords)]:
                        f.write(label.ljust(10)+' '.join(seq)+'\n')
        with (dest/'recovery.csv').open('w',newline='',encoding='utf8') as f:
            wr=csv.writer(f);wr.writerow(['page','locus','word_no','hand','position','previous_end','family','base','actual_prefix','predicted_prefix','p_best','original','reconstructed','correct'])
            for x,g,p,n,e,base,guess,s in tests:wr.writerow([x.r.page,x.r.locus,x.i+1,x.r.hand,x.pos,e,g,n,p,guess,round(s,5),x.w,guess+n,int(p==guess)])
if __name__=='__main__':
    run(sample());print('joined');run(sample(True),False)
