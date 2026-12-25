# FIRE BREATH: one tongue of fire in a narrow cone, from the fireball's own source (a copy of fire_src.py): python flame_src.py side quarter behind
# 4x4 sheets, one life of about 0.85 s: rolls out, lets go of the mouth, tears, dies. Mouth at the bottom, far end at the top; the picture's middle = half way (10 studs, 1 unit = 2 studs).
import sys,os,re,math
D=os.path.expanduser(r"~\Documents\Codex\2026-12-20\make-vfx-for-jutsu"); H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+r"\.renderlibs")
import moderngl as gl,numpy as np,cv2
from scipy.ndimage import map_coordinates
OUT=H+r"\ingame\flamesrc"; os.makedirs(OUT,exist_ok=True)
src=open(D+r"\PyreFinal.py").read(); f=src.split('vol=shader("""')[1].split('""")')[0]
def rep(a,b):
    global f; assert a in f,a; f=f.replace(a,b)
rep("vec2(1.77778,1.),1.48","vec2(1.,1.),3."); rep("if(b<=0.){color=vec4(base,1);return;}","if(b<=0.){color=vec4(0);return;}")
rep("if(rd.y<0.)hi=min(hi,-eye.y/rd.y);",""); rep("i<184","i<300"); rep("color=vec4(sum+transmit*base,1);","color=vec4(sum,1.-transmit);")
rep("vec3 base=texture(ground,uv).rgb;","")
rep("float radius=hit==1?1.3+g*6.:7.8;","float radius=6.9;"); rep("vec3 center=hit==1?vec3(0,2.*u,0):vec3(-3.85,0.,0.);","vec3 center=vec3(5.3,0.,0.);")
a0=f.index("if(hit==0){"); a1=f.index("}else{",a0)
f=f[:a0]+"""if(hit==0){
 float x=p.x; if(x<-.2)continue;
 float front=10.6*(1.-exp(-4.6*u))/(1.-exp(-4.6))+.35;           // where the head of the tongue is
 float left=9.5*pow(max(0.,(u-.42)/.58),1.35);                    // from where on it still burns: it lets go of the mouth
 float w=(x-front+1.5)/1.3; float R=(.19+.168*x)*(1.+.30*exp(-w*w)*smoothstep(.5,3.,x));
 p.y-=.010*x*x*u;                                                 // hot air rises a little
 float r=length(p.yz); if(r>R*2.3+.4)continue;
 float swirl=.38*sin(x*.9-u*6.)+.5*u; p.yz=mat2(cos(swirl),sin(swirl),-sin(swirl),cos(swirl))*p.yz;
 float k=mix(1.55,1.05,smoothstep(0.,5.,x));                       // finer near the mouth
 vec3 q=vec3((x-front*1.15)*.80,p.yz*k)+vec3(3.,-u*1.2,u*.6);
 q+=1.30*vec3(N(q*.69),N(q*.69+45.),N(q*.69-32.));
 float n=turbulence(q)+.13*turbulence(4.*q);
 float e=1.-r/R;
 float hot=e*1.25+n*(.72+.88*smoothstep(1.,7.,x));
 float cap=x+1.05*r*r/max(R,.3)-1.5*n;                             // the head is round and rolls
 hot-=2.8*smoothstep(front-1.3,front+.5,cap);
 hot-=u<.42?0.:2.4*(1.-smoothstep(left-.3,left+2.2,x));
 hot-=1.22*pow(max(0.,(u-.5)/.5),1.6)*(1.-.9*n);                            // burns out, thin places first
 hot+=.34*(1.-smoothstep(0.,4.5,x))*(1.-smoothstep(.4,.6,u));      // brightest at the mouth
 hot-=.9*(1.-smoothstep(-.15,.35,x));                              // no blunt cut at the mouth
 inside=hot; heat=max(0.,hot*1.25+.03+abs(n)*.21*step(0.,hot+.1));
 smoke=max(0.,hot+.12)*smoothstep(.55,.95,u)*.5;
 """+f[a1:]; rep("uniform sampler2D ground;","uniform float haze;")
rep("float density=heat*4.8+smoke*3.4;","smoke*=haze;float density=heat*4.8+smoke*3.4;")
rng=np.random.default_rng(42); ctx=gl.create_standalone_context(); ctx.gc_mode="auto"; rng.random((440,8))
quad='#version 330\nout vec2 uv;void main(){vec2 a=vec2(gl_VertexID%2,gl_VertexID/2);uv=a;gl_Position=vec4(2*a-1,0,1);}'
P=ctx.program(vertex_shader=quad,fragment_shader='#version 330\nout vec4 color;\n'+f); q=ctx.vertex_array(P,[])
tex=ctx.texture3d((128,)*3,1,rng.integers(0,256,(128,)*3,dtype='u1').tobytes()); tex.filter=(gl.LINEAR,gl.LINEAR); tex.use(2); P['tex'].value=2
n=lambda x:x/np.linalg.norm(x)
inv=np.load(H+r"\grade_inv.npy")
def tone(x): return np.power(1-np.exp(-1.25*np.maximum(x,0)),.5)
def render(px,fw,W,u):
    fb=ctx.simple_framebuffer((px,px),4,dtype='f4'); fb.use(); fb.clear(); fw=n(np.array(fw,float)); up=np.array([1.,0,0]); up=n(up-fw*up.dot(fw)); rt=np.cross(fw,up)
    eye=np.array([5.,50.,0])-fw*W*3
    P['cam'].write(np.array([rt,up,fw],'f4').tobytes()); P['eye'].value=tuple(eye); P['ball'].value=(0,50,0); P['hit'].value=0; P['time'].value=u; P['haze'].value=.25
    q.render(gl.TRIANGLE_STRIP,vertices=4); a=np.frombuffer(fb.read(components=4,dtype='f4'),'f4').reshape(px,px,4)[::-1]; fb.release(); return cv2.resize(a,(px//2,px//2),interpolation=cv2.INTER_AREA)
def paint(a):
    s,o=a[...,:3],a[...,3:]; b=.22; lo=tone(s); hi=tone(s+(1-o)*b); al=np.clip(1-(hi-lo).mean(-1,keepdims=True)/tone(np.array(b)),0,1); c=np.clip(lo/np.maximum(al,.02),0,1); sat=(c.max(-1,keepdims=True)-c.min(-1,keepdims=True))/np.maximum(c.max(-1,keepdims=True),.05); w=np.clip((sat-.25)/.3,0,1); return c*(1-w)+c**np.array([.9,1.0,1.35])*w,al
# how the camera looks along the flame: across it, half along it, from behind the shoulder
VIEW=dict(side=((0,0,-1),12.4,1024),quarter=((.70,-.12,-.70),10.2,1024),behind=((.85,-.47,-.24),9.6,1024))
def sheet(k):
    fw,W,px=VIEW[k]; px=int(os.environ.get("PX",px)); F=[render(px,fw,W,.045+.955*i/15.6) for i in range(16)]
    C,A=zip(*[paint(a) for a in F]); cut=.07; A=[np.clip((a-cut)/(1-cut),0,1) for a in A]; m=px//2; b=max(1,m//32)
    print(k,"edge alpha",round(max(float(max(a[:b].max(),a[-b:].max(),a[:,:b].max(),a[:,-b:].max())) for a in A),2))
    e=np.minimum(np.arange(m),np.arange(m)[::-1])/(m*.03); e=np.clip(np.minimum.outer(e,e),0,1)[...,None]; A=[a*e for a in A]
    g=lambda X:np.vstack([np.hstack(X[r*4:r*4+4]) for r in range(4)]); C,A=g(C),g(A)
    sky=np.array([.52,.74,.9]); soil=np.array([.24,.17,.15]); cb=np.linspace(0,1,C.shape[0])[:,None,None]; bgd=np.where((cb*8)%2<1,sky,soil)
    cv2.imwrite(f"{OUT}\\{k}.jpg",cv2.resize((np.clip(C*A+bgd*(1-A),0,1)*255)[...,::-1],(1000,1000),interpolation=cv2.INTER_AREA))
    N=inv.shape[0]; idx=C*(N-1); X=np.stack([map_coordinates(inv[...,c],[idx[...,j] for j in range(3)],order=1) for c in range(3)],-1); X=X*255 if inv.max()<=1.01 else X
    fill=A[...,0]<.004
    cv2.imwrite(f"{OUT}\\{k}.png",np.clip(np.dstack([X[...,::-1],A*255]),0,255).round().astype(np.uint8)); print(k,C.shape,round(float(A.mean()),3))
print("inv",inv.shape,round(float(inv.max()),2))
for k in sys.argv[1:]:
    if k in VIEW: sheet(k)
