# WATER and WIND straight from their own source (Codex make-vfx-for-jutsu/Reel.py = Kurai.mp4): python ww_src.py waterSide windFront ... [test]
# Method of fire_src.py: 4x4 sheets, ball at the bottom, tail up, colours turned back for the game's grading (Brightness 1.5, LightEmission 0).
# Loops exactly: the bands turn a third of a round per sheet and the noise field itself is cross-faded, not the picture.
import sys,os,math
D=os.path.expanduser(r"~\Documents\Codex\2026-12-20\make-vfx-for-jutsu"); H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+r"\.renderlibs")
import moderngl as gl,numpy as np,cv2
from scipy.ndimage import map_coordinates
OUT=H+r"\ingame\wwsrc"; os.makedirs(OUT,exist_ok=True)
here=os.getcwd(); os.chdir(D); g0={'sys':sys}; exec(open("Reel.py").read().split("exec(src")[0],g0); os.chdir(here)
f=g0['src'].split('vol=shader("""')[1].split('""")')[0]
def rep(a,b):
    global f; assert a in f,a; f=f.replace(a,b)
rep("vec2(1.77778,1.),1.48","vec2(1.,1.),3."); rep("if(b<=0.){color=vec4(base,1);return;}","if(b<=0.){color=vec4(0);return;}")
rep("if(rd.y<0.)hi=min(hi,-eye.y/rd.y);",""); rep("i<184","i<520"); rep("color=vec4(sum+transmit*base,1);","color=vec4(sum,1.-transmit);")
rep("vec3 base=texture(ground,uv).rgb;",""); rep("uniform sampler2D ground;","uniform float L,mixer,turn;"); rep("hit==1?.092:.062","hit==1?.05:.03")
# exact loop
rep("float spin=5.*u+p.x*.72;","float spin=(hit==1?5.*u:turn)+p.x*.72;vec3 q2=p;float spin2=spin-2.0943951;q2.yz=mat2(cos(spin2),sin(spin2),-sin(spin2),cos(spin2))*p.yz;")
rep("float n=turbulence(q*1.65+vec3(u*4.,0,0));","float n=turbulence(q*1.65+vec3(u*4.,0,0));if(mixer>0.)n=(n*(1.-mixer)+mixer*turbulence(q2*1.65+vec3((u-L)*4.,0,0)))/sqrt(mixer*mixer+(1.-mixer)*(1.-mixer));\n#define MX(e) mix(e(q),e(q2),mixer)\n")
rep("max(0.,sin(q.z*6.+q.x*2.))","mix(max(0.,sin(q.z*6.+q.x*2.)),max(0.,sin(q2.z*6.+q2.x*2.)),mixer)")
rep("pow(max(0.,cos(q.y*4.+q.x*1.8)),5.)","mix(pow(max(0.,cos(q.y*4.+q.x*1.8)),5.),pow(max(0.,cos(q2.y*4.+q2.x*1.8)),5.),mixer)")
rep("pow(max(0.,sin(q.y*8.+q.z*3.+4.*n)),18.)","mix(pow(max(0.,sin(q.y*8.+q.z*3.+4.*n)),18.),pow(max(0.,sin(q2.y*8.+q2.z*3.+4.*n)),18.),mixer)")
rep("q.x*1.9+3.*u)","q.x*1.9+(hit==1?3.*u:turn*3.))")
exec(open(H+r"\ww_look.py",encoding="utf-8-sig").read())
rng=np.random.default_rng(42); ctx=gl.create_standalone_context(); ctx.gc_mode="auto"; rng.random((440,8))
quad='#version 330\nout vec2 uv;void main(){vec2 a=vec2(gl_VertexID%2,gl_VertexID/2);uv=a;gl_Position=vec4(2*a-1,0,1);}'
P=ctx.program(vertex_shader=quad,fragment_shader='#version 330\nout vec4 color;\n'+f); q=ctx.vertex_array(P,[])
tex=ctx.texture3d((128,)*3,1,rng.integers(0,256,(128,)*3,dtype='u1').tobytes()); tex.filter=(gl.LINEAR,gl.LINEAR); tex.use(2); P['tex'].value=2
n=lambda x:x/np.linalg.norm(x)
inv=np.load(H+r"\grade_inv.npy")
HALO=(.80,.95,1.)
HUE={0:(.23,.82,.67),3:(.01,.48,1.)}
def put(k,v):
    if k in P: P[k].value=v
def tone(x): return np.power(1-np.exp(-1.25*np.maximum(x,0)),.5)
def render(kind,px,fw,up,mid,W,u,hit,turn=0.,mix=0.,L=1.):
    fb=ctx.simple_framebuffer((px,px),4,dtype='f4'); fb.use(); fb.clear(); fw=n(np.array(fw,float)); up=np.array(up,float); up=n(up-fw*up.dot(fw)); rt=np.cross(fw,up)
    eye=np.array([0,50.,0])+up*mid-fw*W*3
    P['cam'].write(np.array([rt,up,fw],'f4').tobytes())
    for k,v in dict(eye=tuple(eye),ball=(0,50,0),hit=hit,time=u,kind=kind,hue=HUE[kind],turn=turn,mixer=mix,L=L).items(): put(k,v)
    q.render(gl.TRIANGLE_STRIP,vertices=4); a=np.frombuffer(fb.read(components=4,dtype='f4'),'f4').reshape(px,px,4)[::-1]; fb.release(); return cv2.resize(a,(px//2,px//2),interpolation=cv2.INTER_AREA)
def paint(a):
    s,o=a[...,:3],a[...,3:]; b=.22; lo=tone(s); hi=tone(s+(1-o)*b); al=np.clip(1-(hi-lo).mean(-1,keepdims=True)/tone(np.array(b)),0,1)
    al=np.clip((al-.04)/.96,0,1); c=np.clip(lo/np.maximum(al,.04),0,1); w=(1-al)**2*.85; return c*(1-w)+np.array(HALO)*w,al
SIDE=((0,0,-1),10.6,3.25,1024); QUARTER=((.70,-.1,-.71),8.8,2.1,1024); FRONT=((-.965,-.19,-.17),5.4,.35,512); BACK=((.985,-.17,0),5.4,.35,512)
VIEW={}
for nm,kd in (("water",3),("wind",0)):
    for v,s in (("Side",SIDE),("Quarter",QUARTER),("Front",FRONT),("Back",BACK),("Burst",((0,-.12,-1),12.6,1.55,1024))): VIEW[nm+v]=(kd,)+s
def frames(k,U0=.95,LU=.30,cnt=16):
    kd,fw,W,mid,px=VIEW[k]; F=[]
    if k.endswith("Burst"):
        for i in range(cnt): F.append(render(kd,px,fw,(0,1,0),mid,W,.03+.95*(i/(cnt-1)),1))
    else:
        for i in range(cnt):
            x=i/cnt; w=max(0,(x-.5)/.5); w=w*w*(3-2*w)
            put('veilK',.16 if k=="waterBack" else .7 if k=="waterQuarter" else 1.); F.append(render(kd,px,fw,(-1,0,0),mid,W,U0+x*LU,0,turn=x*2*math.pi/3+5*U0,mix=w,L=LU))
    return F
def grid(X,c=4): return np.vstack([np.hstack(X[r:r+c]) for r in range(0,len(X),c)])
def over(C,A,back):
    return np.clip(C*A+np.array(back)*(1-A),0,1)
SKY,SOIL=(.52,.74,.9),(.24,.17,.15)
def soft(k,A):
    m=A[0].shape[0]; e=np.minimum(np.arange(m),np.arange(m)[::-1])/(m*.045); e=np.clip(np.minimum.outer(e,e),0,1)[...,None]
    if not k.endswith("Burst"): e=e*(np.clip(np.arange(m)/(m*.2),0,1)**1.2)[:,None,None]
    return [a*e for a in A]
def save(k,C,A):
    C,A=grid(C),grid(A); N=inv.shape[0]; idx=C*(N-1); X=np.stack([map_coordinates(inv[...,c],[idx[...,j] for j in range(3)],order=1) for c in range(3)],-1); X=X*255 if inv.max()<=1.01 else X
    cv2.imwrite(f"{OUT}\\{k}.png",np.clip(np.dstack([X[...,::-1],A*255]),0,255).round().astype(np.uint8)); print(k,C.shape,"mean alpha",round(float(A.mean()),3))
if __name__=="__main__":
    test="test" in sys.argv; names=[a for a in sys.argv[1:] if a in VIEW]; rows=[]
    for k in names:
        C,A=zip(*[paint(a) for a in frames(k,cnt=(6 if "Burst" in k else 4) if test else 16)]); A=soft(k,A)
        if test: rows+= [np.hstack([cv2.resize(over(c,a,b),(420,420),interpolation=cv2.INTER_AREA) for b in (SKY,SOIL) for c,a in (list(zip(C,A))[:3] if "Burst" not in k else list(zip(C,A))[1:4])])]
        else:
            save(k,C,A); s=[over(c,a,SKY if (i//4+i)%2 else SOIL) for i,(c,a) in enumerate(zip(C,A))]
            cv2.imwrite(f"{OUT}\\{k}.jpg",cv2.resize((grid(s)*255)[...,::-1],(1200,1200),interpolation=cv2.INTER_AREA))
    if test: cv2.imwrite(OUT+r"\test.jpg",(np.vstack(rows)*255).astype(np.uint8)[...,::-1])


