"""raw bakes -> atlas_a / atlas_b raw npy, then finish.py turns them into the 4 maps"""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
import finish
W=os.path.dirname(os.path.abspath(__file__)); R=2048
raw=lambda n:np.load(f'{W}/raw/{n}.npy').astype(np.float32)
def band(a,y0,y1): return a[int(R*(1-y1)):int(R*(1-y0))]     # y measured upward, like UVs
def rs(a,h,w):
    return np.dstack([np.asarray(Image.fromarray(a[...,i]).resize((w,h),Image.LANCZOS)) for i in range(a.shape[2])])
def put(A,a,y0,y1,x0=0,x1=1):                                  # y measured from the top
    r0,r1,c0,c1=[int(round(R*v)) for v in(y0,y1,x0,x1)]; A[r0:r1,c0:c1]=rs(a,r1-r0,c1-c0)
if __name__=='__main__':
    ws,cs=raw('wood_strip'),raw('cloth_strip')
    A=np.zeros((R,R,6),np.float32)
    put(A,band(ws,0,.5),0,.28); put(A,band(ws,.5,1),.28,.50)
    ss=raw('stone_strip'); put(A,band(ss,0,.55)[:int(R*.44)],.50,.72); put(A,band(ss,.55,1)[:int(R*.32)],.72,.88)
    put(A,raw('dark_iron')[:int(R*.24)],.88,1)
    np.save(f'{W}/raw/atlas_a.npy',A.astype(np.float16))
    B=np.zeros((R,R,6),np.float32); cl=band(cs,0,.34)
    tall=np.concatenate([cl,cl[::-1]],0)
    def cell(w,h): return rs(tall[:, :R//2],h,w)
    # door curtain: neutral dyed cloth (tinted per village) with a pale brushed ring
    w,h=R//2,int(R*.42); c=cell(w,h); c[...,:3]*=.74; m=Image.new('L',(w,h),0); d=ImageDraw.Draw(m); rng=np.random.default_rng(4)
    for k in range(26):
        o=k*2.6; a0=-60+rng.uniform(0,46)+k*1.2; d.arc((w*.5-300+o,h*.46-300+o,w*.5+300-o,h*.46+300-o),a0,a0+300-rng.uniform(0,60),fill=255,width=4)
    m=np.asarray(m.filter(ImageFilter.GaussianBlur(1.6)),np.float32)[...,None]/255*np.clip(.55+c[...,3:4]*.6,0,1)
    c[...,:3]=c[...,:3]*(1-m)+np.array([.93,.90,.84])*m*.95; put(B,c,0,.42,0,.5)
    c=cell(w,h); n=6; x=(np.arange(w)+.5)/w*n; e=np.abs((x%1)-.5); s=np.clip((e-.25)*60+.5,0,1)[None,:,None]
    y=np.linspace(0,1,h)[:,None,None]; c[...,:3]*=(.52+.42*s)*(1-.18*(y>.86)); put(B,c,0,.42,.5,1)
    put(B,band(cs,.34,.5),.42,.50); put(B,band(cs,.5,.75),.50,.66); put(B,cl,.66,.76); put(B,band(cs,.75,1),.90,1)
    # four sign boards: brushed pictures instead of writing
    sw,sh=R//4,int(R*.14)
    for i in range(4):
        c=rs(band(ws,.5,1)[:, i*R//4:(i+1)*R//4],sh,sw); c[...,:3]*=np.array([.62,.60,.60]); m=Image.new('L',(sw,sh),0); d=ImageDraw.Draw(m); X,Y=sw/2,sh/2
        L=lambda p,wd=15:d.line([(X+a*1.0,Y+b*.78) for a,b in p],fill=255,width=wd,joint='curve')
        P=lambda p:d.polygon([(X+a,Y+b*.78) for a,b in p],fill=255)
        if i==0:   # bowl and steam
            P([(-120,5),(120,5),(78,92),(-78,92)]); d.rectangle((X-52,Y+78,X+52,Y+92),fill=255)
            for q in(-55,0,55): L([(q,-28),(q+17,-55),(q-13,-84),(q+8,-118)],12)
        if i==1:   # tied scroll
            d.rounded_rectangle((X-125,Y-46,X+125,Y+46),14,fill=255); d.rectangle((X-14,Y-46,X+14,Y+46),fill=0); L([(0,48),(-22,104)],10); L([(0,48),(24,108)],10)
            for q in(-1,1): d.rectangle((X+q*142-9,Y-30,X+q*142+9,Y+30),fill=255)
        if i==2:   # hammer over anvil
            P([(-120,10),(110,10),(80,42),(40,48),(50,92),(-50,92),(-40,48),(-80,42)]); L([(105,-34),(-30,-80)],17); P([(-74,-52),(-46,-128),(-6,-114),(-34,-38)])
        if i==3:   # sake flask and cup
            P([(-70,95),(20,95),(32,20),(5,-28),(2,-92),(-52,-92),(-55,-28),(-82,20)]); P([(62,40),(132,40),(116,95),(78,95)])
        m=np.asarray(m.filter(ImageFilter.GaussianBlur(1.4)),np.float32)[...,None]/255; wear=np.clip(c[...,3:4]*3-.55,.12,1); m=m*wear
        c[...,:3]=c[...,:3]*(1-m)+np.array([.80,.72,.56])*m; put(B,c,.76,.90,i/4,(i+1)/4)
    np.save(f'{W}/raw/atlas_b.npy',B.astype(np.float16))
    finish.P.update(atlas_a=(8,.10,.55,.4),atlas_b=(8,.10,.45,.25)); finish.finish('atlas_a'); finish.finish('atlas_b')
