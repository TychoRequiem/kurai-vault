"""python looktest.py <skill> <render name> <big frame> <four small frames>: Earth Wall and Fireball (approved, in game) next to the new skill -> progress/class-skills/look-test-2b.jpg"""
import sys,os
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.abspath(H+"/../../../progress"); sk,nm,big=sys.argv[1:4]; F=sys.argv[4].split(",")
w,h=960,540; W=Image.new("RGB",(2*w+8,2*h+8+278),(18,18,24)); f=ImageFont.truetype("arialbd.ttf",24)
def fit(m,w,h):
    k=max(w/m.width,h/m.height); m=m.resize((round(m.width*k),round(m.height*k)),Image.LANCZOS); x,y=(m.width-w)//2,(m.height-h)//2; return m.crop((x,y,x+w,y+h))
def tag(m,t): d=ImageDraw.Draw(m); d.rectangle([0,0,d.textlength(t,font=f)+20,36],fill=(18,18,24)); d.text((10,5),t,fill=(240,240,245),font=f); return m
r=lambda n:Image.open(f"{H}/out/{sk}-{nm}/{int(n):04d}.png").convert("RGB")
W.paste(tag(fit(Image.open(P+"/gallery-2026-12-24/15-earth-wall-in-leaf.jpg").convert("RGB"),w,h),"Earth Wall (in game, approved)"),(0,0)); W.paste(tag(fit(Image.open(P+"/gallery-2026-12-24/16-fireball-new-look.jpg").convert("RGB"),w,h),"Fireball (in game, approved)"),(w+8,0))
T=sk.replace("_"," ").title(); W.paste(tag(fit(r(big),w,h),T+" (concept, Blender)"),(0,h+8)); W.paste(fit(r(F[0]),w,h),(w+8,h+8))
for i,n in enumerate(F[1:4]): W.paste(fit(r(n),637,270),(i*(637+8),2*h+16))
W.save(P+"/class-skills/look-test-2b.jpg",quality=91); print(W.size)
