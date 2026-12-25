"""A local challenge with two alternatives, plus a matched study with position controls."""
from material import *
from direction import frames
from widths import contrast
from scipy.optimize import minimize
from scipy.special import expit
from scipy.stats import fisher_exact
def line_pairs(w,x):
    g=defaultdict(list)
    for i,s in enumerate(x[:-1]):
        if w[i+1].before=='plain' and s.startswith(('sh','ch')):g[w[i].line,s[2:]].append(i)
    v=[]
    for seq in g.values():
        for i,j in itertools.combinations(seq,2):
            if j==i+1 or x[i][:2]==x[j][:2] or (x[i+1][0]=='q')==(x[j+1][0]=='q'):continue
            v.append((i,j))
    return sorted(v)
def first(w,pairs):
    return [next(g) for k,g in itertools.groupby(pairs,lambda ij:w[ij[0]].line)]
def test_lines(c,j):
    w=stream(c,j);x=[a.text for a in w]
    pairs=line_pairs(w,x);one=first(w,pairs)
    if c=='ZL' and not j:
        z=[]
        for i,t in pairs:
            z.append([w[i].hand,w[i].page,w[i].locus,w[i].j,x[i],x[i+1],w[t].j,x[t],x[t+1],
                      x[i].startswith('sh')==x[i+1].startswith('q'),(i,t) in one,w[i].segment==w[t].segment])
        save('lines.csv','hand page locus pos1 word1 next1 pos2 word2 next2 q_rule_correct selected same_segment',z)
    for method,q in [('pairs',pairs),('first',one),('continuous',first(w,[(a,b) for a,b in pairs if w[a].segment==w[b].segment])),
                     ('one_contrast',[(a,b) for a,b in one if sum(w[i].line==w[a].line for i,j in pairs)==1])]:
        for h in ['all',*'12345']:
            p=[(a,b) for a,b in q if h=='all' or w[a].hand==h]
            if not p:continue
            S=np.array([x[a][:2]=='sh' for a,b in p]);Q=np.array([x[a+1][0]=='q' for a,b in p])
            cells=[int(np.sum((S==a)&(Q==b))) for a,b in itertools.product((True,False),repeat=2)]
            by=encode([w[a].sheet for a,b in p]);M=np.bincount(by);A=np.bincount(by,(S==Q).astype(float))
            ix=np.random.default_rng(3890).integers(len(M),size=(4999,len(M)))
            ci=np.percentile(A[ix].sum(1)/M[ix].sum(1),[2.5,97.5]) if len(M)>3 else np.array([np.nan,np.nan])
            yield [name(c,j),method,h,len(p),len(M),int(sum(S)),int(sum(Q)),int(sum(S==Q)),*cells,*ci.round(4),round(fisher_exact(np.array(cells).reshape(2,2))[1],6)]
def vector(w,i,L):
    a,b=w[i:i+2];x=b.text;u=core(x);N=L[a.line]
    prev=w[i-1].text if a.before=='plain' else ''
    pos=[a.j/N,min(a.j,7)/7,min(N-a.j,7)/7,float(a.j==3),float(N-a.j==2),float(N-a.j==3)]
    prior=[prev.startswith('q'),nunit(prev)/5 if prev else 0,*[prev.endswith(j) for j in 'ylrnso']]
    raw=[x[0]=='q'];tall=[u[0] in 'ktpf']
    shape=[u[0]=='k',u[0]=='t',x.startswith('qok'),x.startswith('qot'),x.startswith('qo') and u[0] not in 'ktpf',nunit(u)/5]
    return np.array([*pos,*prior,*raw,*tall,*shape],dtype=float)
def model(c,j):
    w=stream(c,j);L=Counter(a.line for a in w);g=defaultdict(list)
    for i in frames(w,1):
        a,b=w[i:i+2];g[a.page,a.text[2:],a.role,b.role].append(i)
    # Conditional pairs with exactly one sh. No requirement on the following q.
    X=[];weights=[];sheet=[];hands=[];seen=set()
    for seq in g.values():
        sh=[i for i in seq if w[i].text.startswith('sh')]
        ch=[i for i in seq if w[i].text.startswith('ch')]
        for a,b in itertools.product(sh,ch):
            if w[a].line==w[b].line:continue
            X.append(vector(w,a,L)-vector(w,b,L))
            weights.append(1/len(seq));sheet.append(w[a].sheet);hands.append(w[a].hand)
            seen.update([a,b])
    X=np.array(X);wt=np.array(weights);S=encode(sheet);H=np.array(hands)
    models={'even':[],'position':list(range(6)),'past':list(range(14)),'q_only':[14],
            'past_q':list(range(15)),'past_tall':[*range(14),15],'past_q_tall':list(range(16)),'expanded':list(range(X.shape[1]))}
    scores={};coeffs=[]
    for name1,cols in models.items():
        p=np.zeros(len(X));s=X[:,cols]
        if cols:
            for h in '12345':
                test=H==h
                if not sum(test):continue
                A=s[~test];u=wt[~test]
                def loss(t):
                    z=A@t
                    return u@np.logaddexp(0,-z)+.5*t@t,t-A.T@(u*expit(-z))
                r=minimize(loss,np.zeros(len(cols)),jac=True,method='L-BFGS-B')
                if not r.success:raise ValueError(r.message)
                p[test]=s[test]@r.x
                if 14 in cols:coeffs.append([name(c,j),name1,h,round(math.exp(r.x[cols.index(14)]),5)])
        scores[name1]=1-np.logaddexp(0,-p)/math.log(2)
    out=[]
    for a,b in [('even','position'),('even','past'),('even','q_only'),('past','past_q'),('past','past_tall'),
                ('past_tall','past_q_tall'),('past_q','past_q_tall'),('past_q_tall','expanded')]:
        for h in ['all',*'12345']:
            keep=(H==h) if h!='all' else np.ones(len(wt),bool)
            if not sum(keep):continue
            g=scores[b][keep]-scores[a][keep]
            out.append([name(c,j),a,b,h,len(g),round(wt[keep].sum(),3),*contrast(S[keep],g*wt[keep])])
    return out,coeffs
def run():
    z=[];r=[];cfs=[]
    for c,j in readings:
        v=list(test_lines(c,j));z+=v
        q,k=model(c,j);r+=q;cfs+=k
        for m in v:
            if m[2]=='all':print(*m)
        if name(c,j)=='ZL':
            for m in q:
                if m[3]=='all' or m[2]=='past_q':print(*m)
    save('line_tests.csv','reading subset hand comparisons sheets sh_first q_first q_correct early_both early_sh_late_q late_sh_early_q late_both low high fisher_nominal',z)
    save('position.csv','reading baseline model hand pairs weight gain_bits lo hi sheets positive_sheets',r)
    save('odds.csv','reading model test_hand training_odds',cfs)
if __name__=='__main__':run()
