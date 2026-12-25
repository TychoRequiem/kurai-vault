"""face paint for icon_face.py: u = angle -90..90 deg, v = head height 3.78..5.24"""
import numpy as np, cv2, os
W=os.path.dirname(os.path.abspath(__file__));N=2048;r=np.random.RandomState(3)
def px(x,z): return int(((x/.66)/np.pi+.5)*N),int((1-(z-3.78)/1.46)*N)      # x along the head surface
def blur(a,s): return cv2.GaussianBlur(a,(0,0),s)
def poly(P,s=1.2): m=np.zeros((N,N),np.float32);cv2.fillPoly(m,[np.array([px(*p) for p in P],np.int32)],1.,cv2.LINE_AA);return blur(m,s)[...,None]
def bez(p0,p1,p2,p3,n=30): t=np.linspace(0,1,n)[:,None];p0,p1,p2,p3=[np.array(p) for p in(p0,p1,p2,p3)];return ((1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*p3).tolist()
C=np.ones((N,N,3),np.float32)*np.array((.44,.27,.185),np.float32);n=blur(r.randn(N,N).astype(np.float32),2);C*=(1+n[...,None]*.18);n=blur(r.randn(N,N).astype(np.float32),60);C*=(1+n[...,None]*4)
E=np.zeros((N,N,3),np.float32);mix=lambda m,c:C*(1-m)+np.array(c,np.float32)*m
for s in(-1,1):
    f=lambda P:[(s*x,z) for x,z in P]
    up=bez((.075,4.455),(.14,4.512),(.25,4.548),(.36,4.560));lo=bez((.36,4.560),(.315,4.452),(.18,4.408),(.075,4.455))
    sock=poly(f([(.03,4.40),(.03,4.60),(.40,4.72),(.44,4.50),(.25,4.36)]),34);C=C*(1-sock*.62)
    eye=poly(f(up+lo));C=mix(eye,(.74,.71,.66))
    c=px(s*.205,4.488);rad=int(.070/.66/np.pi*N);ry=int(.070/1.46*N)
    I=np.zeros((N,N),np.float32);cv2.ellipse(I,c,(rad,ry),0,0,360,1.,-1,cv2.LINE_AA);I=blur(I,1.2)[...,None]*eye;yy,xx=np.mgrid[:N,:N];d=np.hypot((xx-c[0])/rad,(yy-c[1])/ry);a=np.arctan2((yy-c[1])/ry,(xx-c[0])/rad);fib=.75+.25*np.sin(a*46+3*np.sin(a*9))
    col=(np.array((.80,.27,.05))*(1.25-.9*np.clip(d,0,1)[...,None]**3)*fib[...,None]).astype(np.float32);C=C*(1-I)+col*I;E+=I*col*.55
    P=(blur((d<.40).astype(np.float32),2)[...,None])*eye;C=C*(1-P);E*=1-P
    h=np.zeros((N,N),np.float32);cv2.circle(h,(c[0]-int(rad*.35),c[1]-int(ry*.38)),int(rad*.20),1.,-1,cv2.LINE_AA);h=blur(h,1.5)[...,None]*eye;C=C*(1-h)+h;E+=h*.5
    sh=poly(f(up+[(.36,4.535),(.25,4.518),(.14,4.482),(.075,4.44)]),7)*eye;C*=1-sh*.6
    lid=poly(f(up+[(.41,4.590),(.37,4.594),(.25,4.582),(.13,4.543),(.055,4.462)]),2);C=mix(lid,(.03,.018,.014));E*=1-lid
    low=poly(f(lo+[(.075,4.448),(.17,4.394),(.315,4.445)]),2.5);C=mix(low*.75,(.09,.045,.03))
    br=poly(f([(.04,4.530),(.05,4.590),(.24,4.668),(.43,4.672),(.25,4.628)]),3);C=mix(br,(.035,.022,.018))
cut=np.zeros((N,N),np.float32);cv2.polylines(cut,[np.array([px(*p) for p in((-.30,4.80),(-.275,4.62),(-.285,4.38),(-.26,4.25))],np.int32)],False,1.,11,cv2.LINE_AA);cut=blur(cut,2.5)[...,None]*(1-np.clip(E.sum(2,keepdims=True)*0,0,1));C=C*(1-cut*.75)+np.array((.62,.30,.23),np.float32)*cut*.75
sv=lambda a,n:cv2.imwrite(f'{W}/maps/{n}',(np.clip(a,0,1)[...,::-1]**(1/2.2)*255).astype(np.uint8))
sv(C,'face_c.png');sv(E,'face_e.png');cv2.imwrite(f'{W}/maps/face_prev.jpg',(np.clip(C[700:1500,500:1550],0,1)[...,::-1]**(1/2.2)*255).astype(np.uint8))
