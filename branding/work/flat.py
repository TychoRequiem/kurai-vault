"""flat geometry of the marks and the flat logo. python flat.py"""
import sys;sys.dont_write_bytecode=True
import numpy as np,cv2,os
from PIL import Image,ImageDraw,ImageFont
W=os.path.dirname(os.path.abspath(__file__));B=os.path.dirname(W);S=2048
STEEL=(201,194,179);DARK=(23,24,27)
def cut(o,a,b,w0,w1,v=0,bow=0.):
    """one blade cut: enters wide, leaves thin. units -1..1, y down"""
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.hypot(*d);n=np.array((-d[1],d[0]))/L;l=[];r=[]
    for t in np.linspace(0,1,60):
        w=(w0*(1-t)+w1*t);p=a+d*t+n*bow*np.sin(np.pi*t);l.append(p+n*w);r.append(p-n*w)
    poly(o,l+r[::-1],v)
def poly(o,p,v):
    h,w=o.shape;q=np.array(p,float)*S/2*.8+np.array((w/2,h/2));cv2.fillPoly(o,[np.round(q*16).astype(np.int32)],float(v),cv2.LINE_AA,4)
def cham(w,h,c):return [(-w+c,-h),(w-c,-h),(w,-h+c),(w,h-c),(w-c,h),(-w+c,h),(-w,h-c),(-w,-h+c)]
def mark_a():
    """riven plate: three blade cuts go right through a headband plate and leave a K"""
    o=np.zeros((S,S),np.float32);poly(o,cham(1.12,1.0,.17),1)
    cut(o,(-.50,-1.1),(-.40,1.1),.165,.075)
    cut(o,(1.02,-1.22),(-.46,.16),.185,.075)
    cut(o,(-.20,-.12),(.94,1.22),.10,.185)
    return o
def mark_b():
    """snapped headband"""
    o=np.zeros((S,S),np.float32)
    J=[(.18,-.6),(.02,-.22),(.14,-.10),(-.08,.18),(.03,.28),(-.14,.6)]
    L=[(-.95,-.42),(-.83,-.52)]+[(x-.05,y) for x,y in J if abs(y)<.5];L=[(-.95,-.40),(-.83,-.50),(.12,-.50),(-.03,-.20),(.08,-.09),(-.14,.18),(-.03,.28),(-.17,.50),(-.83,.50),(-.95,.40)]
    R=[(.30,-.50),(.83,-.50),(.95,-.40),(.95,.40),(.83,.50),(.01,.50),(.15,.28),(.04,.18),(.26,-.09),(.15,-.20)]
    rot=lambda p,a,dx,dy:[(x*np.cos(a)-y*np.sin(a)+dx,x*np.sin(a)+y*np.cos(a)+dy) for x,y in p]
    poly(o,rot(L,.10,-.10,-.12),1);poly(o,rot(R,.10,.10,.16),1)
    for x,y,dx,dy in((-.78,0,-.10,-.12),(.78,0,.10,.16)):
        (a,b),=rot([(x,y)],.10,dx,dy);cv2.circle(o,(int(S/2+a*S*.4),int(S/2+b*S*.4)),int(S*.028),0.,-1,cv2.LINE_AA)
    return o
def mark_c():
    """lantern whose flame is a kunai"""
    o=np.zeros((S,S),np.float32);t=np.linspace(-1,1,60);w=.44+.40*np.sqrt(np.clip(1-(t*.93)**2,0,1))
    poly(o,[(-a,y*.78) for a,y in zip(w,t)]+[(a,y*.78) for a,y in zip(w[::-1],t[::-1])],1)
    poly(o,[(-.40,-1.08),(.40,-1.08),(.40,-.90),(-.40,-.90)],1);poly(o,[(-.40,.90),(.40,.90),(.40,1.08),(-.40,1.08)],1)
    poly(o,[(0,-.70),(.27,.14),(.075,.30),(.075,.56),(-.075,.56),(-.075,.30),(-.27,.14)],0)
    return o
def rgba(m,col):
    a=np.zeros((*m.shape,4),np.uint8);a[...,:3]=col;a[...,3]=np.clip(m*255,0,255);return Image.fromarray(a)
FS=lambda n:ImageFont.truetype(B+'/fonts/AccanthisADFStd-Regular.otf',n);FN=lambda n:ImageFont.truetype(B+'/fonts/SourceSansPro-Semibold.ttf',n)
def options(pick=0):
    im=Image.new('RGB',(1920,1180),(16,17,20));d=ImageDraw.Draw(im)
    T=[('A  Riven plate','A headband plate cut through by three blade strokes: a K'),('B  Snapped headband','The plate broken in two'),('C  Lantern and kunai','The flame is a blade')]
    for i,(f,(t,s)) in enumerate(zip((mark_a,mark_b,mark_c),T)):
        x=80+i*610;m=rgba(f(),STEEL)
        im.paste(m.resize((512,512),3),(x,150),m.resize((512,512),3));q=m.resize((128,128),3);im.paste(q,(x+60,740),q);q=m.resize((32,32),3);im.paste(q,(x+250,788),q)
        d.rectangle((x+330,740,x+458,868),fill=STEEL);k=rgba(f(),DARK).resize((128,128),3);im.paste(k,(x+330,740),k)
        d.text((x+20,60),t,font=FS(46),fill=(217,180,105) if i==pick else (201,194,179));d.text((x+20,120),s,font=FN(22),fill=(150,145,134))
        for tx,l in((x+124,'128 px'),(x+266,'32 px'),(x+394,'dark on light')):d.text((tx,885),l,font=FN(20),fill=(130,126,116),anchor='mt')
    if pick is not None:d.text((100,990),'Picked: A',font=FS(44),fill=(217,180,105));d.text((100,1056),'The only one that says Kurai by itself (K), made the same way as the letters on the load menu plate, and still clear at 32 px.\nB reads as two grey blocks when small. C is clear but could belong to any game with lanterns.',font=FN(26),fill=(201,194,179),spacing=10)
    im.save(B+'/mark-options.jpg',quality=94)
if __name__=='__main__':options()
