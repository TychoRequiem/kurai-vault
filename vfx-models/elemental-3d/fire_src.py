# FIREBALL straight from its own source (Codex make-vfx-for-jutsu/PyreFinal.py = the owner's fireball.mp4): python fire_src.py side quarter front burst
# 4x4 sheets, colours turned back for the game's grading (grade_inv.npy: Brightness 1.5, LightEmission 0). Ball at the bottom, tail up.
import sys,os,re,math
D=os.path.expanduser(r"~\Documents\Codex\2026-12-20\make-vfx-for-jutsu"); H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+r"\.renderlibs")
import moderngl as gl,numpy as np,cv2
from scipy.ndimage import map_coordinates
OUT=H+r"\ingame\firesrc"; os.makedirs(OUT,exist_ok=True)
src=open(D+r"\PyreFinal.py").read(); f=src.split('vol=shader("""')[1].split('""")')[0]
def rep(a,b):
    global f; assert a in f,a; f=f.replace(a,b)
rep("vec2(1.77778,1.),1.48","vec2(1.,1.),3."); rep("if(b<=0.){color=vec4(base,1);return;}","if(b<=0.){color=vec4(0);return;}")
rep("if(rd.y<0.)hi=min(hi,-eye.y/rd.y);",""); rep("i<184","i<300"); rep("color=vec4(sum+transmit*base,1);","color=vec4(sum,1.-transmit);")
rep("vec3 base=texture(ground,uv).rgb;",""); rep("uniform sampler2D ground;","uniform float haze;")
rep("float density=heat*4.8+smoke*3.4;","smoke*=haze;float density=heat*4.8+smoke*3.4;")
rng=np.random.default_rng(42); ctx=gl.create_standalone_context(); ctx.gc_mode="auto"; rng.random((440,8))
quad='#version 330\nout vec2 uv;void main(){vec2 a=vec2(gl_VertexID%2,gl_VertexID/2);uv=a;gl_Position=vec4(2*a-1,0,1);}'
P=ctx.program(vertex_shader=quad,fragment_shader='#version 330\nout vec4 color;\n'+f); q=ctx.vertex_array(P,[])
tex=ctx.texture3d((128,)*3,1,rng.integers(0,256,(128,)*3,dtype='u1').tobytes()); tex.filter=(gl.LINEAR,gl.LINEAR); tex.use(2); P['tex'].value=2
n=lambda x:x/np.linalg.norm(x)
inv=np.load(H+r"\grade_inv.npy")
def tone(x): return np.power(1-np.exp(-1.25*np.maximum(x,0)),.5)
def render(px,fw,up,mid,W,u,hit,haze):
    fb=ctx.simple_framebuffer((px,px),4,dtype='f4'); fb.use(); fb.clear(); fw=n(np.array(fw,float)); up=np.array(up,float); up=n(up-fw*up.dot(fw)); rt=np.cross(fw,up)
    eye=np.array([0,50.,0])+up*mid-fw*W*3
    P['cam'].write(np.array([rt,up,fw],'f4').tobytes()); P['eye'].value=tuple(eye); P['ball'].value=(0,50,0); P['hit'].value=hit; P['time'].value=u; P['haze'].value=haze
    q.render(gl.TRIANGLE_STRIP,vertices=4); a=np.frombuffer(fb.read(components=4,dtype='f4'),'f4').reshape(px,px,4)[::-1]; fb.release(); return cv2.resize(a,(px//2,px//2),interpolation=cv2.INTER_AREA)
def paint(a):
    s,o=a[...,:3],a[...,3:]; b=.22; lo=tone(s); hi=tone(s+(1-o)*b); al=np.clip(1-(hi-lo).mean(-1,keepdims=True)/tone(np.array(b)),0,1); c=np.clip(lo/np.maximum(al,.02),0,1); sat=(c.max(-1,keepdims=True)-c.min(-1,keepdims=True))/np.maximum(c.max(-1,keepdims=True),.05); w=np.clip((sat-.25)/.3,0,1); return c*(1-w)+c**np.array([.9,1.0,1.35])*w,al
VIEW=dict(side=((0,0,-1),10.6,3.25,1024),quarter=((.70,-.1,-.71),8.8,2.1,1024),front=((-.965,-.19,-.17),5.4,.35,512),burst=((0,-.12,-1),12.6,1.55,1024))
def sheet(k):
    fw,W,mid,px=VIEW[k]; F=[]
    if k=="burst":
        for i in range(16): u=.03+.95*(i/15)**1.25; F.append(render(px,fw,(0,1,0),mid,W,u,1,.11*(1-i/19))*(1-max(0,(i-11)/4.3)))
    else:
        dt=.028; L=16*dt
        for i in range(16):
            u=1.42+i*dt; a=render(px,fw,(-1,0,0),mid,W,u,0,.4); w=max(0,(i-10)/6); F.append(a*(1-w)+render(px,fw,(-1,0,0),mid,W,u-L,0,.4)*w if w else a)
    C,A=zip(*[paint(a) for a in F]); cut=(lambda i:.05+.012*i) if k=="burst" else (lambda i:.05); A=[np.clip((a-cut(i))/(1-cut(i)),0,1) for i,a in enumerate(A)]; m=px//2; e=np.minimum(np.arange(m),np.arange(m)[::-1])/(m*.045); e=np.clip(np.minimum.outer(e,e),0,1)[...,None]; e=e*(np.clip(np.arange(m)/(m*.2),0,1)**1.2)[:,None,None] if k!="burst" else e; A=[a*e for a in A]
    g=lambda X:np.vstack([np.hstack(X[r*4:r*4+4]) for r in range(4)]); C,A=g(C),g(A)
    if "edges" in sys.argv: print(k,[round(float(x[...,3].max()),2) for x in F][:3])
    sky=np.array([.52,.74,.9]); soil=np.array([.24,.17,.15]); cb=np.linspace(0,1,C.shape[0])[:,None,None]; bgd=np.where((cb*8)%2<1,sky,soil)
    cv2.imwrite(f"{OUT}\\{k}.jpg",cv2.resize((np.clip(C*A+bgd*(1-A),0,1)*255)[...,::-1],(1000,1000),interpolation=cv2.INTER_AREA))
    N=inv.shape[0]; idx=C*(N-1); X=np.stack([map_coordinates(inv[...,c],[idx[...,j] for j in range(3)],order=1) for c in range(3)],-1); X=X*255 if inv.max()<=1.01 else X
    fill=A[...,0]<.004
    cv2.imwrite(f"{OUT}\\{k}.png",np.clip(np.dstack([X[...,::-1],A*255]),0,255).round().astype(np.uint8)); print(k,C.shape,round(float(A.mean()),3))
print("inv",inv.shape,round(float(inv.max()),2))
for k in sys.argv[1:]:
    if k in VIEW: sheet(k)
