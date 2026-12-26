"""set-13.jpg in the style of set-10.jpg"""
import glob
from PIL import Image, ImageDraw, ImageFont
T=r'C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\99f860b7-9ffe-42ff-85b4-11655d23fae2\tool-results'
R=r'C:\Users\matvo\Documents\Claude Game'
g=lambda c:Image.open(glob.glob(T+'\\*'+c+'.jpg')[0]).convert('RGB')
F=ImageFont.truetype('arialbd.ttf',22); BG=(28,28,30); W=1556; DW=400; rows=[]
def tag(im,x,y,t,low=False):
    d=ImageDraw.Draw(im); w=d.textlength(t,font=F)+20; y=y-34 if low else y; d.rectangle((x,y,x+w,y+34),fill=BG); d.text((x+10,y+5),t,font=F,fill=(255,255,255))
for n,c,l in (('19','ielk80','Stone 19: Toggle Jacket, One Sleeve, Long Glove, Tied Band, Ring Coil, Toggle Pouch'),('20','a8jgd0','Stone 20: Hooded Cape, Wound Sash, Ring Neckcloth, Net Flask, Rope Sack'),('21','v0amfg','Stone 21: One-Shoulder Robe, Laced Belt, Bone Pin, Stone Bangle, Horn Pouch')):
    H=600; r=Image.new('RGB',(W,H),BG); d=Image.open(f'{R}/clothing-drafts/2026-12-24-hd/{n}-hd.png').convert('RGB'); s=min(DW/d.width,H/d.height); d=d.resize((round(d.width*s),round(d.height*s)),Image.LANCZOS)
    r.paste(Image.new('RGB',(DW,H),d.getpixel((3,3)))); r.paste(d,((DW-d.width)//2,(H-d.height)//2))
    p=g(c).crop((0,64,1425,764-0)); w=W-DW-6; h=round(p.height*w/p.width); p=p.resize((w,h),Image.LANCZOS); q=Image.new('RGB',(w,H),p.getpixel((5,h-5))); q.paste(p,(0,(H-h)//2)); q.paste(p.crop((0,0,w,1)).resize((w,(H-h)//2)),(0,0)); r.paste(q,(DW+6,0))
    tag(r,DW+6,0,l); tag(r,0,H,'Drawing',True); rows.append(r)
for c,l,y0,y1 in (('9xikam','Sprint',140,690),('8tb5fn','Sprint, other leg',150,690),('c5u2tl','Slide',205,690),('2h2pod','Same light: Stone 19, 20, 21, Leaf 43, Sand 48',215,600)):
    s=g(c)
    if c=='2h2pod': s.paste(s.crop((13,0,18,764)),(7,0))
    if c=='c5u2tl': s.paste(s.crop((0,344,75,352)),(0,331))
    p=s.crop((36 if c!='2h2pod' else 0,y0,1425,y1)); p=p.resize((W,round(p.height*W/p.width)),Image.LANCZOS)
    tag(p,0,0,l); rows.append(p)
im=Image.new('RGB',(W,sum(r.height+6 for r in rows)-6),BG); y=0
for r in rows: im.paste(r,(0,y)); y+=r.height+6
im.save(R+'/progress/clothing/set-13.jpg',quality=92); print(im.size)
