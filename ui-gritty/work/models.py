"""write Sculta sources for hand signs, medallion, items and fittings, then build GLBs"""
import os,subprocess
W=os.path.dirname(os.path.abspath(__file__));S=r'C:\Users\matvo\tools\sculta\bin\sculta.exe'
def build(n,src):
    p=f'{W}/sculta/{n}.sculta';open(p,'w').write(src);r=subprocess.run([S,'eval','--scene','--no-strict','--out',f'{W}/glb/{n}.glb',p],capture_output=True,text=True);print(n,(r.stdout+r.stderr).split('\n')[0][:200])
c=0
def seg(pts,r):
    """finger: tube with round tip and joint"""
    global c;c+=1;r*=1.36 if r<.15 else 1;P='['+','.join('(%.3f,%.3f,%.3f)'%p for p in pts)+']'
    o=[f't{c} = tube(bezier({P},segs=14),r={r})' if len(pts)>2 else f't{c} = tube({P},r={r})']
    for i,q in enumerate((pts[0],pts[-1])):o.append(f's{c}_{i} = sphere({r*(1.03 if i==0 else 1.0):.3f},segs=16) | move({q[0]:.3f},{q[1]:.3f},{q[2]:.3f})')
    return o
def pol(pts,r):
    o=[]
    for a,b in zip(pts,pts[1:]):o+=seg([a,b],r)
    return o
def palm(x,y,z,sx,sy,sz,rz=0):
    global c;c+=1;sx*=1.16;sy*=1.16;sz*=1.25;return [f'p{c} = sphere(1,segs=24) | scale({sx},{sy},{sz}) | rot(0,0,{rz}) | move({x},{y},{z})']
def arm(a,b,r=.2):
    o=pol([a,b],r)
    for i in range(4):   # bandage turns
        global c;c+=1;t=.12+i*.17;p=[a[k]+(b[k]-a[k])*t for k in range(3)]
        import math;ang=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]));o.append(f'w{c} = cyl({r*1.07:.3f},{r*.80:.3f},segs=28) | rot(0,90,0) | rot(0,0,{ang+(9 if i%2 else -8):.1f}) | move({p[0]:.3f},{p[1]:.3f},{p[2]:.3f})')
    return o
def mir(f):return f(-1)+f(1)
def sign1():
    o=mir(lambda s:arm((s*.98,-1.02,-.05),(s*.36,-.42,0))+palm(s*.24,-.2,0,.27,.34,.2,s*18)+pol([(s*.17,.0,.05),(s*.105,.42,.10),(s*.088,.90,.08)],.088))
    for i,y in enumerate((-.03,-.20,-.37)):
        s=1 if i%2 else -1;o+=pol([(s*.38,y+.03,.10),(s*.16,y+.02,.25),(-s*.24,y-.03,.22)],.082)
    o+=pol([(-.26,-.36,.18),(-.10,-.04,.33),(-.02,.16,.30)],.075)+pol([(.26,-.34,.18),(.15,-.05,.30),(.13,.14,.24)],.075);return o
def sign2():
    o=arm((.52,-1.08,-.05),(.22,-.5,0),.2)+arm((-1.08,-.62,.0),(-.48,-.34,.05),.19)+palm(.10,-.22,0,.27,.36,.2,8)+palm(-.32,-.28,.1,.24,.28,.17,-20)
    o+=pol([(-.02,.02,.06),(-.03,.5,.08),(-.03,.98,.06)],.092)+pol([(.17,.03,.05),(.17,.48,.07),(.16,.90,.05)],.09)
    o+=pol([(.32,.0,.0),(.36,.10,.10),(.30,-.02,.22)],.085)
    for i,y in enumerate((-.09,-.25,-.41,-.56)):o+=pol([(-.32,y+.02,.18),(-.02,y+.02,.30),(.34-.05*i,y-.03,.20)],.082)
    return o
def sign3():
    return mir(lambda s:arm((s*.92,-1.08,0),(s*.60,-.56,0),.19)+palm(s*.58,-.24,0,.27,.40,.15,s*-10)+palm(s*.52,.02,.0,.22,.20,.11)+pol([(s*.44,-.44,.08),(s*.24,-.47,.12),(s*.05,-.36,.12)],.082)+pol([(s*.42,-.02,.05),(s*.28,.26,.10),(s*.055,.47,.10)],.08)+pol([(s*.52,.06,.02),(s*.42,.46,.05),(s*.24,.80,.05)],.08)+pol([(s*.64,.04,.0),(s*.63,.46,.02),(s*.54,.86,.02)],.077)+pol([(s*.75,-.06,-.02),(s*.82,.26,0),(s*.86,.58,0)],.068))
def sign4():
    o=mir(lambda s:arm((s*1.08,-.72,0),(s*.58,-.34,0),.2)+palm(s*.40,-.24,0,.26,.30,.18,s*38)+pol([(s*.30,-.42,.12),(s*.10,-.52,.22),(-s*.05,-.44,.22)],.078))
    for i in range(4):
        for s in(-1,1):
            z=.10+(.11 if (i+(s>0))%2 else 0);y=-.22+i*.15;o+=pol([(s*(.42-.03*i),y,.06),(s*.14,y+.17,z+.08),(-s*(.36-.02*i),y+.42,z)],.074)
    return o
def sign5():
    return mir(lambda s:arm((s*.78,-1.08,0),(s*.24,-.56,0),.19)+palm(s*.17,-.2,.02,.19,.46,.2,s*4)+pol([(s*.10,.06,.14),(s*.092,.5,.15),(s*.085,.93,.12)],.083)+pol([(s*.21,.04,.02),(s*.20,.42,.03),(s*.17,.78,.02)],.08)+pol([(s*.29,-.02,-.08),(s*.29,.3,-.08),(s*.25,.58,-.08)],.074)+pol([(s*.13,-.30,.20),(s*.09,-.06,.28),(s*.075,.18,.26)],.07))
def sign6():
    o=arm((1.08,.62,0),(.52,.26,.02),.2)+arm((-1.08,-.72,0),(-.52,-.44,0),.19)+palm(-.26,-.42,0,.42,.17,.24,4)+palm(.24,.10,0,.36,.33,.24,14)
    for i,z in enumerate((.20,.05)):o+=pol([(-.10,-.44-.10*i,z),(.36,-.46-.11*i,z),(.86-.08*i,-.42-.11*i,z)],.084)
    for i in range(4):o+=pol([(.44-.19*i,.32,.12),(.40-.19*i,.12,.32),(.41-.185*i,-.16,.24)],.084)
    o+=pol([(.40,-.14,.22),(.10,-.20,.34),(-.12,-.12,.30)],.078)+pol([(-.42,-.30,.16),(-.30,-.10,.2),(-.18,.06,.16)],.078);return o
if __name__=='__main__':
    for i,f in enumerate((sign1,sign2,sign3,sign4,sign5,sign6)):build(f'sign{i+1}','\n'.join(f()))
    build('disc','''disc = cyl(1.0,0.14,segs=128) | move(0,0,0.07) | bevel(top_rim,0.03,2) | cut(cyl(0.80,0.2,segs=128),at=(0,0,0.18))
key = cyl(0.17,0.2,segs=48) | move(0,-0.93,0.12) | bevel(top_rim,0.025,2)''')
    # slim forged rail for posture: a drawn-out blade with a channel
    build('rail','''rail = extrude2d([(-2.75,0),(-2.45,-0.10),(2.45,-0.10),(2.75,0),(2.45,0.10),(-2.45,0.10)],0,0.09) | cut(box(4.84,0.085,0.2),at=(0,0,0.135))
stud_l = sphere(0.035,segs=20) | scale(1,1,0.6) | move(-2.53,0,0.09)
stud_r = sphere(0.035,segs=20) | scale(1,1,0.6) | move(2.53,0,0.09)''')
    build('bar','''def rr(w,h,c) = [(-w/2+c,-h/2),(w/2-c,-h/2),(w/2,-h/2+c),(w/2,h/2-c),(w/2-c,h/2),(-w/2+c,h/2),(-w/2,h/2-c),(-w/2,-h/2+c)]
bar = extrude2d(rr(3.4,0.26,0.03),0,0.09) | cut(box(3.24,0.13,0.2),at=(0,0,0.135))''')
    build('vplate','''def rr(w,h,c) = [(-w/2+c,-h/2),(w/2-c,-h/2),(w/2,-h/2+c),(w/2,h/2-c),(w/2-c,h/2),(-w/2+c,h/2),(-w/2,h/2-c),(-w/2,-h/2+c)]
plate = extrude2d(rr(3.0,0.92,0.10),0,0.13) | bevel(top_rim,0.03,2)
'''+'\n'.join(f'rivet{i} = sphere(0.07,segs=28) | scale(1,1,0.62) | move({x},{y},0.13)' for i,(x,y) in enumerate(((-1.32,.28),(-1.32,-.28),(1.32,.28),(1.32,-.28)))))
    # items
    build('it_kunai','''blade = loft([(0,[(-0.03,-0.012),(0.03,-0.012),(0.03,0.012),(-0.03,0.012)]),(0.25,[(-0.20,0),(0,-0.055),(0.20,0),(0,0.055)]),(1.15,[(-0.012,0),(0,-0.006),(0.012,0),(0,0.006)])])
neck = cyl(0.045,0.2,segs=20) | move(0,0,-0.02)
grip = cyl(0.062,0.55,segs=20) | move(0,0,-0.36)
'''+'\n'.join(f'wrap{i} = torus(0.062,0.022,segs=24) | rot({8 if i%2 else -8},0,0) | move(0,0,{-.60+i*.052:.3f})' for i in range(10))+'\nring = torus(0.115,0.03,segs=36) | rot(90,0,0) | move(0,0,-0.76)')
    bl=[(.10*(t/12)**2*1.6,t/12*1.98) for t in range(13)];L_=[(x-.045,z) for x,z in bl[:-1]]+[(bl[-1][0]-.035,1.93)];R_=[(x+.045,z) for x,z in bl[:-1]]
    build('it_katana',f'blade = extrude2d({[(round(x,3),round(z,3)) for x,z in R_]+[(round(bl[-1][0]+.03,3),2.06)]+[(round(x,3),round(z,3)) for x,z in L_[::-1]]},-0.014,0.014) | rot(90,0,0)\n'+'''guard = cyl(0.17,0.035,segs=40) | scale(1,0.8,1) | move(0,0,-0.02)
grip = cyl(0.052,0.62,segs=24) | scale(1.15,0.8,1) | move(0,0,-0.34)
'''+'\n'.join(f'wrap{i} = torus(0.053,0.017,segs=24) | scale(1.15,0.8,1) | rot(0,{26 if i%2 else -26},0) | move(0,0,{-.60+i*.058:.3f})' for i in range(10))+'\ncap = cyl(0.060,0.05,segs=24) | scale(1.15,0.8,1) | move(0,0,-0.67)')
    tri='extrude2d([(-0.62,-0.45),(-0.45,-0.58),(0.45,-0.58),(0.62,-0.45),(0.12,0.52),(-0.12,0.52)],-0.2,0.2) | subsurf(3)'
    build('it_rice',f'ball = {tri}\nwrap = {tri} | scale(1.045,1.045,1.10) | intersect(box(0.40,0.62,2),at=(0.02,-0.40,0))')
    build('it_bandage','roll = cyl(0.40,0.52,segs=72) | bevel(all,0.02,1)\n'+'\n'.join(f'ring{i} = torus({.07+i*.062:.3f},0.024,segs=60) | move({.004*(i%3)},0,{.255+.012*(i%2):.3f})' for i in range(6))+'\n'+'\n'.join(f'edge{i} = torus(0.402,0.012,segs=72) | rot({2 if i%2 else -3},{i-1},0) | move(0,0,{z})' for i,z in enumerate((-.2,-.06,.09,.2)))+'\ntail = sheet([[(-0.05,-0.40,z),(0.25,-0.41,z),(0.5,-0.36,z),(0.72,-0.44,z),(0.86,-0.40,z)] for z in [-0.25,0.0,0.25]],t=0.025)')
    build('it_scroll','''roll = cyl(0.24,1.35,segs=48) | rot(0,90,0)
end_a = cyl(0.13,1.70,segs=32) | rot(0,90,0)
cap_a = cyl(0.19,0.10,segs=32) | rot(0,90,0) | move(0.86,0,0)
cap_b = cyl(0.19,0.10,segs=32) | rot(0,90,0) | move(-0.86,0,0)
cord_a = torus(0.245,0.028,segs=40) | rot(0,90,0) | move(0.05,0,0)
cord_b = torus(0.245,0.028,segs=40) | rot(0,90,0) | move(-0.03,0,0)''')

    build('tplate','''def rr(w,h,c) = [(-w/2+c,-h/2),(w/2-c,-h/2),(w/2,-h/2+c),(w/2,h/2-c),(w/2-c,h/2),(-w/2+c,h/2),(-w/2,h/2-c),(-w/2,-h/2+c)]
plate = extrude2d(rr(7.6,2.1,0.20),0,0.16) | bevel(top_rim,0.04,2)
'''+'\n'.join(f'rivet{i} = sphere(0.095,segs=28) | scale(1,1,0.6) | move({x},{y},0.16)' for i,(x,y) in enumerate([(s*3.52,y) for s in(-1,1) for y in(-.72,0,.72)])))
    build('it_coin','''coin = cyl(0.9,0.14,segs=96) | bevel(top_rim,0.05,2) | cut(cyl(0.72,0.1,segs=96),at=(0,0,0.09)) | cut(box(0.42,0.42,1),at=(0,0,0))
lip = box(0.62,0.62,0.13) | cut(box(0.42,0.42,1),at=(0,0,0))
mark_a = box(0.08,0.30,0.12) | move(0,0.50,0)
mark_b = box(0.30,0.08,0.12) | move(-0.50,0,0)
mark_c = box(0.08,0.30,0.12) | move(0,-0.50,0)
mark_d = box(0.30,0.08,0.12) | move(0.50,0,0)''')


