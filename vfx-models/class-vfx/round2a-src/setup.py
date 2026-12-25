"""once: copies the round 1 scripts and puts the skills of round 2a in"""
import re,os,shutil
H=os.path.dirname(os.path.abspath(__file__)); A=os.path.dirname(H)+"/round1-src/"; os.makedirs(H+"/out",exist_ok=True)
SK='dict(stair_of_air="taijutsu-kenjutsu",bell_body="taijutsu-kenjutsu",leaning_blade="taijutsu-kenjutsu",scabbard_home="taijutsu-kenjutsu",trade_bolt="ninjutsu-medical",breath_out="ninjutsu-medical",hanging_cut_b="taijutsu-kenjutsu")'
for f in("rkit.py","rtex.py","finish.py","sheet.py","check.py","buildmd.py","overview.py"):
    s=open(A+f,encoding="utf-8").read()
    s=re.sub(r"(?m)^SKILLS=dict\(.*\)$","SKILLS="+SK,s); s=re.sub(r"D=dict\(.*?\)","D="+SK,s) if f=="finish.py" else s
    if f=="rkit.py":
        # far=1: the camera of a player 60 studs away, to see whether lines still read
        s=s.replace('def main(sk,build,length,meshes=None):','FAR=False\ndef look(cam,eye,at,lens,roll=0):\n    if FAR: d=(Vector(eye)-Vector(at)).normalized(); eye=Vector(at)+d*(60/S); lens=14.4\n    from kit import look as L; L(cam,eye,at,lens,roll)\ndef main(sk,build,length,meshes=None):\n    global FAR')
        s=s.replace('a=args(); out=f"{ROOT}','a=args(); FAR=a.get("far")=="1"; out=f"{ROOT}')
    open(H+"/"+f,"w",encoding="utf-8").write(s)
