from kit import *
# ===== mannequin (R6, exact part sizes) =====
def rbox(part,z0,z1,hp=True,b=.06):
    return f"box({2*part[2]},{2*part[3]},{z1-z0},at=({part[0]},{part[1]},{(z0+z1)/2})) | bevel(all,{b},segs=4)"
@piece('body','-')
def _(hp):
    o=[(rbox(TORSO,2,4),'skin')]
    for m in(1,-1):o+=[(rbox((m*1.5,0,.5,.5),2,4),'skin'),(rbox((m*.5,0,.5,.5),0,2),'skin')]
    a=[(0,3.9)]+[(.6-.22+.22*np.cos(t),3.9+.22+.22*np.sin(t)) for t in np.linspace(-np.pi/2,0,8)]+[(.6-.26+.26*np.cos(t),5.1-.26+.26*np.sin(t)) for t in np.linspace(0,np.pi/2,9)]
    a[-1]=(0,5.1);a[1]=(.3,3.9)
    return o+[("revolve(["+','.join(pt(p) for p in a)+"],segs=64)",'skin')]

# ===== CHUNIN VEST =====
T=TORSO;PT=perim(1,.5,.1);BK=PT/2
VO=.13
def vest_edge(z):   # diagonal overlap line: from character's right collar down to left waist
    return np.interp(z,[1.98,2.55,3.3,3.75,4.05],[.52,.50,.30,.02,-.16])
@piece('vest_chunin','Torso',keep='top',tint='primary',px=1.35)
def _(hp):
    prof=[(4.085,.0),(4.08,.06),(4.03,.12),(3.8,.135),(3.35,.15),(2.95,.12),(2.5,.115),(2.1,.14),(1.99,.15),(1.96,.13)]
    fo=Folds(3,PT).scatter(10,(2.95,3.7),(20,60),L=(.35,.7),w=(.04,.07),amp=(.022,.042)).scatter(9,(2.95,3.15),(-12,12),L=(.4,.8),w=(.035,.05),amp=(.02,.032))
    def quilt(u,z,h):   # padded rolls round the belly, vertical channels break them up
        k=smooth(2.98,2.92,z)*smooth(2.0,2.1,z)
        roll=np.abs(np.sin(np.pi*(z-2.03)/.225))**.55
        return k*(.055*roll-.012)
    o=[(shell(T,prof,hp,fold=fo if hp else None,extra=quilt,flat=(3,2),lz=None if hp else [4.085,4.07,3.95,3.4,2.975]+[2.03+.225*k+d for k in(3,2,1,0) for d in(.165,.06,.0)]+[1.96]),'canvas_T')]
    # overlapping front panel
    n=(70,90)
    def fp(A,B):
        z=2.99+(4.02-2.99)*B;e=vest_edge(z);return -.86+(e+.86)*A,z
    o.append((patch(T,fp,VO+.055,hp,n,(3,3),t=.03,edge=.05,puff=.4,disp=(lambda U,Z,A,B,h:fo(U,Z)*.8) if hp else None),'canvas_T'))
    # leather binding along the diagonal edge
    def bind(A,B):
        z=2.0+(4.04-2.0)*B;return vest_edge(z)-.045+.09*A,z
    o.append((patch(T,bind,VO+.085,hp,(8,90),(1,5),t=.03,edge=.3,puff=.5),'dleather'))
    # shoulder yokes: thick padded straps over the top
    for m in(1,-1):
        for k in range(3) if hp else (0,):
            w=.40/3; a0=.58+k*w if hp else .58; a1=a0+w-.012 if hp else .98
            pts=[];nr=[]
            for ang in np.linspace(-1,1,19 if hp else 7):
                t=ang*1.0; y=np.interp(t,[-1,-.62,0,.62,1],[-.70,-.665,0,.665,.70]); z=np.interp(t,[-1,-.62,-.45,0,.45,.62,1],[3.54,4.00,4.10,4.115,4.10,4.00,3.54])
                pts.append((m*(a0+a1)/2,y,z)); nr.append((0,np.interp(t,[-1,-.62,-.3,.3,.62,1],[-1,-.75,0,0,.75,1]),np.interp(t,[-1,-.62,-.3,.3,.62,1],[0.02,.66,1,1,.66,.02])))
            o.append((strap(pts,nr,(a1-a0),.115,hp,4)+(' | subsurf(levels=1)' if hp else ''),'canvas_T'))
        # end cap leather with rivet
        for sgn in(-1,1):
            u=m*.78 if sgn<0 else BK-m*.78
            if hp:
                o+=putall([("box(.44,.05,.15) | bevel(all,.018,segs=3)",'dleather'),("cyl(.035,.04,segs=18,axis=y,at=(-.14,-.035,0)) | bevel(all,.01,segs=2)",'brass'),("cyl(.035,.04,segs=18,axis=y,at=(.14,-.035,0)) | bevel(all,.01,segs=2)",'brass')],T,u,3.54,.205)
            else:o+=putall([("box(.44,.06,.15)",'dleather')],T,u,3.54,.205)
    # collar: tall, split at front, higher at the back
    def coll(rad,h0,h1,nu,nv,gap=.23,lip=0):
        G=[]
        for v in np.linspace(0,1,nv+1):
            row=[]
            for q in np.linspace(gap,1-gap,nu+1):
                th=2*np.pi*(q-.25)                         # q=.25.. front(-y) at th=-pi/2
                th=-np.pi/2+2*np.pi*(gap*.55+(1-2*gap*.55)*(q-gap)/(1-2*gap)); bk=.5+.5*np.sin(th)
                hh=h1*(.62+.38*bk**.8)*(1-.25*smooth(.86,1,abs(2*(q-gap)/(1-2*gap)-1)))
                f=rad+.09*v*v+.012*np.sin(v*np.pi*3)*(1 if nv>8 else 0)
                row.append(((f+.05)*np.cos(th),(f-.02)*np.sin(th),h0+(hh)*v))
            G.append(row)
        return G
    o.append((sheet(coll(.655,3.99,.50,90,24) if hp else coll(.655,3.99,.50,14,2),.075)+(' | subsurf(levels=1)' if hp else ''),'canvas_T'))
    if hp:
        g=np.array(coll(.655,3.99,.50,90,24)); rim=g[-1];o.append(("tube(["+','.join(pt(p+np.array([0,0,.01])) for p in rim[::2])+"],r=.048)",'dleather'))
        for lv in(8,16):
            for i in range(2,88,2):
                p=g[lv][i];n=np.array([p[0],p[1],0])/np.hypot(p[0],p[1]);q=p+n*.045;a=np.degrees(np.arctan2(n[1],n[0]))+90
                o.append((f"box(.055,.022,.022) | rot(0,0,{F(a)}) | move({F(q[0])},{F(q[1])},{F(q[2])})",'thread'))
    # three closing straps with buckles across the diagonal
    for z in(3.62,3.30,2.62):
        e=float(vest_edge(z)); lo=VO+(.095 if z>3 else .11)
        o.append((patch(T,quadp((e-.24,z-.055),(e+.25,z-.055),(e+.25,z+.055),(e-.24,z+.055)),lo,hp,(24,8),(2,1),t=.035,edge=.3,puff=.35),'leather'))
        o+=putall(buckle(.17,.19,hp),T,e+.05,z,lo+.035)
        if hp:
            for du in(-.19,.2):o+=putall([("cyl(.026,.03,segs=14,axis=y) | bevel(all,.008,segs=2)",'brass')],T,e+du,z,lo+.025)
    # chest gear: flap pouch on character's right, tool webbing on the left
    o+=putall(pouch(.46,.36,.17,hp,.48,mat='canvas_T'),T,-.52,3.24,VO+.07)
    for k in range(3):
        u=.60+k*.105 
        if hp:
            o+=putall([("cyl(.036,.30,segs=16) | bevel(all,.012,segs=2)",'metal'),("cyl(.05,.10,segs=16,at=(0,0,-.06)) | bevel(all,.012,segs=2)",'dleather'),("torus(.036,.013,segs=16,rings=8,at=(0,0,.175),rot=(90,0,0))",'metal')],T,u,3.22,VO+.06)
        else:o+=putall([("cyl(.045,.34,segs=6)",'metal')],T,u,3.22,VO+.06)
    o.append((patch(T,rectp(.52,.90,3.11,3.21),VO+.10,hp,(40,8),(2,1),t=.03,edge=.25,disp=(lambda U,Z,A,B,h:.02*np.abs(np.cos(np.pi*(U-.60)/.105)))if hp else None),'dleather'))
    # bottom hem binding
    o.append((band(T,lambda s:0*s+2.02,.085,.155,hp,t=.045,flat=(3,2)),'dleather'))
    # back plate: spine panel + two lamellar shoulder-blade pads
    o.append((patch(T,lambda A,B:(BK+(-.30-.12*B)+2*(.30+.12*B)*A,3.02+.92*B),VO+.06,hp,(60,60),(2,2),t=.03,edge=.07,puff=.5),'canvas_T'))
    if hp:
        # stitching
        off=VO+.045
        for (a,b) in(((-.80,3.06),(-.80,3.95)),((-.80,3.06),(.38,3.06))):o+=[(e,'thread') for e in stitches([a,b],T,VO+.06)]
        zs=np.linspace(3.08,3.98,12);o+=[(e,'thread') for e in stitches([(float(vest_edge(z))-.10,z) for z in zs],T,VO+.062)]
        for m in(1,-1):o+=[(e,'thread') for e in stitches([(BK+m*.25,3.08),(BK+m*.36,3.90)],T,VO+.066)]
        for z in(2.03+.225*k for k in range(1,4)):
            for (u0,u1) in((.62,PT-.05-.6+.0),):o+=[(e,'thread') for e in stitches([(u0,z),(u1,z)],T,VO+.0,L=.06,gap=.07)]
    return o
if __name__=='__main__':main(sys.argv[1:])


