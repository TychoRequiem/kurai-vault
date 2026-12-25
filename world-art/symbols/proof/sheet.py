import sys
from PIL import Image, ImageDraw, ImageFont
d=sys.argv[1]; out=sys.argv[2]
f=ImageFont.truetype("arial.ttf",22)
rows=[("gate_back","Gate, Mist symbol",(420,220,1000,560)),("gate_test","Gate, test picture",(420,220,1000,560)),
("hall_back","Hall",(520,230,900,453)),("hall_test","Hall, test picture",(520,230,900,453)),
("band_back","NPC headband (first, smaller symbol)",(560,280,900,480)),("band_test","NPC headband, test picture",(560,280,900,480)),
("goods_back","Shop headbands",(560,270,1425,777)),("goods_test","Shop headbands, test picture",(560,270,1425,777)),
("crest_old","Old HUD crest (off in game), ink mark",(0,0,480,281)),("crest_test","The same, test picture",(0,0,480,281)),
("leaf_gate","Leaf gate",(470,180,1500,790)),("npcs","Mist shinobi",(200,230,1230,700))]
W,H=640,375; s=Image.new("RGB",(W*4,(H+34)*4),(14,14,18)); dr=ImageDraw.Draw(s)
for i,(n,t,b) in enumerate(rows):
    im=Image.open(f"{d}/{n}.jpg").convert("RGB"); b=(b[0],b[1],min(b[2],im.width),min(b[3],im.height)); im=im.crop(b)
    k=min(W/im.width,H/im.height); im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS)
    x,y=i%4*W,i//4*(H+34); s.paste(im,(x+(W-im.width)//2,y)); dr.text((x+8,y+H+4),t,font=f,fill=(230,222,204))
c=Image.open(f"{d}/read_crop.jpg").convert("RGB").resize((2100,409),Image.LANCZOS); s.paste(c,(0,(H+34)*3))
for k,t in enumerate(["Headbands, enlarged:","top from 10 studs,","bottom from 6 studs.","Stone (rogue, scratched),","Cloud, Sand, Leaf, Mist"]): dr.text((2120,(H+34)*3+60+k*34),t,font=f,fill=(230,222,204))
s.save(out,quality=88)
