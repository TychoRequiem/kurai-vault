"""Sheets of Paper Crowd: painted paper people. Needs out/cut0.png and cut1.png (cutout.py). python tex6.py paper_crowd"""
import sys
from tex4 import *
from scipy.ndimage import median_filter,gaussian_filter,binary_dilation
def paper_crowd():
    sk="paper_crowd"; N=512; silk(sk,seed=17); smoke(sk); flakes(sk); P=mat("paper_screen","color")[60:150,40:240].mean(2); P=np.asarray(Image.fromarray((P*255).astype(np.uint8)).resize((N,N),Image.LANCZOS),float)/255; fib=fbm(N,N,5,6,5,.6); pap=np.clip(.80+.22*(P-.75)+.16*(fib-.5),0,1); cells=[]
    for k in(0,1):
        a=np.asarray(Image.open(f"{HERE}/out/cut{k}.png").convert("RGBA").resize((N,N),Image.LANCZOS),float)/255; al=a[...,3]; c=np.dstack([median_filter(a[...,i],7) for i in range(3)]); lum=c.mean(2,keepdims=True); c=np.floor(np.clip(c,0,1)*9+.5*fib[...,None]+.25)/9; e=np.clip(np.abs(gaussian_filter(lum[...,0],1.)-gaussian_filter(lum[...,0],3.))*7,0,1)
        c=(c*.80+lum*.20)*np.array([.98,.94,1.05])*(.86+.30*(pap[...,None]-.6)); c=c*(1-.65*e[...,None]); hard=al>.5; out=binary_dilation(hard,iterations=11); d=edt(out); A=ss(d,0,1.6); m=ss(edt(hard),0,1.5)[...,None]*hard[...,None]; q=np.dstack([pap*.98,pap*.95,pap*1.0])*(1-m)+c*m; q*=(1-.22*(1-ss(d,1,4)))[...,None]; q*=(1-.10*np.exp(-(np.abs(np.arange(N)-N/2)/2.2)**2))[None,:,None]; cells.append((q,A))
    # torn: a hole where he struck, the paper bent open round it
    q,A=cells[0]; y,x=np.mgrid[0:N,0:N]/N; th=np.arctan2(y-.52,x-.5); r=np.hypot(x-.5,(y-.52)*.9); R=.105+.035*np.sin(th*5+1)+.025*np.sin(th*11)+.05*(fib-.5); hole=ss(r-R,0,.004); rim=(1-ss(r-R,.012,.030))*hole; cells.append((q*(1-rim[...,None]*.85)+np.array([.95,.93,.98])*rim[...,None]*.85,A*hole))
    # back: plain washi with a violet wash that has bled in from the edge, pencil lines of the outline
    A=np.maximum(cells[0][1],0); d=edt(A>.5)/N; wash=ss(.55*fib+1.6*np.clip(.16-d,0,1)+.25*(1-y),.28,.62); b=np.dstack([pap*.97,pap*.93,pap*1.0])*(1-wash[...,None]*.62)+np.array([.36,.24,.66])*wash[...,None]*.62*(.7+.5*pap[...,None]); fold=np.exp(-(np.abs(x-.5)*N/2.)**2); b*=(1-.18*fold)[...,None]; cells.append((b,A))
    S=np.concatenate([np.concatenate([np.dstack([np.clip(q,0,1),framed(a,2)]) for q,a in cells[i:i+2]],1) for i in(0,2)],0); savec(sk,"people",S[...,:3],S[...,3])
if __name__=="__main__":
    for s in sys.argv[1:]: globals()[s]()
