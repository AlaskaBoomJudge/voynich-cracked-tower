"""The competing next openings q and l/r. Keep spacing, role and paragraph checks separate."""
from direction import *
def branch(w):
    P={a.line for a in w if a.role=='open'}
    L=Counter(a.line for a in w)
    for i in frames(w,1):
        a,b=w[i:i+2]
        yield i,a,b,a.line in P,int(4*(a.j-1)/L[a.line])
def cases(data,mode,ctrl,hand):
    for i,a,b,f,progress in data:
        if hand!='all' and a.hand!=hand:continue
        x=b.text;h=units(x)[0];t=units(core(x))[0]
        if mode=='rl_noq' and h=='q':continue
        if mode=='q_rl' and h not in ('q','r','l'):continue
        if mode=='qok_lk' and not x.startswith(('qok','lk')):continue
        if mode=='qot_lt' and not x.startswith(('qot','lt')):continue
        if mode=='qok_ok' and not x.startswith(('qok','ok')):continue
        if mode=='qok_k' and not x.startswith(('qok','k')):continue
        if mode=='rl_long' and nunit(x)==1:continue
        hit=(t in ('f','p') if mode=='pf' else h in ('r','l') if mode.startswith('rl') else h==mode if mode in ('r','l','s') else h=='q')
        g=(a.page,a.text[2:],a.role,b.role)
        if ctrl=='paragraph':g+=(f,)
        if ctrl=='progress':g+=(f,progress)
        if ctrl=='same_position':g=(a.page,a.text[2:],b.j,f)
        if ctrl=='row':g=(a.line,a.text[2:])
        if ctrl.startswith('body'):
            # qok vs lk, qot vs lt, qok vs ok, qok vs k.
            rest=x[2:] if h=='q' else x if mode=='qok_k' else x[1:]
            g=({'body_page':a.page,'body_hand':a.hand,'body_sheet':a.sheet,'body_section':meta[a.page]['group']}[ctrl],a.text[2:],rest)
        yield g,a.sheet,int(a.text.startswith('sh')),int(hit)
def run():
    out=[];both=[]
    for c,j in readings:
        w=stream(c,j);data=list(branch(w));label=name(c,j)
        for mode in ['q','r','l','s','rl','rl_long','rl_noq','pf','q_rl','qok_lk','qot_lt','qok_ok','qok_k']:
            controls=['strict','paragraph','progress','same_position','row']
            if mode.startswith('qo'):controls+=['body_hand','body_section','body_sheet','body_page']
            for ctrl in controls:
                for h in ['all']+(list('12345') if ctrl in ('strict','body_hand') and mode in ('rl','qok_lk','q_rl') else []):
                    z=[label,mode,ctrl,h,*profile(cases(data,mode,ctrl,h))]
                    out.append(z)
                    if label=='ZL' and (mode in ('rl','pf','q','rl_noq','q_rl','qok_lk') and h=='all'):print(*z)
        g=defaultdict(list)
        for i,a,b,f,r in data:
            x=b.text
            if x.startswith(('qok','lk')):
                g[a.page,a.text[2:],x.removeprefix('qo') if x[0]=='q' else x[1:]].append(i)
        for k,v in g.items():
            for i,r in itertools.combinations(v,2):
                a,b=w[i:i+2];d,e=w[r:r+2]
                if a.text==d.text or b.text==e.text:continue
                both.append([label,a.hand,a.where(),a.text,b.text,d.where(),d.text,e.text,a.text.startswith('sh')==b.text.startswith('q')])
    save('switches.csv','reading outcome control hand '+head,out)
    save('twins.csv','reading hand at1 source1 target1 at2 source2 target2 q_after_sh',both)
if __name__=='__main__':run()
