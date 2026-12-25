"""Test whether the plume's contrast tracks its own base within the same line."""
import numpy as np
from PIL import Image
from scipy.stats import binomtest
from collections import defaultdict
from sample import work,root,read,ink,write
from verify import table

def darkest(a,n=10):
    return float(np.sort(a.ravel())[:n].mean())

def getrows():
    seeds={int(a['id']):[int(a['plume_x']),int(a['plume_y'])] for name in ('seeds','tops') for a in table(root/(name+'.csv'))}
    words={(r['folio'],r['locus'],a['index']+1):a for r in read(ink/'aligned.json') for a in r['words'] if a['fit']<=.25}
    current=None
    rows=[]
    for a in table(root/'review.csv'):
        if a['opening']!='sh' or a['mark'] not in 'CDU':continue
        p,l,j=a['page'],a['locus'],int(a['j'])
        if current!=p:
            current=p
            with Image.open(work/'data/raw/beinecke'/f'{p}.jpg') as im:
                rgb=np.asarray(im.convert('RGB'))
        i=int(a['id'])
        u,v=seeds[i]
        x,y=int(a['x'])-12,int(a['y'])-57
        z=rgb[y:y+85,x:x+max(98,12+int(a['width'])),:]@np.array([.299,.587,.114])
        # Non-overlapping bands for each local reference and stroke.
        top=z[:44,:77]
        yy,xx=np.ogrid[:44,:77]
        pick=top[(xx-u)**2+(yy-v)**2<=36]
        left=z[44:72,12:34]
        right=z[44:72,37:59]
        base=z[44:72,12:59]
        tail=z[44:72,74:12+int(a['width'])]
        d=dict(id=i,page=p,locus=l,j=j,hand=a['hand'],text=a['text'],mark=a['mark'],q=a['q'])
        for k,arr,bg in [('plume',pick,top),('left',left,left),('right',right,right),('base',base,base),('tail',tail,tail)]:
            if arr.size<10 or (k=='tail' and arr.shape[1]<20):
                d[k]=d[k+'_raw']=d[k+'_bg']=d[k+'_three']=None
                continue
            ref=np.percentile(bg,80)
            d[k]=round(float(1-darkest(arr)/ref),6)
            d[k+'_raw']=round(float(1-darkest(arr)/255),6)
            d[k+'_bg']=round(float(1-ref/255),6)
            d[k+'_three']=round(float(1-darkest(arr,3)/ref),6)
        for k,shift in (('previous',-1),('next',1)):
            other=words.get((p,l,j+shift))
            d[k]=round(other['density'],6) if other else None
        rows.append(d)
    assert len(rows)==175
    return rows

def pairs(rows):
    groups=defaultdict(list)
    for r in rows:groups[r['page'],r['locus']].append(r)
    ls=[]
    for k,g in sorted(groups.items()):
        if len(g)<2:continue
        first,last=sorted(g,key=lambda r:r['j'])[::len(g)-1]
        out={'page':k[0],'locus':k[1],'hand':first['hand'],'first':first['id'],'last':last['id'],
             'steps':last['j']-first['j'],'both_clear':int('U' not in [first['mark'],last['mark']]),
             'gap':int('D' in [first['mark'],last['mark']])}
        for key in list(first)[8:]:
            out[key]=None if first[key]==None or last[key]==None else round(last[key]-first[key],6)
        ls.append(out)
    return ls

def grouped(rows,ks,cols):
    # Keep the same set of rows for the three offsets.
    valid=[r for r in rows if all(r[c]!=None for c in cols)]
    group=defaultdict(list)
    for a in valid:group[tuple(a[k] for k in ks)].append(a)
    blocks=[np.array([[a[c] for c in cols] for a in g]) for g in group.values() if len(g)>1]
    z=np.concatenate([b-b.mean(axis=0) for b in blocks])
    return len(blocks),len(z),np.corrcoef(z.T)
def run():
    rows=getrows();write('shade.csv',rows)
    ps=pairs(rows);write('same_row.csv',ps)
    out=[]
    for sample,f in [('all',lambda a:True),('clear',lambda a:a['both_clear']),('includes_D',lambda a:a['gap']),('2',lambda a:a['hand']=='2'),('3',lambda a:a['hand']=='3')]:
        for key,key2 in [('plume','base'),('plume','tail'),('left','right'),('left','tail'),('plume_raw','base_raw'),('plume_three','base_three'),('plume_bg','base_bg')]:
            v=[a for a in ps if f(a) and a[key] and a[key2]]
            if len(v)<2:continue
            k=sum(a[key]*a[key2]>0 for a in v)
            c=np.corrcoef([[a[x] for a in v] for x in (key,key2)])[0,1]
            lo,hi=binomtest(k,len(v)).proportion_ci()
            r=dict(sample=sample,col1=key,col2=key2,same=k,n=len(v),pages=len({a['page'] for a in v}),fraction=round(k/len(v),3),
              lo=round(lo,3),hi=round(hi,3),r=round(c,3))
            out.append(r)
            if sample=='all' or key2=='base':print(*r.values())
    write('same_row_tests.csv',out)
    offsets=[]
    for sample in ['all','clear','D','C']:
        t=[a for a in rows if sample=='all' or (sample=='clear' and a['mark']!='U') or a['mark']==sample]
        ks=['plume','left','previous','base','tail','next']
        blocks,n,m=grouped(t,['page'],ks)
        for z in ['plume','left']:
            r=dict(sample=sample,measure=z,n=n,pages=blocks,previous=round(m[ks.index(z),2],3),base=round(m[ks.index(z),3],3) if z=='plume' else '',tail=round(m[ks.index(z),4],3),following=round(m[ks.index(z),5],3))
            offsets.append(r)
            print(*r.values())
    write('offsets.csv',offsets)
if __name__=='__main__':run()
