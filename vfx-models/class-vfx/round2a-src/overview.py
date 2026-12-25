"""one picture of the round: six classes, five moments each"""
import os
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__)); O=os.path.abspath(H+"/../../../progress/class-skills/round-1.jpg")
R=[("Taijutsu","Tipping Stone","tipping_stone",(12,16,20,40,48),(1.00,1.18,.52,.60),(255,160,50)),("Kenjutsu","Hanging Cut","hanging_cut",(15,41,55,60,66),(1,1,.5,.5),(150,200,255)),("Ninjutsu","Folded Return","folded_return",(18,30,44,52,57),(1,1,.5,.5),(90,140,255)),("Medical","Lifeline Stitch","lifeline_stitch",(17,34,41,47,57),(1,1,.5,.5),(90,230,160)),("Fuinjutsu","Hanging Scroll","hanging_scroll",(17,23,42,60,68),(1,1,.5,.5),(255,90,60)),("Genjutsu","Upturned Lake","upturned_lake",(14,30,54,61,71),(1,1,.5,.5),(180,140,255))]
w,h,L=440,248,190; W=Image.new("RGB",(L+5*w,6*(h+4)),(18,18,24)); d=ImageDraw.Draw(W); f=ImageFont.truetype("arialbd.ttf",27); g=ImageFont.truetype("arial.ttf",20)
for i,(c,n,s,F,_,col) in enumerate(R):
    y=i*(h+4); d.text((14,y+h/2-32),c,fill=col,font=f); d.text((14,y+h/2+4),n,fill=(225,225,230),font=g)
    for j,k in enumerate(F):
        m=Image.open(f"{H}/out/{s}-full/{k:04d}.png").convert("RGB"); W.paste(m.resize((w-4,h),Image.LANCZOS),(L+j*w,y))
W.save(O,quality=91); print(W.size)
