# Kurai painted skies. Headless:
#   blender.exe -b --factory-startup --python sky_paint.py -- <mood> <face px> <out dir> [view]
# Clouds are clusters of round puffs, ray-marched per direction, so the six cube faces always join.
# "view" renders one wide test view instead of the six faces.
import bpy, gpu, sys, os, math, random, json
import numpy as np
from gpu_extras.batch import batch_for_shader
from mathutils import Matrix

a = sys.argv[sys.argv.index("--") + 1:]
MOOD, PX, OUT = a[0], int(a[1]), a[2]
VIEW = len(a) > 3 and a[3] == "view"
HERE = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(HERE, "moods.json")))[MOOD]
os.makedirs(OUT, exist_ok=True)
gpu.init()

# ---------- cloud layout: units are "sky units", viewer at the origin ----------
rnd = random.Random(int(os.environ.get("SKY_SEED", M["seed"])))
puffs, clusters = [], []

def cluster(az, dist, base, width, height, n, fat=1.0):
    """One cumulus: flat base, puffs piled up towards the middle, small ones on the crown."""
    ca, sa = math.cos(az), math.sin(az)
    side, first = (-sa, ca), len(puffs)
    peaks = [(rnd.uniform(-0.55, 0.55), rnd.uniform(0.55, 1.0)) for _ in range(3)]
    peaks[0] = (rnd.uniform(-0.25, 0.25), 1.0)
    for i in range(n):
        u = rnd.uniform(-1, 1)
        top = max(h * math.exp(-((u - p) / 0.33) ** 2) for p, h in peaks)
        top = max(top, 0.22 * (1 - abs(u) ** 3))
        v = rnd.random() ** 0.8 * top
        r = fat * width * (0.13 + 0.15 * (1 - v)) * rnd.uniform(0.75, 1.2) * (1 - 0.50 * abs(u))
        d = rnd.uniform(-0.30, 0.30) * width * (1 - 0.6 * v)
        x = ca * (dist + d) + side[0] * u * width
        z = sa * (dist + d) + side[1] * u * width
        puffs.append((x, base + r * 0.55 + v * height, z, r))
    body = puffs[first:]
    for i in range(int(n * 1.3)):
        px_, py_, pz_, pr = rnd.choice(body)
        th, up = rnd.uniform(0, 2 * math.pi), rnd.uniform(0.05, 1.0)
        k = math.sqrt(1 - up * up); r = pr * rnd.uniform(0.28, 0.55)
        puffs.append((px_ + pr * .85 * k * math.cos(th), py_ + pr * .85 * up, pz_ + pr * .85 * k * math.sin(th), r))
    ps = puffs[first:]
    c = [sum(p[k] for p in ps) / len(ps) for k in range(3)]
    R = max(math.dist(c, p[:3]) + p[3] * 1.35 for p in ps)
    clusters.append((c, R, first, len(ps), base))

for g in M["groups"]:
    for i in range(g["count"]):
        az = 2 * math.pi * (i + rnd.uniform(-0.3, 0.3)) / g["count"] + math.radians(g.get("turn", 0))
        s = rnd.uniform(*g["scale"])
        cluster(az, rnd.uniform(*g["dist"]), rnd.uniform(*g["base"]), g["width"] * s, g["height"] * s * rnd.uniform(0.7, 1.2), g["puffs"], g.get("fat", 1.0))
clusters.sort(key=lambda c: math.dist(c[0], (0, 0, 0)))
print("clusters", len(clusters), "puffs", len(puffs))

def tex(rows):
    d = np.array(rows, np.float32).reshape(-1)
    return gpu.types.GPUTexture((len(rows), 1), format="RGBA32F", data=gpu.types.Buffer("FLOAT", len(d), d))
puff_tex = tex(puffs)
cl_tex = tex([(*c[0], c[1]) for c in clusters])
ci_tex = tex([(c[2], c[3], c[4], 0) for c in clusters])

FRAG = """
float h13(vec3 p){p=fract(p*0.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
vec3 h33(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.xxy+p.yxx)*p.zyx);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(mix(h13(i),h13(i+vec3(1,0,0)),f.x),mix(h13(i+vec3(0,1,0)),h13(i+vec3(1,1,0)),f.x),f.y),
            mix(mix(h13(i+vec3(0,0,1)),h13(i+vec3(1,0,1)),f.x),mix(h13(i+vec3(0,1,1)),h13(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*vn(p);p=p*2.03+7.1;a*=.5;}return s;}
float wor(vec3 p){vec3 i=floor(p),f=fract(p);float d=9.;
 for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)for(int z=-1;z<=1;z++){vec3 g=vec3(x,y,z);vec3 r=g+h33(i+g)-f;d=min(d,dot(r,r));}
 return sqrt(d);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
// signed distance to the cloud (negative inside), scaled by puff size; bumps grow like cauliflower
float cloud(vec3 p,int first,int n,float base,float R,int det){
 vec3 q=p+(vec3(vn(p*3./R),vn(p*3./R+9.),vn(p*3./R+17.))-.5)*R*.16;
 float d=1e9;
 for(int i=0;i<n;i++){vec4 s=texelFetch(puffTex,ivec2(first+i,0),0);d=smin(d,length(q-s.xyz)-s.w,R*.05);}
 d=max(d,(base-p.y)*.8+(vn(p*5./R)-.5)*R*.10);
 if(d>R*.16) return d-R*.08;
 float f=4.6/R;
 d+=(wor(q*f)-.45)*R*.105;
 d+=(wor(q*f*2.3+3.)-.45)*R*.046;
 if(det>0){ d+=(wor(q*f*5.1+5.)-.45)*R*.020; d+=(fbm(q*f*6.)-.5)*R*edgeSoft; }
 return d;}
vec3 bg(vec3 d){
 float y=d.y;
 vec3 c=mix(cHor,cMid,smoothstep(0.,.26,y));
 c=mix(c,cTop,smoothstep(.16,.95,y));
 c=mix(c,cLow,smoothstep(0.,-.22,y));
 return c;}
void main(){
 vec2 q=(uv*tileScale+tileOff)*2.-1.;
 vec3 rd=normalize(axF+axR*q.x*tanx+axU*q.y*tany);
 vec3 col=bg(rd);
 // high thin brushed streaks
 if(rd.y>.02&&wispAmt>0.){
  vec2 w=rd.xz/(rd.y+.22);
  float ca=.82,sa=.57; w=vec2(ca*w.x+sa*w.y,-sa*w.x+ca*w.y);
  vec2 wp=w+vec2(fbm(vec3(w*.9,2.)),fbm(vec3(w*.9,8.)))*1.1;
  float s=fbm(vec3(wp.x*.75,wp.y*3.2,4.));
  float m=smoothstep(.42,.72,fbm(vec3(w*.55,20.)));
  float k=smoothstep(.47,.80,s)*m*smoothstep(.10,.38,rd.y);
  col=mix(col,cWisp,k*wispAmt);
 }
 float T=1.;vec3 acc=vec3(0.);
 for(int c=0;c<nCl;c++){
  if(T<.02)break;
  vec4 B=texelFetch(clTex,ivec2(c,0),0);vec4 I=texelFetch(ciTex,ivec2(c,0),0);
  float b=dot(rd,B.xyz);float h=b*b-dot(B.xyz,B.xyz)+B.w*B.w;
  if(h<0.||b<0.)continue;
  // light per cloud: from above, over the viewer's shoulder (sun = side, up, towards the viewer)
  vec3 hd=normalize(vec3(B.x,0.,B.z));vec3 L=normalize(vec3(-hd.z,0.,hd.x)*sun.x+vec3(0,sun.y,0)-hd*sun.z);
  h=sqrt(h);float t=max(b-h,.01),te=b+h;float R=B.w;
  t+=R*.012*h13(vec3(gl_FragCoord.xy,float(c)));
  float hz=1.-exp(-max(length(B.xyz)-hazeStart,0.)*hazeAmt);
  float ca=0.;vec3 cc=vec3(0.);float ct=1.;
  for(int i=0;i<150;i++){
   if(t>te||ct<.02)break;
   vec3 p=rd*t;
   float d=cloud(p,int(I.x),int(I.y),I.z,R,1);
   if(d>0.){t+=max(d*.75,R*.007);continue;}
   float st=R*.012;
   float dens=clamp(-d/(R*fringe*(1.+1.4*step(R,3.4))),0.,1.);
   dens*=smoothstep(0.,1.,dens)*.75+.25; float al=1.-exp(-dens*st*density/R);
   float od=0.;float ls=R*.035,lt=ls;
   for(int j=0;j<6;j++){float e=cloud(p+L*lt,int(I.x),int(I.y),I.z,R,0);od+=clamp(-e/(R*.05),0.,1.)*ls;lt+=ls;ls*=1.45;}
   float li=exp(-od*lightK/R);
   float hh=clamp((p.y-I.z)/(R*1.15),0.,1.);
   float occ=clamp(cloud(p+vec3(0,R*.035,0),int(I.x),int(I.y),I.z,R,1)/(R*.035)*.5+.5,0.,1.);
   float fill=clamp(cloud(p+normalize(vec3(-L.x,.55,-L.z))*R*.10,int(I.x),int(I.y),I.z,R,0)/(R*.10)*.5+.5,0.,1.); float k=clamp(li*.56+occ*.40+fill*.24+hh*.18-.17,0.,1.);
   vec3 s=mix(cShade,cHalf,smoothstep(.04,.44,k));
   s=mix(s,cLit,smoothstep(.44,.80,k));
   s=mix(s,cShade,(1.-smoothstep(0.,.30,hh))*.35*(1.-li));
   cc+=ct*al*s;ct*=1.-al;t+=st;
  }
  ca=1.-ct;
  if(ca>.002){
   vec3 s=cc/ca;
   s=mix(s,mix(bg(rd),cHor,.35),hz);
   acc+=T*ca*s;T*=1.-ca;
  }
 }
 col=acc+T*col;
 col=mix(col,mix(cHor,cLow,smoothstep(0.,-.22,rd.y)),1.-smoothstep(-.02,sinkTop,rd.y));
 fragColor=vec4(col,1.);
}
"""
info = gpu.types.GPUShaderCreateInfo()
# push constants are limited to 128 bytes: the rest is written into the source as constants
v3 = lambda c: "vec3(%f,%f,%f)" % tuple(c)
hexc = lambda s: [int(s[i:i + 2], 16) / 255 for i in (1, 3, 5)]
defs = "".join("#define %s %s\n" % (k, v3(hexc(v))) for k, v in M["colors"].items())
defs += "#define sun %s\n#define nCl %d\n" % (v3(M["sun"]), len(clusters))
for k in ("wispAmt", "hazeStart", "hazeAmt", "density", "lightK", "sinkTop", "edgeSoft", "fringe"):
    defs += "#define %s %f\n" % (k, M[k])
for t, n in (("VEC3", "axF"), ("VEC3", "axR"), ("VEC3", "axU"), ("VEC2", "tileOff"), ("FLOAT", "tileScale"), ("FLOAT", "tanx"), ("FLOAT", "tany")):
    info.push_constant(t, n)
for i, n in enumerate(("puffTex", "clTex", "ciTex")):
    info.sampler(i, "FLOAT_2D", n)
info.vertex_in(0, "VEC2", "pos")
io = gpu.types.GPUStageInterfaceInfo("sky_io"); io.smooth("VEC2", "uv")
info.vertex_out(io); info.fragment_out(0, "VEC4", "fragColor")
info.vertex_source("void main(){uv=pos*.5+.5;gl_Position=vec4(pos,0.,1.);}")
info.fragment_source(defs + FRAG)
sh = gpu.shader.create_from_info(info)
quad = batch_for_shader(sh, "TRI_FAN", {"pos": [(-1, -1), (1, -1), (1, 1), (-1, 1)]})

TILE = 96
off = gpu.types.GPUOffScreen(TILE, TILE, format="RGBA32F")
def render(F, R, U, w, h, tanx, tany):
    n = max(w, h); out = np.zeros((h, w, 3), np.float32)
    for y in range(0, h, TILE):
        for x in range(0, w, TILE):
            with off.bind():
                fb = gpu.state.active_framebuffer_get()
                sh.bind()
                for k, v in (("axF", F), ("axR", R), ("axU", U)): sh.uniform_float(k, v)
                sh.uniform_float("tileScale", TILE / n); sh.uniform_float("tileOff", (x / n, y / n))
                sh.uniform_float("tanx", tanx * n / w); sh.uniform_float("tany", tany * n / h)
                # shift so that the tile grid starts at the left/bottom of a non-square picture
                sh.uniform_sampler("puffTex", puff_tex); sh.uniform_sampler("clTex", cl_tex); sh.uniform_sampler("ciTex", ci_tex)
                quad.draw(sh)
                b = fb.read_color(0, 0, TILE, TILE, 4, 0, "FLOAT")
            b.dimensions = TILE * TILE * 4
            px = np.array(b, np.float32).reshape(TILE, TILE, 4)[..., :3]
            hh, ww = min(TILE, h - y), min(TILE, w - x)
            out[y:y + hh, x:x + ww] = px[:hh, :ww]
    return out[::-1]   # top row first

if VIEW:
    yaw, pitch = math.radians(float(a[4]) if len(a) > 4 else 0), math.radians(float(a[5]) if len(a) > 5 else 14)
    S = PX; F = (math.sin(yaw) * math.cos(pitch), math.sin(pitch), -math.cos(yaw) * math.cos(pitch))
    R = (math.cos(yaw), 0, math.sin(yaw))
    U = (R[1] * F[2] - R[2] * F[1], R[2] * F[0] - R[0] * F[2], R[0] * F[1] - R[1] * F[0])
    np.save(os.path.join(OUT, "view.npy"), render(F, R, U, S, S, 0.95, 0.95))
else:
    # padded a little past 90 degrees, so the paint filter sees the neighbour's pixels at the seam
    PAD = PX // 16; W = PX + 2 * PAD; t = W / PX
    FACES = {"nz": ((0, 0, -1), (1, 0, 0), (0, 1, 0)), "pz": ((0, 0, 1), (-1, 0, 0), (0, 1, 0)),
             "px": ((1, 0, 0), (0, 0, 1), (0, 1, 0)), "nx": ((-1, 0, 0), (0, 0, -1), (0, 1, 0)),
             "py": ((0, 1, 0), (1, 0, 0), (0, 0, 1)), "ny": ((0, -1, 0), (1, 0, 0), (0, 0, -1))}
    for k, (F, R, U) in FACES.items():
        np.save(os.path.join(OUT, k + ".npy"), render(F, R, U, W, W, t, t)); print("face", k, flush=True)
print("DONE")
