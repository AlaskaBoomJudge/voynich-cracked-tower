"""Calculate the threshold comparison both allowing and declining to classify contacts."""
from reach import *
def run():
    q={r['upper']:r for r in read('locations.csv') if r['kind']=='q'}
    b={r['id']:r for r in read('boxes.csv')}
    v=read('contact_windows.csv')
    marks=''.join((base/'contact.txt').read_text().split())
    assert len(v)==len(marks)==440 and set(marks)<=set('RSUCX')
    out=[];tests=[]
    for m,a in zip(marks,v):
        r=q[a['upper']];u=b[a['upper']]
        offset=float(u['center'])+float(u['height'])*.5-float(r['y'])
        out.append(dict(**a,code=m,bottom=round(offset,3),**{k:r[k] for k in ['id','text','word','opening','sheet','role','drop','shape','prior']}))
    for m in 'RSUCX':
        z=[a for a in out if a['code']==m]
        if z:print(m,len(z),sum(r['opening']=='ch' for r in z),np.mean([float(a['drop']) for a in z]),np.mean([a['bottom'] for a in z]))
    for codes in ('RS','RSC','RSUCX'):
        sub=[r for r in out if r['code'] in codes]
        for field in ['drop','bottom','long','contact']:
            if field=='contact' and 'C' not in codes or field=='long' and codes!='RS':continue
            for key in ['page','page role','page word']:
                def f(a):return int(a['code']=='R') if field=='long' else int(a['code']=='C') if field=='contact' else float(a[field])/5
                rec=dict(set=codes,measure=field,match=key,**fit(sub,f,'ch',key))
                if key=='page':print(*rec.values())
                tests.append(rec)
    write('contact_tests.csv',tests);write('contact.csv',out)
if __name__=='__main__':run()
