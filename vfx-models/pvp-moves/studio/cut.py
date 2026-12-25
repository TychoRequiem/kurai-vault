"""cut.py <name> <frames folder> <title> "<ms:slow:length ...>" [speed of each]: Studio frames -> film. python cut.py stone_kickup out/f1 "8 Stone Kick-up, rank C" "1798:4:2.4:STILL ..."
shot = start ms : slow factor : length in seconds : what : playback speed (1 = real, .4 = slow) [: skip this many seconds at the start]. Every film frame takes the Studio frame nearest in test time. Also writes <name>-strip.jpg"""
import sys,os,glob,subprocess
import numpy as np
from PIL import Image,ImageDraw,ImageFont
name,src,title=sys.argv[1:4]; shots=[s.split(":") for s in sys.argv[4].split("|")]; G=r"C:\Users\matvo\Documents\Claude Game"; OUT=G+"/progress/pvp-moves/"+name; FPS=30
F=sorted(glob.glob(src+"/*.jpg")); T=np.array([int(os.path.basename(f)[:-4]) for f in F]); font=ImageFont.truetype("arial.ttf",17); small=ImageFont.truetype("arial.ttf",15); LAG=int(os.environ.get("LAG","0"))
def grab(i):
    return Image.open(F[i]).convert("RGB").crop((11,222,1321,959)).resize((960,540),Image.LANCZOS)      # the view inside the Studio window of this PC, without the view cube
p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s","960x540","-r",str(FPS),"-i","-","-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",OUT+".mp4"],stdin=subprocess.PIPE)
cells=[]; n=0; gaps=[]
for ms,slow,length,what,play,*q in shots:
    ms,slow,length,play=int(ms),float(slow),float(length),float(play); off=float(q[0]) if q else 0; ms+=int(off*slow*1000); k=int(length*FPS/play); last=-1; used=set(); moments=[]
    for f in range(k):
        t=f/FPS*play; i=int(np.abs(T-(ms+LAG+t*slow*1000)).argmin()); used.add(i)
        if i!=last: im=grab(i); d=ImageDraw.Draw(im); d.text((12,512),title+"   "+what,font=font,fill=(255,255,255),stroke_width=2,stroke_fill=(20,20,24)); last=i
        p.stdin.write(im.tobytes()); n+=1; moments.append((t,i))
    gaps.append("%s %d pictures for %d film frames"%(what,len(used),k))
    pick=[moments[int(x)] for x in np.linspace(k*.17,k*.93,8)]
    for t,i in pick: c=grab(i).resize((480,270),Image.LANCZOS); ImageDraw.Draw(c).text((6,4),"%s %.2f s"%(what,t+off-.45),font=small,fill=(255,255,255),stroke_width=2,stroke_fill=(20,20,24)); cells.append(c)
p.stdin.close(); p.wait(); S=Image.new("RGB",(1920,270*-(-len(cells)//4)))
for i,c in enumerate(cells): S.paste(c,(i%4*480,i//4*270))
S.save(OUT+"-strip.jpg",quality=86); print(n/FPS,"s |"," | ".join(gaps))
