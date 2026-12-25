"""python finish.py <skill> <peak frame>: out/<skill>-full (960x540, every second frame) -> mp4 at real speed; out/<skill>-still (1280x720, 20 moments) -> sheet and peak; and a strip taken back out of the finished mp4 -> out/strip.jpg"""
import sys,os,glob,subprocess
from PIL import Image,ImageDraw
from rtex import SKILLS
HERE=os.path.dirname(os.path.abspath(__file__)); sk,peak=sys.argv[1:3]; base=sk.replace("_","-"); o=f"{HERE}/../{SKILLS[sk]}/{base}"; F=sorted(glob.glob(f"{HERE}/out/{sk}-full/*.png")); L=f"{HERE}/out/{sk}.txt"
open(L,"w").write("".join(f"file '{f.replace(os.sep,'/')}'\nduration {1/15:.6f}\n" for f in F)+f"file '{F[-1].replace(os.sep,'/')}'\n")
r=subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",L,"-t",f"{len(F)/15:.4f}","-r","30","-c:v","libx264","-crf","16","-preset","slow","-pix_fmt","yuv420p","-movflags","+faststart",o+".mp4"],capture_output=True,text=True); print(len(F),"frames",r.stderr[-300:]); os.remove(L)
S=sorted(glob.glob(f"{HERE}/out/{sk}-still/*.png")); cols,w,h=4,560,315; W=Image.new("RGB",(cols*w,-(-len(S)//cols)*h))
for i,f in enumerate(S): m=Image.open(f).convert("RGB").resize((w,h),Image.LANCZOS); ImageDraw.Draw(m).text((6,4),"%.2fs"%(int(os.path.basename(f)[:4])/30),fill=(255,255,255)); W.paste(m,(i%cols*w,i//cols*h))
W.save(o+"-sheet.jpg",quality=90); Image.open(f"{HERE}/out/{sk}-still/{int(peak):04d}.png").convert("RGB").save(o+"-peak.jpg",quality=93)
r=subprocess.run(["ffmpeg","-y","-v","error","-i",o+".mp4","-vf","fps=5,scale=440:-1,tile=4x4","-frames:v","1","-q:v","3",HERE+"/out/strip.jpg"],capture_output=True,text=True); print("strip from the mp4",r.stderr[-200:]); print(subprocess.run(["ffprobe","-v","error","-show_entries","stream=width,height,r_frame_rate,duration","-of","csv=p=0",o+".mp4"],capture_output=True,text=True).stdout.strip())
