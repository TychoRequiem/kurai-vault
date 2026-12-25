"""floating test in one go: take the PARTDUMP2/MESHDUMP2 outputs from the transcript, match meshes, make shells, run shells.js. Result: float_out.txt"""
import json,re,glob,os,subprocess,shutil,sys
W=r'C:\Users\matvo\AppData\Local\Temp\claude\s\295178654616\scratchpad\sand'; C=r'C:\Users\matvo\Documents\Claude Game\world-art\sand\check'; T=r'C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18'
P={};mesh=None;mt=0;GR={}
for f in glob.glob(T+r'\tool-results\toolu_*.txt'):
    s=open(f,encoding='utf8',errors='replace').read(20); 
    if s.startswith('MESHDUMP2') and os.path.getmtime(f)>mt: mt=os.path.getmtime(f); mesh='\n'.join(x for x in open(f,encoding='utf8').read().split('\n') if x[:1]!='~' and x)+'\n'
    q=re.match(r'GROUNDDUMP (\w)',s)
    if q and os.path.getmtime(f)>GR.get(q[1],(0,))[0]: GR[q[1]]=(os.path.getmtime(f),f)
    m=re.match(r'\W*PARTDUMP2 (\d)',s)
    if m:
        k=int(m[1]); 
        if k not in P or os.path.getmtime(f)>P[k][0]: P[k]=(os.path.getmtime(f),open(f,encoding='utf8').read())
def walk(o):
    if isinstance(o,str): yield o
    elif isinstance(o,list):
        for x in o: yield from walk(x)
    elif isinstance(o,dict):
        for x in o.values(): yield from walk(x)
last={}
for l in open(T+r'\subagents\agent-a59cf686d13c8d4cc.jsonl',encoding='utf8'):
    if 'PARTDUMP2' not in l and 'MESHDUMP2' not in l: continue
    for s in walk(json.loads(l)):
        m=re.match(r'PARTDUMP2 (\d)\n',s)
        if m and '#chunks' in s: last[int(m[1])]=s
for k,s in last.items(): P.setdefault(k,(0,s))
for k,(a,f) in GR.items(): open(W+f'\\g_{k}.txt','w',encoding='utf8').write('\n'.join(x for x in open(f,encoding='utf8').read().split('\n')[1:] if x and x[0]!='~'))
print('ground',sorted(GR))
for f in glob.glob(W+r'\parts_*.txt'): os.remove(f)
for k,(t,s) in P.items(): open(W+f'\\parts_{k}.txt','w',encoding='utf8').write('\n'.join(x for x in s.split('\n') if x.count('|')>=11))
open(W+r'\meshes.txt','w',encoding='utf8').write('\n'.join(mesh.split('\n')[1:]))
print('chunks',sorted(P),'meshes',mesh.count('\n'))
for f in ('glb.py','prep.py','shells.js'): shutil.copy(C+'\\'+f,W)
out=open(W+r'\float_out.txt','w',encoding='utf8')
for cmd in ([sys.executable,W+r'\glb.py'],[sys.executable,W+r'\prep.py',W],['node','--max-old-space-size=1500',W+r'\shells.js',W]):
    r=subprocess.run(cmd,capture_output=True,text=True,encoding='utf8',errors='replace'); out.write('== '+os.path.basename(cmd[-1] if cmd[0]!='node' else 'shells')+f' exit {r.returncode}\n'+r.stdout[-6000:]+r.stderr[-1500:]+'\n'); out.flush()
    if r.returncode: sys.exit(1)