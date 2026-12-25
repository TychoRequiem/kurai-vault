# comparison: reference frames (top) next to our sheets in the same dark setting, and in game-like daylight
import subprocess,numpy as np,cv2,os
H=os.path.dirname(os.path.abspath(__file__)); O=os.path.join(H,"ingame","fire9"); ROOT=os.path.dirname(os.path.dirname(H)); REF=os.path.join(ROOT,"vfx-textures","reference","owner-clips","fireball-TARGET.mp4")
def ref(t,x,y,w):
    r=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",REF,"-frames:v","1","-vf",f"crop={w}:{int(w*.75)}:{x}:{y},scale=400:300","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    return np.frombuffer(r,'u1').reshape(300,400,3)/255.
S={k:np.load(os.path.join(O,k+".npy")).astype('f4') for k in ("side","quarter","behind","burst")}
def cell(k,i): r,c=divmod(i,4); return S[k][r*256:r*256+256,c*256:c*256+256]
def ours(k,i,px,rot,cx,cy,bg,glow,gy):
    im=bg.copy(); Y,X=np.mgrid[0:300,0:400]
    g=np.exp(-(((X-cx)/150)**2+((Y-gy)/34)**2))[...,None]; im=1-(1-im)*(1-glow*.55*g*np.array([.9,.3,.15]))        # light on the ground
    g=np.exp(-(((X-cx)/(px*.30))**2+((Y-cy)/(px*.30))**2))[...,None]; im=1-(1-im)*(1-glow*.38*g*np.array([1.,.55,.18]))   # halo
    a=cell(k,i); a=np.dstack([a[...,:3]*a[...,3:],a[...,3:]]); a=np.rot90(a,rot).copy(); a=cv2.resize(a,(px,px),interpolation=cv2.INTER_CUBIC)
    a=cv2.warpAffine(a,np.float32([[1,0,int(cx-px/2)],[0,1,int(cy-px/2)]]),(400,300)); return np.clip(a[...,:3]+im*(1-a[...,3:]),0,1)
dark=np.zeros((300,400,3)); dark[:]=(.17,.20,.26); dark[150:]=(.22,.24,.29)
day=np.zeros((300,400,3)); day[:]=(.55,.76,.93); day[165:]=(.27,.19,.16)
R=[ref(3.4,230,120,760),ref(4.0,280,110,760),ref(4.7,280,150,760),ref(6.45,340,100,700),ref(6.62,340,60,760),ref(6.95,340,60,760)]
def row(bg,g): return [ours("side",6,330,-1,175,140,bg,g,235),ours("quarter",9,300,-1,190,140,bg,g,235),ours("behind",3,270,0,200,130,bg,g,235),ours("burst",2,330,0,200,150,bg,g,250),ours("burst",7,330,0,200,150,bg,g,260),ours("burst",12,330,0,200,150,bg,g*.4,260)]
cv2.imwrite(os.path.join(O,"board.jpg"),(np.vstack([np.hstack(R),np.hstack(row(dark,1.)),np.hstack(row(day,.7))])*255)[...,::-1].astype('u1'))
