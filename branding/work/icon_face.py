"""blender -b --python icon_face.py -- icon_face   game icon v2: masked shinobi, the riven K worn on the headband"""
import sys,os;sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from brand3d import *
import brand3d as B
Z0,Z1,R0=3.78,5.24,.66
def facemat():
    m=bpy.data.materials.new('face');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(B.WB+'/maps/face_c.png');i.extension='EXTEND';u=t.nodes.new('ShaderNodeUVMap');t.links.new(u.outputs[0],i.inputs[0]);t.links.new(i.outputs[0],b.inputs['Base Color'])
    e=t.nodes.new('ShaderNodeTexImage');e.image=bpy.data.images.load(B.WB+'/maps/face_e.png');e.extension='EXTEND';t.links.new(u.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.3;b.inputs['Roughness'].default_value=.55;b.inputs['Subsurface Weight'].default_value=.08;b.inputs['Subsurface Radius'].default_value=(.08,.03,.02);return m
def around(z,v,an,r,mat,uv,name,th=.03):
    o=uvgrid(np.stack([r*np.sin(an),-r*np.cos(an),z],-1),*uv,mat,name);mod(o,'SOLIDIFY',thickness=th,offset=0);return o
FACEPOSE=[None]
def face(tint):
    figure((0,0,0),0,FACEPOSE[0],mark=False,tint=tint)
    for o in [q for q in bpy.data.objects if q.type=='MESH' and q.data.materials and q.data.materials[0] and q.data.materials[0].name.startswith('wrap')]:bpy.data.objects.remove(o)
    # head: rounded block, face painted through UVs
    nu,nv=360,220;an,v=np.meshgrid(np.linspace(-np.pi,np.pi,nu),np.linspace(0,1,nv));e=np.clip(np.minimum(v,1-v)/.16,0,1);r=R0*(1-.42*(1-e)**2.4);z=Z0+(Z1-Z0)*v
    uvgrid(np.stack([r*np.sin(an),-r*np.cos(an),z],-1),an/np.pi+.5,v,facemat(),'head')
    # mask, pulled over the nose
    cl=uvcloth('mask','hang',bump=.028,scale=(.09,.08),tint=(.50,.56,.68));an,v=np.meshgrid(np.linspace(-2.5,2.5,420),np.linspace(0,1,150));nose=np.exp(-(an/.17)**2);top=4.27+.13*np.exp(-(an/.34)**2)-.03*np.abs(an)
    z=3.66+(top-3.66)*v;fold=vnoise(an*1.6+v*1.1,v*2.6-an*.5,.42,31)*.030+vnoise(an*3.5,v*5+an,.35,32)*.010
    rr=.700+fold+.085*nose*np.clip((v-.45)/.5,0,1)-.03*(1-v)
    around(z,v,an,rr,cl,(an*.8+2.2,v*1.1),'mask')
    # rolled top edge of the mask
    a=np.linspace(-2.5,2.5,300);t=np.linspace(0,2*np.pi,20);A,T=np.meshgrid(a,t);tz=np.interp(A,an[0],top[0]);ro=.715+.085*np.exp(-(A/.17)**2);q=.026;uvgrid(np.stack([(ro+q*np.cos(T))*np.sin(A),-(ro+q*np.cos(T))*np.cos(A),tz+q*np.sin(T)],-1),A*.8+2.2,T*.04,cl,'roll')
    # headband in dried red, then the riven plate riveted on it
    rb=uvcloth('redband','hang',bump=.03,scale=(.10,.085),tint=(3.6,.30,.24));an,v=np.meshgrid(np.linspace(-2.6,2.6,360),np.linspace(-1,1,70));rr=.705+vnoise(an*1.2,v*1.6+an*.6,.35,6)*.028
    around(4.90+v*.235+.02*np.sin(an*3),v,an,rr,rb,(an*.8+2.2,v*.33+.5),'redband')
    for o in markplate(vox=.011,spread=.35,rust=.45):
        def fn(q,S=.335,R_=.735):
            x,y,z=q[:,0]*S*1.12,q[:,1]*S,q[:,2]*S;a=x/R_;return np.stack([(R_+z)*np.sin(a),-(R_+z)*np.cos(a),4.93+y],-1)
        warp(o,fn)
def icon_face():
    sc=reset(int(os.environ.get('SPP','260')),exp=.55);sc.render.film_transparent=False
    SC['world'](((.012,.016,.024),(.030,.042,.062)),1.);m=SC['mats'](False);face((.42,.47,.56))
    bokehs(m,((-3.1,13,7.4),(3.4,15,6.6),(2.2,20,9.3),(-4.9,20,5.2),(4.9,22,4.2)),1.)
    area((-4,-6,8.2),(0,0,4.6),760,2.2,2.2,(.66,.80,1));area((0,7,9),(0,0,4.6),2600,8,2,(.42,.62,.95));area((3.3,-3.2,4.6),(.2,-.6,4.6),120,1.2,1.4,(1,.47,.17));area((4.6,.4,4.3),(0,-.1,4.6),820,1.,1.8,(1,.42,.12));area((-.6,-7,4.6),(0,-.6,4.55),70,1.4,1.0,(.80,.89,1))
    SC['camera']((.55,-9.2,4.52),(.0,0,4.67),158,8.5,.9,(1024,1024));final(os.environ.get('OUT','icon_face'))
def hero():
    sc=reset(int(os.environ.get('SPP','140')),exp=.5);sc.render.film_transparent=True;SC['world'](((.020,.026,.040),(.05,.05,.06)),1.)
    FACEPOSE[0]={'RA':(-52,0,6),'LA':(-14,0,-6),'LL':(10,0,0),'RL':(-10,0,0)};face((.42,.47,.56));katana(Matrix.Identity(4),-52,-1,60)
    area((5,-4,7),(0,0,4),620,2.4,2.4,(1,.52,.22));area((-6,-3,6.5),(0,0,3.8),420,2.4,2.4,(1,.50,.22));area((-3,-8,7),(0,0,4.2),240,3,3,(.66,.80,1));area((0,8,9),(0,0,4),2600,9,3,(.42,.60,.98));area((6,3,5),(0,0,4),900,1.4,3,(1,.42,.14));area((-6,3,5),(0,0,4),700,1.4,3,(1,.42,.14))
    SC['camera']((1.0,-13.5,2.6),(0,0,3.75),62,None,8,(1500,1500));final('hero')
if __name__=='__main__':
    for n in sys.argv[sys.argv.index('--')+1:]:globals()[n]()
