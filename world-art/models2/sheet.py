import os
from PIL import Image, ImageDraw, ImageFont
B=r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-"
P=[("Mist: iron rock","1798021161867-sq6tip","1798022571784-qz9gps",.62),
("Mist: coal rock","1798021163284-uctyz9","1798022099706-whcfbb",.62),
("Mist: signal mast","1798021164836-m0fh5z","1798022323886-aj1b30",1),
("Leaf: signal mast by the path","1798021327218-b9cbbi","1798023251227-jk07sz",.8),
("Leaf: signal mast in the forest","1798021328707-v1zy9t","1798023254913-ahlce1",.9),
("Leaf: weapon window","1798021321193-h7f5r4","WEAPON",.95),
("Leaf: pouches","1798021322864-5o0chr","1798022800310-qt2wnb",1),
("Leaf: seals and paper","1798021325850-c50e1u","1798022706549-qatokj",1),
("Leaf: food","1798021324235-odvzqh","1798022775402-oinxma",1)]
W="1798023253639-gayjma"
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),"sheet_extra.txt")
if os.path.exists(S):
    for l in open(S,encoding="utf8"):
        a=l.strip().split("|")
        if a[0]=="WEAPON": W=a[1]
        elif len(a)==4: P.append((a[0],a[1],a[2],float(a[3])))
w,h=480,270; f=ImageFont.truetype("arial.ttf",17); rows=(len(P)+1)//2
im=Image.new("RGB",(4*w+30,rows*(h+30)+6),(24,24,26)); d=ImageDraw.Draw(im)
def cell(n,z):
    i=Image.open(B+(W if n=="WEAPON" else n)+".jpg").convert("RGB"); a,b=i.size; ch=b*z; cw=min(a*z,ch*w/h); ch=cw*h/w; x=(a-cw)/2; y=(b-ch)/2
    return i.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((w,h),Image.LANCZOS)
for k,(t,b,a,z) in enumerate(P):
    x=(k%2)*(2*w+20)+5; y=(k//2)*(h+30)
    d.text((x+4,y+6),t+"   (before | after)",font=f,fill=(235,235,235)); im.paste(cell(b,z),(x,y+30)); im.paste(cell(a,z),(x+w+4,y+30))
im.save(r"C:\Users\matvo\Documents\Claude Game\world-art\models-2-2026-12-23.jpg",quality=86); print(im.size)
