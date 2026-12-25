exec(open(r"C:\Users\matvo\Documents\Claude Game\clothing-3d\src\_wfix.py",encoding='utf-8-sig').read().split("ed('w_kit.py'")[0])
ed('w_kit.py',
 ("flat=(2,1),cor=1,wave=None):\n        s.part=part","flat=(3,2),cor=2,wave=None,free=False,slope=True):\n        s.free=free;s.slope=slope and part is not LEG and part is not HEAD;s.part=part"),
 ("n=len(cols);return lambda t:np.cos(np.pi*np.interp(","n=len(cols);k=max(1,round(n/per))*2/n;return lambda t:np.cos(np.pi*k*np.interp("),("def wavecols(cols):","def wavecols(cols,per=4):"),
 ("s.wv=wavecols(s.cols) if wave else None","s.wv=wavecols(s.cols,wave[2] if len(wave)>2 else 4) if wave else None"),
 ("s.fold((t%1)*s.P,z,1. if hp else 1.7)*(1. if hp else .8)\n","s.fold((t%1)*s.P,z,1. if hp else 1.2)*(1. if hp else .92)*(1. if s.free else 1-.85*smooth(1.35,1.75,z) if s.part is LEG else 1-.6*smooth(2.6,2.2,z) if s.part is T else 1.)\n"),
 ("hx=np.maximum(hx0+(o+i)/2,.02);hy=np.maximum(hy0+(f+b)/2,.02)","hx=np.maximum(hx0+(o+i)/2,.003);hy=np.maximum(hy0+(f+b)/2,.003);mo=np.minimum(np.minimum(f,b),np.minimum(o,i+.02));r=np.where(z<3.97,np.minimum(r,np.maximum(mo+.03,.03)/.293),r)"),
 ("np.maximum(r,.01),ref","np.maximum(r,.001),ref"),
 ("        p=np.stack([s.part[0]+(o-i)/2+x+nx*d,s.part[1]+(b-f)/2+y+ny*d,zz],-1)","""        X_=s.part[0]+(o-i)/2+x+nx*d;Y_=s.part[1]+(b-f)/2+y+ny*d
        if s.slope:   # shoulders fall from the neck to the arm, neckline dips at the front
            wz=smooth(3.55,3.98,z);ax=np.abs(X_)
            if s.part is ARM:zz=zz+wz*.10*np.clip(2.-ax,0,1)
            else:zz=zz+wz*(.10+.08*np.clip((1-ax)/.36,0,1))*(1-smooth(.78,.42,ax)*smooth(.1,-.35,Y_))
        p=np.stack([X_,Y_,zz],-1)"""),
 ("            if s.capped:zz=","            if s.capped:zz=") if False else ("T_=s._t(hp,arc,st);z1,z0=z or(s.z1,s.z0)","T_=s._t(hp,arc,st);z1,z0=z or(s.z1,s.z0)") ,
 ("zz=np.concatenate([zz[zz<s.z1-.02],[s.z1-.006,s.z1]])","zz=np.concatenate([zz[zz<s.z1-.10],[s.z1-.065,s.z1-.022,s.z1-.004,s.z1]])"),
 ("CAP=lambda z,k=0.:[(z+.012,-.495,-.495,-.495,-.495),(z+.006,-.03+k,-.03+k,-.03+k,-.03+k)]","CAP=lambda z,k=0.:[(z+.055,)+(-.499,)*4,(z+.051,)+(-.30+k,)*4,(z+.033,)+(-.12+k,)*4,(z-.01,)+(.0+k,)*4]"),
 ("PIECES.clear();INFO={}","PIECES.clear();INFO={};CUR=['A']\ndef AT(x):CUR[0]=x\ndef G(g,lst):return [(q[0],q[1],g) for q in (lst if isinstance(lst,list) else [lst]) if q]"),
 ("INFO[name]=dict(slot=slot","INFO[name]=dict(atlas=CUR[0],slot=slot"),
 ("    for k,(e,m) in enumerate(sorted(parts,key=lambda q:q[1])):\n","    for k,q in enumerate(sorted([q for q in parts if q],key=lambda q:q[1])):\n        e,m=q[:2];g=q[2] if len(q)>2 else 0;e=f'({e}) | move(0,0,{50*g})' if g else e\n"),
 ("def tubep(g,r,hp,m=12,l=5)","def tubep(g,r,hp,m=12,l=6)"))
s=open(S+'/w_kit.py',encoding='utf-8').read()+'''
def oval(hp,path,rx,rz,seg=(24,8),side=(1,0,0),taper=None):
    """solid with an oval section along a path (sheaths, hilts): path [(x,y,z)...], capped"""
    p=A_(path,float);x=np.linspace(0,1,len(p));f=PCH(x,p);n=40 if hp else max(3,len(p)-1);v=np.linspace(0,1,n+1);c=f(v);tg=np.gradient(c,axis=0);tg/=np.linalg.norm(tg,axis=1)[:,None];sd=A_(side,float);up=np.cross(sd,tg);up/=np.linalg.norm(up,axis=1)[:,None]
    m=seg[0] if hp else seg[1];a=2*np.pi*np.arange(m)/m;G_=[]
    for i in range(n+1):
        k=1. if taper is None else taper(v[i]);G_.append(c[i]+np.outer(np.cos(a)*rx*k,sd)+np.outer(np.sin(a)*rz*k,up[i]))
    e=.02;G_=[c[0]-tg[0]*0+ (G_[0]-c[0])*.02]+G_+[c[-1]+(G_[-1]-c[-1])*.02];return sheet(G_,.004,True)
def bow(hp,p,r,m,g=1,loops=True,w=None,ang=0,out=.6):
    """tied knot: wrapped centre plus two soft loops, facing -y"""
    x,y,z=p;w=w or r*1.1;o=[(f"sphere({r*.62:.4f},segs={26 if hp else 8},rings={18 if hp else 6}) | scale(1.05,.80,1.25) | move({x},{y-r*.25},{z})",m)]
    if hp:o+=[(f"torus({r*.60:.4f},{r*.10:.4f},segs=30,rings=8) | rot(0,90,0) | scale(1,.82,1.25) | move({x+q*r},{y-r*.25},{z})",m) for q in(-.22,.05,.3)]
    if loops:
        for s_ in(1,-1):
            L=r*2.3;c,q=np.cos(np.radians(ang)),np.sin(np.radians(ang));pp=[(s_*.2*L,0,.0),(s_*.62*L,-r*.35*out,.12*L),(s_*1.0*L,-r*.25,-.02*L),(s_*.95*L,r*.05,-.16*L),(s_*.6*L,r*.12,-.10*L),(s_*.2*L,r*.05,-.02*L)]
            o.append((ribbon(hp,[(x+a*c-d*q,y+b,z+a*q+d*c) for a,b,d in pp],(0,.35,1) ,w,w,.03,.006,ln=6),m))
    return G(g,o)
PCH=_PC
'''
s=s.replace("    e=.02;G_=[c[0]-tg[0]*0+ (G_[0]-c[0])*.02]+","    G_=[c[0]+(G_[0]-c[0])*.02]+")
open(S+'/w_kit.py','w',encoding='utf-8').write(s)
s=open(S+'/w_bake.py',encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
r("d[i].uv*.36","d[i].uv*.30")
r('''    ("angle_limit=math.radians(58)"''','''    ("margin=.0032","margin=.0022"),("ok/max(tot,1)<.012","ok/max(tot,1)<.02"),
    ("side=math_(t,'GREATER_THAN',ax,.707)","side=math_(t,'GREATER_THAN',math_(t,'SUBTRACT',math_(t,'ABSOLUTE',math_(t,'SUBTRACT',X,WC[0])),WC[1]),math_(t,'SUBTRACT',math_(t,'ABSOLUTE',Y),WC[2]))"),
    ("X,Y,Z=sp.outputs;","X,Y,Z0=sp.outputs;Z=math_(t,'SUBTRACT',Z0,math_(t,'MULTIPLY',math_(t,'ROUND',math_(t,'MULTIPLY',Z0,.02)),50.));"),
    ("    for h in hs:\\n        key","    MATC.clear();w_=META[n]['weld'];WC=(CENT[w_][0],HALF[w_][0],HALF[w_][1]);shift(o,1)\\n    for h in hs:\\n        key"),
    ("    o.hide_render=True;me=H.data;","    shift(o,-1);o.hide_render=True;me=H.data;"),
    ("    me=o.data;V=[v.co.copy() for v in me.vertices];own","    me=o.data;at_=me.attributes.new('grp','INT','POINT');at_.data.foreach_set('value',[round(v.co.z/50) for v in me.vertices]);shift(o,-1);V=[v.co.copy() for v in me.vertices];own"),
    ("LP={}\\n","LP={}\\ndef shift(o,s):\\n    a=o.data.attributes['grp'].data\\n    for v in o.data.vertices:v.co.z+=50*s*a[v.index].value\\n    o.data.update()\\n"),
    ("for k in('COL','PRM','NRM','AO'):","for k in('COL','PRM','NRM','AO','AO2'):"),("'AO':(1,1,1,1),","'AO':(1,1,1,1),'AO2':(1,1,1,1),"),
    ("arr={k:np","""b.use_selected_to_active=False;ti.image=imgs['AO2'];sc.cycles.samples=48;sc.world.light_settings.distance=.35
for n,o in LP.items():
    for x in bpy.context.selected_objects:x.select_set(False)
    o.hide_render=False;o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type='AO');o.hide_render=True;o.data.attributes.remove(o.data.attributes['grp'])
arr={k:np"""),("angle_limit=math.radians(58)"''')
r("\"math_(t,'ADD',.70,math_(t,'MULTIPLY',big,.60))\"","\"math_(t,'ADD',.70,math_(t,'MULTIPLY',big,.60))\"")
open(S+'/w_bake.py','w',encoding='utf-8').write(s)
ed('w_compose.py',("exec(compile(s.replace(a","b=\"ao=np.clip(g['AO'][...,:1],0,1)\";assert b in s;s=s.replace(b,\"ao=np.clip(g['AO'][...,:1],0,1)*(.30+.70*np.clip(g['AO2'][...,:1]*1.15,0,1))\")\nexec(compile(s.replace(a"))
s=open(S+'/w_build.py',encoding='utf-8').read();i=s.index("        n0=set");j=s.index("if __name__");s=s[:i]+"        importlib.import_module(m)\n"+s[j:];open(S+'/w_build.py','w',encoding='utf-8').write(s)
ed('w_go.py',("D+'/w_build.py','w_'+m]","D+'/w_build.py',m]"),("I[k].get('atlas')=='w_'+m","I[k].get('atlas')==m"),("'w'+m.upper()","'w'+m"))
ed('w_shots.py',("w=int(800*n);A=dict(cam=[0,-32,6.],focus=[0,0,2.72],lens=36/(n*5.0)*32.*.98,amb=.6)","w=int(800*n);A=dict(cam=[0,-32,6.],focus=[0,0,2.80],lens=36/(n*5.0)*32.*.93,amb=.6)"),("[w,900],n*5","[w,1000],n*5"))
