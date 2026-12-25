import re
S=r"C:\Users\matvo\Documents\Claude Game\clothing-3d\src"
def ed(f,*prs):
    s=open(S+'/'+f,encoding='utf-8-sig').read()
    for a,b in prs:
        assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
    open(S+'/'+f,'w',encoding='utf-8').write(s)
ed('w_kit.py',("        zz=z if s.jag is None","        d=d*(np.clip((s.z1-z)/.10,0,1) if s.capped else 1.)\n        zz=z if s.jag is None"),
 ("s.f=_PC(r[:,0]","s.capped=r[-1,1]<-.4;s.f=_PC(r[:,0]"),("-.47,-.47,-.47,-.47","-.495,-.495,-.495,-.495"))
ed('w_bake.py',('''("SHOTS=[x for x in a[2:]''','''("bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT')\\nbpy.ops.uv.pack","""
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
        if s_<-.15:
            for f in fs:
                for i in f.loop_indices:d[i].uv=d[i].uv*.36
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT')
bpy.ops.uv.pack"""),
    ("angle_limit=math.radians(58)","angle_limit=math.radians(66)"),
    ("SHOTS=[x for x in a[2:]'''))
ed('w_a.py',("base=lambda t:.55*np.cos(2*np.pi*(t-.75))-.40     # hem runs diagonally: high on the right hip, low on the left","base=lambda t:.45*np.cos(2*np.pi*(t-.75))-.30+.55*np.clip(np.cos(2*np.pi*t)+.25,0,1)    # hem: high in front and on the right hip, low back left"),
 ("rr=.16)\n    o=[(s.body(hp,[4.11,4.106,3.95,3.4,2.8,2.2],t=.05),'canvas_T'),cowl_(hp)]","rr=.16,wave=(.055,3.6))\n    o=[(s.body(hp,[4.11,4.106,3.95,3.6,3.2,2.85,2.5,2.2],t=.05),'canvas_T'),cowl_(hp)]"),
 ("rr=.18,flat=(2,2))\n    return [(s.body(hp,[4.13,4.126,3.97,3.5,2.9,2.35],t=.05)","rr=.18,flat=(2,2),wave=(.05,3.7))\n    return [(s.body(hp,[4.13,4.126,3.97,3.5,3.1,2.7,2.35],t=.05)"),
 ("jp=1.4,rr=.18,flat=(2,2))","jp=1.4,rr=.18,flat=(2,2),wave=(.05*k,1.9))"),("1.4,zb],arc=arc","1.6,1.2,zb],arc=arc"),
 (";o.append((ribbon(hp,[(0,-.67,3.84),(.03,-.76,3.62),(.02,-.79,3.42)],(1,0,0),.05,.08,ln=2),'redc'));return o",";return o"))
ed('w_looks.py',("'sleeve_travel:clay'","'sleeve_travel_R:clay'"))
