import math, random, os
TAU=2*math.pi
D=os.path.dirname(os.path.abspath(__file__))
def se(a,b,cx=0,cy=0,p=0.85,n=28):
    o=[]
    for i in range(n):
        t=2*math.pi*i/n; c,s=math.cos(t),math.sin(t)
        o.append((cx+a*math.copysign(abs(c)**p,c), cy+b*math.copysign(abs(s)**p,s)))
    return o
def P(l): return "["+",".join("(%.4f,%.4f)"%q for q in l)+"]"
def P3(l): return "["+",".join("(%.4f,%.4f,%.4f)"%q for q in l)+"]"
def loft(rows): return "loft(["+",".join("(%.4f,%s)"%(z,P(pts)) for z,pts in rows)+"])"
L=[]
def part(n,rows,piv,sm=60):
    L.append(f"{n} = {loft(rows)} | smooth({sm}) | pivot(({piv[0]:.4f},{piv[1]:.4f},{piv[2]:.4f}))")
E=se
part("pelvis",[(0.78,E(.150,.104)),(0.80,E(.166,.118)),(0.86,E(.176,.126)),(0.95,E(.166,.117)),(1.02,E(.143,.101)),(1.06,E(.135,.095))],(0,0,.95))
part("sash",[(0.975,E(.158,.114)),(0.985,E(.170,.126)),(1.055,E(.163,.121)),(1.068,E(.150,.108))],(0,0,.95))
part("chest",[(1.03,E(.133,.094)),(1.12,E(.143,.101)),(1.24,E(.176,.118)),(1.34,E(.197,.124)),(1.41,E(.190,.113)),(1.455,E(.140,.092)),(1.485,E(.082,.074)),(1.50,E(.070,.066))],(0,0,1.05))
part("collar",[(1.445,E(.098,.088,0,0)),(1.45,E(.106,.096)),(1.515,E(.078,.078)),(1.52,E(.070,.070))],(0,0,1.05))
part("neck",[(1.46,E(.058,.058,0,.004,1)),(1.58,E(.052,.054,0,-.004,1))],(0,0,1.50))
part("head",[(1.553,E(.034,.040,0,-.034,1)),(1.566,E(.052,.062,0,-.026,1)),(1.60,E(.074,.092,0,-.010,.95)),(1.645,E(.086,.106,0,-.001,.95)),(1.70,E(.091,.112,0,.004,.95)),(1.745,E(.085,.104,0,.008,1)),(1.78,E(.062,.077,0,.012,1)),(1.796,E(.032,.040,0,.013,1)),(1.80,E(.010,.012,0,.013,1))],(0,0,1.54))
part("band",[(1.672,E(.0915,.1125,0,.004,.95)),(1.674,E(.096,.117,0,.004,.95)),(1.712,E(.0945,.1155,0,.005,.95)),(1.714,E(.089,.110,0,.005,.95))],(0,0,1.54))
for s,n in((1,"L"),(-1,"R")):
    x=.205*s
    L.append(f"shoulder{n} = sphere(0.066) | scale(1,1.05,1) | move({x:.4f},0,1.405) | smooth(70) | pivot(({x:.4f},0,1.405))")
    part("uparm"+n,[(1.14,E(.041,.043,x+.012*s,0,1)),(1.18,E(.049,.051,x+.012*s,0,1)),(1.28,E(.055,.058,x+.009*s,0,1)),(1.37,E(.062,.066,x+.003*s,0,1)),(1.42,E(.046,.052,x,0,1))],(x,0,1.405))
    xe=x+.012*s
    part("loarm"+n,[(0.915,E(.027,.032,xe,-.004,1)),(0.97,E(.036,.040,xe,-.003,1)),(1.07,E(.046,.049,xe,0,1)),(1.13,E(.047,.049,xe,0,1)),(1.165,E(.036,.039,xe,0,1))],(xe,0,1.155))
    part("wrap"+n,[(0.915,E(.033,.037,xe,-.004,1)),(0.92,E(.037,.041,xe,-.004,1)),(1.03,E(.0475,.051,xe,-.001,1)),(1.036,E(.043,.046,xe,-.001,1))],(xe,0,1.155))
    part("hand"+n,[(0.795,E(.014,.030,xe,-.010,.8)),(0.81,E(.021,.040,xe,-.010,.8)),(0.86,E(.025,.044,xe,-.008,.8)),(0.90,E(.023,.034,xe,-.005,.9)),(0.93,E(.021,.026,xe,-.004,1))],(xe,-.004,.915))
    h=.092*s
    part("thigh"+n,[(0.455,E(.050,.055,h,0,1)),(0.50,E(.061,.066,h,0,1)),(0.62,E(.074,.080,h,0,1)),(0.76,E(.086,.095,h,0,1)),(0.88,E(.084,.098,h,0,1)),(0.94,E(.052,.066,h,0,1))],(h,0,.90))
    part("shin"+n,[(0.085,E(.036,.044,h,.004,1)),(0.16,E(.043,.050,h,.006,1)),(0.30,E(.058,.066,h,.010,1)),(0.42,E(.059,.062,h,.003,1)),(0.50,E(.040,.044,h,0,1))],(h,0,.48))
    part("gaiter"+n,[(0.10,E(.044,.052,h,.004,1)),(0.105,E(.048,.056,h,.004,1)),(0.27,E(.0605,.069,h,.009,1)),(0.277,E(.054,.062,h,.009,1))],(h,0,.48))
    part("foot"+n,[(0.0,E(.045,.120,h,-.050,.75)),(0.012,E(.050,.126,h,-.050,.75)),(0.045,E(.047,.112,h,-.044,.8)),(0.075,E(.042,.078,h,-.016,.9)),(0.115,E(.038,.047,h,.004,1))],(h,0,.09))
open(D+"/figure.sculta","w").write("\n".join(L)+"\n")

# ---------- fx parts
rnd=random.Random(7); F=[]
def sheet(rows,t=0,closed="false"): return "sheet(["+",".join(P3(r) for r in rows)+f"],t={t},closed={closed})"
# ribbon strip: x 0..1 length, y -.5...5 width
n=240
F.append("strip = "+sheet([[(i/n,-.5+j/4,0) for i in range(n+1)] for j in range(5)],0.002))
# jag crown: open shell, bottom ring to spiked top, unit radius / unit height
def crown(name,seed,teeth,flare,lo,hi,curl=0.0):
    r=random.Random(seed); seg=teeth*4; top=[]
    for i in range(teeth):
        h=r.uniform(lo,hi); w=r.uniform(.10,.22)
        top+=[w, w+(h-w)*.42, h, w+(h-w)*.30]
    rows=[]
    for k in range(6):
        f=k/5; row=[]
        for i in range(seg+1):
            j=i%seg; z=top[j]*f; a=2*math.pi*i/seg + curl*z
            rr=1+flare*(z**1.4); row.append((rr*math.cos(a),rr*math.sin(a),z))
        rows.append(row)
    F.append(f"{name} = "+sheet(rows,0.004))
crown("crownA",3,26,.55,.35,1.0); crown("crownB",9,34,.25,.25,1.0,.5); crown("crownC",21,18,.95,.3,1.0,.25)
# shards: leaf blade along +z
F.append("spike = revolve([(0,0),(0.055,0.18),(0.075,0.34),(0.035,0.68),(0,1)],segs=4)")
F.append("drop = revolve([(0,0),(0.16,0.10),(0.22,0.28),(0.17,0.50),(0.06,0.80),(0,1)],segs=12) | smooth(60)")
F.append("bead = icosphere(0.5,subdiv=2) | smooth(80)")
# flat crescents, unit radius, various spans
def cres(name,span,w,skew=.5,seg=40):
    a=[];b=[]
    for i in range(seg+1):
        f=i/seg; t=math.radians(span)*(f-.5); ww=w*(math.sin(math.pi*f**(.5+skew))**.8)
        a.append((math.cos(t),math.sin(t))); b.append(((1-ww)*math.cos(t),(1-ww)*math.sin(t)))
    pts=a+b[-2:0:-1]
    F.append(f"{name} = extrude2d({P(pts)},0,0.002)")
cres("cresA",110,.10,.9); cres("cresB",60,.055,.7); cres("cresC",200,.07,1.1); cres("cresD",35,.035,.5)
# four-point glint, flat
g=[]
for i in range(8):
    r=1 if i%4==0 else (.62 if i%2==0 else .085); t=math.pi*i/4; g.append((r*math.cos(t),r*math.sin(t)))
F.append(f"glint = extrude2d({P(g)},0,0.004)")
rows=[[((1+.60*(k/12)**1.6)*math.cos(TAU*i/96),(1+.60*(k/12)**1.6)*math.sin(TAU*i/96),k/12) for i in range(97)] for k in range(13)]
F.append("flare = "+sheet(rows,0.002))
r=random.Random(31); g=[]
for i in range(30):
    a=TAU*i/30; g+=[(r.uniform(.40,.52)*math.cos(a-TAU/60),r.uniform(.40,.52)*math.sin(a-TAU/60)),((1 if i%5==0 else r.uniform(.58,.86))*math.cos(a+r.uniform(-.05,.05)),(1 if i%5==0 else r.uniform(.58,.86))*math.sin(a+r.uniform(-.05,.05)))]
F.append(f"star = extrude2d({P(g)},0,0.002)")
F.append("disc = cyl(1,0.002,segs=96)")
open(D+"/fx.sculta","w").write("\n".join(F)+"\n")

# ---------- seal fracture plates (irregular polar cells covering r<2.3)
rnd=random.Random(12); rings=[0,.42,.95,1.5,2.3]; cnt=[5,9,13,16]
nodes={}
def node(ri,ang_i,N,key):
    if key not in nodes:
        a=2*math.pi*(ang_i+rnd.uniform(-.28,.28))/N; r=rings[ri]*(1+(rnd.uniform(-.13,.13) if ri<4 else 0)); nodes[key]=(a,r)
    return nodes[key]
S=[]; k=0
# boundaries at each ring: polyline of jittered points, 32 per ring shared by both sides
B={}
for ri in range(1,5):
    M=48; B[ri]=[(2*math.pi*i/M, rings[ri]*(1+(rnd.uniform(-.09,.09) if ri<4 else 0))) for i in range(M)]
def arc(ri,i0,i1): return [B[ri][i%48] for i in range(i0,i1+1)]
for ri in range(4):
    N=cnt[ri]; cuts=sorted(set(int(round((i+rnd.uniform(-.25,.25))*48/N))%48 for i in range(N)))
    for c in range(len(cuts)):
        i0=cuts[c]; i1=cuts[(c+1)%len(cuts)]
        if i1<=i0: i1+=48
        poly=[(r*math.cos(a),r*math.sin(a)) for a,r in arc(ri+1,i0,i1)]
        if ri==0: poly.append((0.02,0.01))
        else: poly+=[(r*math.cos(a),r*math.sin(a)) for a,r in reversed(arc(ri,i0,i1))]
        S.append(f"plate{k:02d} = extrude2d({P(poly)},0,0.004)"); k+=1
open(D+"/plates.sculta","w").write("\n".join(S)+"\n"); print(k,"plates")

