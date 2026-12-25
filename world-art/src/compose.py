from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import os
R=r'C:\Users\matvo\Documents\Claude Game'; W=R+r'\world-art'; raw=W+r'\src\raw'+'\\'
F=ImageFont.truetype(r'C:\Windows\Fonts\segoeuib.ttf',30)
def bloom(p):  # same mild bloom on every picture, before and after
    a=Image.open(p).convert('RGB'); b=a.point(lambda v:max(0,v-205)*4).filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.38)); return ImageChops.screen(a,b)
I={k:bloom(raw+k+'.png') for k in('before_day','after_day','before_dusk','after_dusk')}
I['after_day'].save(W+r'\street-day.jpg',quality=93); I['after_dusk'].save(W+r'\street-dusk.jpg',quality=93)
S=(1280,720); g=8; o=Image.new('RGB',(S[0]*2+g,S[1]*3+g*2),(16,16,18)); d=ImageDraw.Draw(o)
def cell(im,c,r,t):
    x,y=c*(S[0]+g),r*(S[1]+g); o.paste(im.resize(S,Image.LANCZOS),(x,y)); w=d.textlength(t,font=F); d.rectangle((x+16,y+14,x+36+w,y+60),fill=(16,16,18)); d.text((x+26,y+16),t,font=F,fill=(235,228,210))
cell(I['before_day'],0,0,'Now, day'); cell(I['after_day'],1,0,'New, day'); cell(I['before_dusk'],0,1,'Now, dusk'); cell(I['after_dusk'],1,1,'New, dusk')
cell(Image.open(R+r'\vfx-models\elemental-3d\earth-v2-peak.jpg').convert('RGB'),0,2,'Our earth jutsu'); cell(Image.open(R+r'\vfx-models\class-vfx\ninjutsu-medical\chakra-pulse-peak.jpg').convert('RGB'),1,2,'Our chakra pulse')
o.save(W+r'\before-after.jpg',quality=91); o.resize((o.width*3//5,o.height*3//5),Image.LANCZOS).save(raw+'ba_small.jpg',quality=88)
