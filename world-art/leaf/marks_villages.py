"""One brush mark per village, drawn as the plain thing it is named after. Own drawings; white paint, tinted in Roblox."""
import math, os, sys, numpy as np
from PIL import Image, ImageDraw
from marks import Mark, OUT
def arc(cx,cy,rx,ry,a0,a1,n=9): return [(cx+rx*math.cos(math.radians(a)),cy+ry*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]
def rot(P,a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return [(x*c-y*s,x*s+y*c) for x,y in P]
def leaf(m):  # a broad pointed leaf hanging from its stalk, open veins
    a=-32; m.stroke(rot([(0,.60),(-.26,.47),(-.46,.14),(-.40,-.24),(-.18,-.54),(.02,-.80)],a),.135,.35,(.35,.12)); m.stroke(rot([(0,.60),(.27,.45),(.45,.10),(.38,-.26),(.18,-.55),(.02,-.80)],a),.135,.45,(.35,.12))
    m.stroke(rot([(.10,.96),(.02,.66),(-.02,.2),(.02,-.24),(.02,-.60)],a),.085,.25,(.95,.15))
    for z,l in((.30,.27),(.02,.31),(-.25,.21)):
        for s in(-1,1): m.stroke(rot([(s*.02,z-.09),(s*l*.55,z+.03),(s*l,z+.15)],a),.052,.35,(.9,.2))
def cloud(m):  # heaped cloud over two flat drifting lines
    m.stroke([(-.80,-.16)]+arc(-.55,.06,.24,.22,215,80,6)+arc(-.12,.30,.36,.36,165,25,8)+arc(.44,.14,.27,.25,95,-55,7)+[(.66,-.18)],.135,.4,(.4,.5)); m.stroke([(-.84,-.20),(-.2,-.25),(.40,-.22),(.86,-.19)],.12,.6,(.5,.25)); m.stroke([(-.46,-.47),(0,-.51),(.60,-.46)],.09,.8,(.5,.2)); m.stroke(arc(-.10,.17,.17,.15,170,30,6),.06,.6,(.6,.2))
def sand(m):  # one big dune with a sharp crest, wind ripples, low sun
    m.stroke([(-.90,-.42),(-.52,-.20),(-.16,.18),(.12,.34)],.15,.35,(.3,.5)); m.stroke([(.10,.35),(.24,.08),(.46,-.18),(.90,-.42)],.13,.4,(.8,.3)); m.stroke([(.10,.32),(.02,.04),(.12,-.16),(-.04,-.40)],.075,.5,(.8,.1))
    m.stroke([(-.86,-.56),(-.2,-.52),(.3,-.58),(.88,-.54)],.09,.75,(.5,.25)); [m.stroke([(x-.17,z),(x,z+.035),(x+.17,z)],.045,.6,(.5,.2)) for x,z in((-.34,-.22),(-.42,-.38),(.44,-.36))]
    m.stroke(arc(-.44,.52,.17,.17,100,455,12),.085,.35,(.6,.5))
def mist(m):  # low hills half lost behind bands of drifting mist
    m.stroke([(-.62,.02),(-.36,.36),(-.20,.50),(-.02,.32),(.14,.10)],.12,.45,(.35,.3)); m.stroke([(.10,.20),(.28,.40),(.40,.42),(.64,.08)],.10,.6,(.3,.3))
    m.stroke([(-.90,-.08),(-.50,-.01),(-.1,-.10),(.32,-.02),(.70,-.09)],.12,.7,(.4,.15)); m.stroke([(-.56,-.32),(-.14,-.25),(.30,-.34),(.90,-.26)],.12,.75,(.4,.15)); m.stroke([(-.80,-.55),(-.30,-.49),(.12,-.57),(.50,-.52)],.095,.85,(.4,.1))
def stone(m):  # a split boulder
    m.stroke([(-.74,-.46),(-.80,-.06),(-.50,.40),(-.10,.60)],.16,.35,(.6,.7)); m.stroke([(-.14,.60),(.36,.48),(.70,.10),(.78,-.44)],.16,.4,(.8,.6)); m.stroke([(-.78,-.50),(-.1,-.56),(.82,-.49)],.15,.5,(.6,.4))
    m.stroke([(.02,.52),(-.12,.20),(.10,-.02),(-.04,-.34)],.08,.3,(.9,.08)); m.stroke([(.10,.0),(.34,-.12),(.42,-.28)],.055,.4,(.8,.1)); m.stroke([(-.52,.08),(-.40,-.10),(-.44,-.26)],.055,.6,(.7,.1))
def snow(m):  # six-armed flake, hand made and a little uneven
    for i in range(6):
        a=90+i*60; l=.80+(.03 if i%2 else -.02); d=lambda r,t,a=a:(r*math.cos(math.radians(a))-t*math.sin(math.radians(a)),r*math.sin(math.radians(a))+t*math.cos(math.radians(a)))
        m.stroke([d(.05,0),d(l*.5,.012),d(l,0)],.095,.35,(.8,.25))
        for s in(-1,1): m.stroke([d(.42,0),d(.55,s*.11),d(.64,s*.21)],.07,.4,(.85,.2))
def waterfall(m):  # water dropping between two rock shoulders into spray
    m.stroke([(-.88,.50),(-.56,.56),(-.34,.46),(-.38,.10),(-.46,-.30)],.13,.4,(.4,.3)); m.stroke([(.88,.50),(.58,.58),(.34,.46),(.40,.08),(.46,-.30)],.13,.45,(.4,.3))
    for x,z0,z1,w in((-.17,.52,-.34,.085),(.01,.58,-.42,.10),(.18,.50,-.32,.08)): m.stroke([(x,z0),(x+.015,.1),(x-.01,z1)],w,.6,(.7,.3))
    m.stroke([(-.80,-.56),(-.40,-.44),(-.04,-.58),(.34,-.45),(.80,-.57)],.115,.5,(.4,.25)); m.stroke([(-.46,-.76),(0,-.71),(.44,-.77)],.075,.8,(.4,.2))
def whirlpool(m):  # flattened, seen from above at a slant, with broken outer water: not a flat spiral badge
    P=[((.10+.80*(1-u))*math.cos(u*4.6*math.pi+.5),-.04+(.05+.45*(1-u))*math.sin(u*4.6*math.pi+.5)-.10*u) for u in np.linspace(0,1,34)]
    m.stroke(P[:14],.125,.5,(.25,.9)); m.stroke(P[13:27],.10,.4,(.9,.8)); m.stroke(P[26:],.075,.3,(.9,.3))
    m.stroke([(-.86,.46),(-.50,.60),(-.10,.62)],.08,.8,(.4,.15)); m.stroke([(.10,-.68),(.50,-.62),(.84,-.42)],.08,.8,(.4,.15))
V=dict(leaf=(leaf,(92,38,30)),cloud=(cloud,(58,64,82)),sand=(sand,(146,104,58)),mist=(mist,(52,74,82)),stone=(stone,(96,76,62)),snow=(snow,(92,112,132)),waterfall=(waterfall,(36,78,86)),whirlpool=(whirlpool,(30,56,86)))
if __name__=='__main__':
    want=sys.argv[1:] or list(V); sh=Image.new('RGB',(2048,1100),(24,20,18)); d=ImageDraw.Draw(sh)
    from PIL import ImageFont
    f=ImageFont.truetype('georgia.ttf',30)
    for i,n in enumerate(V):
        if n in want: m=Mark(); V[n][0](m); im=m.save('village_'+n,.42,7 if n=='leaf' else 0)
        else: im=Image.open(os.path.join(OUT,f'village_{n}.png'))
        t=Image.new('RGB',(1024,1024),V[n][1]); t.paste(Image.new('RGB',(1024,1024),(222,206,172)),mask=im.split()[3]); x,y=(i%4)*512,(i//4)*550; sh.paste(t.resize((500,500),Image.LANCZOS),(x+6,y+6)); d.text((x+256,y+526),n.capitalize(),font=f,fill=(222,206,172),anchor='mm')
    sh.save(os.path.join(OUT,'village-marks.jpg'),quality=92); print('ok')
