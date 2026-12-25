"""newest PARTDUMP3/MESHDUMP3 results (tool-results of this session) -> world data W/inst.json etc. usage: python load3.py"""
import re,glob,os,subprocess,sys,shutil
W=r'C:\Users\matvo\AppData\Local\Temp\claude\s\295178654616\scratchpad\sand'; C=os.path.dirname(os.path.abspath(__file__))
T=r'C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results'
P={};M=(0,None)
for f in glob.glob(T+r'\toolu_*.txt'):
    s=open(f,encoding='utf8',errors='replace').read(30); t=os.path.getmtime(f); m=re.match(r'PARTDUMP3 (\d+) of (\d+)',s)
    if m and t>P.get(int(m[1]),(0,))[0]: P[int(m[1])]=(t,f,int(m[2]))
    if s.startswith('MESHDUMP3') and t>M[0]: M=(t,f)
n=max(P.items(),key=lambda k:k[1][0])[1][2]
for f in glob.glob(W+r'\parts_*.txt'): os.remove(f)
for k in range(1,n+1): open(W+f'\\parts_{k}.txt','w',encoding='utf8').write('\n'.join(x for x in open(P[k][1],encoding='utf8').read().split('\n') if x.count('|')>=11))
open(W+r'\meshes.txt','w',encoding='utf8').write('\n'.join(x for x in open(M[1],encoding='utf8').read().split('\n')[1:] if x and x[0]!='~'))
for f in ('glb.py','prep.py'): shutil.copy(C+'\\'+f,W)
for c in ([sys.executable,W+r'\glb.py'],[sys.executable,W+r'\prep.py',W]):
    r=subprocess.run(c,capture_output=True,text=True,encoding='utf8',errors='replace'); print(r.stdout[-1500:],r.stderr[-800:])
