"""Local separation of rows, measured away from the tested column on either side."""
from spacing import *
def build():
    boxes=defaultdict(list);reg=mapped()
    w,_=indices()
    roles={(a.page,a.locus):a.role for a in w if a.j==1}
    for b in read('boxes.csv'):
        boxes[b['page'],int(b['line'])].append((b['id'],.5*(float(b['left'])+float(b['right'])),float(b['center'])))
    widths=scale()
    rows=readcsv(topdir/'crossings/contexts.csv')
    words={r['id']:r for r in read('words.csv')}
    p='';out=[]
    for r in rows:
        if r['page'] not in reg:continue
        if p!=r['page']:
            p=r['page'];ink=image(p)
        j=int(r['j']);line=int(r['line']);i=tag(p,line,j);prev=words[tag(p,line,j-1)]
        q=reg[p];s=widths[p]*q['sx'];x=float(r['right'])*q['sx']+q['x0']+.28*s
        outrow=dict(id=i,page=p,line=line,hand=r['hand'],sheet=prev['sheet'],role=r['role'],rowtype=roles[p,str(line)],text=r['text'],
                    opening=start(r['text']),tail=r['text'][2:],prior=r['prev'][-1],prev=r['prev'],nextq=r['q'],hit=r['hit'],upper_q=r['upper_q'],upper_y=r['upper_y'],
                    x=round(x,2),width=round(s,2))
        for k,delta in [('up',-1),('down',0),('earlier',-2)]:
            outrow.update({k:'',k+'_left':'',k+'_right':'',k+'_box':''})
            xs=[];ys=[];ls=[]
            for rel in (0,1):
                for name,ax,cy in boxes[p,line+delta+rel]:
                    d=(ax-x)/s
                    if name==i or abs(d)>3.5 or abs(d)<.38:continue
                    xs.append(d);ys.append(cy);ls.append(rel)
            if len(xs)<4:continue
            result=predict(xs,ys,ls)
            if not result:continue
            high,slope,pitch,error=result
            if not (18<=pitch<=80 and abs(slope)<.27*s and error<=9):continue
            outrow[k+'_box']=round(pitch,3)
            outrow[k],outrow[k+'_left'],outrow[k+'_right']=read_ink(ink,x,s,high,slope,pitch,True)
        if outrow['up']!='':out.append(outrow)
    write('rows.csv',out)
    print(len(out),len({a['page'] for a in out}),sum(a['down']!='' for a in out),sum(a['earlier']!='' for a in out))
if __name__=='__main__':build()
