"""Collect image samples for review. Tail shapes are not used in sampling."""
from sample import *
def run():
    allheads=get('heads')
    eight=cases()
    names={(a['page'],a['text']) for a in allheads if a['id'] in eight}
    select=[]
    for a in allheads:
        if a['case']!='0':group='contact'
        elif int(a['old']):continue
        elif int(a['deep'])<=43:group='blank'
        elif int(a['later'])<=43:group='check'
        elif (a['page'],a['text']) in names:group='repeat'
        else:continue
        select.append(dict(group=group,**a))
    select.sort(key=lambda r:(['contact','blank','check','repeat'].index(r['group']),int(r['case']),r['page'],int(r['line']),r['ux']))
    print(Counter((a['group'],a['hand']) for a in select),flush=True)
    out=np.zeros((len(select),146,110,3),'uint8')
    for j,a in enumerate(select):a['n']=j+1
    put('windows',select)
    for p,g in by(select,'page').items():
        with Image.open(scan(p)) as im:
            rgb=np.array(im.convert('RGB'))
        for a in g:
            out[a['n']-1]=extract(rgb,int(a['ux']),int(a['uy']),float(a['scale']))
    out.tofile(base/'samples.rgb')
if __name__=='__main__':run()
