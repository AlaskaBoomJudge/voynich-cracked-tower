"""Which files did each helper of this run open? Reads the tool calls in the agent logs. python logs.py WORKFLOW_DIR"""
import sys,json,glob,re,os,collections
for f in sorted(glob.glob(sys.argv[1]+'/agent-*.jsonl')):
    first=None;calls=[];img=collections.Counter();t=[]
    for l in open(f,encoding='utf8'):
        r=json.loads(l);t.append(r.get('timestamp') or '')
        c=(r.get('message') or {}).get('content')
        if first is None and r.get('type')=='user':first=c if isinstance(c,str) else ' '.join(x.get('text','') for x in c if isinstance(x,dict))
        if isinstance(c,list):
            for x in c:
                if x.get('type')=='tool_use':
                    i=x['input'];p=i.get('file_path','').replace('\\','/')
                    if x['name']=='Read' and '/redraw/decks/' in p:img[p.split('/redraw/decks/')[1].split('/')[0]]+=1;img['different']=len({*calls_p,p}) if (calls_p.add(p) or 1) else 0
                    else:calls.append((x['name'],json.dumps(i,ensure_ascii=False)[:int(sys.argv[2]) if len(sys.argv)>2 else 300]))
        if not t[:-1]:calls_p=set()
    m=re.findall(r'redraw/decks/(\w+)|answers/(\w+\.json)',first or '')
    print('\n==',os.path.basename(f),'| named in task:',sorted({a or b for a,b in m}),'| pictures opened:',dict(img),'|',min(x for x in t if x)[11:19],'to',max(t)[11:19])
    if sum(img.values())<400 and len(calls)<25:
        for c in calls:print('  ',*c)
    else:print('  ',len(calls),'other calls')
