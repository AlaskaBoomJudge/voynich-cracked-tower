"""Build the data for the local reading companion from the checked research tables."""
from pathlib import Path
import csv,json
home=Path(__file__).resolve().parent
def read(s):
    with (home/(s+'.csv')).open() as f:return list(csv.DictReader(f))
def make():
    dt={(r['page'],r['locus'],int(r['pos'])):round(float(r['distance']),3) for r in read('scaling')}
    data=[]
    for r in read('orient')+read('multiple'):
        p,l=r['page'],r['locus']
        full=p+'.'+l
        if 'rule' in r:
            words=(r['left']+' '+r['right']).split()
            after=[len(r['left'].split())];guess=[]
            scores=list(map(int,(r['left_points'],r['right_points'])))
        else:
            words=r['line'].split();after=list(map(int,r['actual_after'].split()));guess=list(map(int,r['predicted_after'].split()));scores=[]
        scan=next(('../data/raw/'+d+'/'+p+'.jpg' for d in ['beinecke_half','beinecke'] if (home.parent/'data'/'raw'/d/(p+'.jpg')).exists()),'')
        data.append(dict(id=full,words=words,cuts=after,guess=guess,scores=scores,gaps=[dt.get((p,l,i)) for i in after],scan=scan))
    examples=['f96r.12','f8r.4','f36r.5','f8r.2','f9v.6','f1v.4']
    data.sort(key=lambda v:examples.index(v['id']) if v['id'] in examples else 100)
    assert len(data)==len({t['id'] for t in data})==516
    print('lines',len(data),'scans available',sum(bool(t['scan']) for t in data),'matched distances',sum(g is not None for t in data for g in t['gaps']))
    (home/'lines.js').write_text('const observations = '+json.dumps(data,separators=(',',':'))+';',encoding='utf8')
if __name__=='__main__':make()
