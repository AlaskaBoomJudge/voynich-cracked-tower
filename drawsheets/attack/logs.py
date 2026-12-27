"""Reader logs, read only: which files did each reader open, how, and did any call touch the key? arg: log folder"""
import json,sys,glob,re,collections
for f in sorted(glob.glob(sys.argv[1]+'/agent-*.jsonl')):
    C=[];first=None;imgs=0
    for l in open(f,encoding='utf8'):
        try:o=json.loads(l)
        except Exception:continue
        m=o.get('message') or {};c=m.get('content')
        if first is None and m.get('role')=='user':first=(c if isinstance(c,str) else json.dumps(c))
        if isinstance(c,list):
            for q in c:
                if q.get('type')=='tool_use':C.append((q['name'],json.dumps(q['input'])))
    kinds=collections.Counter(n for n,_ in C);R=[json.loads(i).get('file_path','') for n,i in C if n=='Read'];pics=[r for r in R if r.endswith('.png')]
    print('\n##',f[-24:],len(C),dict(kinds),'| pictures read',len(pics),'different',len(set(pics)))
    print('  key/pairing files named in calls:',[i[:160] for n,i in C if re.search(r'key|sheets\.json|FROZEN|measure|first\.csv|plant_traits',i) and n!='StructuredOutput'][:6])
    if len(pics)>10 and len(set(pics))>30:
        print('  other calls:',*[f'{n}: {i[:300]}' for n,i in C if not(n=='Read' and i.count('.png')) and n!='StructuredOutput'][:14],sep='\n    ')
        print('  order of first pictures:',[p[-11:] for p in pics[:14]])
