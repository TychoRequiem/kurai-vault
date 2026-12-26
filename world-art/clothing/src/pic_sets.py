"""pic_sets.py <number of the set> : set picture as set-14.jpg. SETS: per outfit (number, picture of front/side/back, line), then the movement strips (picture, line, y0, y1)"""
import glob, sys
from PIL import Image, ImageDraw, ImageFont
T=r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\464c3689-26bb-4ec1-938f-3e9b1b4240dd\tool-results"; R=r"C:\Users\matvo\Documents\Claude Game"
MOVE6=[("cm4ioa","Sprint",0,764),("5uhpn4","Walk, from behind",0,764),("0oosrm","Slide",100,764)]
SETS={"15":([("60","qxlfdr","Stone 60: Knotted Top, One Sleeve, Balloon Trousers, Corded Whistle, Pouch Belt, Round Shield"),("61","l4w0j1","Stone 61: Laced Chest Guard, Short-Sleeved Shirt, Balloon Trousers, Iron Forearm Guards, Hip Gourd, Hip Flaps"),("62","i12wma","Stone 62, townsperson: Folk Tunic, Tied Under-Sleeves, Waist Apron, Wicker Basket")],[(c,l,y0,y0+382 if y0==0 else 430,0) for c,l,y0,_ in MOVE6]),
"16":([("63","ixj9a1","Stone 63: Side Cloak, Round-Neck Tunic, Walking Staff, Hip Roll"),("64","vrwhd6","Stone 64, elder: Three-Peg Jacket, Uneven Sleeves, Long Sash Cloths, Wrist Beads, Scroll Box, Map Case"),("65","xlaz4v","Stone 65, stonecutter: Leather Apron, Work Shirt, Laced Boots, Dust Cloth, Mallet Belt")],[(c,l,y,764,1) for c,l,y in (("cm4ioa","Sprint",430),("5uhpn4","Walk, from behind",415),("0oosrm","Slide",500))])}
try:
    from sets_more import MORE; SETS.update(MORE)
except ImportError: pass
g=lambda c:Image.open(glob.glob(T+"\\*"+c+".jpg")[0]).convert("RGB")
F=ImageFont.truetype("arialbd.ttf",22); BG=(28,28,30); W=1556; DW=400; rows=[]; nr=sys.argv[1]
def tag(im,x,y,t,low=False):
    d=ImageDraw.Draw(im); w=d.textlength(t,font=F)+20; y=y-34 if low else y; d.rectangle((x,y,x+w,y+34),fill=BG); d.text((x+10,y+5),t,font=F,fill=(255,255,255))
for n,c,l in SETS[nr][0]:
    H=600; r=Image.new("RGB",(W,H),BG); d=Image.open(f"{R}/clothing-drafts/2026-12-24-hd/{n}-hd.png").convert("RGB"); s=min(DW/d.width,H/d.height); d=d.resize((round(d.width*s),round(d.height*s)),Image.LANCZOS)
    r.paste(Image.new("RGB",(DW,H),d.getpixel((3,3)))); r.paste(d,((DW-d.width)//2,(H-d.height)//2)); p=g(c); w=W-DW-6
    if p.width<1000: p=p.crop((0,165,870,585) if int(nr)>16 else (0,130,870,630))
    elif c=="xlaz4v": p=p.crop((230,130,1195,630))
    h=round(p.height*w/p.width); h=min(h,H); p=p.resize((round(p.width*h/p.height),h),Image.LANCZOS); q=Image.new("RGB",(w,H),p.getpixel((5,h-5))); q.paste(p,((w-p.width)//2,(H-h)//2)); r.paste(q,(DW+6,0)); tag(r,DW+6,0,l); tag(r,0,H,"Drawing",True); rows.append(r)
for q in SETS[nr][1]: c,l=q[:2]; p=g(c).crop(q[2] if len(q)==3 else (180,q[2],1240,q[3])); p=p.resize((W,round(p.height*W/p.width)),Image.LANCZOS); tag(p,0,0,l); rows.append(p)
im=Image.new("RGB",(W,sum(r.height+6 for r in rows)-6),BG); y=0
for r in rows: im.paste(r,(0,y)); y+=r.height+6
im.save(R+f"/progress/clothing/set-{nr}.jpg",quality=90); print(im.size)
