import numpy as np
from PIL import Image
d=r"C:\Users\matvo\Documents\Claude Game\world-art\models2\ore_iron"
a=np.asarray(Image.open(d+r"\ore_iron_color_mist.png").convert("RGB")).astype(float)/255
r,g,b=a[...,0],a[...,1],a[...,2]; lum=.35*r+.5*g+.15*b
rust=np.clip((r-(g+b)/2)/.16,0,1)                      # how red a pixel is
v=np.clip(lum*1.25+.04,0,1); rust=rust**1.5
och=np.stack([v*1.34,v*.93,v*.66],-1)                  # ochre rust, clearly yellow-brown
warm=np.clip((r-g)/.03,0,1)*(1-rust)                   # greyish pink lumps: bare grey metal
met=np.stack([v*.98,v*1.0,v*1.02],-1)
out=a*(1-rust-warm)[...,None]+och*rust[...,None]+met*warm[...,None]
Image.fromarray((np.clip(out,0,1)*255).astype("uint8")).save(d+r"\ore_iron_color2_mist.png")
s=Image.new("RGB",(1200,600)); 
for i,n in enumerate(("ore_iron_color_mist.png","ore_iron_color2_mist.png")): s.paste(Image.open(d+"\\"+n).convert("RGB").crop((0,520,512,1024)).resize((600,600)),(i*600,0))
s.save(d+r"\recolor_check.jpg",quality=88)
