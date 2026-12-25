"""Build the offline reader and simulation from the tested six training profiles."""
from engine import *
def build_page():
    locations='f108v.8 f79v.18 f81v.12 f88r.27 f78r.6 f43r.11 f4r.1 f1v.1 f26r.1 f34r.1 f94r.7 f65v.1'.split()
    lines={s[0].where().split('#')[0]:s for s in groups(corpus(),'line')}
    refs=[]
    for key in locations:
        s=lines[key];a=s[0]
        refs.append(dict(id=key,job=a.hand+str(a.half),raw=[w.text for w in s],roles=[w.role for w in s]))
    jobs=json.loads((ROOT/'jobs.json').read_text())
    for job in jobs.values():del job['layout']
    text=(ROOT/'reader.html.in').read_text(encoding='utf8')
    for k,v in [('ENGINE',(ROOT/'machine.js').read_text()),('JOBS',pack(jobs)),('LINES',pack(refs))]:
        assert text.count('@@'+k+'@@')==1
        text=text.replace('@@'+k+'@@',v)
    (ROOT/'line-lab.html').write_text(text,encoding='utf8')
if __name__=='__main__':build_page()
