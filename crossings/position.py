"""Alternative position estimates and checks that don't use word-box heights."""
from overhead import *
def recent(data,offset=-1):
    # Leave out the line under study for the reference gap. Never condition on its opening class.
    scale={p:float(np.median([z[3] for z in bs])) for p,bs in coords.items()}
    def previous(row,a):
        b=row.get(a['j']-1)
        if not b or b['q']==-1:return None
        gap=a['x']-b['x']-b['w']
        return (gap,b) if -.1<=gap/scale[a['page']]<=.5 else None
    gaps=defaultdict(list)
    for (p,l),row in data.items():
        for a in row.values():
            if a['text'].startswith(('sh','ch')):
                pair=previous(row,a)
                if pair:gaps[p].append((l,pair[0]))
    for (p,l),row in data.items():
        s=scale[p];top=data.get((p,l+offset))
        if not top or len(top)<2:continue
        control=[g for k,g in gaps[p] if k!=l]
        if len(control)<5:continue
        typical=float(np.median(control))
        # Require continuous upper text over both possible positions and a margin.
        parts=[];old=None
        for b in top.values():
            if not old or old['q']==-1 or old['j']+1!=b['j'] or not (-.15*s<=b['x']-old['x']-old['w']<=.5*s):
                parts.append([])
            parts[-1].append(b);old=b
        for a in row.values():
            if not a['text'].startswith(('sh','ch')):continue
            pair=previous(row,a)
            if pair is None:continue
            gap,b=pair
            origin=b['x']+b['w']
            target=a['x']+.18*s;guess=origin+typical+.18*s
            group=next((v for v in parts if v[0]['x']<=min(target,guess)-.25*s and v[-1]['x']+v[-1]['w']>=max(target,guess)+.25*s),None)
            if not group:continue
            coords1={k:[] for k in ['q','y','o','n']}
            for u in group:
                for t in ['q','o']:
                    if u['text'].startswith(t):coords1[t].append(u['x']+.10*s)
                for t in ['y','n']:
                    if u['text'].endswith(t):coords1[t].append(u['x']+u['w']-.12*s)
            def nearest(at,letters):
                return min([abs(d-at)/s for t in letters for d in coords1[t]],default=99)
            r=dict(**a,tail=a['text'][2:],sh=int(a['text'].startswith('sh')),prev=b['text'],right=origin,
                   scale=s,gap=gap,median=typical,guessed=round(guess,3),actual=round(target,3))
            for k,at in [('actual',target),('estimated',guess),('fixed',origin+.28*s)]:
                for what in ('qy','q','y','o','n','on'):
                    r[k+'_'+what]=int(nearest(at,what)<=.12)
            for sign,dx in [('L',-.50),('R',.50)]:r[sign]=int(nearest(target+dx*s,'qy')<=.12)
            r['predictors']=coords1
            r['margin']=min(target-group[0]['x'],group[-1]['x']+group[-1]['w']-target)/s
            yield r
def fitted(rows):
    # Reassign the size of the previous space among other lines with the same
    # page and actual opening. Compare to all available alternatives, equal weights per instance.
    out=[]
    for which in ('all','ending','spelling'):
        slots=defaultdict(list)
        for a in rows:
            key=(a['page'],a['sh'])
            if which=='ending':key+=(a['prev'][-1],)
            if which=='spelling':key+=(a['tail'],)
            slots[key].append(a)
        for h in (0,1):
            terms=[]
            for key,vs in slots.items():
                if key[1]!=h:continue
                for r in vs:
                    qy=r['predictors']['q']+r['predictors']['y']
                    c=[]
                    for other in vs:
                        if other['line']==r['line']:continue
                        x=r['right']+other['gap']+.18*r['scale']
                        if abs(x-r['actual'])/r['scale']+.12>r['margin']:continue
                        c.append(int(any(abs(z-x)/r['scale']<=.12 for z in qy)))
                    if len(c)>=3:terms.append((r['sheet'],r['actual_qy'],sum(c)/len(c)))
            blocks=defaultdict(list)
            for leaf,obs,ex in terms:blocks[leaf].append(obs-ex)
            vals=np.array([[len(v),sum(v)] for v in blocks.values()])
            boot=vals[np.random.default_rng(102).integers(len(vals),size=(10000,len(vals)))].sum(axis=1)
            lo,hi=np.quantile(boot[:,1]/boot[:,0],[.025,.975])
            n=len(terms);o=sum(a[1] for a in terms);ex=sum(a[2] for a in terms)
            out.append(dict(scope=which,sh=h,n=n,sheets=len(vals),observed=o,expected=round(ex,2),delta=round((o-ex)/n,4),
                    lo=round(lo,4),hi=round(hi,4)))
    return out
def stats(rows,key):
    a=sum(r[key] and r['sh'] for r in rows);n=sum(r[key] for r in rows)
    b=sum(r['sh'] for r in rows)-a
    return dict(sh_hit=a,hit_n=n,sh_else=b,else_n=len(rows)-n)
def run():
    out=[];hands=[];alt=[];moves=[];dist=[]
    for c,join in [('ZL',False),('ZL',True),('IT',False),('RF',False)]:
        name=c+('_join' if join else '')
        data=matches(c,join)
        rows0=list(tests(data))
        for h in ['all',*'12345']:
            sub=[r for r in rows0 if h in ('all',r['hand'])]
            for mode in ('page','word'):
                hands.append(dict(reading=name,hand=h,model=mode,**stats(sub,'hit'),**compare(sub,mode)))
        for offset in [-1,1,-2]:
            rows=list(recent(data,offset))
            for k in ('actual_qy','estimated_qy','fixed_qy','actual_q','actual_y','actual_o','actual_n','actual_on'):
                if offset!=-1 and k!='actual_qy':continue
                for mode in ('page','word','q'):
                    rec=dict(reading=name,line=offset,event=k,mode=mode,**stats(rows,k),**compare(rows,mode,predict=k))
                    out.append(rec)
                    if name=='ZL' and mode=='page':print(*rec.values(),flush=True)
            if offset!=-1:continue
            if name=='ZL':
                writecsv('estimated.csv',[{k:v for k,v in r.items() if k!='predictors'} for r in rows])
                # Same lower openings as horizontal controls, avoiding gaps in coverage.
                common=[r for r in rows if r['margin']>=.65]
                for j in range(-10,11):
                    dx=j*.05
                    for r in common:
                        x=r['actual']+dx*r['scale']
                        r['hit']=int(any(abs(x-y)/r['scale']<=.12 for k in 'qy' for y in r['predictors'][k]))
                    for mode in ('page','word'):
                        dist.append(dict(dx=round(dx,2),mode=mode,**stats(common,'hit'),**compare(common,mode)))
            for a in fitted(rows):
                alt.append(dict(reading=name,**a))
                if name=='ZL':print(*a.values())
            for h in (0,1):
                z=[a for a in rows if a['sh']==h]
                counts=Counter((r['estimated_qy'],r['actual_qy']) for r in z)
                moves.append(dict(reading=name,sh=h,n=len(z),both=counts[1,1],out=counts[1,0],into=counts[0,1],neither=counts[0,0]))
    for f,table in [('by_hand',hands),('robustness',out),('other_gaps',alt),('movement',moves),('offsets',dist)]:writecsv(f+'.csv',table)
if __name__=='__main__':run()
