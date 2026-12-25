"""Make the offline wheel and print templates. No network access."""
from wheel import *
import json,base64,math
out=Path(__file__).parent
ring='oqydTsB'
idx=[labels.index(x) for x in ring]
c,e=counts(paras)
w=fit(paras)['cutouts']
for i,x in enumerate(idx):
    assert set(np.where(w[x]>0)[0])=={idx[(i+offset)%7] for offset in [1,5]}
def point(k,r):
    a=k*2*math.pi/7
    return f'{200+r*math.sin(a):.3f}',f'{200-r*math.cos(a):.3f}'
def disc(cover=False):
    parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" role="img" aria-label="'+('Window disc' if cover else 'Opening groups')+'">']
    def circle(k,r,radius,attrs):
        x,y=point(k,r)
        return f'<circle cx="{x}" cy="{y}" r="{radius}" {attrs}/>'
    def label(k,r,text,size,color):
        x,y=point(k,r)
        return f'<text x="{x}" y="{y}" dy=".32em" fill="{color}" text-anchor="middle" font-size="{size}">{text}</text>'
    if cover:
        parts+=['<defs><mask id="holes"><rect width="400" height="400" fill="white"/>']
        for h in [1,5]:parts.append(circle(h,101,28,'fill="black"'))
        parts+=['</mask></defs>',circle(0,0,140,'fill="#164b49" stroke="#173b38" stroke-width="1.4" mask="url(#holes)"')]
        for h in [1,5]:parts.append(circle(h,101,28,'fill="none" stroke="#c68c43" stroke-dasharray="4 2" stroke-width="1.6"'))
        parts+=['<path d="M200 64l-9 14h18z" fill="#f1ba67" stroke="#be8233"/>',circle(0,0,57,'fill="none" stroke="#b3c3b9"'),circle(0,0,51,'fill="none" stroke="#b3c3b9" stroke-dasharray="1 5"')]
    else:
        parts+=[circle(0,0,196,'fill="#fffcf4" stroke="#173b38" stroke-width="1.5"'),circle(0,0,189,'fill="none" stroke="#b9aa8a"')]
        for i,x in enumerate(ring):
            a,b=point(i+.5,146);d,f=point(i+.5,189)
            parts+=[f'<path d="M{a} {b}L{d} {f}" stroke="#b9aa8a"/>',label(i,165,x,25,'#123937'),label(i,101,x,28,'#123937')]
    parts+=[circle(0,0,7,'fill="white" stroke="#152f2b"'),'<path d="M195 200h10M200 195v10" stroke="#152f2b"/></svg>']
    return ''.join(parts)
data=dict(c=c[np.ix_(idx,idx)].astype(int).tolist(),e=e[np.ix_(idx,idx)].round(3).tolist(),ring=list(ring))
template=(out/'template.txt').read_text(encoding='utf8')
for key,value in [('DATA',json.dumps(data)),('BASE',disc()),('COVER',disc(True))]:
    template=template.replace('@@'+key+'@@',value)
for page in ('f108v','f5v','f10r'):
    b=(ROOT/'data/raw/beinecke_half'/f'{page}.jpg').read_bytes()
    template=template.replace('@@'+page+'@@','data:image/jpeg;base64,'+base64.b64encode(b).decode())
(out/'wheel.html').write_text(template,encoding='utf8')
