import sys
from PIL import Image, ImageDraw, ImageFont
t,o=sys.argv[1],sys.argv[2]; f=ImageFont.truetype('arialbd.ttf',24)
P=[['1798237481522-32mfl4','1798237483126-zeo8yc'],['1798237482330-vo8ect','1798237483919-lnylzt']]; N=[[7,8,9,10,11,12],[48,49,50,51,52,53]]
top,h,g=100,600,6; im=Image.new('RGB',(2850,2*h+g),(28,28,30)); d=ImageDraw.Draw(im)
for r in range(2):
    for c in range(2): im.paste(Image.open(t+P[r][c]+'.jpg').convert('RGB').crop((0,top,1425,top+h)),(1425*c,r*(h+g)))
    for i,n in enumerate(N[r]):
        x=1425*(i//3)+[12,490,968][i%3]; y=r*(h+g)+10; w=d.textlength(str(n),font=f); d.rectangle((x,y,x+w+16,y+32),fill=(28,28,30)); d.text((x+8,y+3),str(n),font=f,fill=(255,255,255))
im.save(o,quality=92); print(im.size)
