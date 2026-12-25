# THUNDERBOLT v2, the hit at the ground. python bolt_v2_foot.py [foot arcs dust]
# foot: 32 moments (0 to 0.62 s) of a crown of raw energy, raymarched like the hit of fire_v10 but shot outwards in blades; torn, never faded.
import sys,os
from bolt_v2 import *
import moderngl as gl
ctx=gl.create_standalone_context(); ctx.gc_mode="auto"
rng=np.random.default_rng(42); nz=ctx.texture3d((128,128,128),1,rng.integers(0,256,(128,128,128),dtype='u1').tobytes()); nz.filter=(gl.LINEAR,gl.LINEAR)
QUAD='#version 330\nout vec2 uv;void main(){vec2 a=vec2(gl_VertexID%2,gl_VertexID/2);uv=a*2.-1.;gl_Position=vec4(2*a-1,0,1);}'
FS='''#version 330
in vec2 uv;out vec4 color;uniform float t,seed,power,tear,cold,dust,W,low;uniform int mode;uniform sampler3D tex;
float N(vec3 p){return texture(tex,p/128.).r-.5;}
float turb(vec3 p){float v=0.,a=1.;for(int i=0;i<5;i++){v+=a*N(p);p=mat3(.00,.8,.60,-.80,.36,-.48,-.60,-.48,.64)*p*2.12+9.32;a*=.55;}return v;}
float h(vec2 p){return fract(sin(dot(p,vec2(34.56,178.32)))*45321.341);}
vec3 temp(float f){vec3 a=mix(vec3(.0006,.004,.05),vec3(.0009,.020,.68),smoothstep(.0,.26,f));a=mix(a,vec3(.006,.11,3.1),smoothstep(.22,.50,f));
a=mix(a,vec3(.22,.62,3.9),smoothstep(.55,.85,f));return mix(a,vec3(2.0,2.6,4.6),smoothstep(.82,1.25,f));}
void main(){vec3 rd=normalize(vec3(0.,-.16,-1.)),up=normalize(vec3(0.,1.,-.16));vec3 mid=vec3(0.,low,0.);
vec3 ro=mid+vec3(1,0,0)*uv.x*W*.5+up*uv.y*W*.5;float st=.085;vec3 sum=vec3(0);float tr=1.;float j=h(gl_FragCoord.xy);
for(float s=-9.+st*j;s<9.;s+=st){if(tr<.01)break;vec3 p=ro+rd*s;if(p.y<-.15)continue;float r=length(p)+1e-3;vec3 n=p/r;float heat=0.,smoke=0.,shade=1.;
 if(mode==0){
  if(r>9.5)continue;
  float grow=1.-.45*exp(-t*60.);vec3 w0=vec3(N(p*1.3+seed),N(p*1.3+37.+seed),N(p*1.3-51.));n=normalize(p+w0*(.22+.10*r+t*1.6*r));
  // blades: a noise that only knows the direction, drawn out along the way outwards
  vec3 q=n*4.1+vec3(seed,seed*1.7,t*3.);float b=N(q)*1.15+.62*N(q*2.1+11.)+.34*N(q*4.6+31.);b=max(0.,b+.10);
  float reach=min(8.2,(1.25+17.*b*b+.9*b)*grow*(.80+.45*abs(n.y))+t*1.5);
  vec3 c=vec3(n*4.2)+n*(r*.42-t*7.5)+vec3(3.,seed,7.);float strk=turb(c);
  vec3 e=p*.85-vec3(0.,t*3.6,0.)+seed;e+=1.3*vec3(N(e*.7),N(e*.7+19.),N(e*.7-27.));float roll=turb(e);
  float d=(reach-r)/(reach*.80+.5);
  heat=max(0.,d*1.55+strk*.62+roll*.42*(1.+2.*t)-.10)*power;heat*=smoothstep(-.05,.25,d+.35*strk);
  if(tear>0.){float m=roll+.5*strk;heat*=mix(1.,smoothstep(-.08,.08,m-mix(-.75,.50,tear)),min(1.,tear*6.));}
  float rg=1.-abs(turb(e*1.25+vec3(5.,-t*3.,2.)))*2.9;heat*=mix(1.,clamp(rg*1.55,0.,1.45),clamp(tear*2.4,0.,.92));heat=max(0.,heat-cold);
 }else{
  // dust: a low torn collar that is pushed outwards and thins from the inside; lit blue from the middle, first strongly
  float R=1.2+6.0*(1.-exp(-t*4.2));vec3 q=vec3(p.x,p.y*1.25-t*.9,p.z);float f=length(p.xz);vec3 c=q*.62+seed+vec3(n.x,0.,n.z)*(-t*2.);c+=1.2*vec3(N(c*.7),N(c*.7+24.),N(c*.7-33.));float m=turb(c);
  R*=1.+.9*N(vec3(n.x,seed,n.z)*3.1);float ring=1.-abs(f-R)/(1.1+R*.34);float hh=(.7+1.5*(1.-exp(-t*4.)))*(.55+2.2*max(0.,N(vec3(n.x*3.3,seed+9.,n.z*3.3+t))+.18))*(1.-.55*smoothstep(R*.8,R*1.5,f))+.25;float high=1.-p.y/hh;shade=clamp((m-turb(c+vec3(-.22,.45,.18)))*2.6+.5+.10*p.y,0.,1.4);float mid0=(1.-f/2.6)*(1.-p.y/(2.6+4.*t))*1.0;
  mid0*=1.-smoothstep(.10,.30,t);smoke=max(0.,min(max(ring,mid0),high*1.4)*.9+m*2.1-.26-tear*1.25)*dust*smoothstep(-.15,.85,p.y+m*1.6);
 }
 float den=heat*5.2+smoke*1.5;if(den<.004)continue;float a=1.-exp(-den*st);
 vec3 lit=vec3(.62)*(.34+1.0*shade)+vec3(.03,.20,1.5)*power*exp(-r*.42)*(1.-.35*clamp(smoke,0.,1.));
 sum+=tr*a*(mode==0?temp(heat):lit);tr*=1.-a;}
color=vec4(sum,1.-tr);}'''
P=ctx.program(vertex_shader=QUAD,fragment_shader=FS)
def render(px,sup=2,**k):
    fb=ctx.simple_framebuffer((px*sup,px*sup),4,dtype='f4'); fb.use(); fb.clear(); nz.use(2)
    for a,v in dict(t=0.,seed=3.,power=1.,tear=0.,cold=0.,dust=0.,W=17.,low=6.2,mode=0,tex=2,**{}).items():
        v=k.get(a,v)
        if a in P: P[a].value=v
    ctx.vertex_array(P,[]).render(gl.TRIANGLE_STRIP,vertices=4); a=np.frombuffer(fb.read(components=4,dtype='f4'),'f4').reshape(px*sup,px*sup,4)[::-1]; fb.release(); return cv2.resize(a,(px,px),interpolation=cv2.INTER_AREA)
tone=lambda x:np.power(1-np.exp(-1.25*np.maximum(x,0)),.5)
def finish(a,k=.5,px=1.):
    s=np.clip(a[...,:3]-.3,0,4.5); b=sum(cv2.GaussianBlur(s,(0,0),px*q)*w for q,w in ((3,.4),(9,.35),(20,.2)))*k
    c=a[...,:3]+b; A=a[...,3]; al=np.clip(A+(1-A)*np.clip(tone(b).max(-1)*.42,0,.5),0,1); C=tone(c)
    m=np.maximum(al,1e-3)[...,None]; C=np.where(A[...,None]>.6,C,np.clip(tone(c/m),0,1)) if False else np.clip(tone(c/m),0,1)
    x=np.linspace(0,1,len(a)); e=np.clip(np.minimum(x,1-x)/.05,0,1); e=e*e*(3-2*e); al=ss(.015,1.,al)*0+np.clip((al-.012)/.97,0,1)
    return np.dstack([C,al*np.minimum.outer(np.maximum(e,(np.arange(len(a))>len(a)*.5)),e)]).astype('f4')
def grid(X,c=4): return np.vstack([np.hstack(X[r:r+c]) for r in range(0,len(X),c)])
FT=.80
def footT(i): return .012+FT*(i/31.)**1.35
def foot():
    F=[]
    for i in range(32):
        t=footT(i); power=1.75*np.exp(-t*7.5)+.80; tear=float(np.clip((t-.06)/.70,0,1))**.62; cold=.55*float(np.clip((t-.20)/.60,0,1))
        F.append(lay(finish(render(256,t=t,seed=3.7 if t<.04 else 8.3 if t<.10 else 14.9,power=float(power),tear=tear,cold=cold)),small(leaps(i,t),17.,0.,6.2,256,900+i)))   # a new crown for the second beat
    return F
def dusts():
    F=[]
    for i in range(16):
        t=.02+1.05*(i/15.)**1.25; F.append(finish(render(256,mode=1,W=21.,low=6.5,t=t,seed=5.1,dust=1.7*np.exp(-t*.7),power=float(3.*np.exp(-t*4.5)),tear=float(np.clip((t-.35)/.8,0,1))**1.3),.0))
    return F
if __name__=="__main__":
    todo=sys.argv[1:] or ["foot","dust"]; sky=np.array((150,196,232),'f4')/255; dark=np.array((30,34,48),'f4')/255
    if "foot" in todo:
        F=foot(); np.save(os.path.join(OUT,"foot.npy"),np.array(F).astype('f2')); jpg("foot.jpg",grid([over(f,sky if (i//8)%2==0 else dark) for i,f in enumerate(F)],8))
    if "dust" in todo:
        F=dusts(); np.save(os.path.join(OUT,"dust.npy"),np.array(F).astype('f2')); jpg("dust.jpg",grid([over(f,np.array((150,170,185),'f4')/255 if i%2==0 else dark) for i,f in enumerate(F)],8))
