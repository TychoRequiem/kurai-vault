"""python agent_check.py : one line per running agent (last step, minutes ago, last action). Read-only."""
import json,glob,os,time,re,subprocess
R=os.path.expanduser(r'~\.claude\projects\C--Users-matvo-Documents-Claude-Game')
B=open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'WORKBOARD.md'),encoding='utf8').read()
for name,i in re.findall(r'^\| ([^|]+?) \| `(a[0-9a-f]{16})`',B,re.M):
    p=glob.glob(R+rf'\**\*{i}*.jsonl',recursive=True)
    if not p: print(i,'no log'); continue
    p=p[0]; age=(time.time()-os.path.getmtime(p))/60; f=open(p,'rb'); f.seek(0,2); n=f.tell(); f.seek(max(0,n-400000)); last=''; say=''
    for l in f.read().decode('utf8','ignore').split('\n'):
        try: d=json.loads(l)
        except Exception: continue
        m=d.get('message') or {}
        for x in (m.get('content') if isinstance(m.get('content'),list) else []) or []:
            if x.get('type')=='tool_use': last=x['name'].split('__')[-1]+' '+str(x['input'].get('description') or x['input'].get('capture_id') or x['input'].get('file_path') or '')[-60:]
            if x.get('type')=='text' and m.get('role')=='assistant' and x['text'].strip(): say=x['text'].strip().replace('\n',' ')[:140]
    print(f"{name[:34]:34} {age:5.1f} min ago | {last} | {say}")