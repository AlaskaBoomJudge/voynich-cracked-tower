"""Individual spelling choices conditioned on an identical reduced target word."""
from atlas import *
from moves import meta
from scipy.stats import hypergeom
def match(cases,mode):
    groups=defaultdict(list)
    for a,b in cases:
        k={'page':(a.page,core(b.text)), 'role':(a.page,b.role,core(b.text)),
           'role_width':(a.page,b.role,core(b.text),len(units(a.text))),
           'sheet':(a.sheet,core(b.text)), 'position':(a.page,b.role)}[mode]
        groups[k].append((a,b))
    ex=o=win=lose=active=available=0;z=np.ones(1);examples=[]
    for pairs in groups.values():
        n=len(pairs);m=sum(a.text[-1]=='l' for a,b in pairs);k=sum(b.text[0] in 'kt' for a,b in pairs)
        if not (0<m<n and 0<k<n):continue
        x=sum(a.text[-1]=='l' and b.text[0] in 'kt' for a,b in pairs)
        ex+=m*k/n;o+=x
        active+=1;available+=n
        win+=x*(n-m-k+x);lose+=(m-x)*(k-x)
        z=np.convolve(z,hypergeom.pmf(np.arange(min(m,k)+1),n,k,m))
        left=[(a,b) for a,b in pairs if a.text.endswith('l')];right=[(a,b) for a,b in pairs if a.text.endswith('y')]
        for (a,b),(c,d) in product(left,right):
            if (b.text[0] in 'kt')==(d.text[0] in 'kt'):continue
            examples.append([a.hand,a.where(),a.text,b.text,c.where(),c.text,d.text,core(b.text),'l' if b.text[0] in 'kt' else 'y'])
    return [active,available,o,round(ex,2),win,lose,min(1.,float(z[:o+1].sum())),min(1.,float(z[o:].sum()))],examples
def run(cd,j,save):
    ws=stream(cd,j);p=[(a,b) for a,b in zip(ws,ws[1:]) if b.before=='plain' and len(units(a.text))>1 and a.text.endswith(('l','y'))]
    records=[];examples=[]
    for h in '12345':
        for h0 in 'kt':
            cases=[(a,b) for a,b in p if a.hand==h and core(b.text).startswith(h0)]
            q=[]
            for c in 'ly':
                t=[b for a,b in cases if a.text.endswith(c)]
                q.extend([sum(b.text.startswith(h0) for b in t),len(t)])
            for mode in ['page','role','role_width','sheet','position']:
                stats,items=match(cases,mode);records.append([cd,j,h,h0,mode,*q,*stats])
                if mode=='role' and save:examples+=items
                if mode=='page' or (mode=='role' and save):
                    print(h,h0,mode,*q,'informative',stats[0],stats[1],'bare l %.0f vs %.2f'%tuple(stats[2:4]),'pairs',*stats[4:6],'tails %.4g %.4g'%tuple(stats[-2:]))
    if save:
        with (base/'k_examples.csv').open('w',newline='') as f:
            wr=csv.writer(f);wr.writerow('hand l_location prior_l next_l y_location prior_y next_y reduced bare_after'.split());wr.writerows(examples)
        z=defaultdict(Counter)
        for a,b in p:
            if not core(b.text).startswith('k'):continue
            g=meta[a.page]['group']
            z[a.hand,g[0],str(g[1])][a.text[-1],int(b.text.startswith('k'))]+=1
        for k,row in sorted(z.items()):
            print('section',*k,*[str(row[q,1])+'/'+str(row[q,1]+row[q,0]) for q in 'ly'])
    return records
if __name__=='__main__':
    with (base/'prefix.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('reading joined hand target control bare_l total_l bare_y total_y active_groups active_tokens observed_l expected_l pairs_favor_l pairs_favor_y p_low p_high'.split())
        for c,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:
            print(c,j);wr.writerows(run(c,j,c=='ZL' and not j))
