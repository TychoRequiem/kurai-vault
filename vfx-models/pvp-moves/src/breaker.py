"""16 Breaker Palm: the air the palm drives out of the enemy's back (three lengths of a torn bell) and the pressure ring round the blow. Plain Python. Picture = heel_drop/air.png (u 1 = solid, 0 = torn; its strands run along u).
Studs, z up, front = +y, the palm at (0,0,0). Writes roblox/breaker_palm/tri/*.tri and out/breaker_look.jpg"""
import os
import numpy as np
from scipy.ndimage import gaussian_filter,gaussian_filter1d
from PIL import Image,ImageDraw
import water_lash as wl
OUT=os.path.join(os.path.dirname(wl.HERE),"roblox","breaker_palm"); wl.TRI=os.path.join(OUT,"tri"); os.makedirs(wl.TRI,exist_ok=True); TAU=2*np.pi; ss=wl.ss
def two(P,U,n,m,t):
    """grid (n rows, m+1 columns) -> both sides, a hair apart, so it can be seen from in front and from behind"""
    V=[];UV=[];F=[]; P=np.asarray(P); gy=np.gradient(P,axis=0); gx=np.gradient(P,axis=1); N=np.cross(gx,gy); N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9
    for side in (1,-1):
        o=len(V); V+=list((P+N*t*side).reshape(-1,3)); UV+=list(np.asarray(U).reshape(-1,2))
        for i in range(n-1):
            for k in range(m): a,b=o+i*(m+1)+k,o+i*(m+1)+k+1; c,d=a+m+1,b+m+1; F+=[(a,b,c),(b,d,c)] if side>0 else [(a,c,b),(b,c,d)]
    return V,F,UV
tri=lambda x: np.abs((x%1)*2-1)                                        # there and back, so the picture has no seam
def bell(L,r0,r1,bend,start,seed,n=20,m=48):
    g=np.random.default_rng(seed); A=np.linspace(0,TAU,m+1); s=np.linspace(0,1,n)
    ln=gaussian_filter1d(g.standard_normal(m),1.7,mode="wrap"); ln/=np.abs(ln).max(); ln=np.r_[ln,ln[0]]; lump=gaussian_filter(g.standard_normal((n,m)),(3,2),mode=("nearest","wrap")); lump/=np.abs(lump).max(); lump=np.c_[lump,lump[:,0]]
    P=np.zeros((n,m+1,3)); U=np.zeros((n,m+1,2))
    for i in range(n):
        ext=L*(.78+.30*ln)*s[i]+start; r=(r0+(r1-r0)*s[i]**bend)*(1+.10*np.sin(3*A+seed)*s[i]+.16*lump[i]*s[i]); a=A+.55*s[i]
        P[i]=np.stack([r*np.cos(a),ext-.10*r*s[i],r*np.sin(a)*.94+.3*s[i]],1); U[i]=np.stack([np.full(m+1,(1-s[i])*.93+.03),.5+.33*(tri(A/TAU*3)*2-1)],1)
    return two(P,U,n,m,.02)
for i,q in enumerate(((4.2,.55,1.9,1.25,0,3),(8.5,.8,3.7,1.35,.6,5),(12.5,1.7,5.4,1.2,2.2,8))): wl.save("bell%d"%i,*bell(*q))
def ring(seed,n=9,m=64):
    g=np.random.default_rng(seed); A=np.linspace(0,TAU,m+1); s=np.linspace(0,1,n); e=gaussian_filter1d(g.standard_normal(m),1.4,mode="wrap"); e/=np.abs(e).max(); e=np.r_[e,e[0]]; P=np.zeros((n,m+1,3)); U=np.zeros((n,m+1,2))
    for i in range(n): r=.50+.50*s[i]+.05*e*(1-s[i])+.025*e*s[i]; P[i]=np.stack([r*np.cos(A),np.full(m+1,.16*(1-s[i])**1.5+.05*np.sin(np.pi*s[i])),r*np.sin(A)],1); U[i]=np.stack([np.full(m+1,.08+.87*s[i]),.5+.33*(tri(A/TAU*5)*2-1)],1)
    return two(P,U,n,m,.006)
V,F,UV=ring(4); wl.save("ring",np.asarray(V)*3,F,UV)
def low(R,seed,n=12,m=56):
    """the dust wall that runs out over the ground: three quarters of a circle, open to the back, crest curling outwards"""
    g=np.random.default_rng(seed); A=np.linspace(-.40,.40,m+1)*TAU; s=np.linspace(0,1,n); e=gaussian_filter1d(g.standard_normal(m+1),1.6); e/=np.abs(e).max(); P=np.zeros((n,m+1,3)); U=np.zeros((n,m+1,2))
    for i in range(n): h=(1.5+.7*e)*np.clip(np.cos(A*.62),0,1)**.6; r=R*(1+.10*np.cos(A))-1.5*(1-s[i])**2+.9*s[i]**3; P[i]=np.stack([r*np.sin(A),r*np.cos(A),h*np.sin(s[i]*np.pi*.62)],1); U[i]=np.stack([np.full(m+1,.95-.83*s[i]),.5+.33*(tri(np.linspace(0,6,m+1))*2-1)],1)
    return two(P,U,n,m,.02)
wl.save("wall",*low(5.,6))
# ------------ dust.png 512 x 256, for the wall and the ring that is drawn in: sand colour, clouds torn into short strands; u 1 = thick, 0 = gone
W_,H_=512,256; g=np.random.default_rng(12); x=np.linspace(0,1,W_)[None]; v=np.linspace(-1,1,H_)[:,None]
def nz(su,sv): a=gaussian_filter(g.standard_normal((H_,W_)),(sv,su),mode="wrap"); return a/a.std()
cloud=.8*nz(26,20)+.55*nz(13,9)+.3*nz(6,4); strand=.6*nz(46,3.2)+.3*nz(22,1.6); cover=np.clip(ss(-.9,1.3,cloud*.75+strand*.45+3.1*(x-.45)),0,1)*ss(0,.22,x)*(1-.8*ss(.86,1,x)); light=np.clip(.66+.16*cloud+.07*strand+.12*x,0,1)[...,None]
c=np.array([134,114,88])/255.+(np.array([232,214,184])-np.array([134,114,88]))/255.*light; Image.fromarray((np.clip(np.dstack([c,cover*.92]),0,1)*255).astype(np.uint8)).save(os.path.join(OUT,"dust.png")); Image.fromarray((np.clip(c*cover[...,None]+np.array([.42,.36,.30])*(1-cover[...,None]),0,1)*255).astype(np.uint8)).save(os.path.join(wl.HERE,"out","breaker_dust.jpg"))
im=np.asarray(Image.open(os.path.join(os.path.dirname(OUT),"heel_drop","air.png")).convert("RGBA"),float)/255.
def look(n,yaw,el):
    a=np.loadtxt(os.path.join(wl.TRI,n+".tri")).reshape(-1,3,8); p=a[...,:3]-(a[...,:3].reshape(-1,3).max(0)+a[...,:3].reshape(-1,3).min(0))/2; Q=np.array([[np.cos(yaw),-np.sin(yaw),0],[np.sin(yaw),np.cos(yaw),0],[0,0,1]]); E=np.array([[1,0,0],[0,np.cos(el),-np.sin(el)],[0,np.sin(el),np.cos(el)]]); p=p@Q.T@E.T
    W=420; I=Image.new("RGB",(W,W),(110,104,98)); sc=W/2/np.abs(p[...,[0,2]]).max()*.95
    for i in np.argsort(-p[:,:,1].mean(1)):
        u=a[i,:,6:].mean(0); c=im[int((1-u[1])*(im.shape[0]-1)),int(u[0]*(im.shape[1]-1))]; M=Image.new("L",(W,W),0); xy=[(W/2+q[0]*sc,W/2-q[2]*sc) for q in p[i]]; b=[int(min(x for x,_ in xy))-1,int(min(y for _,y in xy))-1,int(max(x for x,_ in xy))+2,int(max(y for _,y in xy))+2]; t=Image.new("L",(b[2]-b[0],b[3]-b[1]),0); ImageDraw.Draw(t).polygon([(x-b[0],y-b[1]) for x,y in xy],fill=int(255*c[3])); I.paste(tuple(int(255*v) for v in c[:3]),(b[0],b[1]),t)
    return np.asarray(I)
R=[look("bell%d"%i,.0,.28) for i in range(3)]+[look("ring",.5,.2)]; S=[look("bell%d"%i,1.25,.2) for i in range(3)]+[look("wall",0,.4)]; Image.fromarray(np.vstack([np.hstack(R),np.hstack(S)])).save(os.path.join(wl.HERE,"out","breaker_look.jpg"),quality=90)