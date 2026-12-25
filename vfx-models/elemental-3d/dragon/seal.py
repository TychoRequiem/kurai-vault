# python seal.py <out.png> : a brushed seal circle, white on clear, for the "Seal of Five ..." jutsu (tinted in the game). Own design: two brushed rings, five gates, five strokes in the middle.
import sys, math, random
from PIL import Image, ImageDraw, ImageFilter
random.seed(7); S=2048; im=Image.new("L",(S,S),0); d=ImageDraw.Draw(im); c=S/2
def brush(pts,w0,w1,dry=.0):
    n=len(pts)
    for i,(x,y) in enumerate(pts):
        t=i/(n-1); w=(w0+(w1-w0)*t)*(.85+.15*math.sin(i*.07+w0))
        if t<.04: w*=.5+t*12
        d.ellipse((x-w,y-w,x+w,y+w),fill=255)
    for _ in range(int(9*dry)):  # dry hairs of the brush at the end
        o=random.uniform(-1,1)*w1; a=int(n*random.uniform(.55,.8)); L=[(x+o*.8,y+o*.8) for x,y in pts[a:]]
        d.line(L,fill=0,width=random.randint(3,7))
def arc(r,a0,a1,w0,w1,dry=1): brush([(c+math.cos(a)*r,c+math.sin(a)*r) for a in [a0+(a1-a0)*i/900 for i in range(901)]],w0,w1,dry)
def line(p,q,w0,w1,bow=0,dry=0):
    nx,ny=-(q[1]-p[1]),q[0]-p[0]; brush([(p[0]+(q[0]-p[0])*t+nx*bow*4*t*(1-t),p[1]+(q[1]-p[1])*t+ny*bow*4*t*(1-t)) for t in [i/300 for i in range(301)]],w0,w1,dry)
at=lambda r,a:(c+math.cos(a)*r,c+math.sin(a)*r)
arc(930,-1.4,4.75,30,17); arc(770,.6,6.75,13,20); arc(400,2.2,8.35,20,11)
for k in range(5):
    a=-math.pi/2+k*math.tau/5; line(at(400,a),at(770,a),22,12)
    for j,(r,l) in enumerate(((500,.15),(590,.21),(680,.13))): line(at(r,a-l),at(r+(j%2)*18,a+l),17,8,.03)   # a gate
    b=a+math.pi/5; q=at(600,b); d.ellipse((q[0]-62,q[1]-62,q[0]+62,q[1]+62),outline=255,width=17)
    line(at(545,b),at(655,b),14,7); line(at(820,b),at(880,b),16,9)
    line(at(90,a+.5),at(330,a),30,5,.22,1)
im=im.filter(ImageFilter.GaussianBlur(2.2)).resize((1024,1024),Image.LANCZOS)
o=Image.new("RGBA",(1024,1024),(255,255,255,0)); o.putalpha(im); o.save(sys.argv[1]); bg=Image.new("RGB",(1024,1024),(60,48,40)); bg.paste((190,214,255),mask=im); bg.resize((560,560)).save(sys.argv[1].replace(".png","_look.png"))
