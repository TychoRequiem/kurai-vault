import numpy as np
from PIL import Image, ImageFilter
import random, math
random.seed(4); np.random.seed(4)
W,H=512,1024
a=np.zeros((H,W)); l=np.zeros((H,W))
xs=np.arange(W)
for y in range(H):
    t=2*math.pi*y/H
    for c0,ph in ((120,0),(392,.5)):
        c=c0+5*math.sin(t+ph)+3*math.sin(3*t+ph*2)
        w=17+3*math.sin(2*t+ph*3)
        d=np.abs(xs-c)
        a[y]+=np.exp(-(d/w)**4)*.62*(.8+.2*math.sin(5*t+ph))
        l[y]+=np.exp(-((d-w-7)/6)**2)*.38
def dent(cx,cy,rx,ry,s):
    Y,X=np.ogrid[:H,:W]
    for oy in (-H,0,H):
        a[:]=np.maximum(a,s*np.exp(-(((X-cx)/rx)**2+((Y-cy-oy)/ry)**2)**2))
for i in range(13):
    y=i*H/13
    dent(228+random.uniform(-8,8),y+random.uniform(-8,8),11,16,.5); dent(284+random.uniform(-8,8),y+38+random.uniform(-8,8),11,16,.5)
n=np.array(Image.fromarray((np.random.rand(H//8,W//8)*255).astype('uint8')).resize((W,H),Image.BICUBIC))/255.
a*= .7+.5*n
rgb=np.zeros((H,W,4))
dark=np.array([112,78,46]); lite=np.array([255,232,186])
al=np.clip(a+l*.6,0,.8); m=(a/(a+l*.6+1e-6))[...,None]
rgb[...,:3]=dark*m+lite*(1-m); rgb[...,3]=al*255
im=Image.fromarray(rgb.astype('uint8'),'RGBA').filter(ImageFilter.GaussianBlur(1.5)); im.save('cart_tracks.png')
bg=Image.new('RGBA',(W,H),(214,178,122,255)); bg.alpha_composite(im); bg.convert('RGB').resize((256,512)).save(r'C:\Users\matvo\AppData\Local\Temp\claude\s\295178654616\scratchpad\tracks_prev.jpg')
