"""14 Straw Double: the straw body under the copy. Every stalk is its own bent tube, bound with twisted rope. Plain Python.
Studs, z up. trunk/head/limb fit an R6 body part (their middle = the middle of the part); *_open = the same bundle bursting, rope gone. Writes roblox/straw_double/tri/*.tri, straw.png and out/straw_look.jpg"""
import os
import numpy as np
from scipy.ndimage import gaussian_filter,gaussian_filter1d
from PIL import Image
import water_lash as wl
OUT=os.path.join(os.path.dirname(wl.HERE),"roblox","straw_double"); wl.TRI=os.path.join(OUT,"tri"); os.makedirs(wl.TRI,exist_ok=True); TAU=2*np.pi; ss=wl.ss
class Mesh:
    def __init__(s): s.V=[];s.F=[];s.UV=[]
    def tube(s,P,R,m,uv,cap=True,flat=1.):
        """P (n,3), R radius per point; uv(i,k) -> (u,v)"""
        P=np.asarray(P,float); n=len(P); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; u=np.cross(T[0],[.31,.17,.93]); u/=np.linalg.norm(u); o=len(s.V)
        for i in range(n):
            u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); v=np.cross(T[i],u)
            for k in range(m+1): a=TAU*k/m; s.V.append(P[i]+R[i]*(u*np.cos(a)+v*np.sin(a)*flat)); s.UV.append(uv(i,k))
        for i in range(n-1):
            for k in range(m): a,b=o+i*(m+1)+k,o+i*(m+1)+k+1; c,d=a+m+1,b+m+1; s.F+=[(a,b,c),(b,d,c)]
        if cap:
            for i in (0,n-1):
                q=o+i*(m+1); f=[(q,q+k,q+k+1) for k in range(1,m-1)]; s.F+=[t[::-1] for t in f] if i==0 else f
    def stalk(s,P,r,g):
        c=(g.integers(0,11)+.5)/16; n=len(P); s.tube(P,[r*(1.0 if i<n-1 else .75) for i in range(n)],3,lambda i,k:(c+.012*(k%2),.04+.92*i/(n-1)))
    def rope(s,P,r):
        d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; s.tube(P,[r]*len(P),5,lambda i,k:(.77+.21*k/5,d[i]*1.1))
    def save(s,name): wl.save(name,s.V,s.F,s.UV)
def outline(w,d,a):                                             # rounded box, the shape of an R6 part
    c,q=np.cos(a),np.sin(a); k=1/(abs(c)**3.2+abs(q)**3.2)**(1/3.2); return np.array([c*k*w,q*k*d])
def bundle(name,w,d,h,n,ties,seed,fray=.16,open_=0.,cross=False,ball=False,r=.046):
    """w,d,h = half sizes; ties = heights (-1..1) of the rope; open_ > 0: the stalks fly apart from the middle"""
    g=np.random.default_rng(seed); M=Mesh()
    waist=lambda z: 1-sum(.20*np.exp(-((z-t)/.16)**2) for t in ties) if not open_ else 1
    full=lambda z: (1-.75*max(0,abs(z)-.25)**2*1.3) if ball else 1.
    for i in range(n):
        a=TAU*(i+g.uniform(-.4,.4))/n*3; layer=(.98,.84,.66)[i%3]; o=outline(w,d,a)*layer; tw=g.uniform(-.16,.16); lo,hi=-1-g.uniform(-.12,.26),1+g.uniform(-.12,.26); Z=np.linspace(lo,hi,5); P=[]
        spread=g.uniform(.5,1.3); bend=g.uniform(-.5,.5,2); mid=g.uniform(-.35,.35)
        for z in Z:
            q=outline(w,d,a+tw*z)*layer*waist(z)*full(z)*(1+fray*max(0,abs(z)-.55)*2*g.uniform(.4,1.4)); x=np.array([q[0],q[1],z*h])
            if open_: e=(z-mid); x[:2]=o*(1+open_*spread*(.6+e*e))+bend*e*e*h*.55+np.array([-o[1],o[0]])*e*.9*np.sign(tw)*open_; x[2]=z*h*(1-.18*open_)+g.uniform(-.05,.05)+open_*.5*bend[0]*h
            P.append(x)
        M.stalk(np.array(P),r*g.uniform(.8,1.25),g)
    if not open_:                                               # what you see between the stalks: more straw, darker
        m=12; zz=np.linspace(-.97,.97,7); o=len(M.V)
        for z in zz:
            for k in range(m+1): q=outline(w,d,TAU*k/m)*.80*waist(z)*full(z); M.V.append([q[0],q[1],z*h]); M.UV.append(((11.35+(k%2)*.3)/16,.5+.5*z*.9))
        for i in range(len(zz)-1):
            for k in range(m): a,b=o+i*(m+1)+k,o+i*(m+1)+k+1; c,e=a+m+1,b+m+1; M.F+=[(a,b,c),(b,e,c)]
        for i,z in ((0,zz[0]),(len(zz)-1,zz[-1])):
            c=len(M.V); M.V.append([0,0,z*h]); M.UV.append((11.5/16,.5)); q=o+i*(m+1); M.F+=[((c,q+k+1,q+k) if i==0 else (c,q+k,q+k+1)) for k in range(m)]
        for j,t in enumerate(ties):                             # two turns of rope and a knot with two ends
            A=np.linspace(0,TAU*2.05,30); P=[]
            for a in A: q=outline(w,d,a+j)*1.02*waist(t)*full(t); P.append([q[0],q[1],t*h+(a/TAU-1)*.15+.03*np.sin(a*3)])
            M.rope(np.array(P),.075); e=np.array(P[-1]); out=np.array([e[0],e[1],0]); out/=np.linalg.norm(out)
            for s_ in (-1,1): L=np.linspace(0,1,6); M.rope(e+out*(.05+.24*np.sin(L*2.2))[:,None]+np.stack([-out[1]*s_*L*.34,out[0]*s_*L*.34,-.34*L*L],1),.05)
        if cross:
            for s_ in (-1,1):
                A=np.linspace(-1,1,9); P=[[s_*w*x*.95,-d*1.06-.05*(1-x*x),h*x*.86] for x in A]; M.rope(np.array(P),.07); P=[[s_*w*x*.95,d*1.06+.05*(1-x*x),h*x*.86] for x in A]; M.rope(np.array(P),.07)
    M.save(name)
def loose(name,n,size,seed,flat=False,r=.05):
    g=np.random.default_rng(seed); M=Mesh()
    for _ in range(n):
        L=g.uniform(.8,1.7); a=g.uniform(0,TAU); up=0 if flat else g.uniform(-.8,.8); d=np.array([np.cos(a)*np.cos(up),np.sin(a)*np.cos(up),np.sin(up)]); rad=np.sqrt(g.uniform(0,1))**1.2*size; b=g.uniform(0,TAU)
        c=np.array([np.cos(b)*rad,np.sin(b)*rad,g.uniform(.04,.13) if flat else g.uniform(-.5,.5)*size]); n_=np.cross(d,[0,0,1.]); n_/=np.linalg.norm(n_)+1e-9; k=g.uniform(-.22,.22)
        T=np.linspace(-.5,.5,4); M.stalk(c+d*(T*L)[:,None]+n_*(k*4*(.25-T*T))[:,None],r*g.uniform(.8,1.25),g)
    M.save(name)
bundle("trunk",1.,.5,1.,120,(-.55,.45),1,cross=True); bundle("head",.62,.62,.62,66,(-.62,),2,fray=.5,ball=True); bundle("limb",.5,.5,1.,66,(-.55,.55),3)
bundle("trunk_open",.9,.6,1.05,72,(),4,open_=.8); bundle("limb_open",.42,.42,1.,38,(),5,open_=1.)
loose("loose0",13,1.1,6); loose("loose1",9,.9,7); loose("floor",62,2.9,8,flat=True)
A=np.linspace(0,TAU*1.7,46); M=Mesh(); M.rope(np.stack([np.cos(A)*(.25+.075*A),np.sin(A)*(.25+.06*A),.22*np.sin(A*.9+.5)+.05*A],1),.08); M.save("rope")
# ---------- picture 512 x 512: eleven kinds of stalk side by side, a darker one for the inside, the last quarter is rope
S=512; g=np.random.default_rng(9); c=np.zeros((S,S,3)); y,x=np.mgrid[0:S,0:S]; v=y/S; cw=S//16
fib=gaussian_filter(g.standard_normal((S,S)),(30,.8)); fib/=fib.std(); blot=gaussian_filter(g.standard_normal((S,S)),(16,5)); blot/=blot.std()
lo,hi=np.array([150,112,56])/255.,np.array([244,214,142])/255.
for i in range(12):
    t=[.75,.45,.95,.6,.3,.85,.7,.5,1.,.38,.8,.62][i]; k=x//cw==i; base=lo+(hi-lo)*t; node=np.zeros(S); [node.__iadd__(np.exp(-((np.arange(S)/S-p)/.012)**2)) for p in (g.uniform(.25,.4),g.uniform(.6,.78))]; q=(1+.07*fib+.05*blot-.30*node[:,None]-.25*ss(.9,1,v)-.15*ss(.1,0,v))[...,None]; c[k]=(base*q)[k]
k=(x//cw==11); c[k]=(np.array([158,122,66])/255.*(1+.16*fib+.1*blot)[...,None])[k]
u=(x-S*.75)/(S*.25); ph=(u*2+v*6)%1; st=np.sin(np.pi*ph)**.6; q=(.42+.72*st+.07*fib)[...,None]; k=u>=0; c[k]=(np.array([146,104,62])/255.*q)[k]
Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save(os.path.join(OUT,"straw.png"))
# ---------- quick look: all pieces, flat shading, painter's order
def look(names):
    ims=[]
    for n in names:
        a=np.loadtxt(os.path.join(wl.TRI,n+".tri")).reshape(-1,3,8); p=a[...,:3]; t=.5; R=np.array([[np.cos(t),-np.sin(t),0],[np.sin(t),np.cos(t),0],[0,0,1]]); e=.3; Q=np.array([[1,0,0],[0,np.cos(e),-np.sin(e)],[0,np.sin(e),np.cos(e)]]); p=p@R.T@Q.T; nn=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9
        from PIL import ImageDraw
        W=420; im=Image.new("RGB",(W,W),(96,92,88)); d=ImageDraw.Draw(im); sc=W/2/3.1 if n=="floor" else W/2/1.75
        for i in np.argsort(-p[:,:,1].mean(1)):
            if nn[i,1]>0: continue
            uv=a[i,:,6:].mean(0)%1; col=c[int((uv[1])*(S-1)),int(uv[0]*(S-1))]*(.55+.6*max(0,nn[i]@np.array([.4,-.6,.7]))); d.polygon([(W/2+q[0]*sc,W/2-q[2]*sc) for q in p[i]],fill=tuple(int(255*min(1,max(0,v_))) for v_ in col))
        ims.append(np.asarray(im))
    return ims
I=look(["trunk","head","limb","rope","trunk_open","limb_open","loose0","floor"]); Image.fromarray(np.vstack([np.hstack(I[:4]),np.hstack(I[4:])])).save(os.path.join(wl.HERE,"out","straw_look.jpg"),quality=90)
