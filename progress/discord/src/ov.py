from pk import *
from PIL import ImageDraw,ImageFont
import subprocess,io
def fr(f,t): return Image.open(io.BytesIO(subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',OUT+f,'-frames:v','1','-f','image2pipe','-c:v','png','-']))).convert('RGB')
o=lambda n:Image.open(OUT+n).convert('RGB')
T=[('1  Teaser, 13.8 s (start)',fr('peek-1-teaser.mp4',.1)),('1  Teaser (3.5 s)',fr('peek-1-teaser.mp4',3.5)),('1  Teaser (10.9 s)',fr('peek-1-teaser.mp4',10.9)),('2  Village gate',o('peek-2-village-gate.jpg')),('3  New outfits',o('peek-3-new-outfits.jpg')),('4  Earth wall',o('peek-4-earth-wall.jpg')),('5  Lightning loop (start)',fr('peek-5-lightning-loop.mp4',.55)),('5  Lightning loop (2 s)',fr('peek-5-lightning-loop.mp4',2.0))]
w,h,g,b=620,349,20,34; F=ImageFont.truetype(R+r'\branding\fonts\SourceSansPro-Semibold.ttf',22)
c=Image.new('RGB',(4*w+5*g,2*(h+b)+3*g),(11,11,13)); d=ImageDraw.Draw(c)
for i,(n,im) in enumerate(T):
    x,y=g+i%4*(w+g),g+i//4*(h+b+g); d.text((x,y),n,font=F,fill=(201,194,179)); c.paste(im.resize((w,h),Image.LANCZOS),(x,y+b))
c.save(OUT+'overview.jpg',quality=90)
