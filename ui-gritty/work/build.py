"""BUILD.md = build_head.md + elements.md (HUD rows not repeated)"""
import re,os
R='C:/Users/matvo/Documents/Claude Game/ui-gritty/'
e=open(R+'work/elements.md',encoding='utf-8').read().strip()
secs=re.split(r'\n(?=### )',e);hud=set(secs[0].split('\n')[1:]);out=[]
for i,s in enumerate(secs):
    L=[l for l in s.split('\n') if l]
    if i:
        k=[l for l in L[1:] if l not in hud]
        if len(L)-1-len(k)>=10:k.insert(0,'- The 01 HUD, plus:')
        L=[L[0]]+k
    out.append('\n'.join(L))
t=open(R+'work/build_head.md',encoding='utf-8-sig').read().rstrip()+'\n\n'+'\n\n'.join(out)+'\n'
open(R+'BUILD.md','w',encoding='utf-8').write(t);print(len(t.split('\n')),'lines',len(t)//1024,'KB')
used=set(re.findall(r'^- (?:Image|Slice|Bar) `[^`]*` (\w+)',e,re.M));have={f[:-4] for f in os.listdir(R+'assets')}
print('missing',used-have,'| not in mockups',sorted(have-used));print(len(have),'textures')
