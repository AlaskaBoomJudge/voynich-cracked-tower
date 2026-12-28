"""Everything the five readers were given, opened, wrote. python logs.py LOGDIR"""
import json,sys
for a in 'a0c4ff1da94d99836 a7bb903f937328c37 a0da74c5ba1279953 aa97e57d63e55595e aec32a82996e33352'.split():
    print('#'*20,a)
    for l in open(f'{sys.argv[1]}/agent-{a}.jsonl',encoding='utf8'):
        d=json.loads(l);m=d.get('message') or {};c=m.get('content');t=d.get('timestamp','')[11:19]
        if d.get('type')=='attachment' or m.get('role')=='system': continue
        if d.get('type')=='attachment': print(t,'ATT',json.dumps(d['attachment'])[:1500]);continue
        if isinstance(c,str):print(t,m.get('role'),'STR',c[:5000]);continue
        for b in c or []:
            if b.get('type')=='text':print(t,m.get('role'),'TEXT',b['text'][:6000])
            elif b.get('type')=='thinking':print(t,'THINK',b['thinking'][:3000])
            elif b.get('type')=='tool_use':print(t,'TOOL',json.dumps(b['input'])[:9000])
            elif b.get('type')=='tool_result':
                x=b['content'];print(t,'RES',(x if isinstance(x,str) else ' '.join(y.get('text','<img>') for y in x))[:300])
