"""13 Burning Wheel: the wheel of fire, 16 moments that repeat, from the side and from behind, and the flames that stay on the ground (16 moments, once). Made with the shader of the game's own Fireball v10 (vfx-models/elemental-3d/fire_v10.py), only the shape is new.
python wheel.py [first] : first = only look at one moment. Writes roblox/burning_wheel/side<V>.png, behind<V>.png (4 x 4) and out/wheel_look.jpg"""
import os,sys
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); VER=2; OUT=os.path.join(os.path.dirname(HERE),"roblox","burning_wheel"); os.makedirs(OUT,exist_ok=True)
E=os.path.join(os.path.dirname(os.path.dirname(HERE)),"elemental-3d"); sys.path.insert(0,E); import fire_v10 as f
cv2=f.cv2
FN='''float wf(vec3 q){q=q*vec3(1.05,1.05,1.35);q+=1.2*vec3(N(q*.69),N(q*.69+45.),N(q*.69-32.));return turb(q);}
vec2 rot(vec2 p,float a){return mat2(cos(a),sin(a),-sin(a),cos(a))*p;}
void main(){'''
WH='''if(mode==3){float r=length(p.xy);if(r>4.4||abs(p.z)>2.8)continue;float o=r-1.55,up=max(o,0.),k=.88*o+.10*o*o;
  float n=(wf(vec3(rot(p.xy,6.28318*time-k),p.z)+vec3(31.,7.,3.))+.75*wf(vec3(rot(p.xy,12.56637*time-k*1.3),p.z)+vec3(-9.,22.,14.)))/1.25;
  float e=o>0.?o*mix(.36,.92,smoothstep(-1.,1.,p.x/max(r,.01))):-o*1.25;
  float flow=.52-length(vec2(e,p.z*(.58+.22*up)))+n*(.60+.42*up);
  heat=max(0.,flow*1.75+.02+abs(n)*.21)*(1.-smoothstep(3.2,4.2,r))*smoothstep(-2.0,-1.25,p.y+.7*n);
 }else if(mode==4){if(p.y<-.1||p.y>4.2)continue;float u=time,y=max(p.y,0.);vec3 q=vec3(p.x*1.25,(p.y-u*4.2)*.62,p.z*1.25)+vec3(5.,40.,-17.);q+=1.1*vec3(N(q*.8),N(q*.8+19.),N(q*.8-27.));float n=turb(q);
  float flow=1.10*smoothstep(-.12,.10,u)-length(p.xz*vec2(.40,.70))*(1.+.30*y)-.36*y+n*(1.15+.32*y)-1.38*smoothstep(.10,1.,u);
  heat=max(0.,flow*1.35+abs(n)*.15)*smoothstep(-.02,.30,p.y+.25*n);smoke=.10*max(0.,flow+.45)*smoothstep(.25,.6,u)*(1.-smoothstep(.75,1.,u))*smoothstep(.1,.8,y);
 }else if(mode<2){'''
S=f.FS.replace("void main(){",FN,1).replace("if(mode<2){",WH,1).replace("float span=mode==2?15.:7.4;","float span=mode==2?15.:mode==3?9.5:7.4;"); assert S.count("wf(")>=3 and "9.5" in S
f.P=f.ctx.program(vertex_shader=f.QUAD,fragment_shader=S)
VIEW={"side":((0,-.06,-1),(0,1,0),(-.55,0,0),8.0),"behind":((.94,-.27,-.2),(0,1,0),(-.2,0,0),7.4)}
def one(v,i): fw,up,mid,W=VIEW[v]; return f.finish(f.bloom(f.render(256,256,fw,up,mid,W,i/16,3),90))
def flame(i): return f.finish(f.bloom(f.render(256,256,(0,-.2,-1),(0,1,0),(0,1.75,0),4.8,i/15,4),110))
def look(s,name,bg): im=s[...,:3]*s[...,3:]+np.array(bg)*(1-s[...,3:]); cv2.imwrite(os.path.join(HERE,"out",name),(np.clip(im,0,1)*255)[...,::-1].astype('u1'))
if len(sys.argv)>1: look(np.hstack([one(v,i) for v in VIEW for i in (0,1)]),"wheel_first.jpg",(.42,.36,.30))
else:
    for v in list(VIEW)+["flame"]:
        s=f.grid([flame(i) if v=="flame" else one(v,i) for i in range(16)]); C=f.back(s[...,:3]); cv2.imwrite(os.path.join(OUT,"%s%d.png"%(v,VER)),np.clip(np.dstack([C[...,::-1],s[...,3]])*255,0,255).round().astype('u1')); look(s,"wheel_%s.jpg"%v,(.42,.36,.30)); print(v,s.shape,s[...,3].max())
