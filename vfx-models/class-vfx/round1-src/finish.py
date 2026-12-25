"""python finish.py <skill> <render name> <out base name> <peak frame> <20 sheet frames>  -> mp4 (30 fps), sheet, peak in the class folder"""
import sys,os,glob,subprocess
from PIL import Image,ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__)); D=dict(tipping_stone="taijutsu-kenjutsu",hanging_cut="taijutsu-kenjutsu",folded_return="ninjutsu-medical",lifeline_stitch="ninjutsu-medical",hanging_scroll="fuinjutsu-genjutsu",upturned_lake="fuinjutsu-genjutsu")
sk,nm,base,peak=sys.argv[1:5]; fr=[int(x) for x in sys.argv[5].split(",")]; src=f"{HERE}/out/{sk}-{nm}"; o=f"{HERE}/../{D[sk]}/{base}"
n=len(glob.glob(src+"/*.png")); r=subprocess.run(["ffmpeg","-y","-v","error","-framerate","30","-i",src+"/%04d.png","-c:v","libx264","-crf","15","-preset","slow","-pix_fmt","yuv420p","-movflags","+faststart",o+".mp4"],capture_output=True,text=True); print(n,"frames",r.stderr[-300:])
Image.open(f"{src}/{int(peak):04d}.png").convert("RGB").save(o+"-peak.jpg",quality=93)
cols,w=4,560; ims=[Image.open(f"{src}/{f:04d}.png").convert("RGB") for f in fr]; h=int(w*ims[0].height/ims[0].width); W=Image.new("RGB",(cols*w,-(-len(fr)//cols)*h))
for i,(f,m) in enumerate(zip(fr,ims)): m=m.resize((w,h),Image.LANCZOS); ImageDraw.Draw(m).text((6,4),"%.2fs"%(f/30),fill=(255,255,255)); W.paste(m,(i%cols*w,i//cols*h))
W.save(o+"-sheet.jpg",quality=90)
