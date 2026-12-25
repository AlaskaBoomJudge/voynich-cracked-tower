"""Offline viewer data. Photographs come from the existing full-size page scans."""
from measurements import *
def make():
    traces={**json.loads((base/'profiles.json').read_text()),**json.loads((base/'local.json').read_text())}
    ind={a['n']:a for a in get('windows')+get('local')}
    take={a['n'] for a in get('measured')}|{r['n'] for r in get('timing') if r['group']=='local'}
    end={};pics={}
    for r in read('../descent/words'):end[r['page']]=max(end.get(r['page'],0),int(r['line']))
    for n in sorted(take,key=int):
        a=ind[n]
        rec={k:a[k] for k in ['id','page','text','group']}
        rec.update({k:int(a[k]) for k in ['case','hand','ux','uy','line','n']})
        rec.update(last=int(a['line'])==end[a['page']],file='../'+scan(a['page']).relative_to(work).as_posix(),p=traces[n]['path'])
        pics[n]=rec
    targets=[]
    for r in get('counts'):
        if r['cut']!='0.3' or r['sample']!='all':continue
        t={k:int(r[k]) for k in ['case','as_far','n','near2','all_left','reached']}
        t.update(x=float(r['x']),y=float(r['y']),num=next(a['n'] for a in pics.values() if a['case']==t['case']))
        t['default']={19:203,28:139,47:291,140:48,256:275,267:11,359:44,379:18}[t['case']]
        targets.append(t)
    out='const photos='+json.dumps(pics,separators=(',',':'))+';\nconst targets='+json.dumps(targets,separators=(',',':'))+';\n'
    (base/'data.js').write_text(out,encoding='utf8')
    print(len(take),len(targets))
if __name__=='__main__':make()
