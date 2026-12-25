"""Kurai brush marks: white paint on transparent, tinted in Roblox. Own designs: star, kettle, scroll with brush."""
import numpy as np, math, os, sys
from PIL import Image, ImageDraw, ImageFilter
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'marks'); S=1536; R=np.random.default_rng(7)
def curve(P,n=90):
    P=[np.array(p,float) for p in P]
    if len(P)==2: return np.array([P[0]+(P[1]-P[0])*t for t in np.linspace(0,1,n)])
    Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,max(6,n//(len(P)-1)),endpoint=False):
            a,b,c,d=Q[i-1:i+3]; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-3*c+d-a)*t**3))
    return np.array(o+[P[-1]])
def smooth(n,k,amp): x=np.interp(np.linspace(0,k,n),np.arange(k+1),R.normal(0,1,k+1)); return x*amp
class Mark:
    def __init__(s): s.im=Image.new('L',(S,S),0); s.d=ImageDraw.Draw(s.im)
    def px(s,p): return (S/2+p[0]*S*.46,S/2-p[1]*S*.46)
    def stroke(s,P,w,dry=.35,taper=(.25,.8),n=120):
        """w = width, dry = how much the bristles break up towards the end, taper = width left at start/end"""
        c=curve(P); m=len(c); t=np.gradient(c,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; nn=np.stack([-t[:,1],t[:,0]],1); u=np.linspace(0,1,m)
        prof=np.minimum(1,taper[0]+(1-taper[0])*np.sin(np.minimum(u/.22,1)*math.pi/2))*np.where(u>.55,1-(1-taper[1])*(np.maximum(u-.55,0)/.45)**1.4,1); prof=prof*(1+smooth(m,7,.05))
        for b in range(n):
            f=(b+.5)/n*2-1; f+=R.normal(0,.012); edge=abs(f)**5; ink=1-dry*R.random()**1.3-edge*.25*R.random(); a0=int(m*max(0,R.normal(.01,.012)+edge*.03)); a1=int(m*min(1,1-abs(R.normal(0,.02))-(edge*.05)-(dry*.25*R.random()**3)))
            off=(f+smooth(m,5,.012))*w/2*prof; p=c+nn*off[:,None]; gap=smooth(m,int(8+10*R.random()),1.0)+u*dry*1.5; lw=max(2,int(w*S*.46/n*2.3))
            for i in range(a0,max(a0,a1-1)):
                if gap[i]>1.75-dry*.4 and u[i]>.18: continue
                s.d.line([s.px(p[i]),s.px(p[min(i+1,m-1)])],fill=int(255*min(1,max(.35,ink))),width=lw)
    def fill(s,P): s.d.polygon([s.px(p) for p in P],fill=235)
    def save(s,name,wear=.5,planks=0):
        a=np.asarray(s.im.filter(ImageFilter.GaussianBlur(1.6)),float)/255
        def noise(k): g=(R.random((k,k))*255).astype('uint8'); return np.asarray(Image.fromarray(g).resize((S,S),Image.BICUBIC),float)/255
        n=.45*noise(9)+.3*noise(40)+.25*noise(190); fine=noise(420); lo=np.quantile(n,.02+.16*wear); a*=np.clip((n-lo)/.05,0,1)*.88+.12*(fine>.35); a*=1-.35*wear*(fine>.78)
        if planks:
            x=np.linspace(0,planks,S); g=np.abs(x-np.round(x)); a*=np.clip(g/.022,.12,1)[None,:]; tone=np.repeat(R.uniform(.78,1,planks+1),1)[np.floor(x).astype(int).clip(0,planks)]; a*=tone[None,:]
            grain=np.asarray(Image.fromarray((R.random((14,260))*255).astype('uint8')).resize((S,S),Image.BICUBIC),float)/255; a*=1-.45*wear*np.clip((grain-.62)/.2,0,1)
        im=Image.merge('RGBA',[Image.new('L',(S,S),255)]*3+[Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))]).resize((1024,1024),Image.LANCZOS); os.makedirs(OUT,exist_ok=True); im.save(os.path.join(OUT,name+'.png')); return im
def ring(r,a0,a1,wob=.012): A=np.linspace(math.radians(a0),math.radians(a1),16); return [(math.cos(q)*(r+R.normal(0,wob)),math.sin(q)*(r+R.normal(0,wob))) for q in A]
def star(m,L=.66,w=.25):
    for a in(90,0,270,180):  # each arm: two loaded strokes that meet in the point
        q=math.radians(a); l=L*(1.12 if a in(90,270) else .92); tip=(math.cos(q)*l,math.sin(q)*l)
        for sg in(-1,1): n=(-math.sin(q)*sg*w*.42,math.cos(q)*sg*w*.42); m.stroke([(n[0]-math.cos(q)*.03,n[1]-math.sin(q)*.03),(n[0]*.62+tip[0]*.42,n[1]*.62+tip[1]*.42),tip],w*.62,.22,(.8,.03))
def make():
    m=Mark(); star(m); m.stroke(ring(.86,112,434),.105,.75,(.5,.35)); a=m.save('star',.55,7)
    m=Mark(); m.stroke([(-.44,.02),(-.58,-.26),(-.40,-.58),(0,-.70),(.40,-.58),(.58,-.26),(.44,.02)],.22,.5,(.7,.7)); m.stroke([(-.40,-.40),(0,-.50),(.36,-.42)],.16,.95,(.5,.2)); m.stroke([(-.52,.04),(-.1,.11),(.52,.03)],.13,.35,(.5,.4)); m.stroke([(-.08,.18),(.09,.18)],.12,.1,(.8,.7))
    m.stroke([(-.46,.06),(-.46,.44),(-.17,.72),(.19,.71),(.46,.43),(.45,.08)],.085,.55,(.6,.6)); m.stroke([(.50,-.34),(.70,-.18),(.84,.10)],.15,.35,(.9,.35)); b=m.save('kettle',.06)
    m=Mark(); m.stroke([(-.62,.52),(.30,.56)],.17,.35,(.7,.6)); m.stroke([(-.58,.40),(-.55,-.02),(-.60,-.44)],.06,.45,(.7,.6)); m.stroke([(.24,.42),(.27,0),(.22,-.42)],.06,.45,(.7,.6)); m.stroke([(-.70,-.54),(.34,-.50)],.17,.45,(.7,.5))
    for i,z in enumerate((.24,.04,-.16)): m.stroke([(-.42,z),(-.1,z+.02),(.10-.12*i,z)],.05,.6,(.6,.3))
    m.stroke([(.74,.78),(.52,.16),(.40,-.16)],.085,.25,(.5,.95)); m.stroke([(.40,-.14),(.32,-.42),(.16,-.66)],.17,.3,(.6,.05)); c=m.save('scroll',.45,5)
    sheet=Image.new('RGB',(1536,512))
    for i,(im,bg,ink) in enumerate(((a,(92,38,30),(222,206,172)),(b,(226,214,186),(120,36,28)),(c,(104,74,50),(226,210,176)))): t=Image.new('RGB',(1024,1024),bg); t.paste(Image.new('RGB',(1024,1024),ink),mask=im.split()[3]); sheet.paste(t.resize((512,512)),(i*512,0))
    sheet.save(os.path.join(OUT,'chk_marks.jpg'),quality=90)
if __name__=='__main__': make(); print('ok')