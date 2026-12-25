# the look on top of the source (read by ww_src.py): softer foam bands, a tail that tears into strands, a real splash instead of the source's fence
def cut(a,b,new):
    global f; i=f.index(a); j=f.index(b,i); f=f[:i]+new+f[j:]
rep("float h(vec2 p)","""uniform float veilK;
float M(vec3 p){vec3 i=floor(p-.5),w=fract(p-.5);w=w*w*w*(w*(w*6.-15.)+10.);return texture(tex,(i+w+1.)/128.).r-.5;}
float S(vec3 p){return M(p)+.5*M(mat3(.00,.8,.60,-.80,.36,-.48,-.60,-.48,.64)*p*2.1+7.7);}
float S3(vec3 p){return S(p)+.27*M(p.zxy*4.3+3.1);}
vec3 ph(float i){return fract(sin(vec3(i*12.9898,i*78.233,i*39.425))*vec3(43758.5453,24634.6345,56445.234));}
float h(vec2 p)""")
# ---- the ball in flight
cut(" float d=r-1.51-.22*n;"," }\n float alpha=","""
 vec3 st=vec3(p.x>0.?1.:.5,1.,1.);
 vec3 s1=vec3(p.x>0.?q.x:q.x*.5,q.yz)*1.25+vec3(u*2.6,0,0),s2=vec3(p.x>0.?q2.x:q2.x*.5,q2.yz)*1.25+vec3((u-L)*2.6,0,0);
 float kn=1./sqrt(mixer*mixer+(1.-mixer)*(1.-mixer));
 float s=(S(s1)*(1.-mixer)+mixer*S(s2))*kn;
 float fine=(S3(s1*3.1)*(1.-mixer)+mixer*S3(s2*3.1))*kn;
 float d=r-1.50-.16*s;
 float phase=3.*a+q.x*(1.15)+4.2*s;
 float froth=sin(phase);
 float nose=smoothstep(.12,.62,rad);
 float tear=smoothstep(1.2,6.4,tail);
 float skin=1.37-.125*tail+(.17*froth*nose+.15*s+.10*fine)*(1.+.25*tail);
 float wave=abs(tube-skin);
 float strand=smoothstep(-.12,.16,froth*mix(.55,.30,smoothstep(.9,3.6,tail))+(.55+.55*smoothstep(1.5,4.5,tail))*fine+.70-1.12*tear);
 float veil=(1.-smoothstep(2.6,6.2,tail+1.6*fine))*.95*smoothstep(1.,1.7,tail);strand=max(strand,veil)*mix(veilK,1.,smoothstep(.2,.8,froth)*.8);float rim=1.-abs(dot(normalize(p),rd));
 float late=smoothstep(.9,3.6,tail),far_=smoothstep(-.25,.35,dot(normalize(vec3(0.,p.yz)),rd));
 float foam=smoothstep(.50,.78,mix(froth,.38*froth+.46+1.1*s,late)+(.62+1.25*late)*fine-.1-.05*late)*nose*(1.-.70*far_*smoothstep(.3,1.2,tail));
 float lace=smoothstep(.02,.16,abs(fine+.10*s));
 den=(d<0.?3.2:0.)+4.6*exp(-wave*36.)*strand;
 col=mix(vec3(.002,.030,.22),vec3(.008,.27,.88),clamp(smoothstep(-.20,.10,d)*.8+.55*pow(rim,2.5)+.15*tear,0.,1.));
 col=mix(col,vec3(.02,.40,.98),.9*(.12+.88*smoothstep(.15,.7,veilK))*smoothstep(.2,2.,tail));
 col+=vec3(2.5)*foam*mix(.35,1.,lace)*exp(-wave*mix(11.,4.5,smoothstep(1.,3.,tail)))+2.1*pow(rim,9.)*smoothstep(-.5,.0,d)*exp(-max(0.,d-.12)*4.);
 col+=vec3(.9,1.25,1.4)*smoothstep(.045,.0,abs(fine))*smoothstep(-.32,-.02,d)*(1.-foam)*.16;
""")
# ---- the splash: glossy tongues of water shoot out of the ball, neck into beads and drops, and fall
rep("float radius=hit==1?1.3+g*6.:7.8;","float radius=hit==1?6.6:7.8;"); rep("hit==1?vec3(0,2.*u,0)","hit==1?vec3(0,.2,0)")
rep("void main(){\nvec3 rd","""
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
const float NJ=15.;
float splash(vec3 p,float u){
 float e=1.-exp(-4.2*u),fall=2.7*u*u;
 vec3 wob=.16*e*vec3(M(p*.9+3.),M(p*.9+31.),M(p*.9-17.))*2.;
 vec3 c=p+wob;float r=length(c);
 float d=length(c-vec3(0,.35*e-fall*.55,0))-1.56*(1.-smoothstep(.0,.62,u))*(1.+.5*e);
 float k=mix(1.5,.30,smoothstep(.05,.60,u));
 for(float j=0.;j<NJ;j++){
  vec3 a=ph(j+11.);float y=1.-2.*(j+.5)/NJ;y=y*.85+.27;float q0=sqrt(max(0.,1.-min(1.,y*y))),an=j*2.39996+a.x*.7;
  vec3 v=normalize(vec3(q0*cos(an),y,q0*sin(an)*.5));
  float far=1.25+e*(.9+3.7*a.y*a.y+.9*max(0.,v.y));
  vec3 b=c;float s0=clamp(dot(c+vec3(0,fall*.6,0),v)/far,0.,1.);b.y+=fall*(.35+.9*s0*(.6+.8*a.z));
  float s=clamp(dot(b,v)/far,.0,1.);float near=e*.75*smoothstep(.1,.7,u);s=max(s,near*(.6+.4*a.z));
  float fat=(.55+.42*a.z)*(1.-.88*smoothstep(.30,1.02,u));
  float rad=fat*mix(1.15,.10,pow(s,.8));
  float neck=smoothstep(.12,.7,u);rad*=1.-neck*(.45+.70*sin(s*far*(2.6+1.6*a.x)+a.y*9.));
  vec3 sd=normalize(cross(v,vec3(.2,.3,1.)));b-=sd*(a.x-.5)*1.7*e*s*s;float dj=length(b-v*far*s)-rad;
  d=smin(d,dj,k);
 }
 for(float j=0.;j<16.;j++){vec3 a1=ph(j+1.),a2=ph(j+71.);float z=a1.x*2.-1.,an=a1.y*6.2832,q0=sqrt(1.-z*z);
  float far=1.+e*(2.4+2.5*a1.z);vec3 at=vec3(q0*cos(an),z*.8+.3,q0*sin(an))*far-vec3(0,(2.4+2.*a2.y)*u*u,0);
  d=min(d,length(p-at)-(.05+.12*a2.x*a2.x)*smoothstep(.05,.2,u)*(1.-smoothstep(.55+.35*a2.z,1.,u)));}
 return d+(.20*S(c*1.25+vec3(0,-u*3.,5.))+.05*S(c*3.4))*smoothstep(1.3,.5,u);
}
void main(){
vec3 rd""")
rep(" vec3 sum=vec3(0);float transmit=1.;" if " vec3 sum=vec3(0);float transmit=1.;" in f else "vec3 sum=vec3(0);float transmit=1.;","""vec3 sum=vec3(0);float transmit=1.;
if(hit==1&&kind==3){
 float t=lo;float d=1.,near=9.;
 for(int i=0;i<220;i++){d=splash(ro+rd*t,u);near=min(near,d);if(d<.003||t>hi)break;t+=max(.004,d*.6);}
 if(d<.02&&t<=hi){vec3 p=ro+rd*t;vec2 h2=vec2(.012,0);
  vec3 nn=normalize(vec3(splash(p+h2.xyy,u)-splash(p-h2.xyy,u),splash(p+h2.yxy,u)-splash(p-h2.yxy,u),splash(p+h2.yyx,u)-splash(p-h2.yyx,u)));
  float deep=0.;for(int i=1;i<9;i++)deep+=clamp(-splash(p+rd*float(i)*.14,u)*5.,0.,1.);deep/=8.;
  float ndv=max(0.,-dot(nn,rd)),fine=S3(p*2.6+vec3(0,u*2.,0)),s=S(p*1.3+vec3(0,u,0));
  vec3 col=mix(vec3(.02,.42,.80),vec3(.002,.085,.30),smoothstep(.05,.9,deep));
  col+=vec3(.0,.12,.2)*max(0.,nn.y);
  float rim=smoothstep(.50,.80,1.-ndv+.22*fine);
  float foam=smoothstep(.16,.34,s+.45*fine+.25*nn.y-.12);
  col=mix(col,vec3(1.9,2.05,2.1),clamp(rim*.9+foam*.8,0.,1.));
  vec3 rf=reflect(rd,nn);col+=vec3(2.2)*pow(max(0.,dot(rf,normalize(vec3(-.35,.8,.5)))),26.);
  col+=vec3(.7,1.,1.1)*smoothstep(.045,.0,abs(fine))*.6;
  float al=mix(.80,1.,max(max(rim,foam),deep));sum=col*al;transmit=1.-al;}
 else{float al=.42*exp(-near*9.)*(1.-smoothstep(.6,1.,u));sum=vec3(1.3,1.7,1.9)*al;transmit=1.-al;}
 color=vec4(sum,1.-transmit);return;}
""")

