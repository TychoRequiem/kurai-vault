"""set-14.jpg in the style of set-14.jpg"""
import glob
from PIL import Image, ImageDraw, ImageFont
T=r'C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\99f860b7-9ffe-42ff-85b4-11655d23fae2\tool-results'
R=r'C:\Users\matvo\Documents\Claude Game'
g=lambda c:Image.open(glob.glob(T+'\\*'+c+'.jpg')[0]).convert('RGB')
F=ImageFont.truetype('arialbd.ttf',22); BG=(28,28,30); W=1556; DW=400; rows=[]
def tag(im,x,y,t,low=False):
    d=ImageDraw.Draw(im); w=d.textlength(t,font=F)+20; y=y-34 if low else y; d.rectangle((x,y,x+w,y+34),fill=BG); d.text((x+10,y+5),t,font=F,fill=(255,255,255))
for n,c,l in (('22','9oq4jt','Stone 22: Loop Jacket, One Sleeve, Drop Sash, Riveted Shoulder, Left Laced Guard, Wooden Scroll Case'),('23','skzyhg','Stone 23: Open Long Vest, Long Shirt, Wound Sash, Head Cloth, Bead Necklace, Blanket Roll, Canteen'),('24','66wbt1','Stone 24: Shoulder Wrap, Long Belt Cloth, Balloon Trousers, Bronze Arm Ring, Plaited Belt, Frame Pack')):
    H=600; r=Image.new('RGB',(W,H),BG); d=Image.open(f'{R}/clothing-drafts/2026-12-24-hd/{n}-hd.png').convert('RGB'); s=min(DW/d.width,H/d.height); d=d.resize((round(d.width*s),round(d.height*s)),Image.LANCZOS)
    r.paste(Image.new('RGB',(DW,H),d.getpixel((3,3)))); r.paste(d,((DW-d.width)//2,(H-d.height)//2))
    p=g(c).crop((0,64,1425,764-0)); w=W-DW-6; h=round(p.height*w/p.width); p=p.resize((w,h),Image.LANCZOS); q=Image.new('RGB',(w,H),p.getpixel((5,h-5))); q.paste(p,(0,(H-h)//2)); q.paste(p.crop((0,0,w,1)).resize((w,(H-h)//2)),(0,0)); r.paste(q,(DW+6,0))
    tag(r,DW+6,0,l); tag(r,0,H,'Drawing',True); rows.append(r)
for c,l,y0,y1 in (('se39f8','Sprint',130,690),('8yhd69','Sprint, other leg',150,690),('ywzlw2','Slide',215,690),('vxi775','High kick',190,675),('f2t7ub','Same light: Stone 22, 23, 24, Stone 20, Leaf 43',190,600)):
    s=g(c); e=13 if c=='f2t7ub' else 0
    px=s.load()          # the rulers of the editor at the left edge
    for y in range(764):
        for x in range(72):
            if min(px[x,y])>150 and max(px[x,y])-min(px[x,y])<30: px[x,y]=(160,144,143)
    p=s.crop((0 if e else 48 if c!='vxi775' else 0,y0,1425,y1)); p=p.resize((W,round(p.height*W/p.width)),Image.LANCZOS); tag(p,0,0,l); rows.append(p)
im=Image.new('RGB',(W,sum(r.height+6 for r in rows)-6),BG); y=0
for r in rows: im.paste(r,(0,y)); y+=r.height+6
im.save(R+'/progress/clothing/set-14.jpg',quality=92); print(im.size)
