"""Draws the HUD and the play menu the way Roblox lays them out, before and after, so they can be compared without Studio's camera."""
import numpy as np,cv2,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
P=r'C:\Users\matvo\Documents\Claude Game\\';A=P+r'ui-gritty\assets\\';N=P+r'ui-gritty\refine\out\\';F=P+r'branding\fonts\\'
FN={'acc':F+'AccanthisADFStd-Regular.otf','num':F+'SourceSansPro-Semibold.ttf','tit':r'C:\Windows\Fonts\segoeuib.ttf'}
_c={}
def tex(p):
    if p not in _c:_c[p]=Image.open(p).convert('RGBA')
    return _c[p]
def font(f,ts):
    """Roblox TextSize is the height of a line, not the em size"""
    f0=ImageFont.truetype(FN[f],1000);a,b=f0.getmetrics();return ImageFont.truetype(FN[f],max(1,round(ts*1000/(a+b)*2))/2)
hexc=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5))
class C:
    def __init__(s,bg):s.i=bg.convert('RGBA')
    def img(s,p,x,y,w,h,tint='#ffffff',t=0.,rect=None,flip=False,clip=None):
        im=tex(p)
        if rect:im=im.crop(rect)
        if flip:im=im.transpose(Image.FLIP_LEFT_RIGHT)
        w,h=max(1,round(w)),max(1,round(h));a=np.asarray(im.convert('RGBa').resize((w,h),Image.BILINEAR if w>im.width else Image.BOX if w*2.2<im.width else Image.BILINEAR).convert('RGBA')).astype(np.float32).copy();a[...,:3]*=np.array(hexc(tint))/255.;a[...,3]*=1-t
        im=Image.fromarray(a.astype(np.uint8))
        if clip:im=im.crop((0,0,max(1,round(clip*w)),h))
        s.i.alpha_composite(im,(max(0,round(x)),max(0,round(y)))) if x>=0 and y>=0 else s._neg(im,round(x),round(y))
    def _neg(s,im,x,y):
        im=im.crop((max(0,-x),max(0,-y),im.width,im.height));s.i.alpha_composite(im,(max(0,x),max(0,y)))
    def box(s,x,y,w,h,c,t=0.):
        o=Image.new('RGBA',s.i.size);ImageDraw.Draw(o).rectangle((round(x),round(y),round(x)+max(1,round(w))-1,round(y)+max(1,round(h))-1),fill=(*hexc(c),round(255*(1-t))));s.i.alpha_composite(o)
    def frame(s,x,y,w,h,c,t,th=1.5):
        o=Image.new('RGBA',(s.i.width*2,s.i.height*2));ImageDraw.Draw(o).rectangle([round(2*v) for v in(x-th,y-th,x+w+th,y+h+th)],outline=(*hexc(c),round(255*(1-t))),width=round(th*2));s.i.alpha_composite(o.resize(s.i.size,Image.BOX))
    def text(s,parts,x,y,w,h,f,ts,c='#ffffff',al='l',va='c',stroke=1.,t=0.):
        """parts: str or [(str,colour)]; stroke = Roblox TextStrokeTransparency"""
        if isinstance(parts,str):parts=[(parts,c)]
        ft=font(f,ts);L=sum(ft.getlength(p) for p,_ in parts);X=x if al=='l' else x+w-L if al=='r' else x+(w-L)/2;a,b=ft.getmetrics();Y=y+(h-(a+b))/2 if va=='c' else y if va=='t' else y+h-(a+b)
        o=Image.new('RGBA',s.i.size);d=ImageDraw.Draw(o)
        for p,cc in parts:
            if stroke<1:
                for dx in(-1,0,1):
                    for dy in(-1,0,1):
                        if dx or dy:
                            q=Image.new('RGBA',s.i.size);ImageDraw.Draw(q).text((X+dx,Y+dy),p,font=ft,fill=(0,0,0,round(255*(1-stroke)*.33)));o.alpha_composite(q)
            ImageDraw.Draw(o).text((X,Y),p,font=ft,fill=(*hexc(cc),round(255*(1-t))));X+=ft.getlength(p)
        s.i.alpha_composite(o)
TOP=58
ST=dict(name='Tycho Akafura',hp=(286,420),ck=(312,600),hun=.62,money=1240,held=1,tags=(),cool=None,combat=False,area=None)
def before(bg,st):
    W,H=bg.size;c=C(bg);s=min(max(min(W/1330,H/620),.5),1);X,Y=W/2,H
    ox=X-625*s;oy=H-76*s-32*s if False else H-76*s-32
    ox,oy=X-625*s,(H-76*s)-32*s
    for l,x in((1,-35),(0,885)):c.img(A+'strap.png',ox+x*s,oy+1*s,400*s,62*s,flip=not l)
    for i in range(10):
        sx=ox+(30+62*i if i<5 else 916+62*(i-5))*s;sy=oy+4*s;full=i in(0,1)
        if full:
            c.img(A+('item_katana.png','item_kunai.png')[i],sx,sy,56*s,56*s);c.text(('Katana','Kunai')[i],sx,sy,56*s,56*s,'acc',12*s,'#d9b469' if i==st['held']-1 else '#c9c2b3','c','b')
        c.text(str((i+1)%10),sx,sy+3*s,56*s,16*s,'num',15*s,'#d9b469' if full and i==st['held']-1 else '#c9c2b3','c',t=.1 if full else .65)
    w,h=561*s,132*s;x,y=X-w/2,H-10*s-h;c.img(A+'plate.png',x,y,w,h)
    if st['combat']:c.img(A+'plate_heat.png',x,y,w,h,t=.1)
    for k,(yy,hh,col) in dict(hp=(.332,.207,'#9e1614'),ck=(.593,.145,'#3a688c')).items():
        c.img(A+'bar_fill.png',x+.101*w,y+yy*h,.799*w,hh*h,col,clip=st[k][0]/st[k][1])
        c.text(f'{st[k][0]} / {st[k][1]}',x+.101*w,y+yy*h,.799*w-8,hh*h,'acc',(20 if k=='hp' else 16)*s,'#ffffff' if k=='hp' else '#ece6d8','r',stroke=.55)
    c.box(x+.937*w-2,y+.4*h,4*s,.24*h,'#1c1c1e',.1);c.box(x+.937*w-2,y+.4*h,4*s,.24*h*st['hun'],'#b08e4e')
    c.text(st['name'],x+.104*w,y+.115*h,.5*w,.2*h,'acc',20*s,'#cdc7b8','l',stroke=.6);c.text(f'$ {st["money"]}',x+.65*w,y+.115*h,.246*w,.2*h,'acc',17*s,'#cdc7b8','r',stroke=.6)
    if st['tags']:c.text('   '.join(st['tags']),x,y+.755*h,w,18*s,'acc',16*s,'#beaa82','c',stroke=.3)
    if st['area']:
        ax=.496*W;c.text(st['area'][0],ax-250,TOP+(.0462*(H-TOP)-50)+27,500,58,'tit',46,'#e8e0d5','c',stroke=.53);c.text('- '+st['area'][1]+' -',ax-300,TOP+(.0462*(H-TOP)-50)+27+39,600,38,'tit',20,'#bebebe','c',stroke=.58)
    for i,l in enumerate(('Server Version: 0','Position: -15734,-72,1574','Server Region: Unknown','Server Uptime: 0:00:00:22','Server Heartbeat: 0.43253')):c.text(l,W-300,H-15*(5-i)-(20 if i<3 else 0),300,15,'tit',14,'#ffffff','r',stroke=.75)
    c.text('60 FPS',4,H-42,60,22,'tit',18,'#ffffff','l',stroke=.75)
    c.img(A+'plate_small.png',W-148,H-156,132,34);c.text('RESET',W-148,H-156,132,34,'acc',17,'#ddd4c0','c')
    for x0 in(102,140):c.img(A+'plate_small.png',x0,TOP-32,32,32)
    return c.i
INK='#1d1612'
def after(bg,st,touch=False,sc=None):
    W,H=bg.size;c=C(bg);stack=touch and W<1000
    s=sc or (min(max(min(W/660,H/520),.55),1) if stack else min(max(min(W/1500,H/850),.6),1.6));X=W/2
    w,h=500*s,118*s;x=X-w/2;y=H+(4-(68 if stack else 0))*s-h
    if stack:fw=596;pos=[60*i for i in range(10)];oy=H-(4+72)*s
    else:fw=1088;pos=[60*i if i<5 else 792+60*(i-5) for i in range(10)];oy=H-(23.6+72)*s
    ox=X-fw/2*s
    for l,q in((1,-34),(0,fw-326)):c.img(A+'strap.png',ox+q*s,oy-1*s,360*s,74*s,rect=(0,0,734,151),flip=not l)
    items={0:('item_katana.png','Katana'),1:('item_kunai.png','Kunai'),2:(None,'Fire Ball'),7:('item_scroll.png','Scroll')}
    for i in range(10):
        sx,sy=ox+pos[i]*s,oy+8*s;q=items.get(i);held=q and i==st['held']-1
        c.img(N+'slot.png',sx,sy,56*s,56*s,'#ffffff',0 if q else .25)
        if held:c.box(sx+4*s,sy+4*s,48*s,48*s,'#d9b469',.86)
        if q:
            cool=st['cool']==i
            if q[0]:c.img(A+q[0],sx+2*s,sy+2*s,52*s,52*s,'#6e6960' if cool else '#ffffff')
            if not q[0] or held:c.text(q[1],sx,sy,56*s,54*s,'acc',14*s,'#f0dcae' if held else '#6e6960' if cool else '#ddd4c0','c','b' if q[0] else 'c',stroke=.35)
            if cool:c.box(sx+3*s,sy+(3+50*.45)*s,50*s,50*.55*s,'#000000',.6)
        if held:c.frame(sx+3*s,sy+3*s,50*s,50*s,'#d9b469',0,1.5)
        c.text(str((i+1)%10),sx+6*s,sy+3*s,48*s,16*s,'num',15*s,'#f0cf8a' if held else '#ddd4c0','l',t=0 if q else .4,stroke=.4)
    c.img(N+'hud_plate.png',x,y,w,h)
    if st['combat']:c.img(N+'hud_heat.png',x,y,w,h,t=.05)
    for k,(yy,hh,col,edge) in dict(hp=(.256,.229,'#a81a16','#e8b9a0'),ck=(.5537,.1364,'#3a688c','#b9d2e0'),hu=(.746,.05,'#b08a3e','#e6cf98')).items():
        v=st['hun'] if k=='hu' else st[k][0]/st[k][1];bx,bw=x+.112*w,.7765*w
        if k=='hp':c.img(A+'bar_fill.png',bx,y+yy*h,bw,hh*h,'#968064',clip=min(1,v+.08) if v<1 else 1)
        c.img(A+'bar_fill.png',bx,y+yy*h,bw,hh*h,col,clip=v)
        if v<1:c.box(bx+bw*v-1.5,y+yy*h,1.5,hh*h,edge,.25)
        if k!='hu':
            b=k=='hp';c.text([(str(st[k][0]),'#f4eee0'),(f' / {st[k][1]}','#b9b09f')],bx,y+yy*h-(0 if b else .5),bw-7*s,hh*h,'num',(22 if b else 16)*s,al='r',stroke=.35)
    c.text(st['name'],x+.114*w,y+.06*h,.5*w,.2*h,'acc',20*s,'#e6dfcf','l',stroke=.35)
    c.img(N+'coin.png',x+.8885*w-17*s,y+.16*h-8.5*s,17*s,17*s);c.text(f'{st["money"]:,}',x+.5*w,y+.06*h,.3885*w-22*s,.2*h,'num',17*s,'#e6dfcf','r',stroke=.35)
    tx=0;ws=[font('acc',17*s).getlength(t)+34*s for t in st['tags']];tx=X-(sum(ws)+8*s*(len(ws)-1))/2
    for t,q in zip(st['tags'],ws):
        c.img(A+'paper_strip.png',tx,y-24*s,q,29*s);c.text(t,tx,y-24*s,q,28*s,'acc',17*s,'#5c0d0b' if t in('Knocked','Starving') else INK,'c');tx+=q+8*s
    if st['area']:
        q=min(max(min(W/1300,H/720),.8),1.4);bw,bh=470*q,72*q;by=TOP+6+2*q;c.img(N+'banner.png',X-bw/2,by,bw,bh);c.text(st['area'][0],X-300,by+6*q,600,36*q,'acc',33*q,'#efe6d2','c',stroke=.53)
        for k in range(round(215*q)):
            for sg in(-1,1):c.box(X+sg*k,by+43*q,1,1,'#8f7440',.1+.9*k/(215*q))
        c.text(st['area'][1],X-400,by+44*q,800,20*q,'acc',16*q,'#c9c2b3','c',stroke=.58)
    for i,x0 in enumerate((102,140)):c.img(A+'plate_small.png',x0,TOP-32,32,32)
    c.img(N+'play_plate.png',178,TOP-32,104,32,'#d7d7d7');c.text('Reset',178,TOP-32,104,31,'acc',17,'#ddd4c0','c',stroke=.5)
    return c.i
def menu_bg():
    b=cv2.imread(P+r'progress\in-game\load-menu.jpg');m=np.zeros(b.shape[:2],np.uint8)
    for x0,y0,x1,y1 in((612,578,816,604),(630,612,800,622),(606,640,818,706),(1165,668,1415,760)):m[y0:y1,x0:x1]=1
    return Image.fromarray(cv2.inpaint(b,m,5,cv2.INPAINT_TELEA)[...,::-1])
def menu(bg,state='idle'):
    W,H=bg.size;c=C(bg);X=W/2
    h=.074*H+15;w=h*640/184;y=.904*H;dy=0 if state!='down' else 2
    ts=.024*H+15;ft=font('acc',ts);tw=ft.getlength('The Return');sy=.813*H;c.text('The Return',X-200,sy-25,400,50,'acc',ts,'#d9c79f','c',stroke=.45)
    for sg in(-1,1):
        for k in range(round(.075*H+30)):
            q=k/(.075*H+30);xx=X+sg*(tw/2+16+k);c.box(xx,round(sy)+1,1,1,'#b0935a',.15+.85*q)
    g={'idle':'#e4e4e4','over':'#ffffff','down':'#a8a8a8'}[state];c.img(N+'play_plate.png',X-w/2,y-h/2+dy,w,h,g)
    if state!='idle':c.img(N+'play_warm.png',X-w/2,y-h/2+dy,w,h,t=0 if state=='over' else .3)
    c.text('Play',X-w/2,y-h/2-.03*h+dy,w,h,'acc',.56*h,'#fff1d2' if state=='over' else '#e6dbc3','c',stroke=.25);return c.i
def clean():
    b=cv2.imread(P+r'progress\leaf-now-street.jpg');m=np.zeros(b.shape[:2],np.uint8)
    for x0,y0,x1,y1 in((625,20,790,58),(545,70,872,95),(0,225,230,322),(55,668,1425,790),(0,765,50,790),(1335,735,1425,804),(1285,390,1340,705)):m[y0:y1,x0:x1]=1
    b=cv2.inpaint(b,m,4,cv2.INPAINT_TELEA);return Image.fromarray(b[...,::-1])
def fitbg(im,W,H):
    k=max(W/im.width,H/im.height);im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS);x=(im.width-W)//2;y=(im.height-H);return im.crop((x,y,x+W,y+H))
if __name__=='__main__':
    day=clean();night=Image.open(P+r'ui-gritty\work\raw\bg_night.png').convert('RGB')
    a=dict(ST,area=('Konohagakure','The Village Hidden in the Leaves'));b=dict(ST,combat=True,hp=(96,420),cool=2,tags=('Starving','Chakra sealed'),held=2)
    before(fitbg(day,1425,804),a).convert('RGB').save(N+'b_day.png');after(fitbg(day,1425,804),a).convert('RGB').save(N+'a_day.png')
    before(fitbg(night,1425,804),b).convert('RGB').save(N+'b_night.png');after(fitbg(night,1425,804),b).convert('RGB').save(N+'a_night.png')
    after(fitbg(day,844,390),a,True).convert('RGB').save(N+'a_phone.png');before(fitbg(day,844,390),a).convert('RGB').save(N+'b_phone.png');after(fitbg(night,1920,1080),b).convert('RGB').save(N+'a_1080.png')

    m=menu_bg()
    for s in('idle','over','down'):menu(m,s).convert('RGB').save(N+f'a_menu_{s}.png')
    menu(fitbg(m,844,390)).convert('RGB').save(N+'a_menu_phone.png')


    ld=ImageFont.truetype(FN['num'],22)
    def pair(a,b,out,crop=None):
        ims=[Image.open(N+x+'.png') for x in(a,b)]
        W=Image.new('RGB',(ims[0].width,sum(i.height+34 for i in ims)),(18,18,20));y=0
        for t,i in zip(('Before','After'),ims):ImageDraw.Draw(W).text((12,y+4),t,font=ld,fill=(220,212,192));W.paste(i,(0,y+34));y+=i.height+34
        W.save(P+'ui-gritty\\refine\\'+out,quality=92)
    pair('b_day','a_day','compare-hud-day.jpg');pair('b_night','a_night','compare-hud-combat.jpg');pair('b_phone','a_phone','compare-hud-phone.jpg')
    Image.open(P+r'progress\in-game\load-menu.jpg').save(N+'b_menu.png');Image.open(N+'a_menu_idle.png').save(N+'a_menu.png');pair('b_menu','a_menu','compare-menu.jpg')


