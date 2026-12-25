"""python texview.py <skill> <r,g,b> [sheets]: the sheets of a skill, tinted, on the stage colour -> out/t.jpg"""
import sys,os,glob
import numpy as np
from PIL import Image
from rtex import folder
sk=sys.argv[1]; c=np.array([float(x) for x in sys.argv[2].split(",")]); F=[folder(sk)+"/"+n+".png" for n in sys.argv[3].split(",")] if len(sys.argv)>3 else sorted(glob.glob(folder(sk)+"/*.png"))
W=Image.new("RGB",(620*min(3,len(F)),620*(-(-len(F)//3))),(118,116,148))
for i,f in enumerate(F):
    a=np.array(Image.open(f).convert('RGBA')).astype(float); a[...,:3]*=c; m=Image.fromarray(a.astype("uint8"),"RGBA"); m=m.resize((612,612),Image.LANCZOS); W.paste(m,(i%3*620,i//3*620),m)
W.save(os.path.dirname(os.path.abspath(__file__))+"/out/t.jpg",quality=88); print([os.path.basename(f) for f in F])
