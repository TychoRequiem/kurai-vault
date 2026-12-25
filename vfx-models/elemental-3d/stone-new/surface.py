"""The photographed surfaces, made ready to be tinted in the ground's own colour: brightness and grain stay, two thirds of the colour goes, mean brightness 0.74. python surface.py <real-stone folder> <out>"""
import sys,numpy as np
from PIL import Image
S,O=sys.argv[1:3]; rd=lambda p,m="RGB":np.asarray(Image.open(p).convert(m),float)/255
def tint(p,name,keep=.33,gain=1.0):
    a=rd(p); l=a@[.3,.59,.11]; ok=l>.02; mean=a[ok].mean(0); a=a/mean*mean.mean(); l=a@[.3,.59,.11]; c=l[...,None]+(a-l[...,None])*keep; c=c/l[ok].mean(); c=.74*np.where(c<1,c**gain,1+(c-1)*.62); Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save(f"{O}/{name}.png"); print(name,c[ok].mean().round(2))
b=f"{S}/namaqualand_boulder_04/textures/namaqualand_boulder_04"; r=f"{S}/namaqualand_rocks_01/textures/namaqualand_rocks_01"
tint(b+"_diff_1k.jpg","stone_boulder_color"); tint(f"{S}/rock_face_03/Diffuse.jpg","stone_face_color"); tint(r+"_diff_1k.jpg","stone_chip_color",.2)
for p,n in ((b+"_nor_gl_1k.jpg","stone_boulder_normal"),(f"{S}/rock_face_03/nor_gl.jpg","stone_face_normal"),(r+"_nor_gl_1k.jpg","stone_chip_normal")): Image.open(p).convert("RGB").save(f"{O}/{n}.png")
Image.fromarray((rd(b+"_arm_1k.jpg")[...,1]*255).astype(np.uint8)).convert("RGB").save(f"{O}/stone_boulder_rough.png"); Image.open(f"{S}/rock_face_03/Rough.jpg").convert("RGB").save(f"{O}/stone_face_rough.png")
