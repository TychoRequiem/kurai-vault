# Source pictures for the look test (all made here from noise, nothing borrowed). python make_tex.py
import numpy as np, cv2, os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),"tex"); R=np.random.default_rng(7)
def noise(h,w,fx,fy,oct=5,seed=0,gain=.55,wrapx=False):
    r=np.random.default_rng(seed); o=np.zeros((h,w),np.float32); a=1;s=0
    for k in range(oct):
        gx,gy=max(2,int(fx*2**k)),max(2,int(fy*2**k)); g=r.random((gy+4,gx+4)).astype(np.float32)
        if wrapx: g[:,gx:gx+3]=g[:,0:3]
        X,Y=np.meshgrid(np.arange(w)/w*gx+.5+1e-3,np.arange(h)/h*gy+.5+1e-3)
        n=cv2.remap(g,X.astype(np.float32)+.5,Y.astype(np.float32)+.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); o+=a*n; s+=a; a*=gain
    o/=s; return (o-o.min())/(o.max()-o.min())
def ss(a,b,x): u=np.clip((x-a)/(b-a),0,1); return u*u*(3-2*u)
def save(n,rgb,a): cv2.imwrite(os.path.join(D,n),(np.clip(np.dstack([rgb[...,::-1] if rgb.ndim==3 else np.dstack([rgb]*3),a]),0,1)*255).astype(np.uint8))
if __name__=="__main__":
    # 1 smoke puff: r = light from below-inside, a = shape
    S=512; y,x=np.mgrid[0:S,0:S]/S*2-1.; r=np.hypot(x,y); n=noise(S,S,4,4,5,3); n2=noise(S,S,3,3,5,9); b=1-r+(n-.5)*.85
    a=ss(.12,.55,b)*ss(1.,.8,r); gy=cv2.GaussianBlur(b.astype(np.float32),(0,0),6); sh=np.clip(.5+(np.roll(gy,-10,0)-np.roll(gy,10,0))*2.2+(n2-.5)*.5,0,1); save("puff.png",sh,a)
    # 2 storm coil disc: height map (arms) + alpha; r = arm height, g = fine noise
    S=1024; y,x=np.mgrid[0:S,0:S]/S*2-1.; r=np.hypot(x,y)+1e-4; th=np.arctan2(y,x)
    u=(th/(2*np.pi)+.62*np.log(r+.08))%1.; P=noise(S,S,14,7,6,21,.6,True)       # polar noise sheared along the arms
    pn=cv2.remap(P,(u*S).astype(np.float32)%S,(np.clip(r,0,1)*(S-1)).astype(np.float32),cv2.INTER_LINEAR); arms=.5+.5*np.cos(2*np.pi*(3*u))
    cn=noise(S,S,9,9,5,5); h=np.clip(.62*arms+.55*pn+.35*(cn-.5),0,1.2)/1.1; edge=1-r+(pn-.5)*.42+(arms-.5)*.25+(cn-.5)*.25
    al=ss(.06,.30,edge); cv2.imwrite(os.path.join(D,"coil.png"),(np.clip(np.dstack([cn,cn,h,al]),0,1)*255).astype(np.uint8)); np.save(os.path.join(D,"coil_h.npy"),cv2.resize(cv2.GaussianBlur(h.astype(np.float32),(0,0),9),(128,128)))
    # 3 brush stroke: u along (x), v across (y); r = ink load (for eroding), a = coverage
    H,W=512,1024; v=np.linspace(-1,1,H)[:,None]; hair=noise(H,W,2,34,2,31,.5); hair2=noise(H,W,5,22,3,33,.6); blot=noise(H,W,8,4,5,35); rag=noise(H,W,60,10,4,37)
    hs=noise(H,W,1.01,48,2,39,.6); load=.42*hs+.38*hair+.22*hair2+.22*blot; load=(load-load.min())/(load.max()-load.min())
    edge=1-np.abs(v)+(hair-.5)*.60+(rag-.5)*.16; cov=ss(.13,.18,edge); core=1-ss(.05,.75,np.abs(v)); er=np.clip(.02+.80*load+.26*core,0,1); save("brush.png",er,cov)
    # 4 ink splat for the ground / 5 radial cracks for the ground
    S=1024; c=S//2; k=4; im=np.zeros((S,S),np.uint8)
    for i in range(46):
        an=R.uniform(0,2*np.pi); L=R.uniform(.30,.60+.36*abs(np.cos(an*1.5+.6)))*c; w=R.uniform(.02,.12); p=[]
        for s in np.linspace(0,1,14): p.append((c+np.cos(an+R.normal(0,.008))*L*s+np.cos(an+1.57)*w*c*(1-s)**1.6,c+np.sin(an)*L*s+np.sin(an+1.57)*w*c*(1-s)**1.6))
        for s in np.linspace(1,0,14): p.append((c+np.cos(an)*L*s-np.cos(an+1.57)*w*c*(1-s)**1.6,c+np.sin(an)*L*s-np.sin(an+1.57)*w*c*(1-s)**1.6))
        cv2.fillPoly(im,[np.array(p,np.int32)],255,cv2.LINE_AA)
        if R.random()<.8: q=L*R.uniform(1.02,1.12); cv2.circle(im,(int(c+np.cos(an)*q),int(c+np.sin(an)*q)),int(R.uniform(3,10)),255,-1,cv2.LINE_AA)
    cv2.circle(im,(c,c),int(.33*c),255,-1,cv2.LINE_AA); g=im/255.; g=cv2.GaussianBlur(g,(0,0),2)*(.75+.5*noise(S,S,40,40,4,41)); save("splat.png",noise(S,S,8,8,5,43),ss(.45,.6,g))
    im=np.zeros((S,S),np.float32)
    def crack(p,an,L,w,d=0):
        n=int(L/16)
        for i in range(n):
            an+=R.normal(0,.33); q=(p[0]+np.cos(an)*16,p[1]+np.sin(an)*16); cv2.line(im,tuple(map(int,p)),tuple(map(int,q)),1.,max(1,int(w*(1-i/n)+1)),cv2.LINE_AA); p=q
            if d<2 and R.random()<.16: crack(p,an+R.choice([-1,1])*R.uniform(.5,1.),L*(1-i/n)*.6,w*.55,d+1)
    for i in range(11): crack((c,c),i/11*2*np.pi+R.normal(0,.15),R.uniform(.6,.95)*c,9)
    gl=np.clip(im+.55*cv2.GaussianBlur(im,(0,0),7)+.5*cv2.GaussianBlur(im,(0,0),22),0,1); save("cracks.png",np.clip(im,0,1),gl)
    prev=np.hstack([cv2.resize(cv2.imread(os.path.join(D,f),-1)[...,i],(360,360)) for f,i in (("puff.png",0),("puff.png",3),("coil.png",2),("coil.png",3),("brush.png",3),("splat.png",3),("cracks.png",3))]); cv2.imwrite(os.path.join(D,"_preview.jpg"),prev)
