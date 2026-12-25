# FIREBALL v9: own volumetric fire (few large smooth folds, HDR heat, true 16-frame loop). python fire_v9.py side quarter behind burst smoke glow | board
# Writes ingame/fire9/<name>.png (straight alpha, ball at the bottom, tail up) and work previews. Display colours, no grading applied (see GRADE).
import sys,os
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.expanduser(r"~\Documents\Codex\2026-12-20\make-vfx-for-jutsu"); sys.path.insert(0,D+r"\.renderlibs")
import moderngl as gl,numpy as np,cv2
OUT=H+r"\ingame\fire9"; os.makedirs(OUT,exist_ok=True)
ctx=gl.create_standalone_context(); ctx.gc_mode="auto"; R=np.random.default_rng(11)
def vol3(x,y,z,s):
    t=ctx.texture3d((x,y,z),1,np.random.default_rng(s).integers(0,256,(z,y,x),dtype='u1').tobytes()); t.filter=(gl.LINEAR,gl.LINEAR); return t
LOOP=6; SEED=(68.5,26.5,105.5)
QUAD='#version 330\nout vec2 uv;void main(){vec2 a=vec2(gl_VertexID%2,gl_VertexID/2);uv=a*2.-1.;gl_Position=vec4(2*a-1,0,1);}'
FS='''#version 330
in vec2 uv;out vec4 color;uniform mat3 cam;uniform vec3 mid;uniform float W,time;uniform vec3 seed;uniform int mode;uniform sampler3D A,B,C;
float T3(sampler3D s,vec3 p){vec3 d=vec3(textureSize(s,0));vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return texture(s,(i+f+.5)/d).r-.5;}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
// flight noise: repeats after LOOP cells along x, so the picture strip closes on itself
float flow(vec3 q){float v=0.,a=1.;for(int i=0;i<5;i++){v+=a*T3(A,q);q=q*2.;q.yz=rot(1.1)*q.yz+vec2(7.3,3.1);a*=(i<2?.50:.40);}return v;}
float turb(vec3 q){float v=0.,a=1.;mat3 m=mat3(.0,.8,.6,-.8,.36,-.48,-.6,-.48,.64);for(int i=0;i<5;i++){v+=a*T3(C,q);q=m*q*2.03+9.3;a*=(i<2?.50:.36);}return v;}
vec3 heatc(float f){vec3 a=mix(vec3(.02,.002,.001),vec3(.62,.028,.001),smoothstep(0.,.30,f));a=mix(a,vec3(2.5,.36,.006),smoothstep(.22,.62,f));
a=mix(a,vec3(4.6,1.45,.12),smoothstep(.6,1.05,f));return mix(a,vec3(6.6,4.7,2.0),smoothstep(1.05,1.85,f));}
float h(vec2 p){return fract(sin(dot(p,vec2(34.56,178.32)))*45321.341);}
void main(){vec3 ro=mid+cam*vec3(uv*W*.5,0.),rd=cam*vec3(0,0,1);float st=.05,span=mode==0?16.:14.;vec3 sum=vec3(0);float tr=1.;float j=h(gl_FragCoord.xy);
for(float s=-span*.5+st*j;s<span*.5;s+=st){if(tr<.01)break;vec3 p=ro+rd*s;float heat=0.,smoke=0.;
 if(mode==0){float tail=max(0.,-p.x);if(p.x>2.6||tail>9.||length(p.yz)>3.4)continue;
  p.y-=.30*sin(p.x*.85+time*6.28318)*smoothstep(.6,4.,tail);p.z-=.24*cos(p.x*.85+time*6.28318)*smoothstep(.6,4.,tail);
  float r=length(p.yz);p.yz=rot(.55*sin(p.x*.95+time*6.28318)-.33*tail)*p.yz;
  vec3 q=vec3(p.x*.62+time*6.,p.yz*.98);
  vec3 w=vec3(T3(B,vec3(q.x*.5,q.yz*.6)),T3(B,vec3(q.x*.5,q.yz*.6+19.)),T3(B,vec3(q.x*.5,q.yz*.6+37.)));q.x+=.7*w.x;q.yz+=1.7*w.yz;
  float n=flow(q);
  float ball=1.62-length(vec3(p.x>0.?p.x*1.02:p.x*.80,p.yz))+(.50+.16*tail)*n;
  float body=1.46-.235*tail-r+n*(.80+.34*tail)-max(0.,p.x)*2.4;
  heat=max(0.,max(ball,body)*1.24+.03+abs(n)*.2)*(1.-smoothstep(3.6,6.6,tail));
  smoke=HAZE*max(0.,min(1.,1.75-.10*tail-r+n*1.5))*smoothstep(2.4,5.2,tail)*(1.-smoothstep(4.8,6.9,tail));
 }else{float u=time,g=1.-exp(-7.*u);vec3 q=p-vec3(0,u*1.5,0);float r=length(q),R=1.25+g*2.75;if(r>R*2.1)continue;
  vec3 c=q*(2.35/R)-vec3(0,u*1.5,0);c+=seed;c+=1.5*vec3(T3(C,c*.6),T3(C,c*.6+24.),T3(C,c*.6-33.));float n=turb(c);
  float d=(R*1.06-r)/R+n*(.52+.80*smoothstep(0.,.65,u))-.74*smoothstep(.24,.92,u);
  heat=max(0.,min(d*1.95,1.15)+.42-1.15*u-.62*smoothstep(.45,.85,u)+.25*exp(-u*12.)+abs(n)*.3)*smoothstep(-.06,.26,d);
  smoke=HAZE*max(0.,d+.12)*smoothstep(.10,.5,u)*(1.-smoothstep(.75,1.25,u));}
 float den=heat*(mode==0?3.4:2.4)+smoke*3.;if(den<.004)continue;float a=1.-exp(-den*st);
 vec3 em=heatc(heat)*min(1.,heat*3.5)+vec3(.022,.019,.021)*(1.+.3*p.y);sum+=tr*a*em;tr*=1.-a;}
color=vec4(sum,1.-tr);}'''
def prog(haze): return ctx.program(vertex_shader=QUAD,fragment_shader=FS.replace("HAZE",f"{haze:.3f}"))
TA,TB,TC=vol3(LOOP,64,64,5),vol3(LOOP//2,64,64,6),vol3(64,64,64,7)
n=lambda x:x/np.linalg.norm(x)
def render(P,px,fw,up,mid,W,t,mode,ss=2):
    fb=ctx.simple_framebuffer((px*ss,px*ss),4,dtype='f4'); fb.use(); fb.clear(); fw=n(np.array(fw,float)); up=np.array(up,float); up=n(up-fw*up.dot(fw)); rt=np.cross(fw,up)
    for i,(k,x) in enumerate(zip("ABC",(TA,TB,TC))): x.use(i); P[k].value=i
    P['cam'].write(np.array([rt,up,fw],'f4').tobytes()); P['mid'].value=tuple(up*mid); P['W'].value=W; P['time'].value=t; P['mode'].value=mode; P['seed'].value=SEED
    ctx.vertex_array(P,[]).render(gl.TRIANGLE_STRIP,vertices=4); a=np.frombuffer(fb.read(components=4,dtype='f4'),'f4').reshape(px*ss,px*ss,4)[::-1]; fb.release()
    return cv2.resize(a,(px,px),interpolation=cv2.INTER_AREA)
def bloom(a,k):                                                       # light that spills over the rim, part of the picture
    s=a[...,:3]; px=a.shape[0]; b=sum(cv2.GaussianBlur(np.minimum(s,3.),(0,0),px*q)*w for q,w in ((.008,.5),(.02,.3),(.045,.2))); return np.dstack([s+b*k*np.array([1.25,.62,.4]),a[...,3:]])
def tone(x): return np.power(1-np.exp(-1.25*np.maximum(x,0)),.5)
def straight(a):                                                      # premultiplied HDR -> display colour + alpha that lands right on a middle grey-blue
    s,o=a[...,:3],a[...,3:]; b=.22; lo=tone(s); hi=tone(s+(1-o)*b); al=np.clip(1-(hi-lo).mean(-1,keepdims=True)/tone(np.array(b)),0,1); return np.clip(lo/np.maximum(al,.03),0,1),al
VIEW=dict(side=((0,0,-1),9.4,2.45),quarter=((.70,-.12,-.70),7.6,1.5),behind=((.95,-.26,-.16),5.8,.45))
def edge(m,x=.05): e=np.minimum(np.arange(m),np.arange(m)[::-1])/(m*x); e=np.clip(np.minimum.outer(e,e),0,1); return (e*e*(3-2*e))[...,None]
def frames(k,px=256):
    F=[]
    if k in VIEW:
        fw,W,mid=VIEW[k]; P=prog(.14 if k=='behind' else .50)
        for i in range(16): F.append(render(P,px,fw,(-1,0,0),mid,W,i/16,0))
    elif k=="burst":
        P=prog(.2)
        for i in range(16): u=.055+.80*(i/15)**1.12; F.append(render(P,px,(0,-.12,-1),(0,1,0),.75,11.4,u,1))
    elif k=="smoke":
        P=ctx.program(vertex_shader=QUAD,fragment_shader=FS.replace("HAZE",".16").replace(" float den=","heat=0.;float den="))
        for i in range(16): F.append(render(P,px,(0,-.12,-1),(0,1,0),1.35,12.5,.30+.80*(i/15),1))
    return F
def grid(X): return np.vstack([np.hstack(X[r*4:r*4+4]) for r in range(4)])
def sheet(k):
    F=[bloom(a,.30) for a in frames(k)]; Q=[straight(a) for a in F]; cut=.02; C=[c for c,_ in Q]; A=[np.clip((a-cut)/(1-cut),0,1)*edge(256) for _,a in Q]
    for i in range(16):                                               # carry the rim colour outward so nothing dark bleeds in
        w=np.clip(A[i]*8,0,1)*A[i]+1e-4; b=cv2.GaussianBlur(C[i]*w,(0,0),6)/cv2.GaussianBlur(w[...,0],(0,0),6)[...,None]; m=np.clip(A[i]*8,0,1); C[i]=C[i]*m+np.clip(b,0,1)*(1-m)
    C,A=grid(C),grid(A); np.save(f"{OUT}\\{k}.npy",np.dstack([C,A]).astype('f2')); print(k,C.shape,round(float(A.max()),3),[round(float(x[...,3].max()),2) for x in F][::5]); return C,A
if __name__=="__main__":
    for k in sys.argv[1:]: 
        C,A=sheet(k); sky=np.array([.52,.74,.9]); soil=np.array([.24,.17,.15]); y=np.linspace(0,1,1024)[:,None,None]; bg=np.where((y*4)%2<1,sky,soil) if "dark" not in sys.argv else np.array([.16,.19,.25])
        cv2.imwrite(f"{OUT}\\{k}.jpg",(np.clip(C*A+bg*(1-A),0,1)*255)[...,::-1])

