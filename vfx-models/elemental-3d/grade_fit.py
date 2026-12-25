"""what main's own grading does to a particle colour (Brightness 1.5, LightEmission 0), measured from a chart; makes the inverse table grade_inv.npy (33^3)"""
import numpy as np, cv2, os
from scipy.interpolate import RBFInterpolator
from scipy.spatial import cKDTree
S=r"C:\Users\matvo\AppData\Local\Temp\claude\s\295178654616\scratchpad"
L=np.load(S+r"\chart.npy"); im=cv2.imread(r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-1798062873148-7c42fw.jpg")[...,::-1].astype(float)
k=im.shape[1]/1425; c=650/16; M=[]
for i in range(256):
    y,x=divmod(i,16); X,Y=(398+c*(x+.5))*k,(73+c*(y+.5))*k; M.append(np.median(im[int(Y-9):int(Y+9),int(X-9):int(X+9)],(0,1)))
M=np.array(M); f=RBFInterpolator(L/255,M/255,smoothing=1e-4,kernel="thin_plate_spline")
g=np.linspace(0,1,41); A=np.stack(np.meshgrid(g,g,g,indexing="ij"),-1).reshape(-1,3); O=np.clip(f(A),0,1)
print("fit error", np.abs(np.clip(f(L/255),0,1)*255-M).mean().round(1))
# nearest look, hue first: average of the best few inputs so it stays smooth
h=np.linspace(0,1,33); T=np.stack(np.meshgrid(h,h,h,indexing="ij"),-1).reshape(-1,3); d,i=cKDTree(O).query(T,k=12); w=1/(d+.004)**2; I=(A[i]*w[...,None]).sum(1)/w.sum(1)[:,None]
I=I.reshape(33,33,33,3)
for c_ in range(3): I[...,c_]=cv2.GaussianBlur(I[...,c_].reshape(33,-1),(1,3),.5).reshape(33,33,33)
np.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),"grade_inv.npy"),I.astype(np.float32))
from scipy.ndimage import map_coordinates
for t in ((255,245,180),(255,215,110),(252,170,70),(230,100,50),(170,45,30),(60,20,10)):
    x=np.array([map_coordinates(I[...,q],np.array(t)[:,None]/255*32,order=1)[0] for q in range(3)]); print(t,"<-",(x*255).round().astype(int),"shows",(np.clip(f(x[None]),0,1)[0]*255).round().astype(int))
