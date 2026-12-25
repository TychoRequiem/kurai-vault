exec(open(r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\work\patch.py").read().split("# --- geometry")[0])
sub(W+r"\earth.py",[
("    np.savez(SIM,","""    bad=0
    for i,(fn,o,ctr,rel) in enumerate(acts):       # anything the solver flings gets a plain weighted fall instead
        T=np.array([(Matrix(M[f,i].tolist())@ctr)[:] for f in range(n)]); r0=math.hypot(ctr.x,ctr.y); rad=np.hypot(T[:,0],T[:,1])
        up=np.maximum.accumulate(T[:,2][::-1])[::-1]; rise=(T[:,2]-np.minimum.accumulate(T[:,2])).max()
        if rise<.9 and rad.max()<r0+4.5 and T[:,2].min()>-.4: continue
        bad+=1; rr=random.Random(i); k0=max(0,rel-2); m0=Matrix(M[k0,i].tolist()); p=m0@ctr; q0=m0.to_quaternion(); v=Vector((ctr.x*.25+rr.uniform(-1,1),(1 if ctr.y>0 else -1)*rr.uniform(1.5,3.5),0)); ax=Vector((-v.y,v.x,0)).normalized(); an=0; w=rr.uniform(1.5,3); b_=0
        for f in range(k0,n):
            M[f,i]=np.array(Tr(p)@(Quaternion(ax,an)@q0).to_matrix().to_4x4()@Tr(-ctr)); v.z-=46/FPS; p=p+v/FPS; an+=w/FPS
            if p.z<.55: p.z=.55; v=Vector((v.x*.5,v.y*.5,-v.z*.12 if b_<2 else 0)); w*=.35; b_+=1
    print("SIM fixed",bad)
    np.savez(SIM,"""),
("clamp=lambda x","from mathutils import Quaternion\nTr=Matrix.Translation\nclamp=lambda x"),
("fl1.location=","fl2.data.use_shadow=False; fl1.location="),
("(1-ss(.62,.90,q)))","(1-ss(.48,.78,q)))"),("o.visible_shadow=size>1.3","o.visible_shadow=size>1.8"),
])
