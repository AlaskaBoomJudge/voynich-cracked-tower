"""Transfer check on the two hands with few usable contacts, no new shape fitting."""
from geometry import *
def other_hands():
    rows=[]
    for a in read('anchors'):
        if a['hand'] not in ('1','5') or float(a['lscore'])<.53 or float(a['uscore'])<.60:continue
        a.update(gap=float(a['by'])-float(a['uy']),dist=float(a['ux'])-float(a['bx']))
        if a['gap']<20 or a['gap']>52:continue
        rows.append(a)
    sets=[]
    for h in ['2','3']:
        items=[dict(a,hand=h) for a in rows];opts={a['case']:[('real',a['dist'])] for a in items}
        sets.append({a['case']:a for a in simulations(items,opts,.34)})
    out=[]
    for a in rows:
        row={k:a[k] for k in 'case id hand kind letter gap firm zone'.split()}
        for key in ['p','R','L','B']:
            t=[b[a['case']][key] for b in sets]
            row[key+'2'],row[key+'3']=t;row[key]=number(np.mean(t))
        row['prediction']='R' if row['R']>row['L'] else 'L' if row['L']>row['R'] else 'tie'
        out.append(row)
    save('transfer',out)
    for h,g in by(out,'hand').items():
        sub=[a for a in g if a['firm']=='1' and a['zone'] in 'RL']
        print(h,len(g),len(sub),sum(a['prediction']==a['zone'] for a in sub),Counter(a['prediction'] for a in sub))
if __name__=='__main__':other_hands()
