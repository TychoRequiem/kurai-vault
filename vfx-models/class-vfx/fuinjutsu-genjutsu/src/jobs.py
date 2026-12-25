import subprocess,sys
# run several jobs inside one queue slot: args separated by "+"
B=r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"; S=r"C:\Users\matvo\Documents\Claude Game\vfx-models\class-vfx\fuinjutsu-genjutsu\src"
for j in " ".join(sys.argv[1:]).split("+"):
    k=j.split(); p=subprocess.run([B,"-b","--python",S+"\\"+k[0]+".py","--","out="+S+"\\out\\"+k[1]]+k[2:],capture_output=True,text=True)
    print(k[1],[l for l in (p.stdout+p.stderr).splitlines() if any(w in l for w in("RENDERED","Error","error","line "))][-8:],flush=True)
