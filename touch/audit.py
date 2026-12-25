"""Exploratory checks on the observed junctions, and a local gallery index."""
from study import *

def hand_checks(v):
    rows=[]
    for sample,t in [('all',v),('agree',[a for a in v if a['agree']])]:
        for a in t:
            a['initial']=int(a['first'][0] in 'RLB' and a['ink'])
            a['left']=int(a['side']=='left')
        for x,keys in [('q','page letter short'),('q','page letter short left'),('q','page letter'),('short','page kind letter'),('center','page kind letter short'),('left','page kind letter')]:
            for y in ['firm','visual','initial','weak','strong','ink']:
                m2,b2=effect([a for a in t if a['hand']=='2'],x,keys,y)
                m3,b3=effect([a for a in t if a['hand']=='3'],x,keys,y)
                d=difference(b3,b2)
                rows.append(dict(sample=sample,x=x,keys=keys,y=y,hand2=m2['points'],n2=m2['n'],sheets2=m2['sheets'],
                                 hand3=m3['points'],n3=m3['n'],sheets3=m3['sheets'],**d))
    save('hand_contrasts',rows)

def caps(v):
    a=read('apex')
    assert [int(b['case']) for b in a]==[r['case'] for r in v if r['letter']=='t' and r['status'] in ('bridge','apart')]
    out=[]
    for u in a:
        if not u['left_y']:continue
        r=v[int(u['case'])-1]
        z=(int(u['left_y'])-int(u['right_y']))/float(r['scale'])
        out.append(dict(**u,**{k:r[k] for k in ['id','sheet','hand','agree','zone','status','kind']},
                        higher_right=round(z,3),subset=r['zone'] if r['firm'] else 'apart'))
    save('apex_measured',out)
    rows=[]
    for label,t in [('all',out),('agree',[a for a in out if a['agree']])]:
        for k,g in group(t,'subset').items():
            z=[a['higher_right'] for a in g]
            rows.append(dict(sample=label,area=k[0],n=len(z),right_higher=sum(d>0 for d in z),level=z.count(0),
                             left_higher=sum(d<0 for d in z),mean=round(np.mean(z),2),median=round(np.median(z),2)))
    save('caps',rows)

def line_check():
    # Chosen after inspection. Follow only a narrow strip under the bar.
    pics=pixels();out=[]
    for j,y0,y1,x0,x1,spans in [(117,91,108,105,103,[(92,99),(101,106),(110,117)]),
                                 (278,86,112,91,86,[(66,72),(85,92),(93,101)])]:
        z=tone(pics[j-1])
        for cut in [.25,.40,.55]:
            reach=None
            for y in range(y0,y1+1):
                x=round(x0+(x1-x0)*(y-y0)/(y1-y0))
                xs=set(np.where(z[y,x-2:x+3]>=cut)[0]+x-2)
                reach=xs if reach is None else {p for p in xs if any(q in reach for q in (p-1,p,p+1))}
                peaks=[l+int(np.argmax(z[y,l:h+1])) for l,h in spans]
                a,b,c=peaks
                separate=min(z[y,peaks])>=cut and max(min(z[y,a:b+1]),min(z[y,b:c+1]))<cut
                out.append(dict(case=j,threshold=cut,y=y,center=x,connected=int(bool(reach)),
                                left=a,middle=b,right=c,three=int(separate),mid_darkness=round(z[y,b],3)))
    save('under_bar',out)
    for key,g in group(out,'case threshold').items():
        print(key,'continuous to',max((r['y'] for r in g if r['connected']),default='none'),'three peaks at', [r['y'] for r in g if r['three']])

def gallery(v):
    rows=[]
    control=read('control')
    tr={a['id']:a for a in read('transcript')}
    extra=[]
    links={int(a['case']):float(a['link']) for a in control}
    for a in control:
        if int(a['tall']):continue
        b=tr[a['id']]
        extra.append(dict(a,case=int(a['case']),upper_word=b['uZL'],IT=b['IT'],RF=b['RF'],
                          agree=int(b['agree']==b['upper_agree']=='1'),status='short l',path=float(a['link']),code='',blocked=a['center']))
    assert len(extra)==154
    for a in v+extra:
        path=scan(a['page'])
        assert path.exists()
        fields='case id hand sheet text upper upper_word kind letter code path status pitch agree IT RF x y blocked scan'.split()
        r={k:a[k] for k in fields}
        r['common']=links[a['case']]
        r['file']=('native/' if path.parent==cache else '../data/raw/beinecke/')+path.name
        rows.append(r)
    (base/'evidence.js').write_text('const photos='+json.dumps(rows,separators=(',',':'))+';\n',encoding='utf8')
    print('Review changes',sum(a['first']!=a['code'] for a in v),'initial contact with link',sum(a['initial'] for a in v))
    print('4-neighbor',sum(a['firm']*a['crosscheck'] for a in v))
if __name__=='__main__':
    v=table()
    hand_checks(v)
    caps(v)
    line_check()
    gallery(v)
