import re
D=r'C:\Users\matvo\Documents\Claude Game\vfx-models\class-vfx\round2a-src'+'\\'
o=open(D+'../round1-src/buildmd.py',encoding='utf-8').read(); s=open(D+'buildmd.py',encoding='utf-8').read()
L=[l for l in o.split("\n") if l.startswith("hexs")]; print(L)
k=s.index("def "); s=s[:k]+"\n".join(L)+"\n"+s[k:] if L else s; open(D+'buildmd.py','w',encoding='utf-8').write(s)
# a lock that vanished in between gives the date 1601: never take that for an old lock
p=D+'r.ps1'; s=open(p,encoding='utf-8').read(); a="if ($old -and ((Get-Date)"; assert a in s; open(p,'w',encoding='utf-8').write(s.replace(a,"if ($old -and $old.LastWriteTime.Year -gt 2000 -and ((Get-Date)"))
c=D+'../CLASS-SKILLS.md'; s=open(c,encoding='utf-8').read(); s,n=re.subn(r"(\| Counter \| )Bell Body( \|.*\| )to do \|",r"\1**Bell Body**\2**film done (2a), waits for the owner** |",s); print("row",n); open(c,'w',encoding='utf-8').write(s)
