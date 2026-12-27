"""After seeing test 4 pass: can something other than the drawing explain it? No pass marks here."""
from score import *
from PIL import Image
def feats(d):
    """simple traits of the pictures the helpers saw: widths, stroke thickness, ink, broken pieces, gray depth, and code number / file size as a leak check"""
    F=np.full((21,2,8),np.nan);W=F.copy()[...,:2]
    for n,v in KEY[d].items():
        for c,x in v['codes'].items():
            f=f'{H}/decks/{d}/{n}/{c}.png';a=np.asarray(Image.open(f).convert('L'),float);on=a<200;i=np.where(KS==x['sheet'])[0][0];h='XY'.index(c[0])
            per=sum((on&~np.roll(on,s,k)).sum() for k in(0,1) for s in(1,-1))*np.pi/4;l,m=nd.label(on,np.ones((3,3)));sz=np.bincount(l.ravel())[1:]
            hh,ww=on.shape;box=ww/hh;big=nd.binary_opening(on,iterations=3).sum()/on.sum()
            F[i,h]=[np.log(box),2*on.sum()/per,np.log(on.mean()),np.log((sz>15).sum()),a[on].mean(),np.log(sz.max()/on.sum()),big,np.log(per/hh)];W[i,h]=[int(c[1:]),np.log(os.path.getsize(f))]
    return F,W
z2=lambda F:zs(F.reshape(42,-1)).reshape(21,2,-1)
if __name__=='__main__':
    say('CHECKS AFTER THE RESULT (not planned, no pass mark)\n'+HEAD);M=json.load(open(H+'/measures.json'));tl={k:tab(leafv(grid(M,k))) for k in('skin','paint','line','write')}
    v=lambda x:np.nan if x.strip()=='?' else float(x)
    for d in('gray','color'):
        J=[json.load(open(f'{A}/{d}_{i}.json')) for i in(1,2)];T=[]
        for b in 'ABCDEFG':
            ix=np.where(BKL==b)[0];n,cs=next((n,q['codes']) for n,q in KEY[d].items() if q['booklet']==b);c={(x['sheet'],k[0]):k for k,x in cs.items()}
            T.append((ix,np.mean([(rankdata(t).reshape(t.shape)-1)/(t.size-1) for t in([[j[n][f"{c[KS[i],'X']}|{c[KS[k],'Y']}"] for k in ix] for i in ix] for j in J) for t in[np.array(t,float)]],0)))
        F,W=feats(d);FT=[tab(z2(F[...,[j]])) for j in range(F.shape[-1])];cd=tab(z2(W[...,[0]]));fs=tab(z2(W[...,[1]]))
        line(f'{d}: helpers',T);line('  code numbers alone',cd);line('  file size alone',fs);line('  8 plain picture traits alone',tab(z2(F)))
        for j,q in enumerate('shape,thickness,ink,pieces,depth,biggest piece,solid spots,line length'.split(',')):
            a=ex(FT[j]);say(f"    {q}: diff {a['diff']:.2f} p {a['p']:.3f}, goes with the helpers {cc(T,FT[j]):.2f}")
        line('  helpers, 8 picture traits out',resid(T,FT));line('  helpers, skin paint line writing out',resid(T,list(tl.values())));line('  helpers, all of these out',resid(T,FT+list(tl.values())))
        AL=[r for ix,t in T for i,r in zip(ix,t)]
        say('  true pairs, share of the 0-1 rank scale:',' '.join(f"{KS[i]} {t[k,k]:.2f}" for ix,t in T for k,i in enumerate(ix)))
        # weak spots: false pairs scoring highest, with distance
        near=[];
        for ix,t in T:
            for a_ in range(len(ix)):
                for b_ in range(len(ix)):
                    if a_!=b_:near.append((t[a_,b_],f"f{FOL[ix[a_],0]}/f{FOL[ix[b_],1]}"))
        say('  best false pairs:',', '.join(f'{n} {x:.2f}' for x,n in sorted(near)[::-1][:6]))
    open(H+'/score_check.txt','w',encoding='utf8').write('\n'.join(out)+'\n')
