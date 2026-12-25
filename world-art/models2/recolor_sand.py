import numpy as np
from PIL import Image
d=r"C:\Users\matvo\Documents\Claude Game\world-art\models2\mast_sand"
a=np.asarray(Image.open(d+r"\mast_sand_color_sand.png").convert("RGB")).astype(float)/255
lum=a@np.array([.3,.55,.15]); sat=a.max(-1)-a.min(-1)
k=np.clip((.50-lum)/.30,0,1)*np.clip((a[...,0]-a[...,2]-.02)/.05,0,1)*np.clip((.50-sat)/.15,0,1)*np.clip((a[...,1]/(a[...,0]+1e-4)-.45)/.10,0,1)
t=np.clip(a*np.array([1.62,1.55,1.45])+.012,0,1)
Image.fromarray(((a*(1-k[...,None])+t*k[...,None])*255).astype("uint8")).save(d+r"\mast_sand_color2_sand.png")
s=Image.new("RGB",(1200,600))
for i,n in enumerate(("mast_sand_color_sand.png","mast_sand_color2_sand.png")): s.paste(Image.open(d+"\\"+n).convert("RGB").resize((600,600)),(i*600,0))
s.save(d+r"\recolor_check.jpg",quality=88)
