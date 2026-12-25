W=r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d"
def rep(s,L):
    for a,b in L:
        assert a in s,("MISSING",a[:80]); s=s.replace(a,b)
    return s
# --- spires: own file and own seed, so the v1 rock set does not change
s=open(W+r"\models\make_rocks.py").read()
i=s.index("for i,m in enumerate(MAIN): crag("); 
s2=s[:i]+'''R=random.Random(23); lines[:]=["# EARTH v2: slim spires packed round the wall for a rugged skyline. Units are studs."]; frag[:]=["# Fracture cells of the spires."]
_lv=crag_levels
def crag_levels(rng,w,d,h,lean=(0,0),**k): k["taper"]=rng.uniform(.34,.50); k["ledge"]=.12; return _lv(rng,w,d,h,lean,**k)
SPIRES=[(-6.6,.5,1.5,1.4,4.4,(-.20,.03)),(-5.7,-.9,1.4,1.3,6.6,(-.14,.03)),(-3.9,.7,1.7,1.5,9.0,(-.07,-.01)),(-1.9,-1.0,1.5,1.4,8.6,(-.05,.05)),(-1.7,.9,1.6,1.4,10.3,(-.02,-.03)),
        (.75,.6,1.6,1.5,10.6,(.03,-.02)),(1.0,-1.35,1.3,1.2,7.6,(.03,.07)),(2.9,.6,1.7,1.5,9.7,(.07,-.01)),(4.55,-.8,1.5,1.3,7.9,(.12,.03)),(5.9,.5,1.5,1.4,6.7,(.19,.0)),(6.7,-.5,1.3,1.2,4.1,(.28,.02)),
        (-6.2,-1.9,1.3,1.1,2.7,(-.24,.05)),(-4.3,-2.5,1.4,1.2,3.3,(-.08,.12)),(-2.1,-2.7,1.3,1.1,2.4,(.02,.12)),(-.1,-2.75,1.5,1.2,3.6,(-.03,.11)),(2.0,-2.7,1.3,1.1,2.8,(.08,.12)),(3.9,-2.55,1.5,1.2,3.4,(.12,.10)),(5.9,-1.9,1.3,1.1,2.6,(.26,.05))]
for i,m in enumerate(SPIRES): crag("spire%d"%i,*m,nchip=6,nfr=4 if m[4]>4 else 2,steps=2,nnotch=1 if m[4]>4 else 0)
open(OUT+"/earth_spires.sculta","w").write("\\n".join(lines)+"\\n"); open(OUT+"/earth_spire_fragments.sculta","w").write("\\n".join(frag)+"\\n")
json.dump(meta["crags"],open(OUT+"/earth_spires.json","w"),indent=0); print("spires",len(lines),len(frag))
'''
open(W+r"\models\make_spires.py","w").write(s2)
# --- v2 dust sheets: same painter, but the cloud winds up into a spiral and opens early
t=open(W+r"\models\make_textures.py").read()
t=rep(t,[('"textures")','"textures-v2")'),
("px=X+wx*wk; py=Y+wy*wk","_r=np.hypot(X,Y); tw=(.25+2.3*t)*np.clip(1.05-_r,0,1)**1.1; _c,_s=np.cos(tw),np.sin(tw); px=(X*_c-Y*_s)+wx*wk*1.3; py=(X*_s+Y*_c)*(1.0+.10*np.sin(ga))+wy*wk*1.3"),
("gk=np.clip((t-.30)/.62,0,1)","gk=np.clip((t-.13)/.76,0,1)"),("rng.uniform(.46,.60),rng.uniform(-.6,.6)","rng.uniform(.24,.44),rng.uniform(-.7,.7)"),
("m=int(rng.integers(6,8)) if kind==\"puff\" else 6","m=int(rng.integers(5,8)) if kind==\"puff\" else 5"),("d=rng.uniform(.30,.52); r=rng.uniform(.25,.42)","d=rng.uniform(.34,.58); r=rng.uniform(.20,.42)"),
("rr=R0*(.62+.38*(1-(1-t)**2.4))","rr=R0*(.62+.38*(1-(1-t)**2.4))*(1.12-.50*np.clip(q0,0,1))"),("span=rng.uniform(2.7,3.7)","span=rng.uniform(3.4,5.2)"),("wid=rng.uniform(.36,.50)","wid=rng.uniform(.26,.42)"),
])
open(W+r"\models\make_textures_v2.py","w").write(t)
