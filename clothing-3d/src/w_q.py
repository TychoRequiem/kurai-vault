import subprocess,sys,os,re
B=r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe";d=os.path.dirname(os.path.abspath(__file__));Q=os.path.join(d,'..','..','vfx-models','render-queue','gpu_run.py')
r=subprocess.run([sys.executable,Q,'clothing',B,'-b','--python',os.path.join(d,'w_bake.py'),'--']+sys.argv[1:],capture_output=True,text=True,errors='replace');o=(r.stdout+r.stderr).splitlines()
print('\n'.join(l[:1500] for l in o if re.match(r'(UV|DONE|SHOT|COMPOSE|Traceback|  File|\w*Error|cpu)',l) or 'rror' in l)[-5000:],r.returncode)
