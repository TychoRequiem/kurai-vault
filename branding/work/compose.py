"""grade, rain, crops, flat versions, emoji, overview. python compose.py [step ...]"""
import sys,os;sys.dont_write_bytecode=True
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
import flat
from flat import STEEL,DARK,FS,FN,rgba
W=os.path.dirname(os.path.abspath(__file__));B=os.path.dirname(W);R=W+'/raw/';UI=os.path.join(os.path.dirname(B),'ui-gritty','work','raw')+'/'
for d in('logo','mark','roblox','discord','discord/emoji','social'):os.makedirs(f'{B}/{d}',exist_ok=True)
def load(n):return np.array(Image.open(n if ':' in n else R+n+'.png').convert('RGB'),np.float32)/255
def fit(a,w,h):return np.clip(cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if a.shape[1]>w else cv2.INTER_CUBIC),0,1)
def rain(h,w,n,seed,s=1.):
    """thin falling streaks in three depths"""
    r=np.random.RandomState(seed);o=np.zeros((h,w),np.float32)
    for k,(fr,L,th,al,bl) in enumerate(((.62,34,1,.20,.5),(.30,74,1,.30,.7),(.08,150,2,.26,2.0))):
        l=np.zeros((h,w),np.float32)
        for i in range(int(n*fr)):
            x,y=r.rand()*w,r.rand()*(h+200)-100;q=L*s*(.6+.8*r.rand());dx=q*.055+r.randn()*1.5;cv2.line(l,(int(x*16),int(y*16)),(int((x+dx)*16),int((y+q)*16)),float(al*(.4+.6*r.rand())),max(1,int(th*s)),cv2.LINE_AA,4)
        o=np.maximum(o,cv2.GaussianBlur(l,(0,0),bl*s))
    return o
def grade(a,rn=0,seed=1,exp=1.,con=1.10,warm=1.,vig=.45,sat=1.08,glow=.16,s=1.,grain=.010,black=.0,tint=(.97,1.,1.025)):
    h,w=a.shape[:2];a=np.clip((a-black)/(1-black),0,1)*exp;l=a.mean(2,keepdims=True)
    hi=cv2.GaussianBlur(a*np.clip((a.max(2,keepdims=True)-.55)/.45,0,1),(0,0),w/70);a=1-(1-np.clip(a,0,1))*(1-hi*glow*2)
    a=np.clip(a,0,1);m=.32;a=np.clip(m+(a-m)*con,0,1)*.999
    l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    # richer lantern orange, cooler shadows
    d=np.clip((a[...,0]-a[...,2])*2.2,0,1)[...,None]*warm;a=a*(1-d)+a*np.array((1.04,.86,.62),np.float32)*d;a=a*np.array(tint,np.float32)
    if rn:a=a+rain(h,w,rn,seed,s)[...,None]*np.array((.62,.72,.84),np.float32)*(.35+.65*np.clip(l*2.2,0,1))
    yy,xx=np.mgrid[-1:1:h*1j,-1:1:w*1j];v=1-vig*np.clip((xx**2+yy**2)/2,0,1)**1.3;a=a*v[...,None].astype(np.float32)
    a=a+np.random.RandomState(9).randn(h,w,1)*grain;return np.clip(a,0,1)
def save(a,p,q=94):
    im=a if isinstance(a,Image.Image) else Image.fromarray((a*255+.5).astype(np.uint8));p=f'{B}/{p}';im.save(p,quality=q,subsampling=0) if p.endswith('.jpg') else im.save(p,optimize=True);print(os.path.relpath(p,B),im.size,os.path.getsize(p)//1024,'KB')
def trim(im,pad):
    x0,y0,x1,y1=im.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox();c=im.crop((x0,y0,x1,y1));o=Image.new('RGBA',(c.width+2*pad,c.height+2*pad),(0,0,0,0));o.paste(c,(pad,pad));return o
def over(a,logo,w,cx,cy,shadow=.6):
    """logo with a soft shadow so it sits in the picture"""
    im=Image.fromarray((a*255).astype(np.uint8)).convert('RGBA');g=logo.resize((w,round(logo.height*w/logo.width)),3);x,y=int(cx-g.width/2),int(cy-g.height/2);sh=np.zeros(a.shape[:2],np.float32);al=np.array(g.getchannel('A'),np.float32)/255;sh[y:y+g.height,x:x+g.width]=al;sh=cv2.GaussianBlur(sh,(0,0),w/40);b=np.array(im.convert('RGB'),np.float32)*(1-shadow*sh[...,None]);im=Image.fromarray(b.astype(np.uint8)).convert('RGBA');im.alpha_composite(g,(x,y));return np.array(im.convert('RGB'),np.float32)/255
def lift(im,g=1.,gam=1.):
    a=np.array(im,np.float32)/255;a[...,:3]=np.clip(a[...,:3]**gam*g,0,1);return Image.fromarray((a*255).astype(np.uint8))
# ---- flat one-colour lockups
def flatlogo(col,stacked):
    S=300;L=cv2.imread(W+'/maps/letters.png',0).astype(np.float32)/255;h,w=L.shape;k=2;L=cv2.resize(L,(w*k,h*k),interpolation=cv2.INTER_CUBIC);L=np.clip((cv2.GaussianBlur(L,(0,0),2)-.5)*3+.5,0,1);h,w=L.shape
    o=np.zeros((h,w),np.float32);c=60*k;m=3;p=np.array([(c,m),(w-c,m),(w-m,c),(w-m,h-c),(w-c,h-m),(c,h-m),(m,h-c),(m,c)]);cv2.fillPoly(o,[p],1.,cv2.LINE_AA)
    for sx in(-1,1):
        for y in(-.72,0,.72):cv2.circle(o,(int(w/2+sx*3.52*S*k),int(h/2+y*S*k)),int(.10*S*k),0.,-1,cv2.LINE_AA)
    o=o*(1-L);sz=int((.98 if stacked else .60)*S*k);tr=.12*sz;f=FS(sz);t='The Return';tw=sum(f.getlength(q)+tr for q in t)-tr;H=h+int(sz*(1.30 if stacked else 1.36));im=Image.new('L',(w,H),0);im.paste(Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)),(0,0));d=ImageDraw.Draw(im);x=(w-tw)/2
    for q in t:d.text((x,h+sz*1.14),q,font=f,fill=255,anchor='ls',stroke_width=int(sz*.012));x+=f.getlength(q)+tr
    r=rgba(np.array(im,np.float32)/255,col);T=2400 if not stacked else 1600;g=trim(r,0);g=g.resize((T-80,round(g.height*(T-80)/g.width)),3);return trim(g,40)
def svg(name,col):
    o=(flat.mark_a()>.5).astype(np.uint8);cs,_=cv2.findContours(o,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);d=''.join('M'+'L'.join(f'{x/2:.1f} {y/2:.1f}' for x,y in cv2.approxPolyDP(c,3,True)[:,0])+'Z' for c in cs if cv2.contourArea(c)>500)
    open(f'{B}/mark/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="{col}" d="{d}"/></svg>')
def heal(im,x,y,px):
    """take out the stray scratch standing on the R"""
    a=np.array(im);m=np.zeros(a.shape[:2],np.uint8);w,h=int(px*.03),int(px*.085);m[y-h:y+h,x-w:x+w]=255;a[...,:3]=cv2.inpaint(a[...,:3].copy(),m,5,cv2.INPAINT_TELEA);return Image.fromarray(a)
def logos():
    for n in('wide','stacked'):
        im=trim(heal(Image.open(R+f'logo_{n}.png').convert('RGBA'),*((1208,168,204) if n=='wide' else (1010,170,248))),40);T=2400 if n=='wide' else 1800;save(im.resize((T,round(im.height*T/im.width)),3),f'logo/kurai-logo-{n}.png')
        for c,q in((STEEL,'light'),(DARK,'dark')):save(flatlogo(c,n=='stacked'),f'logo/kurai-logo-{n}-flat-{q}.png')
    im=trim(Image.open(R+'mark.png').convert('RGBA'),0);s=int(max(im.size)*1.1);o=Image.new('RGBA',(s,s),(0,0,0,0));o.paste(im,((s-im.width)//2,(s-im.height)//2));save(o.resize((1024,1024),3),'mark/kurai-mark-steel.png')
    for c,q in((STEEL,'light'),(DARK,'dark')):save(rgba(flat.mark_a(),c).resize((1024,1024),3),f'mark/kurai-mark-flat-{q}.png');svg('kurai-mark-flat-'+q,'#%02x%02x%02x'%c)
def icons():
    save(fit(grade(load('icon_hood'),110,3,exp=1.22,con=1.20,vig=.30,s=1.6,sat=1.15),512,512),'roblox/icon-main-512.png')
    k=grade(load('icon_mark'),70,5,exp=1.15,con=1.18,vig=.55,s=1.6)
    save(fit(k,512,512),'roblox/icon-alt-mark-512.png');save(fit(grade(load('icon_plate'),90,7,exp=1.18,con=1.18,vig=.45,s=1.6),512,512),'roblox/icon-alt-plate-512.png')
    save(fit(k[70:954,70:954],512,512),'roblox/group-icon-512.png')
    save(fit(grade(load('icon_mark'),0,5,exp=1.15,con=1.18,vig=.75,s=1.6),512,512),'discord/server-icon-512.png')
def lk(n='wide'):return Image.open(f'{B}/logo/kurai-logo-{n}.png').convert('RGBA')
def wides():
    save(fit(grade(load('rainplate'),420,1,exp=.86,con=1.22,vig=.45,sat=1.0,black=.02),1920,1080),'roblox/thumb-1-headband-1920x1080.jpg')
    save(over(grade(load('lone'),620,2,exp=.98,con=1.32,vig=.40,glow=.20,sat=1.0),lk(),760,960,190),'roblox/thumb-2-lantern-street-1920x1080.jpg')
    save(grade(load('duel'),560,3,exp=.80,con=1.42,vig=.50,glow=.22,sat=1.05,black=.05,tint=(.93,1.0,1.03)),'roblox/thumb-3-face-off-1920x1080.jpg')
    save(grade(load('splash'),620,4,exp=1.12,con=1.24,vig=.35,glow=.25),'discord/invite-splash-1920x1080.jpg')
    save(fit(grade(load('banner'),260,6,exp=1.12,con=1.18,vig=.50,s=1.3),960,540),'discord/server-banner-960x540.png')
    save(over(grade(load('header'),300,8,exp=.78,con=1.40,vig=.45,sat=1.05,black=.05,tint=(.93,1.0,1.03)),lk(),560,750,300,.5),'social/header-1500x500.jpg')
def emoji():
    J=dict(plate=('plate_e',1.05,.95),kunai=(UI+'it_kunai.png',1.55,.85),scroll=(UI+'it_scroll.png',1.35,.9),lantern=('lantern_e',1.05,1.15),coin=(UI+'it_coin.png',2.2,.85),mark=(B+'/mark/kurai-mark-steel.png',1.1,.95))
    for n,(p,g,gm) in J.items():
        im=trim(Image.open(p if ':' in p else R+p+'.png').convert('RGBA'),0);im=lift(im,g*np.array((1,.80,.50)) if n=='lantern' else g,gm);s=max(im.size);o=Image.new('RGBA',(s,s),(0,0,0,0));o.paste(im,((s-im.width)//2,(s-im.height)//2));q=o.resize((122,122),Image.LANCZOS);c=Image.new('RGBA',(128,128),(0,0,0,0));c.paste(q,(3,3));save(c,f'discord/emoji/kurai_{n}.png')
def sheet():
    C=Image.new('RGB',(2400,3190),(16,17,20));d=ImageDraw.Draw(C);op=lambda p:Image.open(f'{B}/{p}').convert('RGBA')
    def put(p,x,y,w,h=None):
        im=op(p) if isinstance(p,str) else p;h=h or round(im.height*w/im.width);im=im.resize((w,h),3);C.paste(im,(x,y),im);return h
    def lab(t,x,y,a='la'):d.text((x,y),t,font=FN(24),fill=(150,145,134),anchor=a)
    def head(t,y):d.text((60,y),t,font=FS(44),fill=(217,180,105))
    def circ(p,s):
        im=op(p).resize((s*4,s*4),3);m=Image.new('L',(s*4,s*4),0);ImageDraw.Draw(m).ellipse((0,0,s*4-1,s*4-1),fill=255);o=Image.new('RGBA',im.size);o.paste(im,(0,0),m);return o.resize((s,s),3)
    head('Logo and mark',40);put('logo/kurai-logo-wide.png',60,130,1040);put('logo/kurai-logo-stacked.png',1150,120,690);put('mark/kurai-mark-steel.png',1930,130,340)
    put('logo/kurai-logo-wide-flat-light.png',60,560,460);d.rectangle((560,540,1100,750),fill=STEEL);put('logo/kurai-logo-wide-flat-dark.png',600,560,460);put('logo/kurai-logo-stacked-flat-light.png',1200,520,440);put('mark/kurai-mark-flat-light.png',1930,540,170);d.rectangle((2110,540,2280,710),fill=STEEL);put('mark/kurai-mark-flat-dark.png',2110,540,170)
    head('Roblox',800);x=60
    for p,t in(('icon-main','Game icon'),('icon-alt-mark','Alternative 1'),('icon-alt-plate','Alternative 2'),('group-icon','Group icon')):put(f'roblox/{p}-512.png',x,890,400);lab(t,x,1300);x+=430
    lab('Real size, 150 px',1810,890);y=930
    for p in('icon-main','icon-alt-mark','icon-alt-plate'):put(f'roblox/{p}-512.png',1810 if p!='icon-alt-mark' else 1985,930 if p!='icon-alt-plate' else 1105,150)
    put('roblox/group-icon-512.png',1985,1105,150)
    for i,(p,t) in enumerate((('thumb-1-headband','Thumbnail 1'),('thumb-2-lantern-street','Thumbnail 2'),('thumb-3-face-off','Thumbnail 3'))):put(f'roblox/{p}-1920x1080.jpg',60+i*770,1370,740);lab(t,60+i*770,1796)
    head('Discord and social',1870);C.paste(circ('discord/server-icon-512.png',400),(60,1960),circ('discord/server-icon-512.png',400));lab('Server icon in a circle',60,2380)
    for s,xx in((96,490),(48,610),(32,680)):c=circ('discord/server-icon-512.png',s);C.paste(c,(xx,1960),c);lab(f'{s}',xx+s//2,2070,'ma')
    put('discord/server-banner-960x540.png',780,1960,711);lab('Server banner',780,2380);put('discord/invite-splash-1920x1080.jpg',1529,1960,711);lab('Invite splash',1529,2380)
    put('social/header-1500x500.jpg',60,2450,1500);lab('Social header 1500x500',60,2970);d.rounded_rectangle((1620,2450,2340,2950),14,fill=(49,51,56))
    E=('plate','kunai','scroll','lantern','coin','mark')
    for i,n in enumerate(E):put(f'discord/emoji/kurai_{n}.png',1660+(i%3)*225,2470+(i//3)*150,128);put(f'discord/emoji/kurai_{n}.png',1660+i*62,2790,48);put(f'discord/emoji/kurai_{n}.png',1660+i*62,2860,22);put(f'discord/emoji/kurai_{n}.png',2060+i*42,2800,32)
    lab('Emoji at 128, 48, 32 and 22 px',1620,2970);x=60
    for n,c in(('Near black','#0B0B0D'),('Cloth','#17181B'),('Bone','#C9C2B3'),('Gold','#D9B469'),('Dried red','#8A1713'),('Cold blue','#3A6580')):d.rectangle((x,3040,x+350,3100),fill=c,outline=(60,60,64));lab(f'{n}  {c}',x,3112);x+=386
    save(C,'sheet.jpg',90)
if __name__=='__main__':
    for n in sys.argv[1:] or('logos','icons','wides','emoji','sheet'):globals()[n]()
