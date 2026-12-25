"""Agreement on boundary locations across readers, and the same-line k contrasts."""
from atlas import *
from single import assess
from spelling import match
def boundary(ws):
    for seq in groups(ws,'line'):
        for j,(a,b) in enumerate(zip(seq,seq[1:])):
            if b.before=='plain':
                key=(a.page,a.locus,a.text,b.text)
                yield key,''.join(x.text for x in seq[:j]),''.join(x.text for x in seq[j+2:]),a,b
def agree():
    pairs=list(boundary(stream()))
    for cd in ['ZL','RF','IT']:
        tags=set()
        for key,p,s,a,b in boundary(stream(cd,True)):
            tags.update([(key,0,p),(key,1,s)])
        pairs=[(k,p,s,a,b) for k,p,s,a,b in pairs if (k,0,p) in tags or (k,1,s) in tags]
        print('also retained in joined',cd,len(pairs),assess([(a,b) for k,p,s,a,b in pairs],'page role'))
    with (base/'agreement.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('hand location prior next'.split())
        for k,p,s,a,b in pairs:
            if a.text in ('s','l','r'):wr.writerow([a.hand,a.where(),a.text,b.text])
def same_line():
    with (base/'same_line.csv').open('w',newline='') as f:
        wr=csv.writer(f)
        wr.writerow('reading joined hand l_location prior_l next_l y_location prior_y next_y reduced bare_after overlap'.split())
        for cd,j in [('ZL',False),('ZL',True),('IT',False),('RF',False),('RF',True)]:
            w=stream(cd,j)
            cases=[(a,b) for a,b in zip(w,w[1:]) if b.before=='plain' and len(units(a.text))>1 and a.text.endswith(('l','y')) and core(b.text).startswith('k')]
            _,examples=match(cases,'role');cnt=Counter()
            for r in examples:
                la,li=r[1].split('#');ya,yi=r[4].split('#')
                if la!=ya:continue
                overlap=abs(int(li)-int(yi))<2
                wr.writerow([cd,j,*r,overlap]);cnt[r[0],r[-1],overlap]+=1
            print(cd,j,'same line',cnt)
if __name__=='__main__':
    agree();same_line()
