# THE BALL TEARS OPEN: the skin of the water ball itself splits into 4 uneven sheets that curl outward, get thin and full of holes and fall apart.
# python ww_tear.py waterTear waterTearOut [test]     flight = +x, side picture: flight points down, same scale as waterSide (W 10.6)
import sys
ARG=sys.argv[1:]; sys.argv=["x"]
import ww_src as w
from ww_src import ctx,np,cv2,gl
R=1.52; NS,NT=130,110
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
#       middle, half width, length, opens at, opens to, curl, forward
SHEET=[( .35,1.02,1.00,.02, .52,1.75,1.00),
       (2.05, .80, .72,.07, .80,1.30, .80),
       (3.75,1.08,1.16,.00, .62,1.95,1.12),
       (5.30, .62, .62,.11, .95,1.05, .66)]
SPEC=dict(waterTear=((0,0,-1),(-1,0,0),-.25,10.6),waterTearOut=((.985,-.17,0),(0,1,0),0.,10.6))
VS="""#version 330
in vec3 pos;in vec4 dat;in vec2 dir;uniform vec3 eye;uniform mat3 cam;uniform float W;out vec3 P;out vec4 D;out vec2 A;
void main(){P=pos;D=dat;A=dir;vec3 v=pos-eye;vec3 c=vec3(dot(cam[0],v),dot(cam[1],v),dot(cam[2],v));gl_Position=vec4(c.xy*6.,0.,c.z);}"""
FS="""#version 330
in vec3 P;in vec4 D;in vec2 A;out vec4 color;uniform vec3 eye;uniform float t,seed;uniform sampler3D tex;
float M(vec3 p){vec3 i=floor(p-.5),w=fract(p-.5);w=w*w*w*(w*(w*6.-15.)+10.);return texture(tex,(i+w+1.)/128.).r-.5;}
float S(vec3 p){return M(p)+.5*M(mat3(.00,.8,.60,-.80,.36,-.48,-.60,-.48,.64)*p*2.1+7.7);}
float S3(vec3 p){return S(p)+.27*M(p.zxy*4.3+3.1);}
void main(){vec3 rd=normalize(P-eye),n=normalize(cross(dFdx(P),dFdy(P)));float ndv=abs(dot(n,rd));
 float s=D.x,lat=D.y,open=D.z;vec3 q=vec3(s*3.0-t*.5,A*1.5)+seed;                       // the noise sits on the skin, so foam and holes travel with it
 float big=S(q*vec3(1.,1.4,1.4)),fine=S3(q*vec3(2.6,4.2,4.2)+9.);
 float an=atan(A.y,A.x),lobe=.5+.5*sin(an*9.+2.*sin(an*4.)+seed);
 float tip=(1.-s)*2.2-.62*smoothstep(.2,.55,open)*lobe*(.6+.8*big+.4),root=(s-D.w)*2.4;
 float edge=min(min(lat,tip),mix(9.,root,smoothstep(.12,.3,open)));
 float hole=.60-1.22*smoothstep(.18,1.05,open)*(.5+.6*s)+1.7*S(vec3(s*2.6,A*2.6)+seed*2.)+.12*fine;               // below 0 = a hole
 float v=mix(1.,min(edge+.45*big+.10*fine,hole),smoothstep(.0,.16,open));
 float aa=max(fwidth(v),1e-4);float in_=smoothstep(-aa,aa,v);if(in_<.004)discard;

 float gone=v*length(vec2(length(dFdx(P)),length(dFdy(P))))/max(length(vec2(dFdx(v),dFdy(v))),1e-4);   // how far from the tear, in studs of the model
 float wide=.075+.10*smoothstep(-.1,.4,M(q*3.1+4.))+.05*smoothstep(.4,.9,open);
 float torn=(1.-smoothstep(wide*.75,wide,gone))*smoothstep(.02,.14,open),under=(1.-smoothstep(wide,wide*2.4,gone))*smoothstep(.02,.14,open);
 float rim=1.-ndv,froth=sin(3.*atan(A.y,A.x)+s*5.+4.2*big);
 float foam=smoothstep(.55,.85,froth+.62*fine-.1)*(1.-smoothstep(.12,.42,open));
 float vein=smoothstep(.05,.0,abs(fine))*.16;
 float thick=mix(.86,.42,smoothstep(.1,.75,open));
 float al=mix(thick,.96,pow(rim,2.2));al=clamp(max(al,max(torn,foam*.9)),0.,1.);
 vec3 c=mix(vec3(.002,.045,.30),vec3(.008,.30,.92),clamp(.25+.55*pow(rim,1.6)+.45*smoothstep(.1,.8,open)+.5*big,0.,1.));

 c=mix(c,vec3(.002,.07,.40),.75*under);al=max(al,.80*under);
 vec3 rf=reflect(rd,faceforward(n,rd,n));float hl=smoothstep(.93,.965,dot(rf,normalize(vec3(-.55,.35,.75)))+.05*fine)+smoothstep(.95,.975,dot(rf,normalize(vec3(.3,-.6,.75)))+.05*fine)*.7;
 float str=smoothstep(.055,.0,abs(sin(an*4.+s*2.+3.*big)))*smoothstep(.05,.35,M(q*1.7+20.)+.15)*smoothstep(.1,.35,open);
 hl=clamp(hl+str*.8,0.,1.);al=max(al,hl*.95);c=mix(c,vec3(1.9,2.1,2.2),hl);
 c+=vec3(.9,1.25,1.4)*vein+vec3(1.2)*pow(rim,9.);
 vec3 white=mix(vec3(.45,1.0,1.5),vec3(1.9,2.1,2.2),smoothstep(-.25,.25,1.3*M(q*6.)+.45*(gone/wide-.45)));
 c=mix(c,white,clamp(max(torn*.95,foam*.85),0.,1.));al*=in_;color=vec4(c*al,al);}"""
PR=ctx.program(vertex_shader=VS,fragment_shader=FS)
rg=np.random.default_rng(5); WAVE=[(rg.uniform(-1,1,3)*k,rg.uniform(0,6.28),rg.normal(size=3)*(.9/k)) for k in (1.3,1.9,2.6,3.4,4.6,6.) for _ in range(2)]
def sheet(j,t):
    c0,hw,ln,t0,op,curl,fw=SHEET[j]; o=float(np.clip((t-t0)/(1-t0),0,1)); e=1-np.exp(-3.4*o); k=ss(0,.42,o)
    s=np.linspace(0,1,NS); u=np.linspace(-1,1,NT); hw2=hw*(1.0+.10*(1-k)); lnv=ln*(1+.16*np.sin(u*3.1+j*2)+.10*np.sin(u*7.3+j))        # uneven upper edge
    shut=np.pi/2-np.pi*s; out=1.35-(1.35-op)*ss(0,.38,s)+curl*ss(.48,1.,s)**1.3
    psi=(shut*(1-k)+out*k)[:,None]; L=np.pi*R*((1-k)+k*lnv*(.66+.62*e))[None,:]
    ds=1/(NS-1); x=np.cumsum(np.cos(psi)*L*ds,0); r=np.cumsum(np.sin(psi)*L*ds,0); x=x-R+1.05*fw*e; r=np.abs(r)+.02
    th=c0+hw2*u[None,:]*(1-.18*k*s[:,None])+.35*k*(s[:,None]**2)*np.sin(j*2.4+1)
    P=np.stack([x,r*np.cos(th),r*np.sin(th)],-1); d=np.zeros_like(P)
    for f,p,a in WAVE: d+=a*np.sin(P@f+p+2.*t)[...,None]
    P=P+d*.30*k*(.25+s[:,None,None])
    lat=(1-np.abs(u))[None,:]*hw*(.55+.9*s[:,None]); q0=.42*ss(.12,.8,o)
    D=np.stack([np.broadcast_to(s[:,None],x.shape),np.broadcast_to(lat,x.shape),np.full_like(x,o),np.full_like(x,q0)],-1); A=np.stack([np.cos(c0+hw2*u),np.sin(c0+hw2*u)],-1)[None].repeat(NS,0)
    return np.concatenate([P,D,A],-1).reshape(-1,9).astype('f4')
i=np.arange(NS-1)[:,None]*NT+np.arange(NT-1)[None,:]; IDX=np.stack([i,i+NT,i+1,i+1,i+NT,i+NT+1],-1).reshape(-1,3)
def sheets(k,t,px=2048):
    fw,up,mid,W=SPEC[k]; fw=w.n(np.array(fw,float)); up=np.array(up,float); up=w.n(up-fw*up.dot(fw)); rt=np.cross(fw,up); eye=up*mid-fw*W*3
    V=np.concatenate([sheet(j,t) for j in range(4)]); I=np.concatenate([IDX+j*NS*NT for j in range(4)]); z=(V[I][:,:,:3].mean(1)-eye)@fw; I=I[np.argsort(-z)]
    fb=ctx.framebuffer([ctx.texture((px,px),4,dtype='f4')]); fb.use(); fb.clear(); ctx.enable(gl.BLEND); ctx.blend_func=(gl.ONE,gl.ONE_MINUS_SRC_ALPHA)
    PR['cam'].write(np.array([rt,up,fw],'f4').tobytes()); PR['tex'].value=2; w.tex.use(2)
    for a,b in dict(eye=tuple(eye),t=t,seed=3.1,W=W).items():
        if a in PR: PR[a].value=b
    va=ctx.vertex_array(PR,[(ctx.buffer(V.tobytes()),'3f 4f 2f','pos','dat','dir')],ctx.buffer(I.astype('i4').tobytes())); va.render(gl.TRIANGLES)
    a=np.frombuffer(fb.read(components=4,dtype='f4'),'f4').reshape(px,px,4)[::-1]; ctx.disable(gl.BLEND); return cv2.resize(a,(512,512),interpolation=cv2.INTER_AREA)
def ball(k,u):
    fw,up,mid,W=SPEC[k]; w.put('veilK',.16 if k.endswith("Out") else 1.); return w.render(3,1024,fw,up,mid,W,u,0,turn=5*u,L=.30)
def frame(k,x):
    a=sheets(k,max(0,x)); g=1-ss(.0,.15,x)
    if g>0:
        b=ball(k,1.2+x*.3).copy(); m=512
        if not k.endswith("Out"):                                                            # the tail runs into the ball
            y=(.5-(np.arange(m)+.5)/m)*SPEC[k][3]+SPEC[k][2]; b*=(1-ss(1.0+4.6*(1-x/.2)-1.,1.0+4.6*(1-x/.2)+.6,y))[:,None,None]
        f=ss(.0,.10,x); a=b*g+a*f*(1-b[...,3:]*g)
    return a*(1-ss(.86,1.02,x)*.9)
if __name__=="__main__":
    N=16; T=[(i/(N-1))**1.05 for i in range(N)]
    for k in [a for a in ARG if a in SPEC]:
        C,A=zip(*[w.paint(frame(k,x)) for x in T]); A=w.soft("Burst",A)
        s=[w.over(c,a,w.SKY if (i//4+i)%2 else w.SOIL) for i,(c,a) in enumerate(zip(C,A))]
        cv2.imwrite(f"{w.OUT}\\{k}.jpg",(cv2.resize(w.grid(s),(1600,1600),interpolation=cv2.INTER_AREA)*255).astype(np.uint8)[...,::-1])
        if "test" not in ARG: w.save(k,C,A)
