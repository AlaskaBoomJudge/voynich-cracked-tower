"""Compare two rules using exactly the same target words."""
from common import *
from rules import branch,family

def compare(xs,merge=False,save=False):
    above={(r.page,r.locus):p[i-1] for p in allparas() for i,r in enumerate(p) if i}
    output=[]
    print('lines',len(xs))
    for j in (0,1,2):
        d=[];up=[];left=[]
        for v in xs:
            prev=above[v.r.page,v.r.locus]
            a=token(prev,j,merge);l=v.t[j-1] if j else token(prev,-1,merge);b=v.t[j]
            if not family(b):continue
            u=family(a);s=branch(l) in ('LNR','Y')
            vertical='o' if a.startswith('q') else 'qo'
            horizontal='qo' if branch(l)=='Y' else 'o'
            truth='qo' if b.startswith('q') else 'o'
            if u:up.append(vertical==truth)
            if s:left.append(horizontal==truth)
            if not(u and s):continue
            winner='agree' if vertical==horizontal else ('above' if vertical==truth else 'left')
            output.append([v.r.page,v.r.locus,v.r.hand,v.half,prev.locus,j+1,a,l,b,vertical,horizontal,truth,winner])
            d.append((v,int(vertical==truth),int(horizontal==truth)))
        print('word',j+1,'available above right/n',sum(up),len(up),'left right/n',sum(left),len(left))
        for label,part in [('all',d)]+[('fold'+str(i),[r for r in d if r[0].half==i]) for i in (0,1)]+[('hand'+h,[r for r in d if r[0].r.hand==h]) for h in '123']:
            split=[(v,a,b) for v,a,b in part if a!=b]
            print(label,len(part),'above/left correct',sum(a for v,a,b in part),sum(b for v,a,b in part),'disagreements',len(split),'above/left wins',sum(a for v,a,b in split),sum(b for v,a,b in split),'actual qo',sum(v.t[j].startswith('q') for v,a,b in split))
            if label=='all':
                for initial in ('o','q'):
                    z=[r for r in split if r[0].t[j].startswith(initial)]
                    print('  true',initial,len(z),'above/left wins',sum(a for v,a,b in z),sum(b for v,a,b in z))
    if save:
        with (folder/'conflicts.csv').open('w',encoding='utf8',newline='') as f:
            wr=csv.writer(f);wr.writerow(['page','locus','hand','half','previous_locus','word_number','same_position_above','previous_word','target','above_prediction','left_prediction','actual','on_disagreement'])
            wr.writerows(output)

if __name__=='__main__':
    print('main')
    compare(rows(),save=True)
    print('joined')
    compare(rows(merge=True),merge=True)
    print('short')
    compare(rows(group='short',minimum=4,clean=3))
    print('no paragraph-initial line above')
    compare([v for v in rows() if v.pos>1])
