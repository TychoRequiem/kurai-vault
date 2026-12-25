# FIREBALL v10: pictures for the layered fireball, from the owner's reference shader itself (Pyre.py). python fire_v10.py <tag> [head ball tail burst soot lick]
# Tail = slices of ONE looping fire at growing age (dense > torn > last shreds). Same noise in each, so laid over each other they read as one tail that tears apart.
import sys,os
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.expanduser(r"~\Documents\Codex\2026-12-20\make-vfx-for-jutsu"); sys.path.insert(0,D+r"\.renderlibs")
import moderngl as gl,numpy as np,cv2
from scipy.ndimage import map_coordinates
OUT=H+r"\ingame\fire10"; os.makedirs(OUT,exist_ok=True)
DST=os.path.expanduser(r"~\AppData\Local\Roblox\Versions\version-f4c79f07a7ec40d0\content\n2r\fire10"); os.makedirs(DST,exist_ok=True)
L=6.0                                                                 # the fire repeats after this many units along the flight (ball is about 3.5 wide)
ctx=gl.create_standalone_context(); ctx.gc_mode="auto"
rng=np.random.default_rng(42); rng.random((440,8))
nz=ctx.texture3d((128,128,128),1,rng.integers(0,256,(128,128,128),dtype='u1').tobytes()); nz.filter=(gl.LINEAR,gl.LINEAR)
QUAD='#version 330\nout vec2 uv;void main(){vec2 a=vec2(gl_VertexID%2,gl_VertexID/2);uv=a*2.-1.;gl_Position=vec4(2*a-1,0,1);}'
FS='''#version 330
in vec2 uv;out vec4 color;uniform mat3 cam;uniform vec3 mid;uniform vec2 W;uniform float time,slice,haze,fire,twist,burn,cool;uniform int mode;uniform sampler3D tex;
const float L=%.3f;
float N(vec3 p){return texture(tex,p/128.).r-.5;}
float turb(vec3 p){float v=0.,a=1.;for(int i=0;i<5;i++){v+=a*N(p);p=mat3(.00,.8,.60,-.80,.36,-.48,-.60,-.48,.64)*p*2.12+9.32;a*=(i<2?.535:.46);}return v;}
float h(vec2 p){return fract(sin(dot(p,vec2(34.56,178.32)))*45321.341);}
vec3 temp(float f){vec3 a=mix(vec3(.015,.002,.001),vec3(.58,.018,.0007),smoothstep(.0,.32,f));a=mix(a,vec3(2.2,.29,.003),smoothstep(.32,.68,f));
a=mix(a,vec3(4.5,1.3,.115),smoothstep(.63,.93,f));return mix(a,vec3(5.,3.45,1.62),smoothstep(1.,1.5,f));}
// x: place in the loop. Turned and folded as in the reference
float fold(float x,vec2 yz){float sw=twist*(.85*sin(x*6.28318/L)+.35*sin(x*12.56637/L+1.3));yz=mat2(cos(sw),sin(sw),-sin(sw),cos(sw))*yz;
vec3 q=vec3(x*.89,yz*1.51)+vec3(31.,7.,3.);q+=1.46*vec3(N(q*.69),N(q*.69+45.),N(q*.69-32.));return turb(q);}
float loopn(float x,vec2 yz){x=mod(x,L);float w=smoothstep(0.,1.,clamp((x-L*.55)/(L*.45),0.,1.));float a=fold(x,yz);if(w<=0.)return a;float b=fold(x-L,yz);
return (a*(1.-w)+b*w)/sqrt(w*w+(1.-w)*(1.-w));}
void main(){vec3 ro=mid+cam*vec3(uv*W*.5,0.),rd=cam*vec3(0,0,1);float st=mode==2?.075:.05;vec3 sum=vec3(0);float tr=1.;
float span=mode==2?15.:7.4;float j=h(gl_FragCoord.xy);
for(float s=-span*.5+st*j;s<span*.5;s+=st){if(tr<.01)break;vec3 p=ro+rd*s;float heat=0.,smoke=0.;
 if(mode<2){float tail=mode==1?slice:max(0.,-p.x);float r=length(p.yz);if(r>3.6)continue;
  float n=loopn(p.x+time*L,p.yz);float inside=-9.,flow=1.56-.168*tail-r+n*(1.15+.16*tail);
  if(mode==0){float b=length(vec3(p.x>0.?p.x*.92:p.x*.55,p.yz));inside=1.52-b+(.72+.18*tail)*n;flow-=max(0.,p.x+.5)*max(0.,p.x+.5)*.55;}
  float hot=max(inside,flow);heat=max(0.,hot*1.46+.11+abs(n)*.21)*(1.-smoothstep(4.,8.,tail));
  if(haze>0.)smoke=haze*max(0.,min(1.2,2.0-.075*tail-r+n*1.24));
  if(mode==0){float k=1.-smoothstep(slice,slice+2.1,tail);heat*=k;}
 }else{float u=time,g=1.-exp(-6.*u);vec3 q=p-vec3(0.,u*2.6,0.);float r=length(q),R=1.+g*3.1;if(r>R*2.2)continue;
  vec3 c=q*(2.85/R)-vec3(0,u*1.77,0);c+=1.72*vec3(N(c*.55),N(c*.55+24.),N(c*.55-33.));float n=turb(c);float d=(R-r)/R+n*.58;
  float v=u-cool;heat=max(0.,d*2.6+.94-2.67*v+abs(n)*.36)*(1.-smoothstep(.55,1.25,v));
  if(burn>0.){vec3 e=vec3(q.x*.95,q.y*.62-u*2.2,q.z*.4)+vec3(11.,5.,-9.);e+=1.1*vec3(N(e*.8),N(e*.8+19.),N(e*.8-27.));float m=turb(e)+.45*burn*turb(e*2.1+17.)+.12*(1.-r/R);
   heat*=mix(1.,smoothstep(-.07,.07,m-mix(-.46,.42,pow(burn,.85)))*(1.-.35*burn),min(1.,burn*5.));}
  smoke=haze*max(0.,d+.19)*smoothstep(.07,.53,u)*(1.-smoothstep(.82,1.6,u));}
 heat*=fire;
 float den=heat*4.8+smoke*3.4;if(den<.004)continue;float a=1.-exp(-den*st);
 vec3 soot=vec3(.015,.013,.017)+vec3(.048,.045,.054)*clamp(.42+p.y*.13-smoke*.43,0.,1.);
 sum+=tr*a*(temp(heat)*min(1.,heat*4.)+soot);tr*=1.-a;}
color=vec4(sum,1.-tr);}'''%L
P=ctx.program(vertex_shader=QUAD,fragment_shader=FS)
n1=lambda x:x/np.linalg.norm(x)
def put(k,v):
    if k in P: P[k].value=v
def render(px,py,fw,up,mid,W,t,mode,slice=0.,haze=0.,fire=1.,ss=2,twist=1.,burn=0.,cool=0.):
    fb=ctx.simple_framebuffer((px*ss,py*ss),4,dtype='f4'); fb.use(); fb.clear(); fw=n1(np.array(fw,float)); up=np.array(up,float); up=n1(up-fw*up.dot(fw)); rt=np.cross(fw,up)
    nz.use(2); put('tex',2); P['cam'].write(np.array([rt,up,fw],'f4').tobytes()); put('mid',tuple(float(x) for x in mid)); put('W',W if isinstance(W,tuple) else (W,W))
    put('time',t); put('mode',mode); put('slice',slice); put('haze',haze); put('fire',fire); put('twist',twist); put('burn',burn); put('cool',cool)
    ctx.vertex_array(P,[]).render(gl.TRIANGLE_STRIP,vertices=4); a=np.frombuffer(fb.read(components=4,dtype='f4'),'f4').reshape(py*ss,px*ss,4)[::-1]; fb.release()
    return cv2.resize(a,(px,py),interpolation=cv2.INTER_AREA)
def bloom(a,ball,wrap=False,k=.95):                                    # as the reference: light spills up to a fifth of the ball, also inside it. ball: its width in pixels
    s=np.clip(a[...,:3]-.15,0.,4.5); m=a.shape[0]
    if wrap: s=np.vstack([s,s,s])
    b=sum(cv2.GaussianBlur(s,(0,0),ball*q)*w for q,w in ((.02,.35),(.06,.35),(.12,.3)))
    if wrap: b=b[m:2*m]
    return np.dstack([a[...,:3]+b*k,a[...,3:]])
def tone(x): return np.power(1-np.exp(-1.25*np.maximum(x,0)),.5)
def straight(a):
    s,o=a[...,:3],a[...,3:]; b=.22; lo=tone(s); hi=tone(s+(1-o)*b); al=np.clip(1-(hi-lo).mean(-1,keepdims=True)/tone(np.array(b)),0,1); return np.clip(lo/np.maximum(al,.03),0,1),al
def edge(h,w,x=.05,sides=True):
    f=lambda m:np.clip(np.minimum(np.arange(m),np.arange(m)[::-1])/(m*x),0,1)
    e=np.minimum.outer(f(h) if sides else np.ones(h),f(w)); return (e*e*(3-2*e))[...,None]
def finish(a,wrap=False,cut=.02):
    C,A=straight(a); A=np.clip((A-cut)/(1-cut),0,1)*edge(a.shape[0],a.shape[1],.05,not wrap)
    w=np.clip(A*8,0,1)*A+1e-4; pad=(lambda x:np.vstack([x,x,x])) if wrap else (lambda x:x); m=a.shape[0]
    b=cv2.GaussianBlur(pad(C*w),(0,0),6)/cv2.GaussianBlur(pad(w[...,0]),(0,0),6)[...,None]
    if wrap: b=b[m:2*m]
    k=np.clip(A*8,0,1); return np.dstack([C*k+np.clip(b,0,1)*(1-k),A])
def grid(X): return np.vstack([np.hstack(X[r*4:r*4+4]) for r in range(4)])
inv=np.load(os.path.join(H,"grade_inv.npy")); IN=inv.shape[0]
def back(C): i=np.clip(C,0,1)*(IN-1); return np.stack([map_coordinates(inv[...,c],[i[...,j] for j in range(3)],order=1) for c in range(3)],-1)
def save(name,s,graded=True):
    C=back(s[...,:3]) if graded else s[...,:3]
    cv2.imwrite(os.path.join(DST,f"{name}_{TAG}.png"),np.clip(np.dstack([C[...,::-1],s[...,3]])*255,0,255).round().astype('u1')); np.save(os.path.join(OUT,name+".npy"),s.astype('f2')); print(name,s.shape,"max alpha %.2f"%s[...,3].max())
def show(name,s,bg=(.17,.20,.26)): im=s[...,:3]*s[...,3:]+np.array(bg)*(1-s[...,3:]); cv2.imwrite(os.path.join(OUT,name+".jpg"),(np.clip(im,0,1)*255)[...,::-1].astype('u1'))
TW=6.0                                                                # width of the tail pictures in units
SL=(1.2,3.1,5.0)                                                      # ages of the three slices
def BURN(j): # moment j of the burn-out: age of the hit, how far torn (0 to 1), how much cooling is held back, smoke (thins out by itself)
    t=.042*j; u=.02+.91*25/29+t-.35*t*t; b=min(1.,max(0.,(j-1)/14.)); q=min(1.,max(0.,(j-4)/11.)); return u,b,max(0.,u-.84)*.95,.12*(1-.85*q*q*(3-2*q))
if __name__=="__main__":
    TAG=sys.argv[1]; todo=sys.argv[2:] or ["head","ball","tail","burst","soot"]
    if "head" in todo: # seen from the side, nose up in the picture (as v9): the neck melts away where the tail beams take over
        F=[finish(bloom(render(256,256,(0,0,-1),(1,0,0),(-.55,0,0),7.4,i/16,0,slice=.7),121)) for i in range(16)]; save("head",grid(F)); show("head",grid(F))
    if "ball" in todo: # from behind and from in front: only the round ball
        F=[finish(bloom(render(256,256,(.96,-.24,0),(0,1,0),(0,0,0),5.6,i/16,0,slice=.2,twist=.12),160)) for i in range(16)]; save("ball",grid(F)); show("ball",grid(F))
    if "tail" in todo:
        X=[]
        for k,t in enumerate(SL): # flight runs up the picture
            a=render(512,512,(0,0,-1),(1,0,0),(L/2,0,0),(TW,L),0.,1,slice=t); s=finish(bloom(a,290,wrap=True),wrap=True); save("tail%d"%(k+1),s); X.append(s)
        show("tail",np.hstack(X)); show("tail2x",np.vstack([np.hstack(X)]*2))
    if "soot" in todo:
        a=render(512,512,(0,0,-1),(1,0,0),(L/2,0,0),(TW,L),0.,1,slice=3.,haze=1.,fire=0.); A=np.clip(a[...,3:],0,1)*edge(512,512,.12,False); s=np.dstack([np.ones((512,512,3)),A]); save("soot",s,False); show("soot",np.dstack([s[...,:3]*.05,A]))
    if "burn" in todo: # KuraiFire10b: the end of the hit, 16 moments. Starts with moment 25 of the hit; the fire no longer dims as a whole but tears into ever smaller dark red shreds
        F=[finish(bloom(render(256,256,(0,-.16,-1),(0,1,0),(0,1.15,0),13.2,*BURN(j)[:1],2,haze=BURN(j)[3],burn=BURN(j)[1],cool=BURN(j)[2]),110)) for j in range(16)]
        save("burn",grid(F)); show("burn",grid(F))
    if "burst" in todo: # 30 moments: 0 to 0.93 s of the reference's own hit. The second sheet starts with the last two of the first, so the change-over does not show
        F=[finish(bloom(render(256,256,(0,-.16,-1),(0,1,0),(0,1.15,0),13.2,.02+.91*i/29,2,haze=.12),110)) for i in range(30)]
        save("burst1",grid(F[:16])); save("burst2",grid(F[14:])); show("burst",np.hstack([grid(F[:16]),grid(F[14:])]))
