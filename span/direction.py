"""Compare initial sh with ch on otherwise equal spellings. No labels for sound or meaning."""
from material import *
def profile(cells):
    # rows contain group, sheet, sh flag, q flag. Within-group centering.
    bins=defaultdict(Counter);raw=Counter()
    for group,sheet,x,y in cells:
        bins[group][sheet,x,y]+=1
        raw[x,y]+=1
    z=defaultdict(lambda:np.zeros(2))
    n=m=o=0;ex=var=up=down=0.;active=0
    for cnt in bins.values():
        N=sum(cnt.values());S=sum(v for (s,x,y),v in cnt.items() if x)
        Q=sum(v for (s,x,y),v in cnt.items() if y)
        if S==0 or S==N or Q==0 or Q==N:continue
        active+=1
        a=sum(v for (s,x,y),v in cnt.items() if x and y)
        n+=N;m+=S;o+=a;ex+=S*Q/N
        var+=S*Q*(N-Q)*(N-S)/N**2/(N-1)
        up+=a*(N-S-Q+a)/N;down+=(S-a)*(Q-a)/N
        for (s,x,y),v in cnt.items():
            z[s]+=np.array([v*(x-S/N)*(y-Q/N),v*(x-S/N)**2])
    # Pool the risk differences among informative groups. Selection on both margins
    # means this effect size is conditional on both outcomes being present.
    diff=lo=hi=''
    if z:
        u,v=np.array(list(z.values())).T
        diff=round(u.sum()/v.sum(),5)
        if len(u)>=4:
            ix=np.random.default_rng(2317).integers(len(u),size=(1999,len(u)))
            lo,hi=np.quantile(u[ix].sum(1)/v[ix].sum(1),[.025,.975]).round(5)
    return [raw[1,1],raw[1,1]+raw[1,0],raw[0,1],raw[0,1]+raw[0,0],
        active,n,m,o,round(ex,4),round(var**.5,4),round(up/down,4) if down else '',len(z),diff,lo,hi]
head='sh_hits sh_n ch_hits ch_n informative_groups informative_n informative_sh observed_sh expected_sh sd mh_odds active_sheets difference lo hi'
def starts(t):return t.startswith(('sh','ch'))
def frames(w,k,mode='free'):
    for i,a in enumerate(w):
        if not starts(a.text) or not 0<=i+k<len(w):continue
        b=w[i+k]
        if mode in ('gap','wrap'):
            if k!=1 or b.before!=mode:continue
        elif a.segment!=b.segment:continue
        if mode=='shared' and (i<2 or i+2>=len(w) or w[i-2].segment!=a.segment or w[i+2].segment!=a.segment):continue
        yield i
def temporal(w,k,mode,control,d=None,hand='all',panel='all'):
    for i in frames(w,k,mode):
        a,b=w[i],w[i+k]
        if hand!='all' and a.hand!=hand:continue
        x=a.text;y=b.text;tail=x[2:]
        if panel in ('slr','y') and x[-1] not in panel:continue
        if panel=='other' and x[-1] in 'slry':continue
        if panel=='no_common' and tail in ('edy','eedy'):continue
        if panel=='interior' and (a.role!='inside' or b.role!='inside'):continue
        if control in ('width','near','boxes','image'):
            if i not in d:continue
        if control in ('prev','pre_end') and a.before!='plain':continue
        g=(a.page,tail,a.role,b.role)
        if mode=='shared':g=(a.page,tail,a.role,w[i+1].role)
        if control=='hand':g=(a.hand,tail,a.role,b.role)
        if control=='width':g+= (d[i].w,)
        if control=='near':g+= (round(d[i].width*5),)
        if control=='ordinal':g=(a.page,tail,a.j,b.role)
        if control=='line':g=(a.line,tail)
        if control=='prev':g=(a.hand,tail,w[i-1].text)
        if control=='pre_end':g+= (units(w[i-1].text)[-1],)
        yield g,a.sheet,int(x.startswith('sh')),int(y.startswith('q'))
def direction(c,j):
    w=stream(c,j)
    for k in [*range(-5,0),*range(1,6)]:
        for mode in ['free']+(['shared'] if abs(k)<=2 else []):
            yield [name(c,j),k,mode,'page','all','all',*profile(temporal(w,k,mode,'page'))]
    for mode in ['gap','wrap']:
        for control in ['page','hand']:
            yield [name(c,j),1,mode,control,'all','all',*profile(temporal(w,1,mode,control))]
    for ctrl in ['page','width','near','boxes','line','ordinal','pre_end','prev']:
        d=boxes(c,j) if ctrl in ('width','near','boxes') else None
        if d:d={i:v for i,v in d.items() if v.paired}
        for h in ['all']+(list('12345') if ctrl=='page' else []):
            for sub in ['all']+(['slr','y','other','no_common','interior'] if h=='all' and ctrl=='page' else []):
                if h=='all' and ctrl=='page' and sub=='all':continue
                yield [name(c,j),1,'free',ctrl,h,sub,*profile(temporal(w,1,'free',ctrl,d,h,sub))]
    if c=='ZL' and j:yield [name(c,j),1,'free','image','all','all',*profile(temporal(w,1,'free','image',pixel()))]
def examples():
    w=stream();d=boxes();gs=defaultdict(list);rows=[]
    for i in frames(w,1):
        a,b=w[i:i+2];gs[a.page,a.text[2:],a.role,b.role].append(i)
    for key,ix in gs.items():
        for i,j in itertools.product(ix,repeat=2):
            a,b=w[i:i+2];u,v=w[j:j+2]
            if not a.text.startswith('sh') or not u.text.startswith('ch'):continue
            if b.text.startswith('q')==v.text.startswith('q'):continue
            eq=core(b.text)==core(v.text)
            same=a.line==u.line
            width=i in d and j in d and d[i].paired and d[j].paired and d[i].w==d[j].w
            if same or eq or width:
                rows.append([a.hand,a.where(),a.text,b.text,u.where(),u.text,v.text,'sh' if b.text.startswith('q') else 'ch',same,abs(i-j)==1,eq,width])
    save('examples.csv','hand sh_location sh_word sh_next ch_location ch_word ch_next q_after same_line overlap same_core same_width',rows)
def run():
    rows=[]
    for c,j in readings:
        z=list(direction(c,j));rows.extend(z)
        for r in z:
            if r[0]=='ZL' or (r[1:6]==[1,'free','page','all','all']):print(*r)
    save('direction.csv','reading offset window control hand panel '+head,rows);examples()
if __name__=='__main__':run()
