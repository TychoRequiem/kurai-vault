import json,sys,re
for l in open(sys.argv[1],encoding='utf8'):
    try: d=json.loads(l)
    except: continue
    c=d.get('message',{}).get('content')
    if isinstance(c,list):
        for b in c:
            if b.get('type')=='tool_use':
                t=b['input'].get('command','') or b['input'].get('code','') or b['input'].get('body','')
                if re.search(r'python land\.py|rock\.glb|python rocks3|,"rock"',t) and 'jsonl' not in t:
                    i=re.search(r'python land\.py|rock\.glb|python rocks3|,"rock"',t).start(); print(d['timestamp'][11:19],repr(t[max(0,i-200):i+300])); print()
