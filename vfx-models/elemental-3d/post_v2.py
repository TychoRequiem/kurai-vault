# Light finishing pass: bloom from the whites, gentle contrast, vignette. usage: post.py in_dir out_dir part parts
import sys,glob,os
import numpy as np, cv2
i,o,p,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); os.makedirs(o,exist_ok=True); V=None
for f in sorted(glob.glob(i+"/f*.png"))[p::n]:
    a=cv2.imread(f)[...,:3].astype(np.float32)/255; h,w=a.shape[:2]
    if V is None:
        y,x=np.mgrid[0:h,0:w]; r=np.hypot((x/w-.5)*1.05,(y/h-.5)*.95); V=(1-.22*np.clip((r-.30)/.42,0,1)**1.7)[...,None].astype(np.float32)
    lum=a.min(2,keepdims=True); mx=a.max(2,keepdims=True); ember=np.clip((mx-.86)/.12,0,1)*np.clip((mx-lum-.28)/.2,0,1)    # v2 heat also blooms
    hi=a*np.maximum(np.clip((lum-.74)/.22,0,1),ember)
    s=cv2.resize(hi,(w//4,h//4),interpolation=cv2.INTER_AREA); b=sum(cv2.GaussianBlur(s,(0,0),q*w/1920)*k for q,k in ((3,.5),(9,.32),(24,.24))); b=cv2.resize(b,(w,h),interpolation=cv2.INTER_LINEAR)
    c=1-(1-a)*(1-np.clip(b*.62,0,1)); c=c+.10*(c*c*(3-2*c)-c)*2; c*=V
    c+=np.random.default_rng(1).normal(0,.0022,(h,w,1)).astype(np.float32)      # hides sky banding
    cv2.imwrite(o+"/"+os.path.basename(f),np.clip(c*255+.5,0,255).astype(np.uint8))
