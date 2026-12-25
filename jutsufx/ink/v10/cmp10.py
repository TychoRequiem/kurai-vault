import cv2,numpy as np,subprocess,sys
O=r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\ingame\fire10"; S=r"C:\Users\matvo\AppData\Local\Temp\claude\s\192099097666\scratchpad\t"
V=r"C:\Users\matvo\Documents\Claude Game\vfx-textures\reference\owner-clips\fireball-TARGET.mp4"
def ref(t,c): 
    x,y,w=c; r=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",V,"-frames:v","1","-vf",f"crop={w}:{w}:{x}:{y},scale=400:400","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    return np.frombuffer(r,'u1').reshape(400,400,3)[...,::-1]
L={k:np.load(O+"\\"+k+".npy").astype('f4') for k in("burst1","burst2","head","ball")}
def cell(k,i):
    s=L[k]; r,c=divmod(i,4); a=s[r*256:r*256+256,c*256:c*256+256]; im=a[...,:3]*a[...,3:]+np.array((.17,.20,.26))*(1-a[...,3:]); return cv2.resize((np.clip(im,0,1)*255).astype('u1')[...,::-1],(400,400),interpolation=cv2.INTER_CUBIC)
T=[6.42,6.55,6.75,7.0,7.3,7.6]; b=lambda v:max(0,min(31,round(((.46*(v+6.32-6)+.85-1)-.02)/.8*31)))
top=np.hstack([ref(t,(330,20,640)) for t in T]); bot=np.hstack([cell("burst%d"%(1+b(t-6.32)//16),b(t-6.32)%16) for t in T])
mid=np.hstack([ref(t,(400,150,460)) for t in(3.2,3.4,4.1)]+[np.rot90(cell("head",i),-1) for i in(1,6,12)]); m2=np.hstack([ref(t,(400,150,460)) for t in(4.2,4.3,4.5)]+[cell("ball",i) for i in(1,6,12)])
cv2.imwrite(S+r"\cmp.jpg",np.vstack([top,bot,mid,m2]))
