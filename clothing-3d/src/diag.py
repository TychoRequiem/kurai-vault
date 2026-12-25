import subprocess,sys,re
S=r"C:\Users\matvo\tools\sculta\bin\sculta.exe"; f=sys.argv[1]
r=subprocess.run([S,'eval','--scene','--no-strict','--json',f],capture_output=True,text=True);o=r.stdout+r.stderr
r2=subprocess.run([S,'eval','--scene','--no-strict',f],capture_output=True,text=True);o2=(r2.stdout+r2.stderr).splitlines()
for l in o2:
    if ('WT=' in l and ('WT=ok' not in l or 'NM=0' not in l)) or re.search(r'invalid|fail|self|reject',l,re.I):print(l[:260])
print(r2.returncode,o2[-1][:300])
