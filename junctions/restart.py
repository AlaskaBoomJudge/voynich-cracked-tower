"""Check every marked resumption including final words. No requirement on the preceding word."""
from boundaries import *
def audit(merge):
    src={(r.page,r.locus):r for p in allparas() for r in p}
    log=[]
    for raw in voynich.DEFAULT_PATH.read_text(encoding='latin1').splitlines():
        m=voynich._LOCUS.match(raw)
        if not m or m.groups()[:2] not in src:continue
        r=src[m.groups()[:2]]
        parts=m.groups()[-1].split('<->')
        for part_no,part in enumerate(parts):
            txt=voynich._clean(part)[0]
            chunks=voynich._split(txt.replace(',','') if merge else txt)[0]
            for i,b in enumerate(chunks):
                if not ok(b):continue
                tag=next((x for x in ('qo','o','y','') if b.startswith(x) and len(b)>len(x) and b[len(x)] in 'ktpf'),None)
                if tag is None:continue
                position='interior' if i else ('resume' if part_no else 'line')
                log.append([r.page,r.locus,r.hand,int(r.para_start),part_no+1,i+1,position,b,tag or 'bare'])
    pages={r[0] for r in log if r[-3]=='resume'}
    print('joined',merge,'pages with eligible restart',len(pages))
    for first in (0,1):
        for where in ('resume','line','interior'):
            z=[r for r in log if r[-3]==where and r[3]==first and r[0] in pages]
            print('paragraph initial',first,where,len(z),Counter(r[-1] for r in z),'hands',Counter(r[2] for r in z))
            if where=='resume':print('exceptions',[r for r in z if r[-1]=='bare'])
    return log
if __name__=='__main__':
    with (dest/'restarts.csv').open('w',encoding='utf8',newline='') as f:
        wr=csv.writer(f);wr.writerow(['page','locus','hand','paragraph_initial','segment','position_in_segment','location','word','prefix'])
        wr.writerows(audit(False))
    audit(True)
