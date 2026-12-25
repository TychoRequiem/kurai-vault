"""10 Tag Kick: the paper tag (flat on a body, curled in the air), its picture and its ink when it lights up. Own seal: a spiral in a ring with eight strokes, no real signs. Plain Python.
Studs, z up, front = +y. Writes roblox/tag_kick/tri/*.tri, paper2.png, ink2.png"""
import os
import numpy as np
from scipy.ndimage import gaussian_filter,distance_transform_edt
from PIL import Image,ImageDraw
import water_lash as wl
OUT=os.path.join(os.path.dirname(wl.HERE),"roblox","tag_kick"); wl.TRI=os.path.join(OUT,"tri"); os.makedirs(wl.TRI,exist_ok=True); ss=wl.ss
def paper(w,h,bend,n=18,m=7,t=.014,out=0.):
    V=[];UV=[];F=[]
    for side in (1,-1):
        for i in range(n+1):
            for k in range(m+1):
                a,b=k/m*2-1,i/n; y=bend(a,b)+side*t+out; edge=.012*np.sin(b*37+a*3)*(abs(a)==1); V.append((a*w/2+edge,y,(b-.5)*h)); UV.append(((1-a)/2,b))
    N=(n+1)*(m+1)
    for i in range(n):
        for k in range(m): a=i*(m+1)+k; b,c,d=a+1,a+m+1,a+m+2; F+=[(a,b,c),(b,d,c),(N+a,N+c,N+b),(N+b,N+c,N+d)]
    F=np.asarray(F); v=np.asarray(V); A,B,C=v[F[0]]; return V,(F if np.cross(B-A,C-A)[1]>0 else F[:,::-1]),UV
flat=lambda a,b:.05*a*a+.10*max(0,.22-b)**1.0*4*.35+.03*np.sin(b*6)
curl=lambda a,b:.26*np.sin(b*5.2)+.10*a*(b-.5)*2+.05*a*a
wl.save("tag",*paper(.86,1.72,flat)); wl.save("glow",*paper(.86,1.72,flat,out=.03)); wl.save("loose",*paper(.86,1.72,curl)); wl.save("looseglow",*paper(.86,1.72,curl,out=.03))
# ---------------- the picture, drawn four times as big
W,H,S=256,512,4; r=np.random.default_rng(4); im=Image.new("L",(W*S,H*S),0); d=ImageDraw.Draw(im)
def brush(P,w0,w1,seed=0,dry=.0):
    P=np.asarray(P,float); q=np.linspace(0,1,160); s=np.linspace(0,1,len(P)); X=np.interp(q,s,P[:,0]); Y=np.interp(q,s,P[:,1]); X=gaussian_filter(X,5,mode="nearest"); Y=gaussian_filter(Y,5,mode="nearest"); g=np.random.default_rng(seed); k=gaussian_filter(g.standard_normal(160),7); k/=np.abs(k).max()
    for x,y,t,j in zip(X,Y,q,k): w=(w0+(w1-w0)*t)*(1+.18*j)*(.55+.45*min(1,t*9))*S; d.ellipse([x*S-w/2,y*S-w/2*.9,x*S+w/2,y*S+w/2*.9],fill=255)
for o,w in ((14,5),(24,2)): brush([(o,o),(W-o,o+1)],w,w*.8,1); brush([(W-o,o),(W-o-1,H-o)],w,w*.9,2); brush([(W-o,H-o),(o,H-o-1)],w,w*.8,3); brush([(o,H-o),(o+1,o)],w,w*.9,4)
cx,cy=W/2,H*.47
a=np.linspace(0,2*np.pi*2.35,90); brush(np.stack([cx+(5+3.35*a)*np.cos(a),cy+(5+3.35*a)*np.sin(a)],1),7,10,5)
a=np.linspace(.2,.2+2*np.pi*.97,70); brush(np.stack([cx+73*np.cos(a),cy+73*np.sin(a)],1),10,5,6)
for k in range(8): q=k/8*2*np.pi+.2; brush([(cx+82*np.cos(q),cy+82*np.sin(q)),(cx+(98 if k%4 else 93)*np.cos(q+.05),cy+(108 if k%4 else 93)*np.sin(q+.05))],9,3,10+k)
# above and below: strokes of our own that read as writing
for y,seed in ((82,20),(H-92,40)): brush([(cx-44,y-26),(cx+42,y-31)],10,6,seed); brush([(cx-2,y-44),(cx+2,y-8),(cx-8,y+22),(cx-26,y+30)],9,4,seed+1); brush([(cx-46,y-8),(cx-30,y+8)],9,3,seed+2); brush([(cx+26,y-6),(cx+50,y+26)],6,10,seed+3); brush([(cx+12,y+20),(cx+30,y+30),(cx+50,y+12)],7,3,seed+4)
ink=np.asarray(im.resize((W,H),Image.LANCZOS),float)/255; g=gaussian_filter(r.standard_normal((H,W)),(1.2,1.2)); g/=g.std(); fib=gaussian_filter(r.standard_normal((H,W)),(.6,7)); fib/=fib.std(); big=gaussian_filter(r.standard_normal((H,W)),(30,24)); big/=big.std(); ink=np.clip(ink*(.93+.06*g),0,1)
y,x=np.mgrid[0:H,0:W]; e=np.minimum(np.minimum(x,W-1-x),np.minimum(y,H-1-y)); tone=1+.018*fib+.03*big-.20*ss(16,0,e+3*g)
pap=np.array([236,222,186])/255.*tone[...,None]; blk=np.array([30,22,24])/255.; red=np.array([150,34,26])/255.; ring=((x-cx)**2+(y-cy)**2<116**2)[...,None]&(np.abs(x-cx)<101)[...,None]; c=pap*(1-ink[...,None])+np.where(ring,red,blk)*ink[...,None]
Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save(os.path.join(OUT,"paper2.png"))
soft=np.clip(ink+.75*gaussian_filter(ink,5)+.5*gaussian_filter(ink,14),0,1); t=np.clip(ink*.9+.35*gaussian_filter(ink,3),0,1)[...,None]; hot=np.array([255,96,20])/255.+(np.array([255,236,170])/255.-np.array([255,96,20])/255.)*t
Image.fromarray((np.dstack([hot,soft])*255).astype(np.uint8)).save(os.path.join(OUT,"ink2.png"))
look=np.hstack([c,c*(1-soft[...,None])+hot*soft[...,None]]); Image.fromarray((np.clip(look,0,1)*255).astype(np.uint8)).save(os.path.join(wl.HERE,"out","tag_look.jpg"),quality=92)
