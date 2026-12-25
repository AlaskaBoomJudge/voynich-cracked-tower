"""Index the scans and the measured locations used in the comparison."""
from pairs import *
import json
def run():
    g=data();ii,jj,flags,z=edges(g)
    words=stream()
    middle=arr(g,'order')[ii]+1
    clean=np.array(['y' not in v.text for v in words])[middle]
    series={}
    for mode,which in [('adjacent',flags['adjacent']),('skip',flags['skip1']&clean),('stacked',flags['near']),('wrap',flags['wrap'])]:
        series[mode]=[[int(ii[k]),int(jj[k])] for k in np.flatnonzero(which&z['different'])]
    demos=[
     ('Three different endings','f111r.23.2 f111r.23.3 f111r.23.4'),
     ('Across the word kal','f111r.17.7 f111r.17.9'),
     ('Three similar sweeps','f78r.9.6 f78r.9.7 f78r.9.8'),
     ('A change in each word','f84r.26.6 f84r.26.7 f84r.26.8'),
     ('Across the word daiin','f76v.40.3 f76v.40.5'),
     ('Across a line on f84v','f84v.30.4 f84v.30.5 f84v.30.6'),
     ('Down three lines on f84v','f84v.30.6 f84v.31.7 f84v.32.6'),
     ('Three tails above one another','f82r.25.9 f82r.26.9 f82r.27.8'),
     ('Hand 1 on f22v','f22v.15.3 f22v.15.4 f22v.15.5'),
     ('Hand 5 on f48v','f48v.9.4 f48v.9.5 f48v.9.6')]
    pos={a['id']:j for j,a in enumerate(g)}
    series['examples']=[[pos[k] for k in v.split()] for _,v in demos]
    for k,v in series.items():
        print(k,len(v))
    shots=[dict(id=a['id'],h=int(a['hand']),w=a['text'],x=a['ux'],y=a['uy'],d=a['sweep'],path=[float(a['x'+str(i)]) for i in range(1,10)]) for a in g]
    obj=dict(scans={a['page']:'../'+a['file'] for a in rows('scans')},shots=shots,labels=[s for s,v in demos],groups=series,
             middle=[words[g[i]['order']+1].text for i,j in series['skip']])
    (folder/'data.js').write_text('const record='+json.dumps(obj,separators=(',',':'))+';\n',encoding='utf8')
if __name__=='__main__':run()
