"""soft round smoke, 16 pictures: swells, rolls, thins out. Grey, coloured in the game. python smoke_ball.py -> ingame/firecut/smoke.png"""
import numpy as np, cv2, os
from scipy.ndimage import gaussian_filter, map_coordinates
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),"ingame","firecut"); rng=np.random.default_rng(8); N=256; V=[]
for s in (22,11,5.5): v=gaussian_filter(rng.standard_normal((40,N,N)).astype(np.float32),(6,s,s),mode="wrap"); V.append(v/v.std())
y,x=np.mgrid[0:N,0:N].astype(np.float32); X,Y=(x-N/2)/(N/2),(y-N/2)/(N/2); F=[]
def n(k,t,dx=0,dy=0): return map_coordinates(V[k],[np.full_like(x,t),y+dy,x+dx],order=1,mode="wrap")
st=lambda a,b,q:(lambda t:t*t*(3-2*t))(np.clip((q-a)/(b-a),0,1))
for i in range(16):
    q=i/15; t=4+q*22; wx,wy=n(0,t)*3,n(0,t+9)*3; f=n(0,t,wx,wy)*.5+n(1,t,wx,wy+q*20)*.33+n(2,t,wx,wy+q*20)*.17
    R=.60+.16*q**.6; r=np.sqrt(X**2+(Y*1.04)**2)/R; b=1-r+f*(.065+.04*q)
    a=st(0,.5,b)*(1-st(.55,1.05,q)*st(-.6,1.6,f*1.0+r*.8)); a*=1-st(.88,.99,np.sqrt(X**2+Y**2))
    h=np.sqrt(np.clip(1-r*r,0,1))*.9+f*.09; h=gaussian_filter(h,1.6); gx=cv2.Sobel(h.astype(np.float32),cv2.CV_32F,1,0,ksize=3)*4; gy=cv2.Sobel(h.astype(np.float32),cv2.CV_32F,0,1,ksize=3)*4
    s=np.clip(.62-gy*.55-gx*.18+f*.05,.28,1)*235
    F.append(cv2.resize(np.dstack([s,s,s,a*255]).astype(np.float32),(512,512),interpolation=cv2.INTER_CUBIC))
Z=np.clip(np.vstack([np.hstack(F[i:i+4]) for i in range(0,16,4)]),0,255); cv2.imwrite(O+"/smoke.png",Z.astype(np.uint8))
a=Z[...,3:]/255; cv2.imwrite(O+"/smoke.jpg",cv2.resize((Z[...,:3]*.3*a+np.array([215,190,160])*(1-a)).astype(np.uint8),(900,900),interpolation=cv2.INTER_AREA))
