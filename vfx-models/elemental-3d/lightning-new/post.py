# Light bloom (like Roblox BloomEffect) + soft clip, exr -> jpg, and contact sheets. python post.py <tag> [cols] [dim json]
import os,sys; os.environ["OPENCV_IO_ENABLE_OPENEXR"]="1"
import cv2,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"renders")
LAB={'1charge':'-0.45 charge','2build':'-0.22 build-up','3before':'-0.03 just before','4hit':'IMPACT','5p05':'+0.05','6p15':'+0.15','7p35':'+0.35','8p70':'+0.70','9hit_n':'IMPACT night','9p15_n':'+0.15 night'}
DIM={'2build':.86,'3before':.66,'6p15':1.,'4hit':.80,'5p05':.90,'9hit_n':1.}   # world dims just before and during the hit (ColorCorrection)
def grade(p,k):
    im=np.load(p).astype(np.float32); d=DIM.get(k,1.); lum=im.max(2,keepdims=True); m=np.clip((lum-.95)/.5,0,1); im=im*(d+(1-d)*m)
    b=np.clip(im-1.,0,1.6); h=im.shape[0]; g=sum(w*cv2.GaussianBlur(b,(0,0),h*s) for w,s in ((.35,.006),(.22,.02),(.16,.06))); g*=np.array([1.35,.85,.35],np.float32)
    x=im+g; x=np.where(x<.8,x,.8+.2*(1-np.exp(-(x-.8)/.35))); x=np.clip(x,0,1); s=np.where(x<=.0031308,12.92*x,1.055*np.power(x,1/2.4)-.055); return (s*255).astype(np.uint8)
def lab(im,t):
    s=im.shape[0]/216; (w,h),_=cv2.getTextSize(t,cv2.FONT_HERSHEY_SIMPLEX,.45*s,max(1,int(s))); im[:int(20*s),:int(w+12*s)]=(24,24,24); cv2.putText(im,t,(int(6*s),int(15*s)),cv2.FONT_HERSHEY_SIMPLEX,.45*s,(255,255,255),max(1,int(s)),cv2.LINE_AA); return im
if __name__=="__main__":
    tag=sys.argv[1]; cols=int(sys.argv[2]) if len(sys.argv)>2 else 2; cw=int(sys.argv[3]) if len(sys.argv)>3 else 800; want=sys.argv[4].split(',') if len(sys.argv)>4 else [k for k in LAB if os.path.exists(f"{R}/{tag}_{k}.npy")]
    C=[]
    for k in want: g=grade(f"{R}/{tag}_{k}.npy",k); cv2.imwrite(f"{R}/{tag}_{k}.jpg",g,[1,93]); C.append(lab(cv2.resize(g,(cw,cw*9//16),interpolation=cv2.INTER_AREA),LAB[k]))
    while len(C)%cols: C.append(np.zeros_like(C[0]))
    cv2.imwrite(f"{R}/sheet_{tag}.jpg",np.vstack([np.hstack(C[i:i+cols]) for i in range(0,len(C),cols)]),[1,92])
