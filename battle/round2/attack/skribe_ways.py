"""The skribe treated better, or worse, than in the battle.  skribe_ways.py gaps|shake
 gaps : drawing gaps put back into his learning text and layout (the battle files do not mark them), so that his gap rule works
 shake: his hand-set numbers each multiplied by a random factor (spread 30%), another set for every text. If his score depended on fine settings that saw judged pages, it should drop."""
from cfg import *; import gen_out as GO
sys.path.insert(0,str(R2/"adapters/skribe")); import prepare
def gapmap():
    M=defaultdict(list)
    for x in (ROOT/"data/raw/zl/ZL3b-n.txt").read_text(encoding="utf8").splitlines():
        q=re.match(r"<(f\w+)\.\w+,.P\w*>\s+(.*)",x)
        if not q: continue
        t=re.sub(r"<!.*?>|<%>|<\$>","",q[2]); t=t.replace("<->","#").replace("<~>","."); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); g=[];cur=False
        for p in re.split(r"([.,#])",t):
            if p=="#": cur=True
            elif p in("",".",","): continue
            else: g.append((re.sub(r"[{}'?]","",p),cur)); cur=False
        if g: M[q[1]].append(g)
    return M
GM=gapmap(); ST=Counter()
def withgaps(L):
    """battle line -> the raw line of the same page with the same words, in order"""
    at=Counter()
    for l in L:
        raw=GM[l["page"]]; ws=[re.sub(r"[{}'?]","",w) for w in l["ws"]]; ST["lines"]+=1
        for j in range(at[l["page"]],len(raw)):
            r=raw[j]; it=iter(r); gb=[]; ok=True; pend=False
            for w in ws:
                pend=False
                for x,g in it:
                    pend|=g
                    if x==w: break
                else: ok=False; break
                gb.append(pend)
            if ok and len(r)-len(ws)<=2: l["gb"]=gb; at[l["page"]]=j+1; ST["matched"]+=1; ST["gaps"]+=sum(gb); break
    return L
if __name__=="__main__":
    if sys.argv[1]=="gaps":
        C={r:withgaps(prepare.read(W/f"give/{r}.learn.txt",prepare.META[r[0]])) for r in RS}; print("learning lines",dict(ST)); ST.clear(); Lay={}
        for r in RS:
            real=withgaps(prepare.read(W/f"give/{ {'A1':'A2','A2':'A1','B1':'B2','B2':'B1'}[r]}.learn.txt",prepare.META[r[0]],words=False))
            for l in real: l["ws"]=["x"]*len(l["ws"])
            p=W/f"gaplay_{r}.json"; p.write_text(json.dumps(real)); Lay[r]=p
        print("layout lines",dict(ST)); GO.skribe_all(5000,16,"_gaps",C,Lay)
    else:
        num=dict(r_copy=.22,r_mod=.45,tau=4.,vert_bonus=2.,first_copy=.1,p_pf=.42,sigma_style=.3,sigma_line=.25,rho_line=.6,sigma_len=.6,rej_2gall=.35,rej_ei=.25,declose_p=.55,adj_boost=.5,avoid_scale=1.2,pf_back=.75,sigma_e=.45,par_scale=.75,sigma_g0_pg=.4,sigma_g0_line=.7,g0_mu=.35,pf_a=.5,fl_t=.3,fl_sh=.6,fl_rare=.7,fl_e=-.2,pf_f=.4,ll_q=-.5,ll_ch=.3,ld_bench=.4,ld_e=.37,ld_o=.25,ld_d=1.05,sheet_k=2.,sigma_tau=.25,ff_beta=.25,ff_gamma=.25)
        g=random.Random(4); prob={"r_copy","r_mod","first_copy","p_pf","rho_line","rej_2gall","rej_ei","declose_p","pf_back","pf_a","pf_f"}; P=[]
        for _ in range(16): P.append({k:(min(.98,v*math.exp(g.gauss(0,.3))) if k in prob else v*math.exp(g.gauss(0,.3))) for k,v in num.items()}|{"famrep":{f:v*math.exp(g.gauss(0,.3)) for f,v in {'banc+o+l/r':3.2,'gallows+e+dy/y':1.5,'altres':0.8,'banc+e+y/dy':0.55,'-aiin/-ain':0.8}.items()}})
        f=W/"shake.json"; f.write_text(json.dumps(P)); GO.par([(GO.PY+[str(HERE/"sk_run.py"),str(W/f"sk_{r}"),str(W/f"give/{r}.layout.txt"),str(FILE("skribe_shake",r)),"5000","16",str(f)],{}) for r in RS])
