# plate colour -> overlay: wood becomes shade over Head.Color, coin and nails stay as they are
import json, numpy as np
from PIL import Image, ImageDraw
d=r"C:\Users\matvo\Documents\Claude Game\world-art\models2\plate"
im=Image.open(d+r"\plate_color_plate.png").convert("RGB"); S=im.size[0]; a=np.asarray(im).astype(float)/255
def mask(kinds,grow):
    m=Image.new("L",(S*2,S*2),0); q=ImageDraw.Draw(m)
    for k,uv in json.load(open(d+r"\uv.json")):
        if k in kinds: p=[(u*S*2,(1-v)*S*2) for u,v in uv]; q.polygon(p,fill=255); q.line(p+p[:1],fill=255,width=grow)
    return np.asarray(m.resize((S,S),Image.LANCZOS)).astype(float)/255
wood=mask({"wood"},6); metal=np.clip(mask({"iron","brass"},6),0,1)*(1-mask({"wood"},1)); lum=a@np.array([.3,.55,.15])
ref=np.percentile(lum[wood>.9],62); s=lum/ref
dark=np.clip(1-s,0,1)**.9*.92; light=np.clip((s-1)*.55,0,.45)
al=np.maximum(dark,light); rgb=np.where((s<1)[...,None],np.array([.075,.04,.025]),np.array([1,.90,.74]))
rgb=rgb*(1-metal[...,None])+a*metal[...,None]; al=al*(1-metal)+.94*metal
o=np.dstack([rgb,al]); Image.fromarray((np.clip(o,0,1)*255).astype("uint8"),"RGBA").save(d+r"\plate_overlay.png")
sh=Image.new("RGB",(S*3,S)); sh.paste(im,(0,0))
for i,c in enumerate(((122,88,58),(92,44,36))): b=np.array(c)/255*np.ones((S,S,3)); sh.paste(Image.fromarray(((b*(1-al[...,None])+rgb*al[...,None])*255).astype("uint8")),(S*(i+1),0))
sh.save(d+r"\overlay_check.jpg",quality=88); print("ref",round(ref,3),"alpha",round(al[wood>.9].mean(),3))
