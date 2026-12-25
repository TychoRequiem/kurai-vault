"""python finish.py <skill> <file name> <peak frame>: film (15 fps rendered, real speed), sheet of 20 moments, peak, and a strip taken from the finished mp4 (out/strip.jpg)"""
import sys,os,glob,subprocess
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from rtex import SKILLS
sk,base,peak=sys.argv[1:4]; src=f"{H}/out/{sk}-full"; o=f"{H}/../{SKILLS[sk]}/{base}"; F=[f for f in sorted(glob.glob(src+"/*.png")) if int(os.path.basename(f)[:4])%2==0]
L=f"{H}/out/list.txt"; open(L,"w").write("".join(f"file '{f}'\nduration 0.066667\n" for f in F)+f"file '{F[-1]}'\n"); r=subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",L,"-r","30","-c:v","libx264","-crf","16","-preset","slow","-pix_fmt","yuv420p","-movflags","+faststart",o+".mp4"],capture_output=True,text=True); print(len(F),"frames",r.stderr[-300:])
pk=f"{H}/out/{sk}-peak/{int(peak):04d}.png"; Image.open(pk if os.path.exists(pk) else f"{src}/{int(peak):04d}.png").convert("RGB").save(o+"-peak.jpg",quality=93)
def board(L,cols,w,out):
    h=int(w*L[0][1].height/L[0][1].width); W=Image.new("RGB",(cols*w,-(-len(L)//cols)*h))
    for i,(t,m) in enumerate(L): m=m.convert("RGB").resize((w,h),Image.LANCZOS); ImageDraw.Draw(m).text((6,4),t,fill=(255,255,255),stroke_width=1,stroke_fill=(0,0,0)); W.paste(m,(i%cols*w,i//cols*h))
    W.save(out,quality=89)
n=len(F); want=[int(x)//2 for x in sys.argv[4].split(",")] if len(sys.argv)>4 else [round(i*(n-1)/19) for i in range(20)]
board([("%.2fs"%(int(os.path.basename(F[i])[:4])/30),Image.open(F[i])) for i in want],4,560,o+"-sheet.jpg")
for f in glob.glob(H+"/out/st_*.png"): os.remove(f)
subprocess.run(["ffmpeg","-y","-v","error","-i",o+".mp4","-vf","fps=5,scale=400:-1",H+"/out/st_%02d.png"]); board([("mp4 %.1fs"%(i*.2),Image.open(f)) for i,f in enumerate(sorted(glob.glob(H+"/out/st_*.png")))],4,400,H+"/out/strip.jpg")
