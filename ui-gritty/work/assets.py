"""raw renders -> game textures in ui-gritty/assets.  python assets.py [scene names]"""
import os,sys,numpy as np,cv2
from PIL import Image,ImageFilter
from maps import fbm,ss
W=os.path.dirname(os.path.abspath(__file__));A=os.path.join(os.path.dirname(W),'assets');RAW=W+'/raw/'
o=lambda n:Image.open(RAW+n+'.png').convert('RGBA')
def grade(i,sat=1.,gain=1.,gam=1.):
    a=np.asarray(i).astype(np.float32)/255;l=a[...,:3].mean(-1,keepdims=True);a[...,:3]=np.clip((l+(a[...,:3]-l)*sat)*gain,0,1)**gam;return Image.fromarray((a*255+.5).astype(np.uint8))
def shadow(i,off=(3,6),blur=7,op=.75):
    a=i.split()[3];s=Image.new('L',i.size,0);s.paste(a,off);s=s.filter(ImageFilter.GaussianBlur(blur)).point(lambda v:int(v*op));b=Image.new('RGBA',i.size,(0,0,0,0));b.putalpha(s);b.alpha_composite(i);return b
def fit(i,w,h=None):
    h=h or round(i.height*w/i.width);p=i.convert('RGBa').resize((w,h),Image.LANCZOS).convert('RGBA');rgb=p.convert('RGB').filter(ImageFilter.UnsharpMask(.8,55,2));rgb.putalpha(p.split()[3]);return rgb
def save(i,n):i.save(f'{A}/{n}.png',optimize=True);print(n,i.size)
def inkify(i,seed=1):
    a=np.asarray(i).astype(np.float32)/255;al=a[...,3];l=a[...,:3].mean(-1);h,w=l.shape;lo=cv2.GaussianBlur(l,(0,0),2);m=al>.5;v=np.percentile(lo[m],[4,88]);t=np.clip((lo-v[0])/(v[1]-v[0]),0,1)
    e=((cv2.GaussianBlur(al,(0,0),3.5)<.93)*(al>.4)).astype(np.float32);dry=fbm(h,w,5,3,seed);ink=np.clip(ss(.62-t+.22*(dry-.5),0,.34)*.95+e*.95+.30,0,1)*ss(al,.3,.7)
    ink=cv2.GaussianBlur(ink,(0,0),.9);r=np.zeros((h,w,4),np.uint8);r[...,:3]=(20,16,14);r[...,3]=np.clip(ink,0,1)*255;return Image.fromarray(r)
def inkmask(m,seed):
    h,w=m.shape;n=fbm(h,w,7,4,seed);m=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.2);m=ss(m+.30*(n-.5),.40,.56)*(.72+.28*ss(fbm(h,w,4,3,seed+1),.25,.5));r=np.zeros((h,w,4),np.uint8);r[...,:3]=255;r[...,3]=m*255;return Image.fromarray(r)
def L(m,p,w):cv2.polylines(m,[np.array(p,np.int32)],False,1.,w,cv2.LINE_AA)
def main():
    save(fit(shadow(grade(o('plate'),.75)),1024),'plate')
    save(fit(shadow(grade(o('band'),.45,1.15),(3,8),8,.6),1024),'band')
    save(fit(grade(o('patch'),.5),256),'slot')
    save(fit(shadow(grade(o('rail'),.75),(3,6),5,.8),1024),'posture_rail')
    a=np.asarray(grade(o('fill'),0)).astype(np.float32).copy();h,w=a.shape[:2];y=np.linspace(0,1,h)[:,None,None];a[...,:3]*=(.42+.58*ss(y,0,.30))*(1-.40*ss(y,.80,1.));a[...,:3]*=205/np.percentile(a[...,:3],92);a[...,3]=255;save(Image.fromarray(np.clip(a,0,255).astype(np.uint8)).resize((1024,64),3),'bar_fill')
    save(fit(shadow(grade(o('disc'),.75),(5,10),12,.8),256),'medallion')
    at=Image.new('RGBA',(768,512));ai=at.copy()
    for k in range(6):
        s=o(f'sign{k+1}');c=((k%3)*256,k//3*256)
        # fade the forearms out so a sign sits free on its ground
        yy,xx=np.mgrid[0:s.height,0:s.width]/s.width;fa=1-ss(np.hypot(xx-.5,yy-.5),.40,.49);z=np.asarray(s).copy();z[...,3]=z[...,3]*fa;s=Image.fromarray(z)
        at.paste(fit(shadow(grade(s,.8,1.45),(5,9),7,.9),256),c);ai.paste(fit(inkify(s,k),256),c)
    save(at,'signs_steel');save(ai,'signs_ink')
    save(fit(shadow(o('cast'),(2,7),9,.7),1024),'cast_strip');save(fit(shadow(o('strip'),(2,6),8,.7),640),'paper_strip')
    it=Image.new('RGBA',(1024,512))
    for k,n in enumerate(('kunai','katana','rice','bandage','scroll','coin')):it.paste(fit(shadow(grade(o('it_'+n),.9,1.15),(6,12),9,.8),256),((k%4)*256,k//4*256))
    t=o('chak');t=t.resize((150,int(150*t.height/t.width)),3).crop((26,0,124,197));m=np.zeros((197,98),np.float32)
    for p in(((49,18),(49,172)),((24,40),(74,36)),((22,70),(76,70)),((30,100),(68,96)),((22,128),(76,130)),((26,70),(24,100)),((74,70),(70,98))):cv2.line(m,p[0],p[1],1.,6,cv2.LINE_AA)
    ik=np.asarray(inkmask(m,4)).copy();ik[...,:3]=(78,12,10);t.alpha_composite(Image.fromarray(ik));t=t.rotate(-14,3,expand=True);c=Image.new('RGBA',(256,256));c.paste(t,((256-t.width)//2,(256-t.height)//2),t);it.paste(shadow(c,(4,8),5,.8),(512,256));save(it,'items')
    # status marks, brushed: crossed blades, empty bowl, bound tag, broken plate
    st=Image.new('RGBA',(512,128));S=512;ms=[np.zeros((S,S),np.float32) for _ in range(4)]
    for s in(1,-1):
        q=lambda x,y:(int(256+s*x),int(y));cv2.fillPoly(ms[0],[np.array([q(-190,60),q(-120,82),q(60,268),q(30,300),q(-166,130)],np.int32)],1.);L(ms[0],[q(76,214),q(-14,308)],30);L(ms[0],[q(50,290),q(160,408)],34);cv2.circle(ms[0],q(180,430),24,1.,14,cv2.LINE_AA)
    cv2.ellipse(ms[1],(256,210),(190,40),0,0,360,1.,22,cv2.LINE_AA);cv2.ellipse(ms[1],(256,214),(186,200),0,8,172,1.,34,cv2.LINE_AA);L(ms[1],[(190,420),(322,420)],36);L(ms[1],[(330,60),(430,190)],16);L(ms[1],[(300,70),(392,196)],16)
    L(ms[2],[(160,60),(352,54),(356,456),(156,460),(160,60)],26);L(ms[2],[(80,180),(432,330)],34);L(ms[2],[(432,176),(80,336)],34);cv2.circle(ms[2],(256,256),44,1.,-1,cv2.LINE_AA)
    cv2.fillPoly(ms[3],[np.array([(50,250),(230,190),(210,250),(250,280),(226,340),(70,390)],np.int32)],1.);cv2.fillPoly(ms[3],[np.array([(270,176),(456,120),(470,260),(262,330),(290,274),(250,238)],np.int32)],1.);L(ms[3],[(120,440),(400,440)],18)
    for x,y in((100,300),(420,190)):cv2.circle(ms[3],(x,y),20,0.,-1,cv2.LINE_AA)
    for k,m in enumerate(ms):st.paste(inkmask(m,k+10).resize((128,128),3),(k*128,0))
    save(st,'status_ink')
    save(fit(shadow(o('sheet'),(5,12),14,.75),690,1024),'sheet');save(fit(shadow(grade(o('hang'),.5,1.1),(5,12),14,.7),779,1024),'hanging')
    for n in('chak','chakb'):save(fit(shadow(o(n),(4,10),9,.7),389,512),'slip_blank' if n=='chak' else 'slip_fire')
    save(fit(shadow(grade(o('bar'),.75),(3,7),6,.8),1024),'stat_bar');save(fit(shadow(grade(o('vplate'),.75),(4,9),9,.8),768),'plate_small')
def extra():
    pl=np.asarray(o('plate')).astype(np.float32)/255;al=pl[...,3];lum=pl[...,:3].mean(-1);h,w=al.shape
    # heat creeping in from the rim of the plate, only in combat
    d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5);n=fbm(h,w,60,5,9,.6);n2=fbm(h,w,9,3,10);e=np.exp(-d/(15*(.35+1.3*n)))*(al>.5)*(.55+.45*n2)*(.6+1.1*np.clip(lum*2.2,0,1));out=cv2.GaussianBlur((al>.5).astype(np.float32),(0,0),13)*(al<=.5)*.42*(.5+n)
    hot=np.clip(np.exp(-d/5.)*(n>.45)*1.1,0,1)[...,None];c=np.array((104,10,6.))*(1-hot)+np.array((158,30,12.))*hot;z=np.zeros((h,w,4),np.float32);z[...,:3]=np.where((al>.5)[...,None],c,np.array((96,8,4.)));z[...,3]=np.clip(np.where(al>.5,e*.80,out*.8),0,1)*235;save(fit(Image.fromarray(z.astype(np.uint8)),1024),'plate_heat')
    # blood: the bloodied render, cut out by the splash
    b=np.asarray(grade(o('platebl'),1.1,1.55)).astype(np.float32).copy();m=cv2.imread(W+'/maps/blood.png',-1).astype(np.float32)/65535;pad=np.zeros((480,2040),np.float32);pad[48:432,60:1980]=cv2.resize(m,(1920,384),interpolation=cv2.INTER_AREA);b[...,3]*=pad*.96;save(fit(Image.fromarray(b.astype(np.uint8)),1024),'plate_blood')
    # small marks cut into the steel: empty bowl, bound seal
    st=np.asarray(Image.open(A+'/status_ink.png')).astype(np.float32)/255;mk=Image.new('RGBA',(256,128))
    for i,k in enumerate((1,2)):
        a=cv2.resize(st[:,k*128:k*128+128,3],(512,512),interpolation=cv2.INTER_CUBIC);a=ss(cv2.GaussianBlur(a,(0,0),5),.3,.55);hi=np.clip(np.roll(a,(9,6),(0,1))-a,0,1);sh=np.clip(a-np.roll(a,(12,8),(0,1))*.75,0,1);r=np.zeros((512,512,4),np.float32);al2=np.clip(a*.92+hi*.8,0,1);col=np.array((222,184,108.))*(1-.72*sh[...,None])*(a[...,None])+np.array((214,208,192.))*(hi*(1-a))[...,None];r[...,:3]=np.where(al2[...,None]>.02,col/np.maximum(np.maximum(a,hi*(1-a)),.02)[...,None],0);r[...,3]=al2*255;mk.paste(fit(Image.fromarray(np.clip(r,0,255).astype(np.uint8)),128),(i*128,0))
    save(mk,'marks_cut')
    save(fit(shadow(grade(o('bandn'),.45,1.2),(3,7),7,.6),1024),'strap')
    save(fit(shadow(o('plain'),(5,12),14,.75),690,1024),'sheet_plain');save(fit(shadow(o('wide'),(5,12),14,.75),1024),'sheet_wide');save(fit(grade(o('board'),.8,.9),1024),'board')
    save(fit(shadow(o('seal'),(6,12),12,.75),256),'seal');save(fit(shadow(grade(o('nail'),.8),(8,16),10,.85),64),'nail')
    for n in('kunai','katana','rice','bandage','scroll'):save(fit(shadow(grade(o('it_'+n),.9,1.1),(8,16),10,.8),512),'item_'+n)
    save(fit(shadow(grade(o('it_coin'),.9,1.15),(6,12),9,.8),64),'coin')
    c=o('chak').crop((60,20,470,680));c=c.resize((280,int(280*c.height/c.width)),3);tg=np.zeros((c.height,280),np.float32);s=280/98
    for p in(((49,24),(49,150)),((24,42),(74,38)),((22,70),(76,70)),((30,100),(68,96)),((22,124),(76,126)),((26,70),(24,100)),((74,70),(70,98))):cv2.line(tg,tuple(int(q*s) for q in p[0]),tuple(int(q*s) for q in p[1]),1.,16,cv2.LINE_AA)
    ik=np.asarray(inkmask(tg,4)).copy();ik[...,:3]=(78,12,10);c.alpha_composite(Image.fromarray(ik));c=c.rotate(-14,3,expand=True);z=Image.new('RGBA',(560,560));z.paste(c,((560-c.width)//2,(560-c.height)//2),c);save(fit(shadow(z,(8,16),10,.8),512),'item_tag')
def tiles():
    for n in('title','fallen'):
        i=Image.open(f'{W}/bg/{n}.jpg').convert('RGB')
        for k in range(4):i.crop((k%2*960,k//2*540,k%2*960+960,k//2*540+540)).save(f'{A}/{n}_{k+1}.png',optimize=True)
def rain(img,n,seed,op,bright,ang=.10,ln=(30,120)):
    r=np.random.RandomState(seed);h,w=img.shape[:2];m=np.zeros((h,w),np.float32)
    for i in range(n):
        x,y=r.rand()*w*1.1-60,r.rand()*h*1.2-100;l=r.uniform(*ln);z=r.rand();cv2.line(m,(int(x*16),int(y*16)),(int((x+ang*l)*16),int((y+l)*16)),float(.25+.75*z*z),1 if z<.93 else 2,cv2.LINE_AA,4)
    m=cv2.GaussianBlur(m,(0,0),.7)*op;m=m*(.35+.65*np.clip(img.mean(-1)*2.2,0,1));return np.clip(img+(np.array(bright)-img)*m[...,None],0,1)
def film(a,seed=0,vig=.45,g=.007):
    h,w=a.shape[:2];yy,xx=np.mgrid[0:h,0:w];d=np.hypot((xx-w/2)/(w/2),(yy-h/2)/(h/2));a=a*(1-vig*ss(d,.45,1.35))[...,None];b=cv2.GaussianBlur(np.clip(a-.72,0,1).astype(np.float32),(0,0),22);a=a+b*1.1;return np.clip(a+np.random.RandomState(seed).randn(h,w,1)*g*(.4+a.mean(-1,keepdims=True)),0,1)
def scenes(names):
    B=os.path.join(W,'bg');os.makedirs(B,exist_ok=True)
    for n in names:
        a=np.asarray(Image.open(RAW+n+'.png').convert('RGB')).astype(np.float32)/255
        if n=='bg_night':a=film(rain(a,1500,1,.42,(.72,.80,.90)),1,.5)
        if n=='bg_day':
            l=a.mean(-1,keepdims=True);a=np.clip((l+(a-l)*1.22)*1.28*np.array((1.03,1.,.96)),0,1);a=film(a,1,.18,.006)
        if n in('fallen','bg_creation'):a=film(rain(a,700,5,.26,(.70,.80,.92)),2,.5)
        if n=='title':a=film(rain(a,700,2,.34,(.70,.80,.92),ln=(40,190)),2,.55,.014)
        Image.fromarray((a*255).astype(np.uint8)).save(f'{B}/{n}.jpg',quality=95)
        if n=='bg_night':
            b=cv2.GaussianBlur(a.astype(np.float32),(0,0),13)*.62;l=b.mean(-1,keepdims=True);b=l+(b-l)*.75;Image.fromarray((film(b,3,.6,.006)*255).astype(np.uint8)).save(f'{B}/menu_blur.jpg',quality=94)
if __name__=='__main__':
    if sys.argv[1:]==['extra']:extra();tiles()
    elif len(sys.argv)>1:scenes(sys.argv[1:])
    else:main()




