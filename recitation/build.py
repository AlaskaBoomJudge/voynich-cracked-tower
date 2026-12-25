"""Package the workshop for offline use in any modern browser."""
from pathlib import Path
p=Path(__file__).resolve().parent
html=(p/'template.html').read_text(encoding='utf8')
for key in ['styles','machine','ui']:
    js=(p/(key+'.js')).read_text(encoding='utf8')
    assert '</script' not in js and html.count('/*'+key.upper()+'*/')==1
    html=html.replace('/*'+key.upper()+'*/',js)
(p/'generator.html').write_text(html,encoding='utf8')
print('Built offline generator',len(html),'characters')
