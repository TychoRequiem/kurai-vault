"""Runs bake.py / render.py / compose.py on the clothing-3d/wardrobe tree with extra materials. blender -b --python w_bake.py -- bake <atlas> pieces... [shots.json] | -- render shots.json"""
import sys,os
SRC=os.path.dirname(os.path.abspath(__file__));W=os.path.dirname(SRC)+'/wardrobe'
def sub(s,*prs):
    for a,b in prs:
        assert s.count(a)>=1,a[:60];s=s.replace(a,b)
    return s
RT="ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))"
def render(path):
    s=sub(open(SRC+'/render.py').read(),(RT,f"ROOT={os.path.dirname(SRC)!r};WR={W!r}"),("MAN=json.load(open(ROOT+'/models/manifest.json'))","MAN=json.load(open(ROOT+'/models/manifest.json'));M2=json.load(open(WR+'/models/manifest.json'));MAN.update(M2);NEW=set(v['atlas'] for v in M2.values())"),
     ("P=f'{ROOT}/textures/{atlas}'","P=f'{WR if atlas in NEW else ROOT}/textures/{atlas}'"),("load(f'{ROOT}/models/{k}.glb')","load(f'{WR if k in M2 else ROOT}/models/{k}.glb')"),
     ("load(f\"{ROOT}/src/glb/{c['hair']}_hp.glb\")","load(f\"{WR if c['hair'].startswith('w_') else ROOT}/src/glb/{c['hair']}_hp.glb\")"),
     ("bg.inputs[1].default_value=.55","bg.inputs[1].default_value=sh.get('amb',.55)"))
    sys.argv=['x','--',path];exec(compile(s,'render.py','exec'),{'__name__':'r','__file__':SRC+'/render.py'})
def bake(args):
    s=open(SRC+'/bake.py').read()
    s=s[:s.index("# ---- same queue slot")]
    s=sub(s,(RT,f"ROOT={W!r}"),("MATC={}\n","""MATC={}
_k={'lin_T':((.74,.74,.74),.9,0,'gauze',.5),'deep_T':((.27,.27,.27),.86,0,'twill',.8),'stripe_T':((.70,.70,.70),.88,0,'twill',.5),'check_T':((.70,.70,.70),.88,0,'twill',.5),'loz_T':((.62,.62,.62),.62,0,'twill',.5),'quilt_T':((.68,.68,.68),.8,0,'twill',.8),
'fur_T':((.74,.74,.74),.95,0,'fur',.6),'fur':((.52,.42,.30),.95,0,'fur',.6),'straw_T':((.74,.74,.74),.85,0,'straw',.5),'reed_T':((.72,.72,.72),.75,0,'reed',.6),'lac_T':((.60,.60,.60),.40,0,'metal',.6),'oil_T':((.60,.60,.60),.42,0,'oil',1.),
'leath_T':((.62,.62,.62),.52,0,'leather',1.),'wood':((.20,.105,.048),.6,0,'wood',.9),'wood_T':((.60,.60,.60),.6,0,'wood',.9),'iron':((.10,.105,.115),.46,.85,'metal',1.2),'linen':((.50,.435,.32),.92,0,'gauze',.5),'redc':((.27,.040,.026),.82,0,'rope',.5),
'indigo':((.045,.065,.125),.88,0,'twill',.6),'bone':((.60,.52,.38),.5,0,'metal',.8),'rope':((.40,.28,.13),.9,0,'rope',.6)}
CL.update(_k)
def _strn(t,geo,sc_):
    v=N(t,'ShaderNodeVectorMath',operation='MULTIPLY');v.inputs[1].default_value=sc_;t.links.new(geo.outputs['Position'],v.inputs[0]);n=N(t,'ShaderNodeTexNoise',i_Scale=1.,i_Detail=4.,i_Roughness=.65);t.links.new(v.outputs[0],n.inputs['Vector'])
    return math_(t,'MINIMUM',math_(t,'MAXIMUM',math_(t,'MULTIPLY',math_(t,'SUBTRACT',n.outputs[0],.32),2.7),0.),1.)
"""),
    ("    else:h=fine;bs=.002","""    elif kind=='straw':h=_strn(t,geo,(38,38,2.2));bs=.020
    elif kind=='fur':h=_strn(t,geo,(58,58,6));bs=.022
    elif kind=='wood':h=_strn(t,geo,(17,17,1.6));bs=.006
    elif kind=='oil':h=math_(t,'ADD',math_(t,'MULTIPLY',fine,.3),math_(t,'MULTIPLY',big,1.4));bs=.012
    elif kind=='reed':
        an=math_(t,'ARCTAN2',Y,X);rd=math_(t,'SQRT',math_(t,'ADD',math_(t,'MULTIPLY',X,X),math_(t,'MULTIPLY',Y,Y)));h=math_(t,'ADD',math_(t,'MULTIPLY',sn_(math_(t,'MULTIPLY',an,56.)),.55),math_(t,'MULTIPLY',sn_(math_(t,'MULTIPLY',rd,k*13)),.45));bs=.012
    else:h=fine;bs=.002"""),
    ("math_(t,'ADD',.90,math_(t,'MULTIPLY',h,.025 if kind in('twill','knit') else .09 if kind in('gauze','rope') else .10))","math_(t,'ADD',{'straw':.42,'fur':.70,'reed':.60,'wood':.62}.get(kind,.90),math_(t,'MULTIPLY',h,.025 if kind in('twill','knit') else .09 if kind in('gauze','rope') else {'straw':.95,'fur':.42,'reed':.55,'wood':.6}.get(kind,.10)))"),
    ("math_(t,'ADD',.70,math_(t,'MULTIPLY',big,.60))","math_(t,'ADD',.44,math_(t,'MULTIPLY',big,1.12))"),("{'NRM':(.5,.5,1,1),'AO':(1,1,1,1)}","{'NRM':(.5,.5,1,1),'AO':(1,1,1,1),'COL':(-1,-1,-1,1),'PRM':(.85,0,1,1)}"),
    ("    vm=N(t,'ShaderNodeVectorMath',operation='SCALE')","""    gr=math_(t,'MINIMUM',math_(t,'MAXIMUM',math_(t,'ADD',math_(t,'MULTIPLY',Z,.62),math_(t,'MULTIPLY',big,.75)),.52),1.);val=math_(t,'MULTIPLY',val,gr)
    st=lambda e,d:math_(t,'SUBTRACT',1.,math_(t,'MULTIPLY',math_(t,'GREATER_THAN',e,d),.52))
    if key=='stripe_T':val=math_(t,'MULTIPLY',val,math_(t,'MULTIPLY',st(sn_(math_(t,'MULTIPLY',U,k*5.5)),.80),st(sn_(math_(t,'ADD',math_(t,'MULTIPLY',U,k*5.5),1.7)),.965)))
    if key=='check_T':val=math_(t,'MULTIPLY',val,math_(t,'MULTIPLY',st(sn_(math_(t,'MULTIPLY',U,k*4.)),.72),st(sn_(math_(t,'MULTIPLY',W,k*4.)),.72)))
    if key=='loz_T':
        a_=sn_(math_(t,'MULTIPLY',math_(t,'ADD',U,W),k*3.2));b_=sn_(math_(t,'MULTIPLY',math_(t,'SUBTRACT',U,W),k*3.2));val=math_(t,'MULTIPLY',val,st(math_(t,'MAXIMUM',a_,b_),.955));val=math_(t,'MULTIPLY',val,st(math_(t,'SUBTRACT',1.,math_(t,'MAXIMUM',a_,b_)),.80))
    vm=N(t,'ShaderNodeVectorMath',operation='SCALE')"""),
    ("bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT')\nbpy.ops.uv.pack","""
# faces that look at the body get a third of the texture density
for n,o in LP.items():
    me=o.data;d=me.uv_layers[0].data;c=CENT[META[n]['weld']];uv=np.array([l.uv[:] for l in d]);par=list(range(len(me.polygons)))
    def fd(i):
        while par[i]!=i:par[i]=par[par[i]];i=par[i]
        return i
    ek={}
    for f in me.polygons:
        li=list(f.loop_indices);vi=list(f.vertices)
        for q in range(len(li)):
            a_,b_=q,(q+1)%len(li);A=(vi[a_],*np.round(uv[li[a_]],4));B=(vi[b_],*np.round(uv[li[b_]],4));k_=(A,B) if A<B else (B,A)
            if k_ in ek:par[fd(f.index)]=fd(ek[k_])
            else:ek[k_]=f.index
    g={}
    for f in me.polygons:g.setdefault(fd(f.index),[]).append(f)
    for fs in g.values():
        s_=sum(f.area*(f.normal.x*(f.center.x-c[0])+f.normal.y*(f.center.y-c[1])+(f.normal.z*(f.center.z-c[2]) if META[n]['weld']=='Head' else .3*f.normal.z))/max(.2,math.hypot(f.center.x-c[0],f.center.y-c[1])) for f in fs)/max(1e-6,sum(f.area for f in fs))
        cs=np.array([me.vertices[v].co[:] for f in fs for v in f.vertices]);dg=np.sum((cs.max(0)-cs.min(0))**2);thin=sum(f.area for f in fs)<.045*dg and len(fs)>3
        if s_<-.15 or thin:
            for f in fs:
                for i in f.loop_indices:d[i].uv=d[i].uv*.30
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT')
bpy.ops.uv.pack"""),
    ("b.margin=RES//170","b.margin=0"),("margin=.0032","margin=.0022"),("ok/max(tot,1)<.012","ok/max(tot,1)<.02"),
    ("side=math_(t,'GREATER_THAN',ax,.707)","side=math_(t,'GREATER_THAN',math_(t,'SUBTRACT',math_(t,'ABSOLUTE',math_(t,'SUBTRACT',X,WC[0])),WC[1]),math_(t,'SUBTRACT',math_(t,'ABSOLUTE',Y),WC[2]))"),
    ("X,Y,Z=sp.outputs;","X,Y,Z0=sp.outputs;Z=math_(t,'SUBTRACT',Z0,math_(t,'MULTIPLY',math_(t,'ROUND',math_(t,'MULTIPLY',Z0,.02)),50.));"),
    ("    for h in hs:\n        key","    MATC.clear();w_=META[n]['weld'];WC=(CENT[w_][0],HALF[w_][0],HALF[w_][1]);shift(o,1)\n    for h in hs:\n        key"),
    ("    o.hide_render=True;me=H.data;","    shift(o,-1);o.hide_render=True;me=H.data;"),
    ("    me=o.data;V=[v.co.copy() for v in me.vertices];own","    me=o.data;at_=me.attributes.new('grp','INT','POINT');at_.data.foreach_set('value',[round(v.co.z/50) for v in me.vertices]);shift(o,-1);V=[v.co.copy() for v in me.vertices];own"),
    ("LP={}\n","LP={}\ndef shift(o,s):\n    a=o.data.attributes['grp'].data\n    for v in o.data.vertices:v.co.z+=50*s*a[v.index].value\n    o.data.update()\n"),
    ("for k in('COL','PRM','NRM','AO'):","for k in('COL','PRM','NRM','AO','AO2'):"),("'AO':(1,1,1,1),","'AO':(1,1,1,1),'AO2':(1,1,1,1),"),
    ("arr={k:np","""b.use_selected_to_active=False;ti.image=imgs['AO2'];sc.cycles.samples=48;sc.world.light_settings.distance=.35
for n,o in LP.items():
    for x in bpy.context.selected_objects:x.select_set(False)
    o.hide_render=False;o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type='AO');o.hide_render=True;o.data.attributes.remove(o.data.attributes['grp'])
arr={k:np"""),("angle_limit=math.radians(58)","angle_limit=math.radians(66)"),
    ("SHOTS=[x for x in a[2:] if x.endswith('.json')] ","SHOTS=[]"))
    sys.argv=['x','--',os.environ.get('WRES','2048')]+[x for x in args if not x.endswith('.json')];exec(compile(s,'bake.py','exec'),{'__name__':'b','__file__':SRC+'/bake.py'})
    import subprocess
    r=subprocess.run([r'C:\Users\matvo\AppData\Local\Programs\Python\Python312\python.exe',SRC+'/w_compose.py',args[0]],capture_output=True,text=True);print('COMPOSE',r.stdout[-200:],r.stderr[-400:])
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]
    if a[0]=='bake':bake(a[1:])
    for x in a:
        if x.endswith('.json'):render(x if ':' in x else W+'/src/'+x)
