R=r"C:\Users\matvo\Documents\Claude Game\clothing-3d\src"
def sub(f,L):
    s=open(f'{R}/{f}').read()
    for a,b in L:
        assert s.count(a)>=1,(f,a[:80]); s=s.replace(a,b)
    open(f'{R}/{f}','w').write(s)
sub('village.py',[("pads(z,3.60,.235,2,.05)","pads(z,3.66,.205,2,.035)"),("[(4.13,0),(4.12,.07),(4.06,.13),(3.85,.15),(3.62,.15),(3.60,.05)]","[(4.12,0),(4.11,.05),(4.05,.095),(3.85,.11),(3.68,.115),(3.66,.04)]"),("[4.13,4.09,3.95,3.835,3.72,3.60]","[4.12,4.085,3.965,3.865,3.76,3.66]"),
 ("zipper(hp,1.97,3.97,VO+.068)","zipper(hp,1.97,3.97,VO+.058)"),("(16,90),(1,3),t=.035,edge=.2,puff=.4)","(16,90),(1,3),t=.10,edge=.2,puff=.4)")])
s=open(f'{R}/wardrobe.py').read();i=s.index("@piece('hair_a','-')");j=s.index("# ---------------- original village emblems")
s=s[:i]+'''def chunk(b,d0,d1,L,w,h=.6):     # one thick, blunt, faceted lock
    b=np.array(b,float);d0=np.array(d0,float);d1=np.array(d1,float);p=[b+(d0*t+(d1-d0)*t*t*.5)*L for t in np.linspace(0,1,5)]
    prof='['+','.join(pt((w*x,w*h*y)) for x,y in((1,0),(.45,1),(-.45,1),(-1,0),(-.45,-1),(.45,-1)))+']';return f"sweep({prof},[{','.join(pt(q) for q in p)}],scale_end=.22) | flat()"
def haircap():
    a=[(0,4.50),(.632,4.50)]+[(.632-.26+.26*np.cos(t),4.88+.26*np.sin(t)) for t in np.linspace(0,np.pi/2,7)];a[-1]=(0,5.14)
    return [("revolve(["+','.join(pt(p) for p in a)+"],segs=40) | cut(box(1.5,.9,.9,at=(0,-.62,4.50)))",'hair')]
@piece('hair_a','-')
def _(hp):
    o=haircap()
    for i in range(6):
        t=np.pi*(.06+.88*i/5);c,s_=np.cos(t),np.sin(t);o.append((chunk((c*.50,s_*.50,4.62),(c*.7,s_*.7,-.7),(c*.3,s_*.4,-1.3),.42,.24),'hair'))
    for i in range(7):
        t=2*np.pi*i/7+np.pi/2;c,s_=np.cos(t),np.sin(t);f=.5+.5*s_;o.append((chunk((c*.36,s_*.36,4.98),(c*.8,s_*.8+.1,.55),(c*.8,s_*.8+.5,.35),.36+.10*f,.27),'hair'))
    o.append((chunk((0,.05,5.05),(0,.4,.8),(0,1.1,.6),.42,.28),'hair'));return o
@piece('hair_b','-')
def _(hp):
    o=haircap()
    for i in range(6):
        t=np.pi*(.06+.88*i/5);c,s_=np.cos(t),np.sin(t);o.append((chunk((c*.50,s_*.50,4.66),(c*.6,s_*.6,-.8),(c*.2,s_*.3,-1.3),.46,.24),'hair'))
    for x,L in((-.42,.42),(-.15,.36),(.14,.40),(.42,.46)):o.append((chunk((x,-.42,5.02),(x*.5,-1.0,-.1),(x*.3+.08,-.2,-1.5),L+.08,.21),'hair'))
    return o
'''+s[j:]
open(f'{R}/wardrobe.py','w').write(s)
sub('bake.py',[("k*22)),sn_(math_(t,'MULTIPLY',W,k*22)));bs=.007","k*30)),sn_(math_(t,'MULTIPLY',W,k*30)));bs=.0015"),("math_(t,'ADD',.80,math_(t,'MULTIPLY',big,.40))","math_(t,'ADD',.70,math_(t,'MULTIPLY',big,.60))")])
sub('render.py',[("c.get('haircol',(.13,.10,.10)),.5)","c.get('haircol',(.13,.10,.10)),.95)"),("skin,.5,part=='Head'","skin,.85,part=='Head'"),("b.inputs['Specular IOR Level'].default_value=.25","b.inputs['Specular IOR Level'].default_value=.10")])
open(f'{R}/face.py','w').write('''from PIL import Image,ImageDraw
import os
S=2048;im=Image.new('RGBA',(S,S),(120,70,50,0));d=ImageDraw.Draw(im);X=lambda x:(x+.6)/1.2*S;Y=lambda z:S-(z-3.9)/1.2*S;K=(26,20,20,255)
for m in(1,-1):
    d.ellipse([X(m*.21-.055),Y(4.55),X(m*.21+.055),Y(4.36)],fill=K);d.ellipse([X(m*.21-.005),Y(4.525),X(m*.21+.032),Y(4.475)],fill=(255,255,255,255))
    d.line([X(m*.10),Y(4.60),X(m*.33),Y(4.655)],fill=K,width=44)
d.line([X(-.09),Y(4.215),X(0),Y(4.20),X(.10),Y(4.225)],fill=K,width=24,joint='curve')
im.resize((1024,1024),3).save(os.path.dirname(os.path.abspath(__file__))+'/face.png')
''')
