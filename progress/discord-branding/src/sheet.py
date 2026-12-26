"""Contact sheet: every piece the way Discord shows it."""
from brand import *
SK=2; BG=(49,51,56); SIDE=(43,45,49); RAIL=(30,31,34); TXT=(219,222,225); DIM=(148,155,164)
O=lambda n:Image.open(OUT+n).convert('RGB')
def F(s): return ImageFont.truetype(R+r'\branding\fonts\SourceSansPro-Semibold.ttf',s*SK)
def rounded(im,w,h,r):
    im=im.resize((w*SK,h*SK),Image.LANCZOS); m=Image.new('L',(w*SK*2,h*SK*2)); ImageDraw.Draw(m).rounded_rectangle((0,0,w*SK*2-1,h*SK*2-1),r*SK*2,fill=255); return im,m.resize(im.size,Image.LANCZOS)
W,H=1180,1010; S=Image.new('RGB',(W*SK,H*SK),BG); d=ImageDraw.Draw(S)
def paste(n,x,y,w,h,r=0): im,m=rounded(O(n),w,h,r); S.paste(im,(x*SK,y*SK),m)
def text(x,y,t,s=14,c=TXT,a='lm'): d.text((x*SK,y*SK),t,font=F(s),fill=c,anchor=a)
box=lambda x,y,X,Y,c,r=0:d.rounded_rectangle((x*SK,y*SK,X*SK-1,Y*SK-1),r*SK,fill=c)
box(0,0,72,H,RAIL); box(72,0,312,H,SIDE)
paste('server-icon-512.png',12,12,48,48,16); box(0,16,4,56,(242,243,245),2)
for i in range(3): box(12,72+i*56,60,120+i*56,(49,51,56),24)
paste('server-banner-960x540.png',72,0,240,135)
g=Image.new('L',(1,60*SK)); [g.putpixel((0,i),int(120*(1-i/(60*SK)))) for i in range(60*SK)]; S.paste((0,0,0),(72*SK,0),g.resize((240*SK,60*SK)))
text(88,24,'Kurai: The Return',16,(255,255,255))
for i,(c,on) in enumerate((('welcome',1),('villages',0),('outfits',0),('jutsu',0),('sneak-peeks',0))):
    y=160+i*34; 
    if on: box(80,y-15,304,y+15,(64,66,73),4)
    text(92,y,'#',17,DIM); text(112,y,c,15,TXT if on else DIM)
y=20
for n in ('welcome','villages','outfits','jutsu'): paste(f'header-{n}-1600x500.png',332,y,400,125,6); y+=137
from os import path
P='sneak-peeks\\'
for i,n in enumerate(('peek-2-lantern-street.jpg','peek-3-new-outfits.jpg','peek-4-earth-wall.jpg')): paste(P+n,756+(i%2)*206,20+i//2*122,198,111,6)
im=Image.fromarray((frame(r'progress\discord-branding\sneak-peeks\peek-5-lightning-loop.mp4',.5)*255).astype(np.uint8)); im,m=rounded(im,198,111,6); S.paste(im,(962*SK,142*SK),m)
im=Image.fromarray((frame(r'progress\discord-branding\sneak-peeks\peek-3-new-outfits.mp4',2.6)*255).astype(np.uint8)); im,m=rounded(im,404,227,6); S.paste(im,(756*SK,264*SK),m)
d.polygon([((946)*SK,362*SK),((946)*SK,394*SK),((974)*SK,378*SK)],fill=(255,255,255))
# invite page
paste('invite-background-1920x1080.jpg',332,584,728,409,8)
box(362,674,602,904,BG,6); paste('server-icon-512.png',454,692,56,56,16); text(482,768,'You have been invited to join',11,DIM,'mm'); text(482,790,'Kurai: The Return',17,(242,243,245),'mm'); box(382,846,582,878,(88,101,242),4); text(482,862,'Accept Invite',13,(255,255,255),'mm')
# icon in all sizes
for i,z in enumerate((80,40,24)): paste('server-icon-512.png',1076+(80-z)//2,584+(0,92,144)[i],z,z,z//2)
S.save(OUT+'contact-sheet.jpg',quality=92,subsampling=0)
