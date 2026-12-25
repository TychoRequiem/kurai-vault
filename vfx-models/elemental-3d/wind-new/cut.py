"""Real filmed smoke and scanned leaves (vfx-textures/real-wind/SOURCE.md) cut into the pictures of the wind jutsu. All smoke is white with its thickness as cover: the game gives colour and light.
python cut.py <folder with frames mist/ wisp/> <folder with leaf030/ leaf024/> <out folder>
wmist, wwisp: 4x4 strips, a puff that tears apart. wstreak: air rushing past, runs on endlessly sideways, sharp at the top (the front) and torn at the bottom. leafA/B dry, leafC/D green: 4x4, one leaf that tumbles, runs round."""
import sys,glob,os,numpy as np
from scipy.ndimage import gaussian_filter,gaussian_filter1d,map_coordinates,label,find_objects
from PIL import Image
I,L,O=sys.argv[1:4]; os.makedirs(O,exist_ok=True); F=256; rg=np.random.default_rng(9)
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def lum(d,i): f=sorted(glob.glob(f"{I}/{d}/f*.jpg"))[i]; return np.asarray(Image.open(f).convert("L"),float)/255
def size(a,w,h): return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).resize((w,h),Image.LANCZOS),float)/255
yy,xx=np.mgrid[0:F,0:F]/(F/2.)-1+1/F
def noise(s): n=gaussian_filter(rg.standard_normal((F,F)),s,mode="wrap"); return n/n.std()
N0,N1=noise(26),noise(12)
def puff(name,d,cx,cy,h,lo,hi,g,soft,rough):
    S=np.zeros((1024,1024))
    for i in range(16):
        a=lum(d,i); c=size(a[max(0,cy-h):cy+h,max(0,cx-h):cx+h],F,F); q=i/15.
        base=gaussian_filter(c,30); c=c-.55*base*(d=="mist") # the even grey goes, the threads stay
        k=ss(lo,hi,c)**g; r=np.hypot(xx,yy)+rough*(.6*N0+.3*N1); k=k*ss(.98,.98-soft,r)
        hole=.6*np.clip(c/max(np.percentile(c,97),.01),0,1)+.4*ss(-1.6,1.6,N0); th=1.0*max(0,(q-.35)/.65); k=k*ss(th-.16,th+.16,hole+.02) if q>.35 else k
        k*=np.clip(np.minimum((1-np.abs(xx))*12,(1-np.abs(yy))*12),0,1); y,x=divmod(i,4); S[y*F:(y+1)*F,x*F:(x+1)*F]=k
    save(name,S)
def save(name,k): Image.fromarray((np.dstack([np.ones_like(k)]*3+[np.clip(k,0,1)])*255+.5).astype(np.uint8)).save(f"{O}/{name}.png")
def streak(name,W=1024,H=256):
    acc=np.zeros((H,W))
    for n,(i,d,y0,y1,w) in enumerate([(5,"mist",60,420,1.),(11,"mist",120,520,.8),(8,"wisp",60,620,1.5),(13,"wisp",40,600,1.3)]): # the film, drawn out four times along the way it blows
        a=lum(d,i)[y0:y1]; a=size(a,int(W*1.25),H); a=gaussian_filter1d(a,16 if d=="mist" else 9,axis=1); a=a-.75*gaussian_filter(a,(18,60)); m=W//4; t=ss(0,1,np.arange(m)/m); b=a[:,:W].copy(); b[:,:m]=a[:,:m]*t+a[:,W:W+m]*(1-t); acc+=w*np.roll(np.clip(b,0,None),n*240,1)
    acc/=np.percentile(acc,97); v=(np.arange(H)[:,None]+.5)/H
    n=gaussian_filter(rg.standard_normal((H,W)),(5,42),mode="wrap"); n/=n.std(); vv=v+.05*n*v
    front=np.exp(-((v-.085-.012*n)/.026)**2)*np.clip(.46+.24*n,.08,.9); body=np.clip(acc,0,1.15)**.9*ss(.05,.13,v)*(1-ss(.20,.97,vv))
    k=np.clip(front+.85*body+.16*ss(.05,.1,v)*(1-ss(.1,.6,vv)),0,1)*ss(0,.045,v)*ss(1.,.93,v); save(name,np.rot90(k)) # a Beam reads its picture from top to bottom: the front lies left
def leaves(folder,file,names,pick):
    C=np.asarray(Image.open(f"{L}/{folder}/{file}_Color.jpg").convert("RGB"),float)/255; A=np.asarray(Image.open(f"{L}/{folder}/{file}_Opacity.jpg").convert("L"),float)/255
    lab,n=label(A>.5); ob=sorted([(s,j+1) for j,s in enumerate(find_objects(lab)) if (lab[s]==j+1).sum()>3000],key=lambda t:(t[0][0].start//150,t[0][1].start)); print(folder,len(ob),"leaves")
    for name,p in zip(names,pick):
        s,j=ob[p]; c=C[s]; m=(lab[s]==j)*A[s]; h,w=m.shape; D=max(h,w); G=128; S=np.zeros((G*4,G*4,4)); gy,gx=np.mgrid[0:G*2,0:G*2]/(G)-1+.5/G
        fill=np.dstack([gaussian_filter(c[...,e]*m,5) for e in range(3)])/(gaussian_filter(m,5)[...,None]+1e-3); c=c*m[...,None]+np.clip(fill,0,1)*(1-m[...,None])
        for i in range(16):
            t=2*np.pi*i/16; a1=t; a2=.55*np.sin(t)+.35; ca,sa,cb,sb=np.cos(a1),np.sin(a1),np.cos(a2),np.sin(a2) # tumbles over its long side while it rocks
            gu,gv=np.meshgrid(np.linspace(-1,1,420),np.linspace(-1,1,420)); X=gu*w/D; Y=gv*h/D; lon=w>=h; b=(Y if lon else X); Z=.55*b*b+.22*(X if lon else Y)**2-.08 # curled
            if lon: y1=Y*ca-Z*sa; z1=Y*sa+Z*ca; x1=X; x2=x1*cb+z1*sb; z2=-x1*sb+z1*cb; px,py=x2,y1
            else: x1=X*ca-Z*sa; z1=X*sa+Z*ca; y1=Y; y2=y1*cb+z1*sb; z2=-y1*sb+z1*cb; px,py=x1,y2
            q=1/(1-.22*z2); px,py=px*q*.9,py*q*.9; u=((gu+1)/2*(w-1)),((gv+1)/2*(h-1)); col=np.dstack([map_coordinates(c[...,e],[u[1],u[0]],order=1) for e in range(3)]); al=map_coordinates(m,[u[1],u[0]],order=1)
            lit=.80+.28*np.clip(np.cos(a1),-1,1)*.6+.25*z2; col=np.clip(col*lit[...,None],0,1); P=G*2; im=np.zeros((P,P,4)); zb=np.full((P,P),-9.)
            ix=((px+1)/2*P).astype(int); iy=((py+1)/2*P).astype(int); ok=(al>.5)&(ix>=0)&(iy>=0)&(ix<P)&(iy<P); o=np.argsort(z2[ok]); im[iy[ok][o],ix[ok][o]]=np.dstack([col,np.ones_like(al)])[ok][o]
            a=im[...,3]; f=gaussian_filter(a,1.0); full=np.clip(f*1.6-.2,0,1); rgb=np.dstack([gaussian_filter(im[...,e]*a,.9) for e in range(3)])/(gaussian_filter(a,.9)[...,None]+1e-3); wide=np.dstack([gaussian_filter(im[...,e]*a,5) for e in range(3)])/(gaussian_filter(a,5)[...,None]+1e-3); rgb=np.where(f[...,None]>.05,rgb,wide); y,x=divmod(i,4)
            S[y*G:(y+1)*G,x*G:(x+1)*G]=np.asarray(Image.fromarray((np.clip(np.dstack([rgb,full]),0,1)*255).astype(np.uint8)).resize((G,G),Image.LANCZOS),float)/255
        Image.fromarray((np.clip(S,0,1)*255+.5).astype(np.uint8)).save(f"{O}/{name}.png")
if __name__=="__main__":
    puff("wmist","mist",560,330,300,.10,.62,.95,.55,.20); puff("wwisp","wisp",330,360,330,.07,.50,.85,.40,.12); streak("wstreak")
    leaves("leaf030","LeafSet030_1K-JPG",["leafA","leafB"],[1,8]); leaves("leaf024","LeafSet024_1K-JPG",["leafC","leafD"],[2,4])
    P=Image.new("RGB",(1800,1500),(92,112,96))
    def put(n,x,y,w,h,bg): im=Image.open(f"{O}/{n}.png").convert("RGBA").resize((w,h),Image.LANCZOS); b=Image.new("RGBA",(w,h),bg); b.alpha_composite(im); P.paste(b.convert("RGB"),(x,y))
    put("wmist",0,0,900,900,(80,96,84,255)); put("wwisp",900,0,900,900,(70,72,80,255)); put("wstreak",0,900,62,250,(70,86,74,255))
    for i,n in enumerate(("leafA","leafB","leafC","leafD")): put(n,i*450,1150,350,350,(150,150,150,255))
    P.save(f"{O}/look.jpg",quality=90)
