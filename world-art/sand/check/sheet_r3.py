"""before/after sheet of round 3"""
import glob
from PIL import Image,ImageDraw,ImageFont
T=r'C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results'; I=r'C:\Users\matvo\Documents\Claude Game\world-art\sand\inspection2'
P=[('gate square','li9mqv','wo518v'),('outside the gate','0b69ny','sj4psp'),('beehive houses','78hhhu','2pbd05'),('beehive houses 2','#02_','m0r58l'),('cliff foot','i5vei9','45pea0'),('awning','hvuc9m','ti57hq'),('shop 2','w172ao','06z4yn'),('shrine flags','uz64it','pa5ml8'),('outside board','7fdwh7','37ntdj'),('hall window','bakn6b','8t7vmh')]
HALL='ptu0d5'
def get(k):
    k=HALL if k=='HALL' else k; g=glob.glob(I+'\\'+k[1:]+'*.jpg') if k[0]=='#' else glob.glob(T+'\\*'+k+'.jpg')
    im=Image.open(g[0]).convert('RGB'); w,h=im.size; W,H=476,236; s=max(W/w,H/h); im=im.resize((round(w*s),round(h*s)),Image.LANCZOS); x=(im.width-W)//2;y=(im.height-H)//2; return im.crop((x,y,x+W,y+H))
S=Image.new('RGB',(1920,5*240+4),(24,20,16)); d=ImageDraw.Draw(S); f=ImageFont.truetype('arial.ttf',18)
for i,(n,b,a) in enumerate(P):
    r,c=i%5,i//5
    for q,k in enumerate((b,a)):
        x,y=4+c*960+q*478,4+r*240; S.paste(get(k),(x,y)); t=n+(': before' if q==0 else ': after'); d.rectangle((x,y,x+d.textlength(t,font=f)+12,y+25),fill=(24,20,16)); d.text((x+6,y+2),t,font=f,fill=(255,236,200) if q else (200,190,180))
S.save(r'C:\Users\matvo\Documents\Claude Game\world-art\sand\sand-round3-2026-12-23.jpg',quality=88); print(S.size)

