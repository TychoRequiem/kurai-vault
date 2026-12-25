# duo.py : NOW left, NEW right. views: (name, dir/numbers now, dir/numbers new)
import os,cv2,numpy as np,subprocess,sys
S=r"C:\Users\matvo\AppData\Local\Temp\claude\s\214161371390\scratchpad"; OUT=r"C:\Users\matvo\Documents\Claude Game\progress\jutsu\ink-thunder.mp4"
V=eval(open(S+r"\views.txt").read()); C=(282,205,860,763); W,H=960,852; BAR=60
def load(d,n):
    ms0,z,hold=n; G=[]
    for f in sorted(int(x[:-4]) for x in os.listdir(os.path.join(S,d)) if x.endswith(".jpg")):
        r=f+30-ms0-z; g=r/1000/24 if r<0 else max(0.,(r-hold)/1000/24)
        if -1.2<=g<=1.2: G.append((g,f))
    return d,np.array([g for g,_ in G]),[f for _,f in G]
def pic(L,t):
    d,k,f=L; i=int(np.clip(np.searchsorted(k,t+.004)-1,0,len(k)-1)); a=cv2.imread(os.path.join(S,d,f"{f[i]}.jpg"))[C[1]:C[1]+C[3],C[0]:C[0]+C[2]]; return cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA)
def put(im,s,x,y,sc,c=(255,255,255),th=2): cv2.putText(im,s,(x,y),cv2.FONT_HERSHEY_DUPLEX,sc,c,th,cv2.LINE_AA)
if __name__=="__main__":
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{2*W}x{H+BAR}","-r","50","-i","-","-pix_fmt","yuv420p","-crf","18","-movflags","+faststart",OUT],stdin=subprocess.PIPE)
    for name,a,b in V:
        A,B=load(*a),load(*b); print(name,len(A[1]),len(B[1]),np.diff(A[1]).max(),np.diff(B[1]).max())
        for sp,txt,rep in ((1.,"real speed",2),(.2,"5x slower",1)):
            for _ in range(rep):
                t=-1.0 if sp==1 else -.25
                while t<1.15:
                    im=np.zeros((H+BAR,2*W,3),np.uint8); im[:]=(24,24,24); im[BAR:,:W]=pic(A,t); im[BAR:,W:]=pic(B,t); im[BAR:,W-2:W+2]=24
                    put(im,"NOW",24,42,1.2); put(im,"NEW",W+24,42,1.2); put(im,f"{name}, {txt}",W-420,40,.8,(190,190,190),1); p.stdin.write(im.tobytes()); t+=.02*sp
    p.stdin.close(); p.wait(); print(os.path.getsize(OUT)//1024,"KB")

