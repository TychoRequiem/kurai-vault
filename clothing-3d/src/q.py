import subprocess,sys,os
B=r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe";Q=r"C:\Users\matvo\Documents\Claude Game\vfx-models\render-queue\gpu_run.py"
d=os.path.dirname(os.path.abspath(__file__))
r=subprocess.run([sys.executable,Q,'clothing',B,'-b','--python',os.path.join(d,sys.argv[1]),'--']+sys.argv[2:],capture_output=True,text=True,errors='replace')
o=(r.stdout+r.stderr).splitlines();import re
print('\n'.join(l[:300] for l in o if re.match(r'(LP|UV|BAKED|DONE|SHOT|Traceback|  File|\w*Error|cpu)',l) or 'rror' in l)[-3500:],r.returncode)
