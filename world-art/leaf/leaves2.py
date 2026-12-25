"""New crowns (2026-12-22): round leaf clumps instead of flat cushions, trunks untouched.
python leaves2.py tex                      -> tex/leaf_color.png is NOT touched, writes tex/leaf2_color.png
gentle_blender leaves2.py prev|export      -> chk_leaves_*.jpg / leaves2.glb + pos_leaves2.json"""
import sys,os,math,random,json
D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_)
def tex():
    import numpy as np
    from PIL import Image,ImageDraw,ImageFilter
    R=random.Random(21); S=2048; can=Image.new('RGBA',(S,S),(0,0,0,0)); NL=5
    def one(d,x,y,a,l,lit,hue):
        w=l*R.uniform(.25,.33); b=(70+36*hue,108+16*hue,44-4*hue) if R.random()>.06 else (142,124,52); c=[max(0,min(255,int(v*lit*R.uniform(.88,1.14)))) for v in b]; dx,dy=math.cos(a),math.sin(a); bend=R.uniform(-.16,.16)
        P=lambda u,s:(x+dx*l*u-dy*(w*s+l*bend*u*u),y+dy*l*u+dx*(w*s+l*bend*u*u)); pr=[(0,.05),(.08,.40),(.2,.82),(.36,1),(.54,.88),(.72,.56),(.87,.24),(1,0)]; mid=[P(u/8,0) for u in range(9)]
        d.polygon([P(u,s) for u,s in pr]+mid[::-1],fill=tuple(c)+(255,)); d.polygon([P(u,-s) for u,s in pr]+mid[::-1],fill=tuple(int(v*.74) for v in c)+(255,)); d.line(mid,fill=tuple(min(255,int(v*1.35)) for v in c)+(255,),width=5)
        for u in(.2,.36,.52,.68): d.line([P(u,0),P(u+.17,.74*(1-u*.75))],fill=tuple(min(255,int(v*1.17)) for v in c)+(255,),width=3); d.line([P(u,0),P(u+.17,-.74*(1-u*.75))],fill=tuple(int(v*.9) for v in c)+(255,),width=3)
    for lay in range(NL):
        L=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(L); lit=.50+.17*lay; q=[]
        # seven sprays per layer from an off-centre fork: ragged, open edge, no rosette
        for t in range(11):
            a0=t*2*math.pi/11+lay*.55+R.uniform(-.2,.2); sx,sy=S/2+R.uniform(-190,190),S/2+R.uniform(-190,190); sq=1/max(abs(math.cos(a0)),abs(math.sin(a0)))**.75; L_=S*.49*sq*R.uniform(.80,1.0)*(1-.075*lay); cur=R.uniform(-.55,.55); p=(sx,sy); n=9
            for i in range(1,n+1):
                u=i/n; a=a0+cur*u; x=sx+math.cos(a)*L_*u*.86; y=sy+math.sin(a)*L_*u*.86; d.line([p,(x,y)],fill=(int(84*lit),int(66*lit),int(46*lit),255),width=int(13*(1-u)+4)); p=(x,y)
                for sd in(-1,1): q.append((x,y,a+sd*R.uniform(.45,1.05),R.uniform(135,190)*(1-.18*u),lit*(.80+.26*u),R.random()))
            q.append((x,y,a,R.uniform(170,220),lit*1.06,R.random()))
        R.shuffle(q)
        for z in q:
            m=16; x,y=z[0]+math.cos(z[2])*z[3],z[1]+math.sin(z[2])*z[3]
            if m<x<S-m and m<y<S-m: one(d,*z)
        if lay:
            sh=L.split()[3].filter(ImageFilter.GaussianBlur(20)); al=np.asarray(can.split()[3]).astype(float)/255*np.asarray(sh).astype(float)*.62; keep=can.split()[3]; can=Image.composite(Image.new('RGBA',(S,S),(9,16,8,255)),can,Image.fromarray(al.astype('uint8'))); can.putalpha(keep)
        can.alpha_composite(L)
    a=np.asarray(can.resize((1024,1024),Image.LANCZOS)).astype(float); al=a[...,3:]/255; hard=np.where(al>.42,1.,al*1.2)
    # colour bleeds past the edge so small sizes do not get a dark rim
    pm=np.asarray(can.convert('RGBa').resize((1024,1024),Image.LANCZOS)).astype(float); from scipy.ndimage import gaussian_filter as G; num=np.stack([G(pm[...,i],12) for i in range(3)],-1); den=G(al[...,0],12)[...,None]+1e-4; rgb=np.where(al>.5,a[...,:3],num/den); lum=(rgb*(al>.5)).sum((0,1))/(al>.5).sum(); print('mean',lum,'cover',float((al>.5).mean()))
    Image.fromarray(np.concatenate([rgb.clip(0,255),hard*255],-1).clip(0,255).astype('uint8')).save(D_+'/tex/leaf2_color.png')
if 'tex' in sys.argv: tex(); sys.exit()
import env,forest,heroes
from forest import *
TWO='two' in sys.argv  # cards are single; Studio shows both sides with MeshPart.DoubleSided, half the triangles
OLD=env.pad; Q=random.Random(5); u_=Q.uniform
def pad(k,c,rx,ry,rz,n,size,core=True,tone=1.0):
    OLD(Kit('burn'),c,rx,ry,rz,n,size,core,tone)   # uses up the same random numbers, so trunks and branches stay as they are in the game
    c=V(c); s0=size*.80*(.86 if size>12 else .92 if size>8 else 1.0); hz=max(rz*.95,min(rx,ry)*.34); B=[]
    if core and rx>4:
        m=5 if rx<9 else 6 if rx<18 else 7; B.append((c+V((0,0,hz*.22)),rx*.62,ry*.62,hz*1.0)); o=u_(0,6)
        for i in range(m): a=o+2*math.pi*i/m+u_(-.22,.22); g=u_(.34,.47); f=1-g*.92; B.append((c+V((math.cos(a)*rx*f,math.sin(a)*ry*f,hz*u_(-.30,.16))),rx*g,ry*g,hz*u_(.60,.82)))
    else: B.append((c,rx*.92,ry*.92,hz*.95))
    inside=lambda p,j: any(i!=j and ((p.x-b.x)/x)**2+((p.y-b.y)/y)**2+((p.z-b.z)/z)**2<.62 for i,(b,x,y,z) in enumerate(B))
    top=max(b.z+z for b,_,_,z in B); bot=min(b.z-z for b,_,_,z in B); H=max(.1,top-bot)
    for j,(b,x,y,z) in enumerate(B):
        # inner mass, only ever seen between the leaves
        sg,rg=7,4; w=[[b+V((x*.60*math.sin(math.pi*i/rg)*math.cos(2*math.pi*(g+.5*(i%2))/sg),y*.60*math.sin(math.pi*i/rg)*math.sin(2*math.pi*(g+.5*(i%2))/sg),z*.54*math.cos(math.pi*i/rg))) for g in range(sg)] for i in range(rg+1)]
        for i in range(rg):
            for g in range(sg):
                q=[w[i][g],w[i+1][g],w[i+1][(g+1)%sg],w[i][(g+1)%sg]]; q=q[:3] if i==0 else [q[0],q[1],q[3]] if i==rg-1 else q; g0=u_(0,.05); k.leafq(q,[(.46+g0,.46),(.52+g0,.46),(.52+g0,.52),(.46+g0,.52)][:len(q)],[tone*(.40+.18*(v.z-bot)/H) for v in q],[(v-b)+V((0,0,.4)) for v in q])
        area=4*math.pi*((x*y)**.8+2*((x+y)/2*z)**.8)/3; area=area**1.0 if x<6 else area*1.45; N=max(12,int(area*2.05/(s0*s0)))
        for i in range(N):
            t=(i+.5)/N; cz=1-2*t; r=math.sqrt(max(0,1-cz*cz)); a=i*2.39996+u_(-.35,.35); e=V((r*math.cos(a),r*math.sin(a),cz)); p=b+V((e.x*x,e.y*y,e.z*z))*u_(.80,.98)
            if inside(p,j) or (cz<-.55 and i%2): continue
            nr=V((e.x/x,e.y/y,e.z/z)).normalized(); ov=V(((p.x-c.x)/rx,(p.y-c.y)/ry,(p.z-c.z)/hz*.8)); nn_=nr*.75+ov.normalized()*.55+V((0,0,.38))
            # half the cards lie on the clump, half stand out of it, so edges show leaves and never thin streaks
            if i%5<3: f=(nr+V((u_(-.6,.6),u_(-.6,.6),u_(-.4,.5)))).normalized()
            else: h=nr.cross(V((u_(-1,1),u_(-1,1),u_(-1,1)))).normalized(); f=(h+nr*u_(-.25,.35)).normalized()
            ax=f.cross(V((0,0,1)) if abs(f.z)<.95 else V((1,0,0))).normalized(); ay=f.cross(ax); th=u_(0,6.28); ax,ay=ax*math.cos(th)+ay*math.sin(th),ay*math.cos(th)-ax*math.sin(th); s=s0*u_(.82,1.22)/2
            q=[p-ax*s-ay*s,p+ax*s-ay*s,p+ax*s+ay*s,p-ax*s+ay*s]; uv=[(0,0),(1,0),(1,1),(0,1)]; j_=u_(-.07,.07); cc=[tone*max(.46,min(1.12,.60+.40*(v.z-bot)/H+.14*nr.z+j_)) for v in q]; nn=[(nn_.normalized()*1.7+(v-b).normalized()*.4) for v in q]
            k.leafq(q,uv,cc,nn); TWO and k.leafq(q[::-1],uv[::-1],cc[::-1],nn[::-1])
env.pad=forest.pad=heroes.pad=pad
FN=dict(tree_a=env.tree_a,tree_b=env.tree_b,tree_c=env.tree_c,bush=env.bush,landmark=env.landmark,shrub=heroes.shrub,giant_a=forest.giant_a,giant_b=forest.giant_b,giant_c=forest.giant_c,giant_d=forest.giant_d,jumper=forest.jumper,jumper_b=forest.jumper_b,jumper_c=forest.jumper_c)
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
bpy.ops.wm.read_factory_settings(use_empty=True); M=heroes.mats3()
for m in('reed','reedhead','cap','branch1','branch2','branch3'): M[m]=M['bark'] if m!='bark' else M[m]
im=bpy.data.images.load(D_+'/tex/leaf2_color.png'); nt=M['leaf'].node_tree
for n in nt.nodes:
    if n.type=='TEX_IMAGE': n.image=im
M['leaf'].surface_render_method='DITHERED'; M['leaf'].use_backface_culling=TWO
nt=M['leaf'].node_tree; bs=nt.nodes['Principled BSDF']
want=[x for x in a if x in FN] or list(FN); R={}; pos={}
for n in want:
    random.seed(sum(map(ord,n))); Q.seed(sum(map(ord,n))+7); c=bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c); R[n]=FN[n]().build(M,c,75)
    if n.startswith(('giant','jumper')):
        f=lambda z: 6.5*(lambda t:t*t*(3-2*t))(min(1,max(0,z/7.5)))
        for o in R[n]:
            for v in o.data.vertices: v.co.z+=f(v.co.z)
    t=tris(R[n]); print('TRI',n,{q.split('__')[1]:v for q,v in t.items()})
    for o in R[n]:
        v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]; pos[o.name]=[round(x,3) for x in(c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
if 'export' in a:
    P={k:v for k,v in pos.items() if k.endswith(('__leaf','__bark'))}; json.dump(P,open(D_+'/pos_leaves2.json','w')); print('POS',json.dumps(P)); export([o for n in want for o in R[n] if o.name.endswith('__leaf')],D_+'/leaves2.glb',False)
else:
    # show vertex shade in the preview as Roblox does
    l=bs.inputs['Base Color'].links[0].from_socket; vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Col'; y=nt.nodes.new('ShaderNodeMix'); y.data_type='RGBA'; y.blend_type='MULTIPLY'; y.inputs[0].default_value=1; nt.links.new(l,y.inputs[6]); nt.links.new(vc.outputs[0],y.inputs[7]); nt.links.new(y.outputs[2],bs.inputs['Base Color'])
    xs={}; x=0
    for n in want: w=max(pos[o.name][3] for o in R[n]); x+=w/2; xs[n]=x; [setattr(o,'location',(x,0,0)) for o in R[n]]; x+=w/2+4
    h=max(pos[o.name][1]+pos[o.name][4]/2 for n in want for o in R[n]); d=max(x*.95,h*1.9); preview(D_+'/chk_leaves_side.jpg',(x/2-d*.2,-d,h*.45),(x/2,0,h*.47),32); preview(D_+'/chk_leaves_under.jpg',(xs[want[0]]+16,-34,6),(xs[want[0]],0,h*.55),24)
