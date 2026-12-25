"""Leaf region textures: neutral (tintable) versions of the kit maps + bark + leaf cluster. python tex.py"""
import os, math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
W=os.path.dirname(os.path.abspath(__file__)); M=W+'/../materials/'; O=W+'/tex/'; os.makedirs(O,exist_ok=True)
rd=lambda n,k:np.asarray(Image.open(f'{M}{n}/{n}_{k}.png').convert('RGB')).astype(float)/255
def sv(a,n): Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(O+n+'.png',optimize=True)
def gray(a): return a@np.array([.3,.59,.11])
def neutral(a,sat,mean,con=1):
    g=gray(a)[...,None]; x=g+(a-g)*sat; m=x.mean(); return mean+(x-m)*con*(mean/m)
def cp(n,out,color):
    sv(color,out+'_color')
    for k in('normal','roughness'): Image.open(f'{M}{n}/{n}_{k}.png').convert('RGB' if k=='normal' else 'L').save(f'{O}{out}_{k}.png',optimize=True)
def fft(n,fx,fy,seed,p=2.0):  # periodic noise; fx,fy = stretch
    r=np.random.default_rng(seed); k=np.fft.fftfreq(n)*n; X,Y=np.meshgrid(k,k); f=np.sqrt((X/fx)**2+(Y/fy)**2); f[0,0]=1e9
    s=np.fft.ifft2(np.fft.fft2(r.normal(size=(n,n)))*(f+1)**-p*(f<200)).real; return s/s.std()
cp('old_timber','timber',neutral(rd('old_timber','color'),.45,.66,.85))
t=rd('clay_tiles','color'); cp('clay_tiles','tile',neutral(t,.35,.66,.9))
c=rd('plaster_clean','color'); n=c.shape[0]; st=fft(n,1.5,3,5,1.6); st=np.clip(st*.5-.35,0,1)[...,None]
c=neutral(c,.7,.83,.55); c=c*(1-st*np.array([.12,.17,.26])); cp('plaster_clean','plaster',c)
cp('cobble_dry','cobble',neutral(rd('cobble_dry','color'),.9,.56,.9)*np.array([1.05,1,.92]))
cp('packed_dirt','dirt',neutral(rd('packed_dirt','color'),.55,.66,.7))
cp('moss_rock','stone',neutral(rd('moss_rock','color'),.75,.42,.85)); cp('cliff_rock','cliff',neutral(rd('cliff_rock','color'),.7,.45,1))
# atlases: brush ring on the curtain painted out (reads as an emblem)
Image.open(M+'atlas_a/atlas_a_color.png').save(O+'atlasa_color.png')
b=rd('atlas_b','color'); q=b[:428,:510]; g=gray(q); m=(g>.66).astype(float); m=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(15))).astype(float)/255
bl=lambda a:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(38))).astype(float)/255
w=bl(1-m)[...,None]; f=bl(q*(1-m[...,None]))/np.maximum(w,.03); hi=np.roll(q[-60:],0,0); wv=np.tile(hi-hi.mean((0,1)),(8,1,1))[:428]; q[:]=np.where(m[...,None]>.02,f+wv*.6,q); sv(b,'atlasb_color')
for a,o in(('a','atlasa'),('b','atlasb')):
    for k in('normal','roughness'): Image.open(f'{M}atlas_{a}/atlas_{a}_{k}.png').convert('RGB' if k=='normal' else 'L').save(f'{O}{o}_{k}.png')
# bark: vertical ridges
N=1024; a=fft(N,9,1.6,1,1.5); wp=fft(N,2,2,2,2.4); idx=(np.arange(N)[None,:]+(wp*14).astype(int))%N; a=np.take_along_axis(a,idx,1)
rg=1-np.abs(np.clip(a,-1.6,1.6))/1.6; crack=np.clip((rg-.72)/.28,0,1); fine=fft(N,40,6,3,1.0)
h=1-crack**.8+.10*fine; gx=(np.roll(h,-1,1)-np.roll(h,1,1))*3.2; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*3.2; nz=1/np.sqrt(gx*gx+gy*gy+1)
sv(np.stack([-gx*nz*.5+.5,gy*nz*.5+.5,nz*.5+.5],-1),'bark_normal')
base=np.array([.47,.39,.31])+(fft(N,3,3,7,1.8)[...,None]*np.array([.03,.028,.025]))+fine[...,None]*.025; col=base*(1-.72*crack[...,None]); ms=np.clip(fft(N,3,3,9,1.7)-.7,0,1)[...,None]*(1-crack[...,None]*.6); col=col*(1-ms)+np.array([.30,.36,.17])*ms; sv(col,'bark_color')
Image.fromarray((np.clip(.86+.1*crack,0,1)*255).astype('uint8')).save(O+'bark_roughness.png')
# leaf cluster: twigs + pointed leaves, light from above
random.seed(4); S=2048; im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
def leaf(x,y,a,L,w,sh):
    c=[int(v*sh) for v in(104,142,58)]; hu=random.uniform(-.12,.12); c[0]=int(c[0]*(1+hu*1.6)); dx,dy=math.cos(a),math.sin(a); P=lambda t,s:(x+dx*L*t-dy*w*s,y+dy*L*t+dx*w*s)
    pr=[(0,.05),(.15,.62),(.38,1),(.62,.8),(.85,.32),(1,0)]
    d.polygon([P(t,s) for t,s in pr]+[P(0,0)],fill=tuple(c)+(255,)); d.polygon([P(t,-s) for t,s in pr]+[P(0,0)],fill=tuple(int(v*.80) for v in c)+(255,)); d.line([P(0,0),P(.95,0)],fill=tuple(min(255,int(v*1.25)) for v in c)+(255,),width=5)
tw=[(random.uniform(0,6.283),random.uniform(.55,.93)) for _ in range(30)]
for lay in range(3):
    for k,(a0,r0) in enumerate(tw):
        a0+=lay*.21; R=S/2*r0*(1-.12*lay); p=(S/2,S/2)
        for i in range(1,17):
            t=i/16; x=S/2+math.cos(a0+.25*t)*R*t*.86; y=S/2+math.sin(a0+.25*t)*R*t*.86
            if lay==0: d.line([p,(x,y)],fill=(70,54,38,255),width=int(16*(1-t)+5))
            p=(x,y)
            for s in(-1,1): leaf(x,y,a0+s*random.uniform(.5,1.25),random.uniform(92,150),random.uniform(23,36),(.55+.2*lay+.18*t)*random.uniform(.85,1.12))
im=im.resize((1024,1024),Image.LANCZOS); a=np.asarray(im).astype(float); al=a[...,3:]/255; bg=np.array([78,106,46]); rgb=np.where(al>.02,a[...,:3],bg); out=np.concatenate([rgb,np.where(al>.45,255,al*255*1.3)],-1).clip(0,255).astype('uint8'); Image.fromarray(out).save(O+'leaf_color.png')
# ground blends: dirt with a ragged alpha edge
D=np.asarray(Image.open(O+'dirt_color.png').convert('RGB')).astype(float)/255; D=np.asarray(Image.fromarray((D*255).astype('uint8')).resize((512,512),Image.LANCZOS)).astype(float)/255; D2=np.tile(D,(2,2,1))
yy,xx=np.mgrid[0:1024,0:1024]/1023.; nz=fft(1024,5,5,21,1.5)*.09+fft(1024,40,40,22,.9)*.05
ed=np.minimum(np.minimum(xx,1-xx),np.minimum(yy,1-yy)); ed=np.where((np.minimum(xx,1-xx)<.25)&(np.minimum(yy,1-yy)<.25),.25-np.hypot(.25-np.minimum(xx,1-xx),.25-np.minimum(yy,1-yy)),ed)
a1=np.clip((ed+nz*.9-.085)/.05,0,1); Image.fromarray((np.dstack([D2,a1*np.clip((ed-.004)*60,0,1)])*255).clip(0,255).astype('uint8')).save(O+'patch_color.png')
a2=np.clip((1-yy+nz*2.6-.50)/.16,0,1)*np.clip(yy*0+(1-yy)*30-.6,0,1); a2=np.where(yy<.12,1,a2); Image.fromarray((np.dstack([np.repeat(np.tile(D[:256],(1,2,1)),4,0),a2])*255).clip(0,255).astype('uint8')).resize((1024,512),Image.LANCZOS).save(O+'strip_color.png')
# sheet
T=['timber','tile','plaster','cobble','dirt','stone','cliff','bark','patch','strip','leaf']; sh=Image.new('RGB',(5*400,1200),(120,120,130))
for i,t in enumerate(T):
    p=Image.open(O+t+'_color.png').convert('RGBA').resize((400,400)); sh.paste(p,(i%5*400,i//5*400),p)
sh.save(O+'_sheet.jpg')
