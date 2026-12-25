# CUTTING GUST in the look of the source's wind ball (white bands, clear green between): python ww_wind.py [test] gustSide gustQuarter gustBack gustFront gustBurst
# One sickle of air flying along +x. Each picture leans the blade so that it always shows itself: the view is chosen in the game, as with the ball.
import sys,os,math
A=[a for a in sys.argv[1:]]; sys.argv=["x"]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import ww_src as w
from ww_src import np,cv2,ctx,quad
w.HALO=(.86,1.,.95); w.HUE[9]=(.20,.80,.62)
FS="""
in vec2 uv;uniform vec3 eye;uniform mat3 cam;uniform sampler3D tex;uniform float u,cyc,W;uniform vec3 LA,NA,hue;uniform int hit;
float h(vec2 p){return fract(sin(dot(p,vec2(34.56,178.32)))*45321.341);}
float M(vec3 p){vec3 i=floor(p-.5),w=fract(p-.5);w=w*w*w*(w*(w*6.-15.)+10.);return texture(tex,(i+w+1.)/128.).r-.5;}
float S(vec3 p){return M(p)+.5*M(mat3(.00,.8,.60,-.80,.36,-.48,-.60,-.48,.64)*p*2.1+7.7);}
float S3(vec3 p){return S(p)+.27*M(p.zxy*4.3+3.1);}
vec3 ph(float i){return fract(sin(vec3(i*12.9898,i*78.233,i*39.425))*vec3(43758.5453,24634.6345,56445.234));}
// noise that streams backwards and closes after one round
float flow(vec3 p,float run){float m=smoothstep(.5,1.,cyc);return (S3(p-vec3(run*cyc,0,0))*(1.-m)+m*S3(p-vec3(run*(cyc-1.),0,0)))/sqrt(m*m+(1.-m)*(1.-m));}
// one wisp: half a bow that leaves the blade near its nose, follows the arc to the tip and streams back, thin at both ends
void wisp(vec3 p,float l,float n,float side,float x0,float a,float len,float wd,float off,float beat,inout float den,inout vec3 col){
 float q=(x0-p.x)/len;if(q<=0.||q>=1.)return;
 float d=x0-p.x,run=q*5.2-cyc*6.28318+beat,amp=.20*q;
 float c=side*a*pow(d,.5)*(1.-.16*q)+amp*sin(run),slope=side*a*.5/sqrt(max(d,.02))+amp*5.2/len*cos(run);
 float tp=smoothstep(0.,.30,q)*pow(1.-q,.85),hw=wd*tp+.003;
 float across=(l-c)*side/sqrt(1.+slope*slope),e=across/hw,z=(n-off*q-.10*q*sin(run*.7+1.))/(hw*.75+.012);
 float body=smoothstep(1.,.55,length(vec2(e,z)));
 float veil=exp(-max(0.,-across)*7.)*smoothstep(.02,-.02,across)*exp(-abs(z)*1.1)*tp;
 float dd=body*13.*smoothstep(1.,.8,q)+veil*1.0;den+=dd;
 col=mix(col,mix(mix(hue,vec3(1.35,1.9,1.75),.45),vec3(2.,2.2,2.12),smoothstep(-.7,.35,e)),clamp(body*13./max(den,.001),0.,1.));}
void air(vec3 p,out float den,out vec3 col){den=0.;col=hue;
 float l=dot(p,LA),n=dot(p,NA),t=l/2.75,a=abs(t);float s=1.35-.335*l*l-p.x;
 if(abs(l)>3.3||s<-.25||abs(n)>1.5)return;
 wisp(p,l,n, 1.,1.02,1.52,5.6,.150, .55,0. ,den,col);
 wisp(p,l,n,-1., .86,1.44,4.6,.125,-.45,2.1,den,col);
 if(u<.5)wisp(p,l,n, 1., .30, .92,3.3,.075,-.25,4.0,den,col);
 if(a<.998){float tp=pow(max(0.,1.-a*a),.80),wide=.30*tp+.003,e=abs(s-wide*.55)/wide,edge=smoothstep(1.,.70,length(vec2(e*.92,n/(.12*tp+.003))));
  col=mix(col,mix(vec3(2.1,2.25,2.2),vec3(.75,1.6,1.35),smoothstep(.45,1.1,s/wide)),edge);den+=edge*28.;
  den+=.42*exp(-max(0.,s)*2.1)*exp(-abs(n)*9.)*tp*tp*tp*step(0.,s);}
}
// the hit: three thin cuts cross each other, open and are gone
void broken(vec3 p,out float den,out vec3 col){den=0.;col=hue;
 for(int k=0;k<3;k++){float j=float(k);float an=k==0?.56:k==1?-.27:1.02,half_=k==0?3.8:k==1?3.3:1.7,bend=k==0?.040:k==1?-.050:.065;
  float v=clamp((u-.075*j)/(.86-.05*j),0.,1.);if(v<=0.||v>=1.)continue;
  vec2 d=vec2(cos(an),sin(an));float x=dot(p.xy,d),y=dot(p.xy,vec2(-d.y,d.x))-bend*(x*x-2.)-(k==0?.25:k==1?-.45:.95);x-=k==2?-.5:k==1?.7:-.3;
  float grow=1.-pow(1.-min(v/.30,1.),3.);float b=x/(half_*(.25+.75*grow));if(abs(b)>=1.)continue;
  float lens=pow(1.-b*b,1.25),hw=(k==0?.185:k==1?.13:.085)*lens*smoothstep(0.,.16,v)*(1.+.9*v)+.002;
  float z=(p.z-(j-1.)*.25)/(hw*.6+.02),q=abs(y)/hw;
  float hollow=smoothstep(.22,.85,v)*1.05;float body=smoothstep(1.,.72,q)*smoothstep(hollow-.22,hollow,q+.001)*smoothstep(1.,.5,abs(z))*(1.-smoothstep(.72,1.,v));
  float haze=exp(-max(0.,abs(y)-hw)*5.)*lens*exp(-abs(z)*.7)*(1.-smoothstep(.1,.75,v))*smoothstep(0.,.1,v);
  den+=body*26.+haze*.5;col=mix(col,mix(vec3(2.1,2.25,2.2),vec3(.8,1.7,1.45),smoothstep(.15,.6,v)*.6),clamp(body*26./max(den,.001),0.,1.));}
}// the wind ball: a hollow ball wound of a few thin bands of air that turn round the flight line and run out behind it in long wisps
void orb(vec3 p,out float den,out vec3 col){den=0.;col=hue;float x=p.x,q=length(p.yz);if(x>1.95||x<-6.2)return;
 float R=x>0.?sqrt(max(0.,2.25-x*x)):1.5*(1.-.105*(-x))-.10*sin(x*1.3)*smoothstep(0.,-1.,x);float phi=atan(p.z,p.y);
 float shell=x>0.?abs(length(p)-1.5):abs(q-R)*.97;if(shell>.9&&q>R)return;
 for(int k=0;k<4;k++){float j=float(k);bool big=k<3;float a0=big?j*2.094:j*2.6+.4;float tw=big?.95:1.25;float back=k==0?5.8:k==1?4.6:k==2?3.8:k==3?2.4:1.6;
  float an=a0+tw*(1.5-x)+cyc*6.28318;float g=(1.5-x)/(1.5+back);if(g<=0.||g>=1.||x>1.5)continue;
  float tp=smoothstep(0.,.22,g)*pow(1.-g,.9),hw=(k==0?.37:k==1?.30:big?.23:.10)*tp+.003;float dd=mod(phi-an+3.14159,6.28318)-3.14159;float slope=tw*max(q,.15);
  float ac=dd*max(q,.05)/sqrt(1.+slope*slope*.8),e=ac/hw;float z=(x>0.?length(p)-1.5:(q-R));z/=.055*sqrt(tp)+.012;
  float body=smoothstep(1.,.62,abs(e))*smoothstep(1.,.35,abs(z));
  float white=smoothstep(-.75,.15,e);float d=body*(5.+17.*white)*smoothstep(1.,.75,g);
  float veil=.5*tp*exp(-abs(z)*.8)*smoothstep(-2.8,-.2,e)*smoothstep(.25,-.2,e);
  den+=d+veil;col=mix(col,mix(mix(hue,vec3(.9,1.75,1.5),.5),vec3(2.1,2.25,2.2),white),clamp(d/max(den,.001),0.,1.));}
 if(x>-1.5&&length(p)<1.5)den+=.008;                                                     // a breath of green inside
 float rim=1.-abs(dot(normalize(p),normalize(cam*vec3(0,0,1))));den+=1.7*exp(-abs(length(p)-1.5)*26.)*pow(clamp(rim,0.,1.),5.)*smoothstep(-1.4,-.2,x);
}
// the wind ball comes undone: four thin arms unwind outwards, get thinner and are gone
void undone(vec3 p,out float den,out vec3 col){den=0.;col=hue;p.yz=mat2(.94,-.34,.34,.94)*p.yz;float r=length(p.xy),phi=atan(p.y,p.x),g=1.-exp(-3.6*u),out_=1.-smoothstep(.45,1.,u);
 for(int k=0;k<4;k++){float j=float(k);vec3 a=ph(j+5.);float len=(k%2==0?2.5:1.8)*(1.-.35*u),a0=j*1.571+.5*a.x-3.2*g;
  float t=mod(phi-a0,6.28318)/len;if(t>=1.)continue;                                      // t: 0 = tip that runs ahead, 1 = the end in the middle
  float R=(1.05+g*(1.9+.9*a.y))*(1.-(.30+.30*g)*t);float tp=pow(sin(3.14159*pow(t,.62)),1.2),hw=(k%2==0?.24:.15)*(1.-.55*u)*tp+.003;
  float e=(R-r)/hw,z=(p.z-(a.z-.5)*.9*g)/(hw*.45+.012);float body=smoothstep(1.,.6,abs(e))*smoothstep(1.,.35,abs(z)),white=smoothstep(.8,-.2,e);
  float d=body*(5.+17.*white)*out_,veil=.36*tp*exp(-abs(z)*.6)*smoothstep(3.,.2,e)*smoothstep(-.3,.2,e)*out_*out_;
  den+=d+veil;col=mix(col,mix(mix(hue,vec3(.9,1.75,1.5),.5),vec3(2.1,2.25,2.2),white),clamp(d/max(den,.001),0.,1.));}
 den+=.0*exp(-abs(r-1.1-2.2*g)*7.)*exp(-abs(p.z)*3.)*(1.-smoothstep(.05,.5,u));
}
void main(){vec3 rd=normalize(cam*vec3(uv-.5,3.));vec3 ro=eye;float rad=hit%2==1?4.6:6.2;vec3 c=hit%2==1?vec3(0):vec3(-1.9,0,0);
 float a=dot(c-ro,rd),b=rad*rad-dot(c-ro,c-ro)+a*a;if(b<=0.){color=vec4(0);return;}float lo=a-sqrt(b),hi=a+sqrt(b);float st=.022;lo+=st*h(gl_FragCoord.xy);
 vec3 sum=vec3(0);float tr=1.;for(int i=0;i<620;i++){float t=lo+st*float(i);if(t>hi||tr<.012)break;vec3 p=ro+rd*t;float den;vec3 col;if(hit==1)broken(p,den,col);else if(hit==2)orb(p,den,col);else if(hit==3)undone(p,den,col);else air(p,den,col);
  if(den<.002)continue;float al=1.-exp(-den*st*2.);sum+=tr*al*col;tr*=1.-al;}
 color=vec4(sum,1.-tr);}
"""
P=ctx.program(vertex_shader=quad,fragment_shader='#version 330\nout vec4 color;\n'+FS); q=ctx.vertex_array(P,[])
def put(k,v):
    if k in P: P[k].value=v
def draw(px,fw,up,mid,W,lean,u=0.,cyc=0.,hit=0):
    n=lambda x:x/np.linalg.norm(x); fw=n(np.array(fw,float)); up=np.array(up,float); up=n(up-fw*up.dot(fw)); rt=np.cross(fw,up); eye=up*mid-fw*W*3
    ax=np.array([1.,0,0]); flat=n(np.cross(ax,fw)) if abs(fw[0])<.999 else np.array([0,0,1.]); high=np.cross(flat,ax); b=math.radians(lean); L=flat*math.cos(b)+high*math.sin(b); N=np.cross(ax,L)
    fb=ctx.simple_framebuffer((px,px),4,dtype='f4'); fb.use(); fb.clear(); w.tex.use(2); P['cam'].write(np.array([rt,up,fw],'f4').tobytes())
    for k,v in dict(eye=tuple(eye),tex=2,u=u,cyc=cyc,W=W,LA=tuple(L),NA=tuple(N),hue=w.HUE[9],hit=hit).items(): put(k,v)
    q.render(w.gl.TRIANGLE_STRIP,vertices=4); a=np.frombuffer(fb.read(components=4,dtype='f4'),'f4').reshape(px,px,4)[::-1]; fb.release(); return cv2.resize(a,(px//2,px//2),interpolation=cv2.INTER_AREA)
# view: looking direction, width of the picture, middle, pixels, lean of the blade
VIEW=dict(gustSide=((0,0,-1),8.6,1.7,1024,18),gustQuarter=((.70,-.1,-.71),7.6,1.0,1024,20),gustBack=((.95,-.31,0),8.4,.55,1024,16),gustFront=((-.95,-.31,0),7.6,.2,1024,16),gustBurst=((0,-.12,-1),8.6,0,1024,0),orbBurst=((0,-.12,-1),8.6,0,1024,0),orbSide=((0,0,-1),8.4,2.2,1024,0),orbQuarter=((.70,-.1,-.71),7.4,1.6,1024,0),orbFront=((-.97,-.24,0),4.6,.2,1024,0),orbBack=((.97,-.24,0),4.6,.2,1024,0))
if __name__=="__main__":
    test="test" in A; rows=[]
    for k in A:
        if k not in VIEW: continue
        fw,W,mid,px,lean=VIEW[k]; n=4 if test else 16
        F=[draw(px,fw,(0,1,0),mid,W,0,u=.03+.94*(i+(.4 if test else 0))/n,hit=1 if k=="gustBurst" else 3) for i in range(n)] if k.endswith("Burst") else [draw(px,fw,(-1,0,0),mid,W,lean,u=float(k=="gustFront"),cyc=i/n,hit=2*k.startswith("orb")) for i in range(n)]
        C,Al=zip(*[w.paint(a) for a in F]); Al=w.soft("Burst" if k.endswith("Burst") else k,Al)
        if test: rows.append(np.hstack([cv2.resize(w.over(c,a,b),(420,420),interpolation=cv2.INTER_AREA) for b in (w.SKY,w.SOIL) for c,a in list(zip(C,Al))[:3]]))
        else:
            w.save(k,C,Al); s=[w.over(c,a,w.SKY if (i//4+i)%2 else w.SOIL) for i,(c,a) in enumerate(zip(C,Al))]; cv2.imwrite(f"{w.OUT}\\{k}.jpg",(cv2.resize(w.grid(s),(1200,1200),interpolation=cv2.INTER_AREA)*255).astype(np.uint8)[...,::-1])
    if test: cv2.imwrite(w.OUT+r"\gust_test.jpg",(np.vstack(rows)*255).astype(np.uint8)[...,::-1])
