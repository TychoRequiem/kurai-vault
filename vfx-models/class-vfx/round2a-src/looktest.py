"""python looktest.py <skill> <frame> <out>: Earth Wall and the Fireball of the game beside our frame"""
import sys,os
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__)); G=os.path.abspath(H+"/../../../progress")+"/"; sk,f,o=sys.argv[1:4]
a=Image.open(G+"gallery-2026-12-24/15-earth-wall-in-leaf.jpg").convert("RGB"); b=Image.open(G+"jutsu/fireball-v10b-30-moments.jpg").convert("RGB"); c=Image.open(f"{H}/out/{sk}-full/{int(f):04d}.png").convert("RGB"); k=b.width/1133; W,Hh=1280,720
S=Image.new("RGB",(W*2+8,Hh*2+8),(18,18,24)); S.paste(c,(0,0)); S.paste(a.resize((int(a.width*Hh/a.height),Hh)).crop((30,0,30+W,Hh)),(W+8,0))
row=[b.crop(tuple(int(q*k) for q in(51+180.3*i,y,51+180.3*(i+1),y+137))).resize((426,324)) for i,y in((3,137),(1,417),(2,417),(5,417),(1,697),(5,697))]
for i,m in enumerate(row): S.paste(m,(W+8+i%3*427,Hh+8+i//3*330))
for i,q in enumerate(sys.argv[4].split(",")): S.paste(Image.open(f"{H}/out/{sk}-full/{int(q):04d}.png").convert("RGB").resize((636,358)),(i%2*640,Hh+8+i//2*362))
d=ImageDraw.Draw(S); F=ImageFont.truetype("arialbd.ttf",26)
for x,y,t in((14,Hh-40,"NEW (film render)"),(W+22,Hh-40,"Earth Wall, in game"),(W+22,Hh+20,"Fireball, in game")): d.text((x+2,y+2),t,fill=(0,0,0),font=F); d.text((x,y),t,fill=(255,255,255),font=F)
S.save(G+"class-skills/"+o,quality=90)
