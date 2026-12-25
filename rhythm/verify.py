"""Rebuild key statistics from the word positions independently of the pair-generation code."""
from collect import *
import json,re
def run():
    s=[a for a in rows('strokes') if int(a['main'])]
    assert len(s)==4406 and len(by(s,'page'))==157
    assert not any(a['page'] in ['f103r','f116r'] for a in s)
    assert sum(int(a['hi_ok']) for a in s)==3576
    assert len({a['id'] for a in s})==len(s)
    words=stream()
    observed={k:[] for k in ('adjacent','skip1','skip2','near','next','wrap','skip_clean')}
    lookup={a['id']:i for i,a in enumerate(s)}
    for p,items in by(s,'page').items():
        size=float(items[0]['width'])
        vals=np.array([float(a['sweep']) for a in items]);labs=np.array([a['text'] for a in items])
        ds=abs(vals[:,None]-vals[None,:]);mask=labs[:,None]!=labs[None,:]
        if not mask.any():continue
        ref=ds[mask].mean()
        for ia,a in enumerate(items):
            i=int(a['order']);u=words[i];assert u.text==a['text'] and tag(u)==a['id']
            for ib in range(ia+1,len(items)):
                b=items[ib];j=int(b['order']);v=words[j]
                gap=int(v.locus)-int(u.locus)
                if gap>1:break
                if u.text==v.text or u.hand!=v.hand:continue
                dx=int(b['ux'])-int(a['ux']);dy=int(b['uy'])-int(a['uy'])
                def use(key):observed[key].append((lookup[a['id']],lookup[b['id']],ds[ia,ib],ref))
                if u.segment==v.segment and dx>12 and abs(dy)<32:
                    if j==i+1:use('adjacent')
                    if j==i+2:
                        use('skip1')
                        if 'y' not in words[i+1].text:use('skip_clean')
                    if j==i+3:use('skip2')
                if gap==1 and u.para==v.para:
                    use('next')
                    if abs(dx)<=size and 15<=dy<=70:use('near')
                    if j==i+1 and v.before=='wrap':use('wrap')
    stats=[r for r in rows('results')+rows('no_y') if r['hand']=='all']
    view=json.loads((folder/'data.js').read_text(encoding='utf8').split('=',1)[1].strip()[:-1])
    assert len(view['shots'])==len(s)
    for k,r in observed.items():
        v=next(a for a in stats if a['relation']==k)
        avg=np.mean(r,axis=0);val=100*(1-avg[2]/avg[3])
        print(k,len(r),round(val,4))
        assert len(r)==int(v['n']) and abs(val-float(v['closer']))<.0002
        alias={'near':'stacked','skip_clean':'skip'}.get(k,k)
        if alias in view['groups']:assert view['groups'][alias]==[[a,b] for a,b,_,_ in r]
    assert all((folder/view['scans'][a['page']]).exists() for a in s)
    for name in ('FINDINGS.md','METHODS.md'):
        for url in re.findall(r'\]\(([^)]+)\)',(folder/name).read_text(encoding='utf8')):
            if not url.startswith('https'):assert (folder/url.split('#')[0]).is_file(),url
    print('Locations, manuscript files, viewer pairs and links verified.')
if __name__=='__main__':run()
