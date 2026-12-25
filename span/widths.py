"""Distinguish word length, horizontal extent and initial mark on held-out data."""
from material import *
from lengths import matrix,fit
from scipy.sparse import csr_matrix,hstack

def contrast(sheet,g):
    s=encode(sheet)
    by=np.bincount(s,g)
    choices=np.random.default_rng(9214).integers(len(by),size=(4999,len(by)))
    ci=np.quantile(by[choices].sum(axis=1),[.025,.975])
    return [round(g.sum(),3),*ci.round(3),len(by),int((by>0).sum())]
def spline(x,knots):
    x=np.array(x);r=(x-1)/.3
    return csr_matrix(np.column_stack([r,*[np.maximum(0,(x-c)/.3) for c in knots]]))
def design(w,d,panel):
    if panel=='slr':ix=[i for i in d if w[i].text[-1] in 'slr']
    if panel=='start':ix=[i for i in d if w[i].text.startswith(('ch','sh'))]
    a=[w[i] for i in ix];b=[w[i+1] for i in ix]
    end=[t.text[-1] for t in a]
    common=[end,[t.role for t in a],[t.role for t in b],[(x,y.role) for x,y in zip(end,b)]]
    if panel=='start':common.append([t.text[2:] for t in a])
    style=[[t.hand for t in a],[meta[t.page]['group'] for t in a]]
    x=np.array([d[i].width for i in ix])
    n=np.array([nunit(t.text) for t in a])
    v={'base':matrix(common),'style':matrix(style),
       'width':spline(np.clip(x,.12,2.5),[.5,.75,1,1.25,1.5]),
       'count':matrix([np.minimum(n,7)]),
       'first':matrix([['sh' if t.text.startswith('sh') else 'ch' if t.text.startswith('ch') else 'other' for t in a]]),
       'word':matrix([[t.text for t in a]])}
    return ix,v
def evaluate(w,d,panel,fold):
    ix,X=design(w,d,panel)
    test=['base','base width','base count','base count width','base count first','base count first width','base count word','base count word width']
    pairs=[(0,1),(0,2),(1,3),(2,3),(2,4),(3,5),(4,5),(6,7)]
    if panel=='start':
        test=['base','base width','base first','base first width']
        pairs=[(0,1),(0,2),(1,3),(2,3)]
    y=np.array([int(w[i+1].text.startswith('q')) for i in ix])
    sheet=np.array([str(w[i].sheet) for i in ix])
    hands=np.array([w[i].hand for i in ix])
    split=hands if fold=='hand' else np.array([w[i].half for i in ix])
    L=np.zeros((len(ix),len(test)))
    for j,label in enumerate(test):
        A=hstack([X[t] for t in label.split()]+([X['style']] if fold=='sheet' else []),format='csr')
        for k in np.unique(split):
            ev=split==k
            assert not set(sheet[ev])&set(sheet[~ev])
            z=A[ev]@fit(A[~ev],y[~ev])
            L[ev,j]=np.logaddexp(0,z*(1-2*y[ev]))/np.log(2)
    for i,j in pairs:
        for h in ['all',*sorted(set(hands))]:
            mask=np.ones(len(y),bool) if h=='all' else hands==h
            yield [panel,fold,test[i],test[j],h,len(y[mask]),int(y[mask].sum()),round(L[mask,i].sum(),3),round(L[mask,j].sum(),3),*contrast(sheet[mask],L[mask,i]-L[mask,j])]
def matched(w,d,panel):
    ix=[i for i in d if panel=='all' or w[i].text[-1] in panel]
    for control in ['none','size','word','word_role']:
        gg=defaultdict(list)
        for i in ix:
            a=w[i]
            g={'none':(), 'size':(a.page,a.text[-1],nunit(a.text)), 'word':(a.page,a.text),'word_role':(a.page,a.text,a.role,w[i+1].role)}[control]
            gg[g].append(i)
        for f in ['width','gap']:
            if f=='gap' and any(not d[i].paired for i in ix):continue
            A=[];B=[];T=[];J=[]
            for g in gg.values():
                y=[w[i+1].text.startswith('q') for i in g];n=sum(y)
                if n in (0,len(g)):continue
                for i,z in zip(g,y):
                    A.append(getattr(d[i],f));B.append(z-n/len(g));T.append(str(w[i].sheet));J.append(z)
            if not A:continue
            a,b,g,y=np.asarray(A),np.asarray(B),encode(T),np.array(J)
            # Within-stratum OLS slope. To resample entire sheets, all groups must nest in sheets.
            n=np.bincount(g,b*a);den=np.bincount(g,b*b)
            r=n.sum()/den.sum()
            if control=='none':
                lo=hi=''
            else:
                ch=np.random.default_rng(9412).integers(len(n),size=(4999,len(n)))
                v=den[ch].sum(1);u=n[ch].sum(1)
                lo,hi=np.quantile(u[v>0]/v[v>0],[.025,.975]).round(5)
            yield [panel,f,control,len(ix),len(a),int(y.sum()),round(a[y].mean(),5),round(a[~y].mean(),5),round(r,5),lo,hi]
def run():
    checks=[];scores=[]
    modes=[('ZL',False,'pair'),('ZL',False,'strict'),('ZL',False,'left'),('ZL',True,'pair'),('IT',False,'pair'),('RF',False,'pair'),('ZL',True,'image')]
    for c,j,mode in modes:
        w,d=samples(c,j,mode);label=[name(c,j),mode]
        print(*label,flush=True)
        for panel in ['all','slr','y']:
            for row in matched(w,d,panel):
                checks.append([*label,*row])
                if panel=='slr' and row[1]=='width':print(*row)
        if mode=='image':continue
        for fold in ['hand','sheet']:
            for panel in ['slr','start']:
                for row in evaluate(w,d,panel,fold):
                    scores.append([*label,*row])
                    if row[4]=='all' and (fold=='hand' or label==['ZL','pair']):print(*row)
    save('matched.csv','reading sample panel measure control total informative q_hits mean_q mean_nonq difference lo hi',checks)
    save('models.csv','reading sample panel fold reference extended hand n q_hits base_loss extended_loss gain_bits lo hi sheets positive_sheets',scores)
if __name__=='__main__':run()
