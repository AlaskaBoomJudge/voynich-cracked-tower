"""Last words of each matching helper and the task it was given; read only. arg: log folder"""
import json,sys
for a in('a9f2743b881891d10','a62539dd62f2c4d2d','a683cfe2846266f4b','ab154c08a5308e5f0'):
    U=[];T=[]
    for l in open(f'{sys.argv[1]}/agent-{a}.jsonl',encoding='utf8'):
        o=json.loads(l);m=o.get('message') or {};c=m.get('content');c=[dict(type='text',text=c)] if isinstance(c,str) else c or []
        for q in c:
            if q.get('type')=='text':(U if m.get('role')=='user' else T).append(q['text'])
    print('\n####',a)
    if a[1]=='9':print('TASK',[u[:2600] for u in U if 'likeness' in u.lower() or 'score' in u.lower()][:1])
    print('LAST',T[-1][:2600])
