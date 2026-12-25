"""Where does the initial sh association reach? Decompose tall starts and spelling choices."""
from direction import *
def contacts(w):
    for i in frames(w,1):
        a,b=w[i:i+2];u=core(b.text);h=units(u)[0]
        yield a,b,u,h,int(a.text.startswith('sh')),int(b.text.startswith('q'))
def choices(pairs,response,control):
    for a,b,u,h,x,q in pairs:
        if response=='q|o' and not b.text.startswith(('o','qo')):continue
        if response=='q|other_o' and (h in ('k','t','f','p') or not b.text.startswith(('o','qo'))):continue
        if response in ('q|k','q|t') and h!=response[-1]:continue
        if response=='q|tall' and h not in ('k','t','p','f'):continue
        if response=='q|ok' and not b.text.startswith(('ok','qok')):continue
        if response=='q|k_bare' and not b.text.startswith(('k','qok')):continue
        if response=='q|k_noy' and not b.text.startswith(('k','qok','ok')):continue
        y=int(h in ('k','t','p','f')) if response=='tall' else int(h==response) if response in ('k','t') else int(b.text.startswith('qok')) if response=='qok' else q
        target=b.text.removeprefix('q') if response in ('q|o','q|other_o','q|ok') else u
        tail=a.text[2:]
        key={
            'strict':(a.page,tail,a.role,b.role),
            'ordinal':(a.page,tail,b.j),
            'simple':(a.page,tail),
            'same_hand':(a.hand,tail,target),
            'same_group':(meta[a.page]['group'],tail,target),
            'same_sheet':(a.sheet,tail,target),
            'same_page':(a.page,tail,target),
            'target_end':(a.page,a.text[-1],target),
            'target_suffix':(a.hand,units(a.text)[-2:],target),
            'both_role':(a.hand,tail,target,a.role,b.role),
            'both_head':(a.page,tail,h)
        }[control]
        yield key,a.sheet,x,y
def run():
    rows=[]
    for c,j in readings:
        p=list(contacts(stream(c,j)))
        for resp in ['q','tall','k','t','qok','q|o','q|other_o','q|tall','q|k','q|t','q|ok','q|k_bare','q|k_noy']:
            for ctrl in ['strict','ordinal','simple']+(['same_hand','same_group','same_sheet','same_page','target_end','target_suffix','both_role','both_head'] if resp.startswith('q|') else []):
                for h in ['all']+(list('12345') if c=='ZL' and not j and ctrl in ('strict','same_hand') and resp in ('q|k','qok','tall','k') else []):
                    t=p if h=='all' else [r for r in p if r[0].hand==h]
                    row=[name(c,j),resp,ctrl,h,*profile(choices(t,resp,ctrl))]
                    rows.append(row)
                    if c=='ZL' and not j and (ctrl=='strict' and h=='all' or resp=='q|k' and (h=='all' or ctrl=='same_hand')):print(*row)
    save('families.csv','reading response control hand '+head,rows)
if __name__=='__main__':run()
