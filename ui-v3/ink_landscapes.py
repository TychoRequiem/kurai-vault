"""Quiet ink landscapes for villages without pictures of their own (Cloud, Stone, Whirlpool, any other) and the main menu's feet piece without the straight reflection edge.
python ink_landscapes.py <vault> -> ui-v3/ink-drawings/villages.png (2 x 2 cells of 768 x 512), ui-v3/menu3d/menu_feet_soft.png"""
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
R=sys.argv[1];rng=np.random.default_rng(11);W,H=768,512;S=2
def noise(h,w,s,sy=None):
    sy=sy or s;n=np.asarray(Image.fromarray(np.float32(rng.random((max(2,h//sy+2),max(2,w//s+2)))),'F').resize((w,h),Image.BICUBIC));return (n-n.min())/(np.ptp(n)+1e-6)
def step(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def line1(n,scales):
    r=np.zeros(n)
    for s,a in scales:
        k=rng.random(n//s+3);r+=a*(np.interp(np.arange(n)/s,np.arange(len(k)),k)-.5)
    return r
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
def paper():return .60+.10*(1-Y/H)+(noise(H,W,120)-.5)*.10
def ridge(P,top,ink,depth,rough=.35):
    """a hill as ink: darkest at its edge, thinning to mist"""
    d=Y-top[None,:];on=step(d,-1.2,1.2);body=np.exp(-np.maximum(d,0)/depth)
    streak=noise(H,W,7,60);wet=noise(H,W,46)
    a=on*ink*(.22+.78*body)*(1-rough+rough*(.5*streak+.5*wet)*2);edge=np.exp(-(d-2)**2/9)*ink*.45*(.4+noise(H,W,30))
    return P*(1-np.clip(a+edge*on,0,.93))
def mist(P,y,h,amt):
    b=np.exp(-((Y-y-(noise(H,W,150,60)-.5)*50)/h)**2)*amt;return P+(.70-P)*b
def draw(P,fn,ink=.88,soft=.8):
    m=Image.new('L',(W*S,H*S),0);fn(ImageDraw.Draw(m));m=np.asarray(m.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(soft)),np.float32)/255
    return P*(1-m*ink*(.78+.3*noise(H,W,9)))
def poly(d,p):d.polygon([(x*S,y*S) for x,y in p],fill=255)
def stroke(d,p,w):d.line([(x*S,y*S) for x,y in p],fill=255,width=int(w*S),joint='curve')
def pine(d,x,y,h):
    stroke(d,[(x,y),(x+h*.03,y-h)],max(1.2,h*.045))
    for i in range(6):
        t=i/6;w=h*(.34-.25*t);yy=y-h*(.28+.68*t);poly(d,[(x-w,yy+h*.05),(x-w*.3,yy-h*.03),(x+h*.02,yy-h*.07),(x+w*.4,yy-h*.02),(x+w*.9,yy+h*.04),(x+w*.2,yy+h*.02)])
def gate(d,x,y,w):
    h=w*.86
    stroke(d,[(x-w*.36,y),(x-w*.31,y-h)],w*.075);stroke(d,[(x+w*.36,y),(x+w*.31,y-h)],w*.075)
    stroke(d,[(x-w*.42,y-h*.72),(x+w*.42,y-h*.72)],w*.055)
    poly(d,[(x-w*.62,y-h*1.10),(x-w*.3,y-h*1.035),(x+w*.3,y-h*1.035),(x+w*.62,y-h*1.10),(x+w*.56,y-h*.95),(x-w*.56,y-h*.95)])
def hall(d,x,y,w):
    for i in range(3):
        k=1-i*.24;yy=y-i*w*.36;poly(d,[(x-w*.3*k,yy),(x+w*.3*k,yy),(x+w*.28*k,yy-w*.22),(x-w*.28*k,yy-w*.22)]);poly(d,[(x-w*.55*k,yy-w*.17),(x-w*.2*k,yy-w*.36),(x+w*.2*k,yy-w*.36),(x+w*.55*k,yy-w*.17),(x+w*.3*k,yy-w*.21),(x-w*.3*k,yy-w*.21)])
    stroke(d,[(x,y-w*1.05),(x,y-w*1.32)],w*.04)
x=np.arange(W)
def peaks(list_,base,rough):
    t=np.full(W,float(base))
    for c,h,w,p in list_:t=np.minimum(t,base-h*np.exp(-np.abs((x-c)/w)**p))
    return t+line1(W,rough)
def cloud():
    P=paper();P=ridge(P,peaks([(120,210,60,1.3),(420,250,55,1.2),(650,190,60,1.3)],380,[(40,16),(9,7)]),.34,130);P=mist(P,330,46,.85)
    t=peaks([(250,300,62,1.5),(560,230,54,1.5)],440,[(34,22),(8,9)]);P=ridge(P,t,.72,120);P=draw(P,lambda d:hall(d,250,t[250]+20,50))
    P=draw(P,lambda d:[pine(d,a,t[a]+6,b) for a,b in((560,40),)]);P=mist(P,392,34,.95);P=mist(P,470,34,.95);return P
def stone():
    P=paper()
    def mesa(base,blocks,r):
        t=np.full(W,float(base))
        for a,b,h in blocks:t=np.minimum(t,base-h*step(x,a-9,a+7)*(1-step(x,b-7,b+11)))
        return t+line1(W,r)
    P=ridge(P,mesa(380,[(30,170,170),(210,300,120),(430,560,200),(600,740,140)],[(30,12),(6,5)]),.32,150);P=mist(P,350,40,.7)
    t=mesa(440,[(-40,130,190),(130,210,110),(500,640,240),(640,800,150)],[(26,12),(5,6)]);c=.78+.44*noise(H,W,5,150);P=ridge(P,t,.70,170)*np.where(Y>t[None,:],c,1)
    P=draw(P,lambda d:hall(d,572,t[572]+8,46));P=mist(P,430,24,.7)
    t2=462+line1(W,[(90,40),(12,8)]);P=ridge(P,t2,.86,90);P=draw(P,lambda d:(gate(d,330,t2[330]+8,92),pine(d,226,t2[226]+4,60),pine(d,420,t2[420]+4,44)));return P
def whirl():
    P=paper();P=ridge(P,peaks([(140,90,90,1.7),(300,60,80,1.7)],250,[(40,14),(8,6)]),.34,60);P=mist(P,262,22,.9)
    t=peaks([(590,130,95,1.8),(680,95,80,1.8)],296,[(30,14),(7,7)]);P=np.where(Y<300,ridge(P,t+70*(1-step(x,440,535)),.74,120),P);P=mist(P,300,9,.9)
    P=draw(P,lambda d:(hall(d,592,t[592]+8,44),[pine(d,a,t[a]+5,b) for a,b in((640,40),(545,32),(690,36))]))
    def sea(d):
        for i in range(30):
            y=302+(i/30)**1.5*205;k=.35+i/18
            for _ in range(7):
                a=rng.uniform(-40,W);l=rng.uniform(30,110)*k;q=np.linspace(0,1,14);stroke(d,[(a+l*u,y+np.sin(u*np.pi*2+a)*2.2*k) for u in q],.7+.8*k*rng.random())
    P=draw(P,sea,.42)
    def spin(d):
        for j in range(7):
            q=np.linspace(.12,1,90);o=j*np.pi*2/7;stroke(d,[(270+np.cos(o+u*7.5)*165*u,410+np.sin(o+u*7.5)*58*u) for u in q],2.3)
    P=draw(P,spin,.66,1.0);g=np.exp(-(((X-270)/44)**2+((Y-410)/15)**2));P=P*(1-.75*g);P=draw(P,lambda d:gate(d,452,372,78));return P
def other():
    P=paper();P=ridge(P,peaks([(180,120,130,1.7),(480,170,120,1.6),(700,120,100,1.7)],330,[(60,18),(10,6)]),.30,110);P=mist(P,318,34,.8)
    P=ridge(P,peaks([(60,110,120,1.8),(640,120,150,1.8)],400,[(60,18),(9,7)]),.56,100);P=mist(P,392,26,.8)
    t=430+line1(W,[(140,46),(14,6)]);P=ridge(P,t,.80,90);u=(Y-t[None,:]);road=np.exp(-((X-(384+np.sin(Y/34)*26))/np.maximum(4,(Y-415)*.55))**4)*step(u,2,14);P=P+(.62-P)*road*.8
    P=draw(P,lambda d:(gate(d,372,t[372]+10,112),[pine(d,a,t[a]+5,b) for a,b in((150,96),(208,70),(560,108),(622,76),(676,92))]));return P
def finish(P,tone):
    N=np.clip(P,0,1);dark=np.array([15,18,25],np.float32)/255;bone=np.array([212,205,190],np.float32)/255*np.array(tone,np.float32)
    rgb=(dark+(bone-dark)*(N*.92)[...,None])*(1+(noise(H,W,4)-.5)[...,None]*.06)
    u=np.abs(X/(W-1)*2-1);v=np.abs(Y/(H-1)*2-1);e=1-(u**3.2+v**3.2)**(1/3.2)+(noise(H,W,26)-.5)*.13+(noise(H,W,90)-.5)*.12
    dry=np.asarray(Image.fromarray(np.float32(rng.random((H,24))),'F').resize((W,H),Image.BICUBIC));return np.dstack([np.clip(rgb,0,1),step(e+(dry-.5)*.12,.03,.16)])
c=[finish(cloud(),(.95,.98,1.05)),finish(stone(),(1.03,.99,.93)),finish(whirl(),(.94,1,1.05)),finish(other(),(1,1,1))]
s=np.vstack([np.hstack(c[:2]),np.hstack(c[2:])]);Image.fromarray(np.uint8(np.round(s*255)),'RGBA').save(R+'/ui-v3/ink-drawings/villages.png',optimize=True)
bg=np.array([18,21,27],np.float32);Image.fromarray(np.uint8(bg+(s[...,:3]*255-bg)*s[...,3:])).save(sys.argv[2]+'/villages.jpg',quality=88)
# the feet piece: the hard reflection of the stand-in legs becomes a soft dark in the water
D=R+'/ui-v3/menu3d';w=Image.open(D+'/menu_wide.png').convert('RGB').resize((3440,1440),Image.LANCZOS).crop((1973,747,2987,1441));f=Image.open(D+'/menu_feet.png').convert('RGB').resize((1014,694),Image.LANCZOS)
w=np.asarray(w,np.float32);w[-1]=w[-2];f=np.asarray(f,np.float32);q=np.clip((f.mean(2)+3)/(w.mean(2)+3),.3,1.15)
b=np.asarray(Image.fromarray(np.uint8(q*200)).filter(ImageFilter.GaussianBlur(46)),np.float32)/200;b=1+(b-1)*.8
y=np.arange(694,dtype=np.float32)[:,None];m=step(y,436,470)*np.ones((1,1014));o=f*(1-m[...,None])+w*b[...,None]*m[...,None]
o=Image.fromarray(np.uint8(np.clip(o,0,255)));a=Image.new('L',o.size,0);ImageDraw.Draw(a).rectangle((44,44,970,693),fill=255);o.putalpha(a.filter(ImageFilter.GaussianBlur(18)));o.save(D+'/menu_feet_soft.png')
base=Image.fromarray(np.uint8(w)).convert('RGBA');base.alpha_composite(o);t=np.asarray(base.convert('RGB'),np.float32)/255;Image.fromarray(np.uint8(np.clip(t**.45*330,0,255))).save(sys.argv[2]+'/feet.jpg',quality=85)
