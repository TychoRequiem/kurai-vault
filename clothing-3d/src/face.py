from PIL import Image,ImageDraw
import os
S=2048;im=Image.new('RGBA',(S,S),(120,70,50,0));d=ImageDraw.Draw(im);X=lambda x:(x+.6)/1.2*S;Y=lambda z:S-(z-3.9)/1.2*S;K=(26,20,20,255)
for m in(1,-1):
    d.ellipse([X(m*.21-.055),Y(4.55),X(m*.21+.055),Y(4.36)],fill=K);d.ellipse([X(m*.21-.005),Y(4.525),X(m*.21+.032),Y(4.475)],fill=(255,255,255,255))
    d.line([X(m*.10),Y(4.60),X(m*.33),Y(4.655)],fill=K,width=44)
d.line([X(-.09),Y(4.215),X(0),Y(4.20),X(.10),Y(4.225)],fill=K,width=24,joint='curve')
im.resize((1024,1024),3).save(os.path.dirname(os.path.abspath(__file__))+'/face.png')
