import numpy as np
from PIL import Image,ImageFilter,ImageDraw
rng=np.random.default_rng(7)
def noise(h,w,cells,oct=5,sx=1,sy=1):
    o=np.zeros((h,w),np.float32);a=1;t=0
    for i in range(oct):
        c=max(2,int(cells*2**i*sy)),max(2,int(cells*2**i*sx))
        c=(min(c[0],h),min(c[1],w))
        o+=a*np.asarray(Image.fromarray(rng.random(c).astype(np.float32)).resize((w,h),Image.BICUBIC));t+=a;a*=.5
    return o/t
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def save(rgb,a,n,size=None):
    im=Image.fromarray(np.dstack([np.clip(rgb,0,1),np.clip(a,0,1)[...,None]] if False else [np.clip(rgb,0,1)*255,np.clip(a,0,1)*255]).astype(np.uint8),"RGBA")
    if size: im=im.resize(size,Image.LANCZOS)
    im.save("ui-paper/"+n+".png")
def rect_sdf(h,w,m,r):
    y,x=np.mgrid[0:h,0:w].astype(np.float32)
    dx=np.abs(x-w/2+.5)-(w/2-m-r); dy=np.abs(y-h/2+.5)-(h/2-m-r)
    return np.hypot(np.maximum(dx,0),np.maximum(dy,0))+np.minimum(np.maximum(dx,dy),0)-r
def over(rgb,a,crgb,ca):
    ca=ca[...,None]; na=ca[...,0]+a*(1-ca[...,0])
    out=(crgb*ca+rgb*(a[...,None])*(1-ca))/np.maximum(na,1e-4)[...,None]
    return out,na
# --- washi panel: soft shadow, dark cloth mount, paper sheet, thin ink rule
H=W=1024
def panel(name):
    d=rect_sdf(H,W,34,6); wob=(noise(H,W,90,2)-.5)*5
    sh=1-ss(-6,32,rect_sdf(H,W,34,10)); rgb=np.zeros((H,W,3),np.float32);a=sh*.55
    y,x=np.mgrid[0:H,0:W]
    weave=.5+.25*np.sin(x*np.pi/2.5)*np.sign(np.sin(y*np.pi/5))+.25*np.sin(y*np.pi/2.5)
    cl=(np.array([.105,.12,.165])*(.75+.35*weave[...,None]+.5*(noise(H,W,6)[...,None]-.5)))
    ed=ss(-14,0,d); cl=cl*(1-.5*ed[...,None])+.05*(np.exp(-((d+4)/2.)**2))[...,None]
    rgb,a=over(rgb,a,cl.astype(np.float32),1-ss(-1,1,d))
    p=rect_sdf(H,W,62,3)+wob*.7
    psh=1-ss(-2,12,p); rgb,a=over(rgb,a,np.zeros((H,W,3),np.float32),psh*.55)
    f=noise(H,W,5); fib=noise(H,W,40,3,sx=.25,sy=2.2); fine=rng.random((H,W)).astype(np.float32)
    base=np.array([.875,.835,.745]); warm=np.array([.80,.72,.585])
    k=np.clip(ss(-120,0,p)*.55+(f-.5)*.7,0,1)[...,None]
    pc=base*(1-k)+warm*k; pc=pc*(1+(fib-.5)[...,None]*.09+(fine-.5)[...,None]*.035)
    fibre=Image.new("L",(W,H),0);dr=ImageDraw.Draw(fibre)
    for i in range(420):
        fx,fy=rng.random(2)*W;an=rng.random()*6.28;l=rng.uniform(8,34);b=rng.uniform(-6,6)
        dr.line([(fx,fy),(fx+np.cos(an)*l/2+b,fy+np.sin(an)*l/2+b),(fx+np.cos(an)*l,fy+np.sin(an)*l)],fill=int(rng.uniform(30,95)),width=1)
    fb=np.asarray(fibre.filter(ImageFilter.GaussianBlur(.6))).astype(np.float32)/255
    pc=pc*(1-fb[...,None]*.35); pc=pc*(1-.22*ss(-9,0,p)[...,None])+.06*np.exp(-((p+2)/1.2)**2)[...,None]
    rgb,a=over(rgb,a,pc.astype(np.float32),1-ss(-1,1,p))
    r=rect_sdf(H,W,80,0); ln=np.exp(-((r)/1.1)**2)*(.45+.55*ss(.35,.6,noise(H,W,60,2)))
    rgb,a=over(rgb,a,np.full((H,W,3),(.16,.13,.11),np.float32),ln*.6)
    save(rgb,a,name)
panel("panel")
# --- brush stroke shape
def stroke(h,w,m,dry,seedcell=5):
    y,x=np.mgrid[0:h,0:w].astype(np.float32)
    top=m+noise(1,w,14,3)[0]*h*.10-h*.03; bot=h-m-noise(1,w,11,3)[0]*h*.10+h*.03
    b=noise(h,w,3,3,sx=.6,sy=16)            # bristles, long in x
    row=noise(h,1,14,3)[:,:1]
    l=m*1.0+(row-.35)*70; r=w-m*1.0-(row[::-1]-.3)*90
    a=ss(-1.5,1.5,y-top)*ss(-1.5,1.5,bot-y)*ss(-3,3,x-l)*ss(-6,6,r-x+(b-.5)*110)
    dr=ss(.62,.98,x/w)*dry; a*=1-dr*ss(.46,.60,b)
    return a,b
h,w=192,1024
a,b=stroke(h,w,16,.55)
ink=np.array([.085,.082,.095])*(1+(b-.5)[...,None]*1.1); ink=ink+.035*ss(.55,.75,noise(h,w,8))[...,None]
save(ink,a*(.965),"ink_button")
a,b=stroke(h,w,16,.5)
red=np.array([.60,.115,.085])*(1+(b-.5)[...,None]*.75)*(1-.18*ss(.5,.75,noise(h,w,6))[...,None])
save(red,a*.98,"red_button")
# thin rule
h,w=48,1024;y,x=np.mgrid[0:h,0:w].astype(np.float32)
c=h/2+(noise(1,w,3,2)[0]-.5)*7; th=(1.2+4.6*np.sin(np.pi*np.clip(x/w,0,1))**.6*(.55+.7*noise(1,w,9,3)[0])); a=1-ss(-1,1.2,np.abs(y-c)-th); a*=1-ss(.6,1,x/w)*ss(.45,.6,noise(h,w,4,3,sx=.8,sy=6))
save(np.full((h,w,3),(.10,.09,.095)),a*.85,"ink_rule")
# brushed check frame + tick (supersampled)
def draw(fn,n,col,size=256):
    S=size*3;im=Image.new("L",(S,S),0);fn(ImageDraw.Draw(im),S);A=np.asarray(im.filter(ImageFilter.GaussianBlur(3))).astype(np.float32)/255
    A=ss(.38,.62,A+(noise(S,S,40,3)-.5)*.35); save(np.full((S,S,3),col,np.float32),A,n,(size,size))
def path(d,pts,ws):
    for i in range(len(pts)-1):
        for t in np.linspace(0,1,120):
            q=(1-t)*np.array(pts[i])+t*np.array(pts[i+1]);r=(1-t)*ws[i]+t*ws[i+1];d.ellipse([q[0]-r,q[1]-r,q[0]+r,q[1]+r],fill=255)
draw(lambda d,S:path(d,[(S*.15,S*.17),(S*.84,S*.14),(S*.86,S*.85),(S*.16,S*.86),(S*.145,S*.15)],[S*.032,S*.022,S*.030,S*.022,S*.018]),"check_box",(.10,.09,.095))
draw(lambda d,S:path(d,[(S*.20,S*.50),(S*.29,S*.60),(S*.43,S*.78),(S*.60,S*.46),(S*.90,S*.10)],[S*.03,S*.062,S*.075,S*.05,S*.012]),"check_tick",(.60,.10,.075))
# paper tag for name plate / list rows : lighter strip with soft ink outline
h,w=192,768;d=rect_sdf(h,w,20,4)+(noise(h,w,60,2)-.5)*5;sh=1-ss(-3,14,d-2)
rgb=np.zeros((h,w,3),np.float32);A=sh*.38
f=noise(h,w,6);pc=np.array([.925,.89,.81])*(1-.10*(f-.3)[...,None])*(1+(noise(h,w,40,3,sx=.25,sy=2)-.5)[...,None]*.08);pc=pc*(1-.25*ss(-8,0,d)[...,None])
rgb,A=over(rgb,A,pc.astype(np.float32),1-ss(-1,1,d));save(rgb,A,"tag")
# preview
P=Image.new("RGBA",(1500,1060),(120,105,92,255))
def put(n,x,y,s=None):
    i=Image.open("ui-paper/"+n+".png"); i=i.resize(s,Image.LANCZOS) if s else i; P.alpha_composite(i,(x,y))
put("panel",10,18);put("ink_button",120,140,(512,96));put("red_button",120,260,(512,96));put("ink_rule",120,390,(700,34));put("tag",120,450,(480,120))
for i in range(2): put("check_box",130+150*i,620,(96,96))
put("check_tick",276,606,(116,116));put("panel",1050,60,(420,300));put("ink_button",1090,150,(200,40));put("red_button",1090,210,(200,40));put("check_box",1320,150,(34,34));put("check_tick",1318,142,(42,42))
P.convert("RGB").save("ui-paper/preview.jpg",quality=92)
