"""Post-review comparison with the lower letter l and other q and y traces."""
from study import *
def short_forms(v):
    # No fitted lower stem for either set. Use the identical projection for l and k/t.
    pages={a['page'] for a in v}
    r=records()
    pitches={a['id']:a for a in read('../room/pitch')}
    activ=[a for a in read('../room/sites') if a['main']==a['hit']=='1' and a['page'] in pages and a['letter']=='l']
    assert len(activ)==155
    li=defaultdict(list)
    for a in activ:li[a['page']].append(a)
    low=[];frames=[]
    for p,t in li.items():
        with Image.open(scan(p)) as f:im=np.asarray(f.convert('RGB'))
        s=r[p]['width']/1400
        for a in t:
            b=pitches[a['id']]
            x=round((float(b['target'])+.5)*s-.5)-87
            y=round((float(b['above_row'])+.5)*s-.5)-115
            frames.append(im[y:y+H,x:x+W])
            low.append(dict(a,x=x,y=y,scale=round(s,6),pitch=b['above'],projected_x=round(87+float(a['dx'])*float(b['s'])*s,1),
                            scan=r[p]['id'],case=407+len(low)+1))
    np.array(frames).tofile(base/'short.rgb')
    out=[];pics=pixels()
    for a in v+low:
        j=a['case']
        if not a['pitch']:
            assert a['id']=='f75v.63.6'
            continue
        z=tone(pics[j-1] if j<=407 else frames[j-408])
        pt=autobox(dict(a,stem=''),z)
        m=score(z,pt)
        out.append(dict(**{k:a[k] for k in 'case id page sheet hand text pre letter rest upper kind x y pitch scan'.split() if k!='rest'},
                        rest=a['text'][len(a['pre'])+1:],short=int(float(a['pitch'])<32),left=int(float(a['dx'])<0),
                        tall=int(j<=407),center=int(a['blocked']),upperx=pt[0],uppery=pt[1],lowerx=pt[2],lowery=pt[3],
                        weak=int(m['link']>=.25),ink=int(m['link']>=.4),strong=int(m['link']>=.55),**m))
    save('control',out)
    for k,g in group(out,'letter').items():print(k,len(g),sum(a['ink'] for a in g))
    print('l hits',[(a['case'],a['id'],a['text'],a['kind'],a['link']) for a in out if not a['tall'] and a['ink']])
    rates=[];eff=[]
    for s,t in [('all',out),('2',[a for a in out if a['hand']=='2']),('3',[a for a in out if a['hand']=='3'])]:
        for key in ['tall','tall kind','tall short']:
            for cat,g in group(t,key).items():
                rates.append(dict(sample=s,match=key,value=' '.join(map(str,cat)),n=len(g),**{k:sum(u[k] for u in g) for k in ['weak','ink','strong','edge']}))
        for keys in ['page kind','page kind short','page kind short pre','page kind short left','page kind short center','page pre rest','page kind pre rest']:
            for y in ['ink','weak','strong','edge']:
                b,_=effect(t,'tall',keys,y)
                eff.append(dict(sample=s,match=keys,y=y,**b))
    save('control_rates',rates);save('control_effects',eff)
def traces(v):
    ids={a['upper'] for a in v};sheets={a['page']:a['sheet'] for a in v}
    rows=[dict(a,sheet=sheets[a['page']]) for a in read('../descent/traces') if a['id'] not in ids and a['page'] in sheets
          and a['hand'] in ('2','3') and float(a['shape'])>=.65 and (a['kind'],a['side']) in [('q','start'),('y','end')]]
    out=[]
    for cat,g in group(rows,'hand kind').items():
        out.append(dict(hand=cat[0],kind=cat[1],n=len(g),faces=len(set(a['page'] for a in g)),sheets=len(set(a['sheet'] for a in g)),
                        **{k:round(np.mean([float(a[k]) for a in g]),3) for k in ['drop','weak','strong','strict','sz','peak']}))
    save('other_tails',out)
if __name__=='__main__':
    v=table();traces(v);short_forms(v)
