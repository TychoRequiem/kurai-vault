"""title lettering: five letters made of single blade cuts, own drawing"""
from maps import *
S=300;WU,HU=7.6,2.1
def cut(o,p,w0,w1,bow=0.):
    """one cut: enters wide, leaves thin"""
    (x0,y0),(x1,y1)=p;n=40;L=np.hypot(x1-x0,y1-y0);nx,ny=-(y1-y0)/L,(x1-x0)/L;l=[];r=[]
    for i in range(n+1):
        t=i/n;w=(w0*(1-t)+w1*t)*(min(1,t/.05+.25))*(1-.75*max(0,(t-.86)/.14));b=bow*np.sin(np.pi*t);x=x0+(x1-x0)*t+nx*b;y=y0+(y1-y0)*t+ny*b;l.append((x+nx*w,y+ny*w));r.append((x-nx*w,y-ny*w))
    q=np.array(l+r[::-1])*S;cv2.fillPoly(o,[q.astype(np.int32)],1.)
def letters():
    """units; each letter in a 0.86 x 1.1 cell, y down"""
    o=np.zeros((int(HU*S),int(WU*S)),np.float32);T,B=.50,1.60;H=B-T;st=.060;th=.033
    X=1.19;adv=1.215
    K,U,R_,A,I=[X+adv*i for i in range(5)]
    cut(o,((K+.10,T-.06),(K+.10,B+.05)),st,st*.7);cut(o,((K+.72,T-.03),(K+.14,T+H*.56)),th*1.3,th*.6,-.03);cut(o,((K+.24,T+H*.44),(K+.80,B+.07)),st*.75,st*1.0,.03)
    cut(o,((U+.10,T-.05),(U+.12,B-.22)),st,st*.8);cut(o,((U+.12,B-.27),(U+.42,B+.0)),st*.8,th,.07);cut(o,((U+.36,B+.0),(U+.70,B-.26)),th,th*1.0,.07);cut(o,((U+.70,T-.03),(U+.70,B+.06)),th*1.2,st*.8)
    cut(o,((R_+.10,T-.05),(R_+.10,B+.06)),st,st*.7);cut(o,((R_+.04,T+.02),(R_+.52,T+.10)),th,th*1.4,-.03);cut(o,((R_+.52,T+.07),(R_+.50,T+.46)),st*.7,th,-.09);cut(o,((R_+.54,T+.42),(R_+.12,T+.56)),th*1.1,th*.7,.02);cut(o,((R_+.28,T+.52),(R_+.78,B+.08)),st*.7,st*1.0,.03)
    cut(o,((A+.42,T-.09),(A+.02,B+.05)),th*1.2,th*.9,.02);cut(o,((A+.38,T-.02),(A+.80,B+.06)),st*.7,st*1.05,-.02);cut(o,((A+.16,T+H*.66),(A+.66,T+H*.63)),th,th*.7)
    cut(o,((I+.20,T-.08),(I+.20,B+.09)),st*1.05,st*.55)
    return o
o=letters();h,w=o.shape
n=fbm(h,w,20,4,5)-.5;xx=np.arange(w)[None]+0;yy=np.arange(h)[:,None]
mx=(xx+n*5).astype(np.float32)*np.ones((h,1),np.float32);my=(yy+(fbm(h,w,20,4,6)-.5)*5).astype(np.float32)*np.ones((1,w),np.float32);o=cv2.remap(o,mx,my,cv2.INTER_LINEAR)
d=cv2.distanceTransform((o>.5).astype(np.uint8),cv2.DIST_L2,5);V=np.clip(d/(.052*S),0,1.15);V=cv2.GaussianBlur(V,(0,0),1.2)
metal('title0',w,h,77,sc=3.2,rust=.7)
m=cv2.imread(D+'/title0_m.png').astype(np.float32)/255;hh=cv2.imread(D+'/title0_h.png',-1).astype(np.float32)/65535
lip=np.clip(cv2.GaussianBlur((d>0).astype(np.float32),(0,0),4)*2,0,1)*(d<=0)
m[...,1]=np.maximum(m[...,1],np.clip(V*2,0,1)*(.75+.25*fbm(h,w,6,3,8)));m[...,1]=np.maximum(m[...,1],lip*.5);m[...,2]*=1-np.clip(V*3,0,1)
save('title_m',m[...,::-1]);save('title_h',hh);save('title_V',V/1.15)

