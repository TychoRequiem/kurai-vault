# A. Torn sky: storm coil -> braided 3D trunk -> strands grip the ground like roots -> climb back -> go out one by one
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; import lib
TOP=V((-1.5,28.,29.5)); CR=8.   # coil heart, height where the trunk opens
def coil_mat():
    m,n=nt_('coil',True); N=n.nodes.new; L=n.links.new; i=N('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.join(TEX,'coil.png')); i.image.colorspace_settings.name='Non-Color'; i.extension='CLIP'; u=N('ShaderNodeUVMap'); L(u.outputs[0],i.inputs[0]); s=N('ShaderNodeSeparateColor'); L(i.outputs[0],s.inputs[0])
    a=N('ShaderNodeVertexColor'); a.layer_name='c'; b=N('ShaderNodeVertexColor'); b.layer_name='d'                       # c = cloud tone, d = inner light (falls off from the heart)
    ar=N('ShaderNodeMapRange'); L(s.outputs[0],ar.inputs[0]); ar.inputs[1].default_value=.25; ar.inputs[2].default_value=.85; ar.inputs[3].default_value=.45; ar.inputs[4].default_value=1.6
    x=N('ShaderNodeVectorMath'); x.operation='SCALE'; L(a.outputs[0],x.inputs[0]); L(ar.outputs[0],x.inputs[3])
    gl=N('ShaderNodeMapRange'); L(s.outputs[0],gl.inputs[0]); gl.inputs[1].default_value=.62; gl.inputs[2].default_value=.18; gl.inputs[3].default_value=.05; gl.inputs[4].default_value=1.; y=N('ShaderNodeVectorMath'); y.operation='SCALE'; L(b.outputs[0],y.inputs[0]); L(gl.outputs[0],y.inputs[3])
    z=N('ShaderNodeVectorMath'); z.operation='ADD'; L(x.outputs[0],z.inputs[0]); L(y.outputs[0],z.inputs[1]); e=N('ShaderNodeEmission'); L(z.outputs[0],e.inputs[0]); t=N('ShaderNodeBsdfTransparent'); q=N('ShaderNodeMath'); q.operation='MULTIPLY'; L(i.outputs[1],q.inputs[0]); L(a.outputs[1],q.inputs[1]); w=N('ShaderNodeMixShader'); L(q.outputs[0],w.inputs[0]); L(t.outputs[0],w.inputs[1]); L(e.outputs[0],w.inputs[2]); o=N('ShaderNodeOutputMaterial'); L(w.outputs[0],o.inputs[0]); return m
def coil(size,spin,glow,alpha,night,sink=1.):
    """three stacked funnel discs, one picture, each turned at its own speed"""
    if 'coil' not in MATS: MATS['coil']=coil_mat()
    H=np.load(os.path.join(TEX,'coil_h.npy')); NR,NA=11,40; base=.35 if night else 1.
    for k,(sc_,dz,rt,tone,ga) in enumerate(((1.12,3.4,.55,(.085,.10,.15),.55),(.86,1.4,1.,(.055,.066,.105),.9),(.52,-1.0,1.7,(.035,.044,.08),1.4))):
        v=[];uv=[];c=[];d=[];f=[]
        for i in range(NR+1):
            r=(i/NR)**1.1
            for j in range(NA):
                a=2*math.pi*j/NA; ux,uy=.5+.5*r*math.cos(a),.5+.5*r*math.sin(a); h=H[min(127,int(uy*127)),min(127,int(ux*127))]; aa=a+spin*rt
                R=size*sc_*r; v.append(TOP+V((R*math.cos(aa),R*math.sin(aa)*.92,dz*size/13+size*.24*(1-(1-r)**2)*.9-h*size*.17*sink+math.sin(aa*2+k)*size*.03))); uv.append((ux,uy)); c.append((*[t*base*(.8+.5*r) for t in tone],alpha)); g=glow*ga*(math.exp(-r*3.4)*2.0+.05); d.append((.10*g,.55*g,2.1*g,1))
        for i in range(NR):
            for j in range(NA): b=i*NA+j; b2=i*NA+(j+1)%NA; f.append((b,b2,b2+NA,b+NA))
        mesh(f'coil{k}',v,f,MATS['coil'],c,uv,d,smooth=True)
    if glow>.2: cards('coilheart',[(TOP+V((0,0,-1)),size*.42*(.6+.4*glow),0,(.10*glow,.6*glow,2.2*glow,min(1,.75*glow)),None)],'ball')
def braid(B,seed,foot,swell=1.,n=4,thick=1.,keep=None):
    """n strands twisting round a crooked middle line, from the coil to height CR"""
    r=random.Random(seed); mid=jag(TOP,foot,3,.075,r); out=[]
    for k in range(n):
        ph=k*2*math.pi/n+.4; P=[];R=[]; m=17; tw=r.uniform(.92,1.12)
        for i in range(m+1):
            s=i/m+(r.uniform(-.014,.014) if 0<i<m else 0); a=ph+tw*s*8.0+r.uniform(-.30,.30); rad=swell*((.6 if k==0 else 1.35)+(.6 if k==0 else 1.55)*math.sin(s*9.5+1.2+k*.5)**2)*(.35+.65*ss(0,.12,s))*r.uniform(.7,1.28); P.append(poly(mid,max(0,min(1,s)))+V((math.cos(a)*rad,math.sin(a)*rad,r.uniform(-.35,.35)))); R.append(thick*(1.22 if k==0 else (.78,.55,.38)[(k-1)%3])*r.uniform(.72,1.25)*(.75+.35*s))
        if keep is None or k in keep: out.append((P,R))
    return mid,out
def grip(B,P,R,az,reach,peak,r,thick=1.,hops=2,lift=0.):
    """one strand opens out of the trunk like a root flare: steep first, then sweeping out, then jumping on over the ground"""
    a=P[-1]; d=V((math.cos(az),math.sin(az),0)); c=V((T.x,T.y,0)); Q=[a]; m=7; w0=a-V((T.x,T.y,a.z)); sd=V((-d.y,d.x,0)); k0=r.uniform(-1,1)
    for i in range(1,m+1):
        s=i/m; q=c+w0*(1-s)+d*reach*s**2.1+sd*k0*math.sin(s*3.1)*1.1; q.z=lerp(a.z,lift,min(1,s*1.02)**.80); Q.append(q+rvec(r)*(.62*(1-s*.4) if i<m else 0))
    B.add(P+Q[1:],R+[R[-1]*lerp(1.0,.42,(i/m)**1.1)*r.uniform(.75,1.25) for i in range(1,m+1)])
    p=Q[-1]; rad=R[-1]*.42; az2=az
    for h in range(hops):
        L=r.uniform(3.4,6.4)*(.8**h); az2+=r.uniform(-.45,.45); q=p+V((math.cos(az2),math.sin(az2),0))*L; q.z=0; hh=r.uniform(2.6,5.6)*(.72**h); W=[]
        for i in range(7): s=i/6; w=p.lerp(q,s); w.z=lift*(1-s)+math.sin(s*math.pi)**.8*hh; W.append(w+(rvec(r)*.42 if 0<i<6 else V((0,0,0))))
        B.add(W,[rad*(1-s_/7.5)*r.uniform(.7,1.2)+.05 for s_ in range(7)],.9); 
        if h==0 and r.random()<.8: B.fork(W[3],d+V((0,0,.9)),r.uniform(3.5,6.5),rad*.75,1,.85,2,-.1)
        p=q; rad*=.62
    return p
def forks(B,mid,r,spec,thick=1.):
    for s,az,L,rr in spec: B.fork(poly(mid,s),V((math.cos(az),math.sin(az),-.32)),L,rr*thick,0,.95,3,.18)
def hand(t,B,p):
    r=B.r
    for k in range(5):
        a=k*1.26+t*9; q=p+V((math.cos(a)*.9,math.sin(a)*.7,-.9)); w=p+V((math.cos(a+2.4)*1.0,math.sin(a+2.4)*.8,1.0+.5*(k%2))); m=[]
        for i in range(11): s=i/10; b=a+2.4*s; m.append(V((p.x+math.cos(b)*1.05,p.y+math.sin(b)*.85,lerp(q.z,w.z,s)))+rvec(r)*.17)
        B.add(m,[.10*math.sin(i/10*math.pi)+.006 for i in range(11)])
def dust(seed,rad,size,h,al,lit,night,n=16):
    r=random.Random(seed); it=[]; b=.30 if night else 1.
    for i in range(n): a=2*math.pi*i/n+r.uniform(-.15,.15); q=rad*r.uniform(.8,1.15); s=size*r.uniform(.7,1.3); it.append((V((T.x+math.cos(a)*q,T.y+math.sin(a)*q,h*r.uniform(.5,1.2)+s*.3)),s,r.uniform(0,6),(.20*b,.175*b,.17*b,al*r.uniform(.6,1)),(.42*b+.10*lit,.38*b+.34*lit,.36*b+1.0*lit)))
    cards('dust',it,'puff')
def rocks(t,seed=3,n=18):
    r=random.Random(seed); it=[]
    for i in range(n):
        a=r.uniform(0,6.28); v=r.uniform(9,22); up=r.uniform(16,34); z=.3+up*t-60*t*t; q=1.5+v*t
        if z>0: it.append((V((T.x+math.cos(a)*q,T.y+math.sin(a)*q,z)),r.uniform(.25,.75),i))
    shards('stones',it)
AZ=[-.35,.55,1.5,2.6,3.55,4.35,5.25]
def moment(t,night):
    n=night; B=Bolt(11); r=random.Random(5); foot=V((T.x+.2,T.y,CR))
    if t<-.3:
        h=arm('ra',172,4); arm('la',18); hand(t,B,h); B.build('hand',halo=5,ha=.4,hull=(.05,.12)); cards('hglow',[(h,2.6,0,(.03,.3,1.5,.55),None)],'ball'); light(h+V((0,.3,.6)),260,.5); coil(5.5,.2,.35,.75,n); return
    if t<-.1:
        h=arm('ra',176,4); arm('la',20); hand(t,B,h); coil(10.5,1.4,.9,.95,n);
        for k in range(5): a=k*1.3+.3; e=TOP+V((math.cos(a)*7.5,math.sin(a)*7,.5+r.uniform(-1,1))); B.line(TOP+V((0,0,-1.5)),e,.20,.08,3,.16)
        for k in range(3): B.line(TOP+V((0,0,-2)),TOP+V((r.uniform(-4,4),-1,-r.uniform(7,12))),.24,.04,4,.13)
        B.build('arcs',halo=4,ha=.4); cards('hglow',[(h,2.6,0,(.03,.3,1.5,.55),None)],'ball'); light(h+V((0,.3,.6)),260,.5); light(TOP+V((0,0,-3)),4500,2); return
    if t<0:
        arm('ra',120,4); arm('la',10); coil(15,2.6,1.4,1.,n); mid,S=braid(B,21,V((T.x,T.y,6)),1.2,4,.32)
        for P,R in S: k=r.randint(17,25); B.add(P[:k+1],[q*(1-.8*i/k) for i,q in enumerate(R[:k+1])],.8)
        for k in range(4): a=k*1.57+.5; p=V((T.x+math.cos(a)*r.uniform(1,4),T.y+math.sin(a)*3,0)); B.line(p,p*.6+V((T.x*.4,T.y*.4,r.uniform(3,6))),.16,.03,3,.13)
        forks(B,mid,r,[(.25,.3,9,.2),(.35,3.4,10,.2),(.5,5.2,7,.16)]); B.build('leader',halo=4,ha=.35); light(TOP+V((0,0,-4)),9000,2); decal('crk','cracks',T,5,(.05,.5,1.8,.5)); return
    arm('ra',78,2); arm('la',-15)
    if t<.1:
        k=0 if t<.02 else 1; coil(16,3+k*.3,2.0-.4*k,1.,n); mid,S=braid(B,21+k*2,foot,1.+.12*k,4,1.12-.12*k)
        az=[-.25,2.9,4.45,1.2];
        for i,(P,R) in enumerate(S):
            if i==0: g=V((T.x,T.y,0)); Q=jag(P[-1],g,3,.12,r); B.add(P+Q[1:],R+[R[-1]*1.15]*(len(Q)-1))
            grip(B,P if i else P[-2:],R if i else [.4,.42],az[i],r.uniform(5.6,6.8),5,r,1,2+k)
            grip(B,P[-2:],[x*.72 for x in R[-2:]],az[i]+r.uniform(.6,.85),r.uniform(5.0,6.6),6.5,r,1,1+k)
        forks(B,mid,r,[(.13,3.3,17,.40),(.25,-.1,20,.46),(.36,4.45,12,.44),(.50,2.85,15,.38),(.62,.3,11,.32),(.74,5.35,8,.30),(.42,1.5,12,.3)] if k==0 else [(.18,.1,12,.32),(.33,3.0,13,.34),(.50,5.6,10,.3),(.66,3.7,8,.28)])
        B.build('bolt',halo=3.4,ha=.34); cards('heart',[(V((T.x,T.y,3.4)),(12.,12.),0,(.05,.42,1.9,.80),None),(V((T.x,T.y-3.5,2.2)),(7.2,3.6),0,(1.5,2.1,2.8,1.),None),(V((T.x,T.y-3.6,1.2)),(11.,1.5),0,(1.0,1.7,2.6,.9),None)],'ball')
        decal('halo','ball',T,1,(0,0,0,0)); mesh('pool',[V((T.x+x*17,T.y+y*17,.05)) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],MATS['ball'],[(.04,.34,1.5,.75)]*4,[(-1,-1),(1,-1),(1,1),(-1,1)])
        decal('crk','cracks',T,9,(.5,1.4,2.6,1.)); light(V((T.x,T.y-2,8)),42000,2.5); light(V((T.x,T.y-2,18)),22000,3); rocks(t+.03); dust(3,6.5+18*t,2.2,.6,.55,1.,n); return
    if t<.25:
        coil(16,3.8,1.1,.95,n); mid,S=braid(B,29,V((T.x,T.y,CR+2.5)),1.45,4,.55)                               # let go of the ground: the feet pull up
        az=[-.3,2.8,4.6,1.3]
        for i,(P,R) in enumerate(S): grip(B,P,R,az[i],r.uniform(4,5.6),7,r,1,0,r.uniform(1.2,4.2)); grip(B,P[-2:],[x*.6 for x in R[-2:]],az[i]+.9,r.uniform(3,5),7,r,1,0,r.uniform(2.5,5))
        forks(B,mid,r,[(.2,3.2,10,.24),(.4,.2,9,.24),(.6,4.9,7,.2)]); crawl(B,r,7,4,10,.17,2.4); B.build('climb',halo=3.6,ha=.36); decal('crk','cracks',T,9,(.08,.75,2.2,.95)); light(V((T.x,T.y-1,8)),11000,2.5); cards('heart',[(V((T.x,T.y,8)),(5,6),0,(.05,.42,1.9,.5),None)],'ball'); rocks(t,3); dust(3,8.3,3.,.8,.6,.45,n); return
    if t<.5:
        coil(15.5,4.8,.45,.72,n); mid,S=braid(B,33,V((T.x,T.y,4)),1.2,4,.30,keep=(0,2))
        for j,(P,R) in enumerate(S):
            for a,b in (((0,7),(9,14),(17,25)),((2,5),(12,19)))[j]: B.add(P[a:b+1],[x*math.sin((i+.35)/(b-a+.7)*math.pi)**.7 for i,x in enumerate(R[a:b+1])],.75)
        crawl(B,r,6,3,8.5,.17,2.6); B.build('last',halo=4,ha=.32); decal('crk','cracks',T,9,(.05,.55,1.9,.8)); light(V((T.x,T.y-1,3)),3500,2); rocks(t,3); dust(3,9.6,3.9,1.3,.55,.12,n); return
    coil(14.5,6.2,.12,.3,n); crawl(B,r,3,2,6,.11,1.6); B.build('rest',halo=4,ha=.3); decal('crk','cracks',T,9,(.03,.28,1.1,.42)); light(V((T.x,T.y-1,2)),500,1); dust(3,10.8,4.8,2.,.30,0,n)
def crawl(B,r,n,r0,r1,th,h):
    """arcs that stand up from the ground and jump outward"""
    for k in range(n):
        a=2*math.pi*k/n+r.uniform(-.4,.4); q0=r.uniform(r0,r1*.6); p=V((T.x+math.cos(a)*q0,T.y+math.sin(a)*q0,0)); a2=a+r.uniform(-.7,.7); q=p+V((math.cos(a2),math.sin(a2),0))*r.uniform(2.5,r1-q0+1); W=[]
        for i in range(8): s=i/7; w=p.lerp(q,s); w.z=math.sin(s*math.pi)**.8*h*r.uniform(.8,1.1); W.append(w+(rvec(r)*.32 if 0<i<7 else V((0,0,0))))
        B.add(W,[th*r.uniform(.8,1.3)*(1-.6*i/7) for i in range(8)],.85)
if __name__=="__main__": main('A',moment,MOM)
