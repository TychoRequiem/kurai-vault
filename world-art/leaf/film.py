"""One-take map film. Each recorded frame carries its path time in a 15-square strip at the bottom left (14 bits t*200 + parity).
film.py sheet OUT.jpg TAKE.mp4...   contact sheet by path time
film.py cut OUT.mp4 T0 T1 TAKE.mp4...   even 30 fps film rebuilt from the frames, blended by optical flow"""
import sys, subprocess, cv2, numpy as np

def frames(path):
    c=cv2.VideoCapture(path)
    while True:
        ok,f=c.read()
        if not ok: return
        H,W=f.shape[:2]; bits=[int(f[H-8:H-3,i*24+8:i*24+16].mean()>127) for i in range(15)]
        q=sum(b<<i for i,b in enumerate(bits[:14]))
        if q and (sum(bits[:14])+bits[14])%2==1: yield q/200,f[:H-14]

def load(paths):
    d={}
    for p in paths:
        n=0
        for t,f in frames(p):
            if t not in d: d[t]=cv2.imencode('.png',f,[cv2.IMWRITE_PNG_COMPRESSION,1])[1]; n+=1
        print(p[-12:],n,'frames')
    ts=sorted(d); gaps=[(round(b-a,2),a) for a,b in zip(ts,ts[1:])]; print(len(ts),'frames',ts[0],'..',ts[-1],'largest gaps',sorted(gaps)[-4:]); return d,ts

if __name__=='__main__':
    mode,out=sys.argv[1:3]
    if mode=='sheet':
        d,ts=load(sys.argv[3:]); pick=[ts[int(i)] for i in np.linspace(0,len(ts)-1,30)]; im=[]
        for t in pick:
            f=cv2.resize(cv2.imdecode(d[t],1),(400,221)); cv2.putText(f,f'{t:.1f}',(6,20),0,.6,(0,255,255),2); im.append(f)
        cv2.imwrite(out,np.vstack([np.hstack(im[r*5:r*5+5]) for r in range(6)]),[1,88])
    else:
        t0,t1=float(sys.argv[3]),float(sys.argv[4]); d,ts=load(sys.argv[5:]); ts=np.array(ts); W,H,fps=1920,1080,30
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-vf','unsharp=5:5:0.5,format=yuv420p','-c:v','libx264','-crf','17','-preset','slow','-movflags','+faststart',out],stdin=subprocess.PIPE)
        dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); cache={}; N=int((t1-t0)*fps); gx,gy=None,None
        def get(i):
            if i not in cache:
                for k in [k for k in cache if k<i-2]: del cache[k]
                f=cv2.imdecode(d[ts[i]],1); cache[i]=(f,cv2.cvtColor(f,cv2.COLOR_BGR2GRAY))
            return cache[i]
        fl=(-1,None,None)
        for n in range(N):
            t=t0+n/fps; i=int(np.clip(np.searchsorted(ts,t,'right')-1,0,len(ts)-2)); u=float(np.clip((t-ts[i])/(ts[i+1]-ts[i]),0,1)); a,ga=get(i); b,gb=get(i+1)
            if u<.04: f=a
            elif u>.96: f=b
            else:
                if fl[0]!=i: fl=(i,dis.calc(ga,gb,None),dis.calc(gb,ga,None))
                if gx is None: gx,gy=np.meshgrid(np.arange(a.shape[1],dtype=np.float32),np.arange(a.shape[0],dtype=np.float32))
                A=cv2.remap(a,gx-u*fl[1][...,0],gy-u*fl[1][...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); B=cv2.remap(b,gx-(1-u)*fl[2][...,0],gy-(1-u)*fl[2][...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); f=cv2.addWeighted(A,1-u,B,u,0)
            h,w=f.shape[:2]; w2=min(w,int(h*16/9)); x=(w-w2)//2; f=cv2.resize(f[:,x:x+w2],(W,H),interpolation=cv2.INTER_LANCZOS4)
            g=min(1,(n+1)/12,(N-n)/24)
            ff.stdin.write((f*g).astype(np.uint8).tobytes() if g<1 else f.tobytes())
        ff.stdin.close(); ff.wait(); print('film',N,'frames')
