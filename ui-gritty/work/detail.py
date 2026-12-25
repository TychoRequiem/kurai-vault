"""detail.jpg: 100% crops of the materials"""
from PIL import Image
R='C:/Users/matvo/Documents/Claude Game/ui-gritty/';A=R+'assets/'
o=lambda n:Image.open(A+n+'.png').convert('RGBA')
c=Image.new('RGBA',(1920,1200),(16,16,19,255))
def p(im,x,y,box=None):
    if box:im=im.crop(box)
    c.alpha_composite(im,(x,y))
p(o('plate'),20,20);b=o('plate');b.alpha_composite(o('plate_heat'));b.alpha_composite(o('plate_blood'));p(b,20,280)
p(o('strap'),20,540);p(o('cast_strip'),20,710)
sh=o('sheet').crop((0,0,690,520));sh.alpha_composite(o('signs_ink').crop((0,0,512,256)),(90,140));p(sh,1140,20)
p(o('hanging'),1140,560,(0,384,779,1024))
p(o('board'),20,910,(0,0,640,270));p(o('seal'),690,920);p(o('item_kunai'),880,880,(60,60,320,360))
c.convert('RGB').save(R+'detail.jpg',quality=92)
