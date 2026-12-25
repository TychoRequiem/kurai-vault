import glob
from PIL import Image, ImageDraw, ImageFont
R=r'C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results'
def im(i):
    g=glob.glob(R+'/*-'+i+'.jpg'); return Image.open(g[0]).convert('RGB')
W=960;H=403;P=6;F=ImageFont.truetype('arialbd.ttf',22)
rows=[(('krjvkl','before: shade cloths'),('7dzg4s','after')),(('t15po5','before: flag lines'),('1ze8jv','after')),(('pit4e6','before: main street'),('idxc04','after')),(('b6zevp','before: main hall'),('tszw12','after')),(('z4j1cw','market'),('k7br7y','hall square')),(('mpme5x','covered market'),('pjuwwv','tea house'))]
S=Image.new('RGB',(W*2+P*3,P+(H+P)*len(rows)+int(1926*804/1914)+P),(24,20,16)); d=ImageDraw.Draw(S)
def put(i,t,x,y,w,h):
    S.paste(im(i).resize((w,h),Image.LANCZOS),(x,y)); b=d.textbbox((0,0),t,font=F); d.rectangle((x,y,x+b[2]+16,y+b[3]+12),fill=(24,20,16)); d.text((x+8,y+5),t,font=F,fill=(255,236,205))
y=P
for r in rows:
    for n,(i,t) in enumerate(r): put(i,t,P+n*(W+P),y,W,H)
    y+=H+P
put('mpmw9o','overview',P,y,W*2+P,int((W*2+P)*804/1914))
S.save(r'C:\Users\matvo\Documents\Claude Game\world-art\sand\sand-village-allout-2026-12-22.jpg',quality=86); S.resize((S.width//2,S.height//2)).save(r'C:\Users\matvo\AppData\Local\Temp\claude\s\295178654616\scratchpad\sand\allout_s.jpg',quality=80); print(S.size)