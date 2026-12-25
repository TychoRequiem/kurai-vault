D=r'C:\Users\matvo\Documents\Claude Game\vfx-models\class-vfx\round2a-src'+'\\'
def ed(f,L):
    s=open(D+f,encoding='utf-8').read()
    for a,b in L: assert a in s,(f,a); s=s.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(s)
ed('bell_body.py',[("armL=(-98,0,44),armR=(-112,0,-44)","armL=(-92,0,-52),armR=(-108,0,50)"),("armL=(24,-20,0),armR=(24,20,0)","armL=(10,-5,0),armR=(10,5,0)"),
("[(CRACK,(.95,.50,.15)),(CRACK+.25,BRZ),(END,BRZ_D)]","[(CRACK,(.60,.29,.085)),(CRACK+.25,(.36,.17,.055)),(END,(.28,.13,.045))]"),("color=(.34,.17,.06),tex","color=(.27,.13,.045),tex"),
("(.9+.45*k+sx,-7.0,2.05+sz),(.45+.40*k+sx*.5","(.8+.20*k+sx,-7.2,2.05+sz),(.42+.32*k+sx*.5")])
ed('paint.py',[("g=g_+.40*(fine-g_)","g=g_+.16*(fine-g_)"),("g=.42+.58*ss(g,.02,.98)*(1-.12*(1-rim)); g=g*(1-.22*ss(y,.62,.96))","g=.58+.42*ss(g,-.10,1.05)*(1-.12*(1-rim)); g=g*(1-.26*ss(y,.60,.96))")])
ed('c2b.py',[("COVER6=dict(root=(4,0,0),torso=(4,0,0),head=(-14,0,0),armL=(-158,0,18),armR=(-158,0,-18)","COVER6=dict(root=(4,0,0),torso=(4,0,0),head=(-14,0,0),armL=(-158,0,-18),armR=(-158,0,18)")])
ed('breath_out.py',[("armL=(-112,0,36),armR=(-112,0,-36)","armL=(-112,0,-36),armR=(-112,0,36)")])
ed('trade_bolt.py',[("armL=(-74,0,40),armR=(-74,0,-40)","armL=(-74,0,-40),armR=(-74,0,40)")])
ed('leaning_blade.py',[("armL=(-168,0,12),armR=(-168,0,-12)","armL=(-168,0,-22),armR=(-168,0,22)"),("armL=(-66,0,20),armR=(-66,0,-20)","armL=(-66,0,-34),armR=(-66,0,34)"),("armL=(-168,0,8),armR=(-168,0,-8)","armL=(-168,0,-20),armR=(-168,0,20)")])
open(D+'finish.py','w',encoding='utf-8').write('''"""python finish.py <skill> <file name> <peak frame>: film (15 fps rendered, real speed), sheet of 20 moments, peak, and a strip taken from the finished mp4 (out/strip.jpg)"""
import sys,os,glob,subprocess
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from rtex import SKILLS
sk,base,peak=sys.argv[1:4]; src=f"{H}/out/{sk}-full"; o=f"{H}/../{SKILLS[sk]}/{base}"; F=[f for f in sorted(glob.glob(src+"/*.png")) if int(os.path.basename(f)[:4])%2==0]
L=f"{H}/out/list.txt"; open(L,"w").write("".join(f"file '{f}'\\nduration 0.066667\\n" for f in F)+f"file '{F[-1]}'\\n"); r=subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",L,"-r","30","-c:v","libx264","-crf","16","-preset","slow","-pix_fmt","yuv420p","-movflags","+faststart",o+".mp4"],capture_output=True,text=True); print(len(F),"frames",r.stderr[-300:])
pk=f"{H}/out/{sk}-peak/{int(peak):04d}.png"; Image.open(pk if os.path.exists(pk) else f"{src}/{int(peak):04d}.png").convert("RGB").save(o+"-peak.jpg",quality=93)
def board(L,cols,w,out):
    h=int(w*L[0][1].height/L[0][1].width); W=Image.new("RGB",(cols*w,-(-len(L)//cols)*h))
    for i,(t,m) in enumerate(L): m=m.convert("RGB").resize((w,h),Image.LANCZOS); ImageDraw.Draw(m).text((6,4),t,fill=(255,255,255),stroke_width=1,stroke_fill=(0,0,0)); W.paste(m,(i%cols*w,i//cols*h))
    W.save(out,quality=89)
n=len(F); want=[int(x)//2 for x in sys.argv[4].split(",")] if len(sys.argv)>4 else [round(i*(n-1)/19) for i in range(20)]
board([("%.2fs"%(int(os.path.basename(F[i])[:4])/30),Image.open(F[i])) for i in want],4,560,o+"-sheet.jpg")
for f in glob.glob(H+"/out/st_*.png"): os.remove(f)
subprocess.run(["ffmpeg","-y","-v","error","-i",o+".mp4","-vf","fps=5,scale=400:-1",H+"/out/st_%02d.png"]); board([("mp4 %.1fs"%(i*.2),Image.open(f)) for i,f in enumerate(sorted(glob.glob(H+"/out/st_*.png")))],4,400,H+"/out/strip.jpg")
''')
open(D+'full.ps1','w',encoding='utf-8').write('''# full.ps1 <skill> <file name> <peak frame>: export, film at 960 x 540 with every second frame, one peak at full size, finish
param([string]$sk,[string]$base,[string]$peak,[string]$moments='')
$d=$PSScriptRoot; & "$d\\r.ps1" $sk export; & "$d\\r.ps1" $sk render name=full pct=75 spp=16 step=2; & "$d\\r.ps1" $sk render name=peak pct=100 spp=24 "frames=$peak"
if ($moments) { python "$d\\finish.py" $sk $base $peak $moments } else { python "$d\\finish.py" $sk $base $peak }
''')
