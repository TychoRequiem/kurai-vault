import random, math, subprocess, os, sys, glob
from PIL import Image, ImageDraw
W=os.path.dirname(os.path.abspath(__file__)); S=r'C:\Users\matvo\tools\sculta\bin\sculta.exe'
F={}
def b(sx,sy,sz,x,y,z,bev=.04,rot=None):  # centre-based bevelled box
    r=f' | rot({rot[0]},{rot[1]},{rot[2]})' if rot else ''
    bv=f' | bevel(all,{bev})' if bev else ''
    return f'box({sx:.3f},{sy:.3f},{sz:.3f}, at=(0,0,0)) | align(z,center,0){bv}{r} | move({x:.3f},{y:.3f},{z:.3f})'
def grp(name,mat,items):  # one part per item; the part name carries the atlas region
    F[cur]+=[f'{mat}__{name}{i} = {it}' for i,it in enumerate(items)]
def new(n):
    global cur; cur=n; F[n]=[]; random.seed(len(n)*7+ord(n[0]))
j=lambda a:random.uniform(-a,a)
def poly(p): return '['+','.join('('+','.join(f'{c:.3f}' for c in q)+')' for q in p)+']'
CY='align(z,center,0)'
def disc(r,h,x,y,z,segs=12,bev=0,sm=1):  # cylinder along Y, centred
    return f'cyl({r},{h},segs={segs}) | {CY}'+(f' | bevel(all,{bev})' if bev else '')+f' | rot(90,0,0) | move({x:.3f},{y:.3f},{z:.3f}) | smooth(40)'
def rod(r,h,x,y,z,segs=12):  # cylinder along X, centred
    return f'cyl({r},{h:.3f},segs={segs}) | {CY} | rot(0,90,0) | move({x:.3f},{y:.3f},{z:.3f}) | smooth(40)'

new('lantern')
pr=[(.30+.42*math.sin(math.pi*(i/12*.86+.07))+(.035 if i%2 else 0),.06+1.55*i/12) for i in range(13)]
pr=[(0,0),(.30,0)]+pr+[(.30,1.67),(0,1.67)]
grp('body','paper',[f'revolve({poly(pr)},segs=14) | smooth(30)'])
grp('cap','woodD',[f'cyl(.36,.14,segs=14) | {CY} | bevel(all,.03) | move(0,0,{z})' for z in(0,1.69)])
grp('ring','iron',['torus(.13,.025,segs=10,rings=5) | rot(90,0,0) | move(0,0,1.87)'])
grp('tas','cloth',['cone(.13,.05,.55,segs=8) | align(z,max,-.05)'])

new('barrel')
pr=[(0,.0),(.92,.0),(1.10,.5),(1.18,1.2),(1.18,1.6),(1.10,2.3),(.92,2.8),(.80,2.8),(.80,2.62),(0,2.62)]
grp('body','woodA',[f'revolve({poly(pr)},segs=16) | smooth(30)'])
grp('hoop','iron',[f'pipe({r+.045:.3f},{r-.06:.3f},.17) | align(z,center,{z}) | smooth(40)' for r,z in((1.075,.42),(1.185,1.02),(1.185,1.78),(1.075,2.38))])
grp('lid','woodD',[b(1.3,.16,.12,0,0,2.70,.03),b(.22,.22,.16,.45,.45,2.68,.04)])

new('crate')
s=2.4
grp('in','woodA',[b(s-.22,s-.22,s-.22,0,0,s/2,0)])
fr=[]
for z in(.14,s-.14):
    for sg in(-1,1): fr+=[b(s,.28,.28,0,sg*(s/2-.14),z),b(.28,s-.5,.28,sg*(s/2-.14),0,z)]
for x in(-1,1):
    for y in(-1,1): fr.append(b(.30,.30,s-.5,x*(s/2-.14),y*(s/2-.14),s/2))
grp('fr','woodD',fr)
d=s/2-.09
grp('br','woodA',[b(.26,.12,2.5,0,-d,s/2,.03,(0,45,0)),b(.26,.12,2.5,0,d,s/2,.03,(0,-45,0)),b(.12,.26,2.5,d,0,s/2,.03,(45,0,0)),b(.12,.26,2.5,-d,0,s/2,.03,(-45,0,0))])
grp('ir','iron',[b(.40,.40,.22,x*(s/2-.17),y*(s/2-.17),z,.03) for x in(-1,1) for y in(-1,1) for z in(.10,s-.10)])

new('roof_ridge')  # 4.5 studs along X
L=4.5
grp('co','tile',[b(L,.95,.20,0,0,.10,.05),b(L,.78,.20,0,0,.30,.05),b(L,.62,.18,0,0,.49,.05)])
grp('cap','tile',[rod(.30,L/3-.03,(i-1)*L/3,0,.66) for i in range(3)])
grp('ov','tile',[rod(.35,.18,(i-1.5)*L/3-.09,0,.66) for i in range(1,4)])

new('ridge_end')
sh=[(-.75,0),(.75,0),(.80,.45),(.55,.95),(.62,1.35),(.36,1.20),(0,1.75),(-.36,1.20),(-.62,1.35),(-.55,.95),(-.80,.45)]
grp('sh','tile',[f'extrude2d({poly(sh)},0,.34) | bevel(all,.05) | rot(90,0,0) | align(y,center,0)'])
grp('bo','tile',['sphere(.30,segs=12,rings=6) | align(z,center,0) | scale(1,.55,1) | move(0,-.18,.72) | smooth(50)','torus(.44,.06,segs=16,rings=5) | rot(90,0,0) | move(0,-.17,.72) | smooth(50)'])

new('eave_trim')  # 4.5 studs = 3 tile columns, along X, faces -Y
grp('bd','woodD',[b(4.5,.22,.42,0,0,-.10,.04)])
grp('ro','tile',[x for i in range(3) for x in(disc(.31,.95,-1.98+1.5*i,.10,.30),disc(.36,.14,-1.98+1.5*i,-.42,.30,12,.03),disc(.17,.08,-1.98+1.5*i,-.52,.30,8))])
grp('pa','tile',[f'extrude2d({poly([(-.42,.02),(0,-.13),(.42,.02),(.42,.16),(0,.03),(-.42,.16)])},0,.95) | rot(90,0,0) | align(y,center,.10) | move({-1.23+1.5*i:.3f},0,.20)' for i in range(3)])

new('beam_end')  # bracket under an eave, projects to -Y
p=[(0,0),(1.9,0),(1.9,.32),(1.55,.42),(1.45,.62),(1.0,.70),(.9,.95),(0,1.05)]
p=[(x,-z) for x,z in p][::-1]
grp('br','woodA',[f'extrude2d({poly(p)},-.25,.25) | bevel(all,.045) | rot(90,0,0) | rot(0,0,-90)'])
grp('cap','woodD',[b(.72,.34,.30,0,-1.68,.14,.05),b(.80,.20,1.35,0,-.05,-.52,.05)])
grp('ir','iron',[b(.56,.14,.36,0,-1.92,-.16,.03)])

new('window_lattice')  # 3.4 w x 3.8 h, back on y=0, faces -Y
w=3.4;h=3.8
grp('fr','woodD',[b(w+.5,.42,.36,0,-.18,h),b(w+.9,.60,.30,0,-.27,-.05),b(.34,.36,h-.2,-w/2,-.16,h/2),b(.34,.36,h-.2,w/2,-.16,h/2)])
grp('ba','woodA',[b(.17,.17,h-.2,-w/2+w*(i+1)/7,-.20,h/2,.03,(0,0,j(6))) for i in range(6)]+[b(w-.3,.12,.18,0,-.12,h*.34,.03),b(w-.3,.12,.18,0,-.12,h*.70,.03)])
grp('pn','paper',[b(w-.2,.06,h-.2,0,-.03,h/2,0)])

def frayed(x0,x1,z0,z1,n,rag):
    q=[(x0,z1),(x0,z0+j(rag))]
    for i in range(1,n): q.append((x0+(x1-x0)*i/n+j(.02),z0+(rag if i%2 else -rag)*random.uniform(.3,1.6)))
    return q+[(x1,z0+j(rag)),(x1,z1)]
new('door_curtain')  # 4.4 wide, hangs down from z=0
grp('rod','woodA',[rod(.09,5.0,0,0,0,8)])
grp('lp','rope',[f'torus(.13,.045,segs=8,rings=5) | rot(0,90,0) | move({x},0,0)' for x in(-2.3,2.3)])
for i in range(4):
    x0=-2.2+1.1*i; q=frayed(x0+.03,x0+1.07,-2.7+j(.25),.02,9,.09)
    if i==2: q=[(x0+.03,.02),(x0+.03,-1.8),(x0+.22,-1.95),(x0+.30,-1.35),(x0+.42,-2.15),(x0+.6,-2.5),(x0+.78,-2.4),(x0+.92,-2.68),(x0+1.07,-2.55),(x0+1.07,.02)]
    grp(f's{i}x','curtain',[f'extrude2d({poly(q)},-.03,.03) | rot(90,0,0) | rot({4+j(5):.1f},0,0)'])

new('rope_span')  # 14 studs, 1.6 sag, hangs from its ends
pts=[(-7+i,0,-1.6*(1-(2*i/14-1)**2)) for i in range(15)]
grp('r','rope',[f'tube({poly(pts)},r=.07)'])
grp('kn','rope',[f'icosphere(.17,subdiv=1) | align(z,center,-.02) | move({x},0,0) | smooth(60)' for x in(-6.95,6.95)])

new('rope_coil')
grp('c','rope',[f'torus({r},.13,segs=18,rings=6) | rot({j(5):.1f},{j(5):.1f},{i*50}) | move({j(.06):.2f},{j(.06):.2f},{z}) | smooth(60)' for i,(r,z) in enumerate(((.85,.13),(.80,.36),(.72,.58),(.45,.14)))])
grp('t','rope',[f'tube({poly([(.8,.2,.5),(1.05,.0,.25),(1.25,-.35,.10),(1.65,-.45,.10),(1.95,-.2,.10)])},r=.12)'])

new('sign_board')  # bracket along -Y, origin on the wall
grp('ar','woodD',[b(.26,3.0,.26,0,-1.5,0),b(.20,1.5,.20,0,-.62,-.55,.03,(45,0,0)),b(.42,.20,1.6,0,-.08,-.45)])
grp('ch','iron',[f'torus(.12,.03,segs=8,rings=4) | rot({(i%2)*90},90,0) | move(0,{y},{-.24-.19*i:.2f})' for y in(-1.0,-2.4) for i in range(3)])
grp('fr','woodD',[b(.24,2.2,.20,0,-1.7,-.76),b(.24,2.2,.20,0,-1.7,-2.36),b(.24,.20,1.5,0,-.68,-1.56),b(.24,.20,1.5,0,-2.72,-1.56)])
grp('bd','sign',[b(.12,1.95,1.5,0,-1.7,-1.56,0)])

new('stone_lantern')
def sq(r): return poly([(r*math.cos(math.pi/4+k*math.pi/2),r*math.sin(math.pi/4+k*math.pi/2)) for k in range(4)])
grp('st','stone',[b(2.3,2.3,.45,0,0,.22,.09),b(1.7,1.7,.35,0,0,.60,.09),f'loft([(0.75,{sq(.80)}),(1.0,{sq(.62)}),(2.5,{sq(.58)}),(2.75,{sq(.78)})]) | bevel(sharp,.04)',b(1.75,1.75,.32,0,0,2.88,.08)]
 +[b(.30,.30,1.05,x*.52,y*.52,3.52,.05) for x in(-1,1) for y in(-1,1)]
 +[f'loft([(4.02,{sq(1.62)}),(4.24,{sq(1.70)}),(4.55,{sq(1.0)}),(4.85,{sq(.42)})]) | bevel(sharp,.04)',f'cyl(.30,.24,segs=10) | align(z,center,4.93)','sphere(.30,segs=10,rings=6) | scale(1,1,1.25) | align(z,center,5.28) | smooth(50)'])
grp('gl','paper',[b(.92,.92,1.0,0,0,3.52,0)])

new('fence')  # 6 studs along X
grp('po','woodD',[b(.42,.42,3.3,-2.8,0,1.62,.07,(0,2,0)),b(.42,.42,3.5,2.8,0,1.70,.07,(0,-2,4))])
grp('ra','woodA',[b(6.0,.20,.34,0,-.10,1.05,.04,(0,1.5,0)),b(6.0,.20,.34,0,-.10,2.35,.04,(0,-1.2,0))])
grp('pk','woodA',[f'extrude2d({poly([(-.24,0),(.24,0),(.24,k-.12*(i%2)),(.05,k+.14),(-.24,k-.1)])},-.07,.07) | bevel(all,.03) | rot(90,0,0) | rot(0,{j(4):.1f},0) | move({-2.1+.70*i:.2f},.10,.08)' for i,k in enumerate([2.9,3.1,2.7,3.0,1.9,3.05,2.85])])
grp('la','rope',[f'torus(.30,.055,segs=8,rings=4) | rot({a},0,0) | move({x},-.02,{z})' for x in(-2.8,2.8) for z in(1.05,2.35) for a in(12,-10)])

new('awning')  # 8 wide (X), 5 deep to -Y, back edge at y=0 z=7
grp('po','woodD',[b(.34,.34,6.2,x,-4.7,3.1,.05,(0,r,0)) for x,r in((-3.7,1.2),(3.7,-1.5))])
grp('ra','woodA',[b(8.2,.24,.26,0,-4.7,6.05),b(8.2,.24,.26,0,-.12,7.0)]+[b(.18,4.8,.18,x,-2.4,6.42,.03,(11.3,0,0)) for x in(-3.6,0,3.6)])
rows=[]
for a in range(7):
    t=a/6; rows.append([(-4.1+8.2*i/12,-5.05*t,7.22-.95*t-.34*math.sin(math.pi*t)*abs(math.sin(math.pi*i/6))) for i in range(13)])
grp('cl','awning',[f'sheet([{",".join(poly(r) for r in rows)}],t=0.05) | smooth(40)'])
grp('fl','awnflap',[f'extrude2d({poly(frayed(-4.1,4.1,-.62,.03,26,.10))},-.025,.025) | rot(90,0,0) | move(0,-5.05,6.27)'])

new('weeds')
it=[]
for i in range(34):
    a=random.uniform(0,6.28); r=random.uniform(.02,.62); H=random.uniform(.7,2.1)*(1.15-r*.8); ln=H*random.uniform(.25,.65); wd=random.uniform(.09,.16); d=a+j(.6); c=[]
    for k in range(4):
        t=k/3; cx=r*math.cos(a)+ln*t*t*math.cos(d); cy=r*math.sin(a)+ln*t*t*math.sin(d); z=H*(t-.18*t*t); ww=wd*(1-t)**.7+.008; nx,ny=-math.sin(d),math.cos(d); q=.03*(1-t)+.004
        c.append((z,[(cx+nx*ww,cy+ny*ww),(cx-q*math.cos(d),cy-q*math.sin(d)),(cx-nx*ww,cy-ny*ww)]))
    it.append('loft(['+','.join(f'({z:.3f},{poly(p)})' for z,p in c)+'])')
grp('bl','leaf',it)

new('rubble')
it=[]
for i in range(15):
    a=random.uniform(0,6.28); r=(i/15)**.6*1.7; s=random.uniform(.30,.62)*(1.25-r*.35)
    k=6; ra=[s*random.uniform(.75,1.2) for _ in range(k)]; ph=random.uniform(0,6); c=[]
    for z,m in((-.42*s,.80),(-.05*s,1.05),(.32*s,.88),(.52*s,.45)):
        dx,dy=j(.10*s),j(.10*s); c.append((z,[(dx+ra[q]*m*math.cos(ph+q*math.tau/k),dy+ra[q]*m*math.sin(ph+q*math.tau/k)) for q in range(k)]))
    it.append('loft(['+','.join(f'({z:.3f},{poly(p)})' for z,p in c)+f']) | flat() | rot({j(28):.0f},{j(28):.0f},0) | move({r*math.cos(a):.2f},{r*math.sin(a):.2f},{s*.34+max(0,.6-r*.45):.2f})')
grp('rk','stone',it)
grp('ti','tile',[f'extrude2d({poly([(-.45,.02),(0,-.15),(.45,.02),(.45,.14),(0,-.03),(-.45,.14)])},0,{l}) | rot({x},{y},{zz}) | move({px},{py},{pz})' for l,x,y,zz,px,py,pz in((1.0,70,20,40,1.2,-1.0,.25),(.8,95,-15,110,-1.3,-.9,.25),(.7,60,30,200,-.6,1.4,.3))])
grp('wd','woodA',[b(2.9,.34,.14,.2,-.7,.72,.03,(14,17,25)),b(2.0,.30,.14,-1.0,.5,.55,.03,(-20,-22,-60))])

for n in (sys.argv[1:] or F):
    p=f'{W}/sculta/{n}.sculta'; open(p,'w').write('\n'.join(F[n]))
    r=subprocess.run([S,'eval','--scene','--no-strict','--out',f'{W}/sculta/{n}.glb','--render',f'{W}/sculta/{n}.png','--view','iso','--size','380',p],capture_output=True,text=True)
    print(n,r.returncode,'' if r.returncode==0 else (r.stdout+r.stderr)[-500:])
f=sorted(glob.glob(W+'/sculta/*.png')); o=Image.new('RGB',(1900,380*(-(-len(f)//5))))
for i,p in enumerate(f):
    o.paste(Image.open(p).convert('RGB').resize((380,380)),(i%5*380,i//5*380)); ImageDraw.Draw(o).text((i%5*380+8,i//5*380+8),os.path.basename(p),fill=(255,0,0))
o.save(W+'/raw/props0.jpg')
