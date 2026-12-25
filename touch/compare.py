"""Cross-check readings in corresponding lines after masking the k/t distinction."""
from windows import *
import re,difflib
sys.path.insert(0,str(work/'span'))
from material import records
def maprows(c):
    return {(r.page,str(r.locus)):list(r.words(True)) for r in records(c) if r.kind=='P' and r.subkind in ('0','1')}
def compare():
    src=maprows('ZL');alt=[maprows(c) for c in ['IT','RF']]
    def mask(w):
        return re.sub('^(q?o)[kt]',r'\1K',w)
    def get(ids):
        p,l,j=ids.split('.');j=int(j)-1
        seq=src.get((p,l),[])
        if len(seq)<=j:return ['']*3
        ans=[seq[j]]
        for d in alt:
            target=d.get((p,l),[])
            i1=list(map(mask,seq));i2=list(map(mask,target));w=''
            for a,b,n in difflib.SequenceMatcher(None,i1,i2,autojunk=False).get_matching_blocks():
                if a<=j<a+n and (n>=2 or len(seq)==len(target) and a==b):
                    w=target[b+j-a];break
            ans.append(w)
        return ans
    out=[]
    for a in read('../room/sites'):
        if a['main']!='1':continue
        low=get(a['id']);assert low[0]==a['text'],(a['id'],low)
        high=get(a['upper']) if a['upper'] else ['']*3
        out.append(dict(id=a['id'],ZL=low[0],IT=low[1],RF=low[2],agree=int(len(set(low))==1),upper=a['upper'],
                        uZL=high[0],uIT=high[1],uRF=high[2],upper_agree=int(high[0]!='' and len(set(high))==1)))
    save('transcript',out)
    print(len(out),sum(a['agree'] for a in out),next(a for a in out if a['id']=='f107v.6.9'))
if __name__=='__main__':compare()
