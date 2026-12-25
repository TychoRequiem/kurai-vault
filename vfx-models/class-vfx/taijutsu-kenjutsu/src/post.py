"""Post: bloom, toe/shoulder, grade, flash/radial, sheet and mp4.  post.py <dir> [out.mp4] [fps]"""
import os,sys,glob,json; os.environ["OPENCV_IO_ENABLE_OPENEXR"]="1"
import numpy as np, cv2, subprocess
from concurrent.futures import ThreadPoolExecutor
def bloom(x,thr=1.0,amt=.55):
    h,w=x.shape[:2]; b=np.maximum(x-thr,0); b=b/(1+b*.12); acc=np.zeros_like(x); W=[.5,.32,.22,.14,.08]
    cur=b
    for i,k in enumerate(W):
        cur=cv2.resize(cur,(max(2,cur.shape[1]//2),max(2,cur.shape[0]//2)),interpolation=cv2.INTER_AREA)
        g=cv2.GaussianBlur(cur,(0,0),1.6); acc+=k*cv2.resize(g,(w,h),interpolation=cv2.INTER_LINEAR)
    return x+amt*acc
def radial(x,cx,cy,amt):
    h,w=x.shape[:2]; o=x.copy(); n=6
    for i in range(1,n):
        s=1+amt*i/n; Mx=np.float32([[s,0,cx*w*(1-s)],[0,s,cy*h*(1-s)]]); o+=cv2.warpAffine(x,Mx,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return o/n
def tone(x):
    a=.72; y=np.where(x>a,a+(1-a)*(1-np.exp(-(x-a)/(1-a))),x)
    return np.where(y<=.0031308,12.92*y,1.055*np.power(np.maximum(y,1e-6),1/2.4)-.055)
def rd(f):
    h=subprocess.run(["ffprobe","-v","error","-show_entries","stream=width,height","-of","csv=p=0",f],capture_output=True,text=True).stdout.split(",")
    w,h=int(h[0]),int(h[1]); b=subprocess.run(["ffmpeg","-v","error","-i",f,"-pix_fmt","gbrpf32le","-f","rawvideo","-"],capture_output=True).stdout
    g=np.frombuffer(b,np.float32).reshape(3,h,w); return np.stack([g[1],g[0],g[2]],-1).copy()
def proc(f):
    x=rd(f); m=json.load(open(f[:-4]+".json"))
    x=x*m.get("exp",1.)
    if m.get("rad",0)>0: x=radial(x,m.get("cx",.5),m.get("cy",.5),m["rad"])
    x=bloom(x,1.0,m.get("bloom",.55))
    h,w=x.shape[:2]; yy,xx=np.mgrid[0:h,0:w]; r=((xx/w-.5)**2+((yy/h-.5)*.8)**2); x*= (1-.55*np.clip(r-.08,0,1))[...,None]
    x=x+m.get("white",0.)*np.float32(m.get("wcol",[1,1,1]))
    y=tone(np.clip(x,0,None)); 
    sat=m.get("sat",1.08); l=y@np.float32([.11,.59,.3]); y=l[...,None]+(y-l[...,None])*sat
    y=np.clip(y*255+np.random.default_rng(1).normal(0,.5,y.shape[:2])[...,None],0,255).astype(np.uint8)
    cv2.imwrite(f[:-4]+".png",y); return f
def sheet(fs,out,cols,w,lab=True):
    T=[]
    for f in fs:
        i=cv2.imread(f); i=cv2.resize(i,(w,int(w*i.shape[0]/i.shape[1])),interpolation=cv2.INTER_AREA)
        if lab: cv2.putText(i,f"{int(os.path.basename(f)[1:5])/60:.2f}s",(6,16),cv2.FONT_HERSHEY_SIMPLEX,.45,(255,255,255),1,cv2.LINE_AA)
        T.append(i)
    while len(T)%cols: T.append(np.zeros_like(T[0]))
    cv2.imwrite(out,np.vstack([np.hstack(T[k:k+cols]) for k in range(0,len(T),cols)]),[cv2.IMWRITE_JPEG_QUALITY,90])
if __name__=="__main__":
    d=sys.argv[1]; fs=sorted(glob.glob(os.path.join(d,"f*.exr")))
    with ThreadPoolExecutor(6) as p: list(p.map(proc,fs))
    a=sys.argv[2:]
    if a and a[0]=="sheet": sheet([f[:-4]+".png" for f in fs],a[1],int(a[2]),int(a[3]))
    if a and a[0]=="mp4":
        subprocess.run(["ffmpeg","-v","error","-y","-framerate","60","-start_number",os.path.basename(fs[0])[1:5],"-i",os.path.join(d,"f%04d.png"),"-c:v","libx264","-crf","15","-preset","slow","-pix_fmt","yuv420p","-movflags","+faststart",a[1]])

