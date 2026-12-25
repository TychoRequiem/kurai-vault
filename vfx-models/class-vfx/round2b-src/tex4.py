"""Sheets of the Medical, Genjutsu and Chalk Dog skills in the look of the game. python tex4.py <skill>"""
import sys
from tex3 import *
def resize(a,w,h): return np.dstack([np.asarray(Image.fromarray(np.clip(a[...,i]*255,0,255).astype(np.uint8)).resize((w,h),Image.LANCZOS),float)/255 for i in range(a.shape[2])])
def silk(sk,name="silk",seed=3,rows_=4):
    """living light: a bundle of fine glowing threads along u, bright heart, soft falloff, frayed ends; rows: growing, full, thinning, last threads"""
    W,H=1024,1024//rows_; y,x=np.mgrid[0:H,0:W]; u=x/W; v=(y-H/2)/(H/2); r=np.random.default_rng(seed); wv=fbm(W,H,2,seed,3,.5,2.)-.5; R=[]
    for k in range(rows_):
        g=np.zeros((H,W)); a0=[.35,.02,.03,.08][k]; a1=[.98,.985,.97,.93][k]; f=np.clip((u-a0)/(a1-a0),0,1); en=np.clip(f*4,0,1)**.8*np.clip((1-f)*5,0,1)**.7*((u>a0)&(u<a1))
        for i in range([22,34,22,12][k]):
            o=r.normal(0,.30); ph=r.uniform(0,6.28); c=(o*(.55+.45*np.sin(PI*f))+.16*np.sin(u*r.uniform(4,11)+ph)+wv*.4)*(1-.35*f**3); w=r.uniform(.010,.034)*[1,1,.9,.8][k]; d=np.abs(v-c); br=.65+.35*np.sin(u*r.uniform(8,26)+ph); g+=(np.exp(-(d/w)**2)*.75+np.exp(-(d/(w*4.5))**2)*.16)*br*r.uniform(.5,1)
        g+=np.exp(-((v-wv*.4)/(.24))**2)*[.35,.50,.22,.05][k]*(.6+.8*fbm(W,H,6,seed+k,4,.6,3.)); g*=en*np.clip((1-np.abs(v))*5,0,1)
        if k>=2: g*=1-[0,0,.55,.85][k]*ss(fbm(W,H,7,seed+20+k,4,.6,2.5),.40,.62)
        al=margin(np.clip(1-np.exp(-g*1.5),0,1),3); R.append(rgba(np.clip(.70+.30*ss(g,.25,1.3),0,1),al))
    save(sk,name,np.concatenate(R,0))
def glow(sk,name="glow",N=256): x,y=xy(N); r=np.hypot(x,y); save(sk,name,rgba(np.clip(.55+.6*np.exp(-(r/.25)**2),0,1),framed(np.clip(np.exp(-(r/.36)**2)*(1-ss(r,.75,.98)),0,1),2)))
def wave(sk,name="wave",seed=8):
    """soft ring of light over the ground, 2x2: bright narrow front, long feathered inside made of threads; growing, wide, breaking, gone"""
    N=512; x,y=xy(N); r=np.hypot(x,y); th=np.arctan2(y,x); C4=[]
    for k in range(4):
        n=map_coordinates(fbm(N,N,8,seed,5,.6),[(r*46)%N,(th/(2*PI)*N*5)%N],order=1,mode="grid-wrap"); R=.88+.03*np.sin(th*5+k)+.025*(n-.5); d=R-r; fr=np.exp(-(d/.022)**2)*(d>-.08); tail=np.where(d>0,np.exp(-d/([.16,.30,.26,.20][k])),0)*(.10+1.3*ss(n,.40,.80)); g=fr*1.1+tail*.75
        if k>=2: g*=1-[0,0,.7,1.][k]*ss(fbm(N,N,5,seed+k,4,.6),.36,.58)
        al=framed(np.clip(1-np.exp(-g*1.5),0,1)*(r<.97),3); C4.append((np.clip(.72+.4*fr,0,1),al))
    save(sk,name,quad_sheet(C4))
def cord_sheet(sk,name="cord",c1=(.86,.80,.66),c2=(.20,.52,.38)):
    """hand-twisted cord of bandage linen with a jade strand; u along, v round; colour + normal + glow (light between the strands)"""
    N=512; y,x=np.mgrid[0:N,0:N]/N; t=(x*4+y*1.)%1; k3=np.floor(((x*4+y)%3+3)%3); d=np.abs(t-.5); h=np.sqrt(np.clip(.25-(t-.5)**2,0,1))*2; fib=noise(N,N,2.,2.,5); fi=.5+.5*np.sin((x*4+y)*2*PI*7+(x-y)*18+fib*4); g=(.34+.66*h**.8)*(.86+.18*fi)*(.90+.2*fib); col=np.where((np.floor(x*4+y)%2==0)[...,None],np.array(c1),np.array(c2)); li=(1-ss(.5-d,.02,.11))[...,None]; savec(sk,name+"_color",col*g[...,None]*1.12*(1-li)+np.array([.50,.92,.70])*li); H=h*30+fi*2.2; n=normal(H,.35); savec(sk,name+"_normal",n*.5+.5); savec(sk,name+"_glow",np.dstack([1-ss(.5-d,.02,.12)]*3))
# ---------------------------------------------------------------- medical
def second_heart(): sk="second_heart"; [os.remove(f"{folder(sk)}/{f}") for f in os.listdir(folder(sk)) if f.endswith(".png")]; cord_sheet(sk); silk(sk); wave(sk); motes(sk)
def motes(sk,name="mote"):
    """2x2 particles: little seeds of light with a soft tail"""
    N=128; out=[]
    for k in range(4): x,y=xy(N); y2=y+.25; g=np.exp(-((x/(.13+.03*k))**2+(y2/(.16+.03*k))**2))+.55*np.exp(-(x/(.05+.05*np.clip(y2+.1,0,1)))**2)*np.clip(1-(y2)/.95,0,1)*(y2>0); out.append((np.clip(.5+.6*g,0,1),framed(np.clip(1-np.exp(-g*2.2),0,1),3)))
    save(sk,name,quad_sheet(out))
def shed_skin():
    """the husk: like an insect skin, thin and horny, amber-jade, with ridges and veins; 4 stages: whole, cracked, breaking, last shreds. colour is grey (tint), glow = the split and the cracks"""
    sk="shed_skin"; N=512; silk(sk,seed=6); flakes(sk); smoke(sk); motes(sk); F=fbm(N,N,4,3,5,.6); r=np.random.default_rng(4); P=r.random((46,2)); y,x=np.mgrid[0:N,0:N]/N
    D=np.sort(np.stack([np.hypot(np.abs((x-a+.5)%1-.5),np.abs((y-b+.5)%1-.5)) for a,b in P]),0); vein=D[1]-D[0]; rid=.5+.5*np.sin((y*13+.35*np.sin(x*2*PI)+F*.6)*2*PI); g=.50+.26*rid+.20*(F-.5)+.22*(1-ss(vein,.004,.022)); H=rid*14+(1-ss(vein,.0,.03))*8+F*10; n=normal(blur(H,1.2),.45); g=np.clip(g*(.75+.5*np.clip(n@np.array([-.4,.6,.69]),0,1)),0,1); fld=.55*F+.45*ss(D[0]/D[0].max(),0,1); fld=(fld-fld.min())/(fld.max()-fld.min()); C4=[];G4=[]
    for k in range(4):
        cut=[-1,.20,.42,.66][k]; al=ss(fld,cut,cut+.015)*(.90+.10*rid); e=(1-ss(fld,cut+.01,cut+.05))*al if k else np.zeros((N,N)); cr=(1-ss(vein,.0,.010))*(k>0)*ss(F,.42,.55); C4.append((np.clip(g+.35*e,0,1),al)); G4.append(np.clip(e+cr*.8,0,1))
    save(sk,"husk",quad_sheet(C4)); savec(sk,"husk_glow",np.dstack([np.concatenate([np.concatenate(G4[:2],1),np.concatenate(G4[2:],1)],0)]*3)); savec(sk,"husk_normal",np.tile(n*.5+.5,(2,2,1)))
# ---------------------------------------------------------------- genjutsu
def moth_lantern():
    sk="moth_lantern"; N=1024; silk(sk,seed=12); glow(sk); smoke(sk); motes(sk)
    # wing: painted moth wing, root at the left middle; own pattern: bands and scallops, no eye spots. 2x2: upper wing, lower wing, upper worn, lower worn
    M=512; x,y=xy(M); X=(x+1)/2; out=[];gl=[]; n1=fbm(M,M,5,4,5,.6); n2=fbm(M,M,14,9,4,.6)
    for k in range(4):
        low=k%2; t=X; top=(.80*np.sin(PI*np.clip(t*.80+.06,0,1))**.75*(1-.10*np.sin(t*9)) if not low else .72*np.sin(PI*np.clip(t*.92+.04,0,1))**.65); bot=(.42*np.sin(PI*np.clip(t*.95+.03,0,1))**.7 if not low else .74*np.sin(PI*np.clip(t*.88+.05,0,1))**.6); s_=.020*np.sin(np.arctan2(y,X)*22); lim=.93+.035*np.sin(y*9)+s_; rr=np.hypot(X,y*.55); d=np.minimum(np.minimum(top+y,bot-y),(lim-rr)*1.2); al=ss(d,0,.012)
        an=np.arctan2(y,X+.06); vein=np.abs(np.sin(an*11+.3*np.sin(X*6))); ve=(1-ss(vein,.02,.10))*(X>.04); band=ss(np.sin(rr*17+n1*2.2+an*.8),.15,.65); g=.50+.26*band-.22*ss(rr,.72,.90)+.30*ss(rr,.86,.90)-.28*ve+.22*(n2-.5)+.20*np.exp(-((rr-.0)/.30)**2); g*=.80+.20*ss(d,0,.06)
        if k>1: al*=ss(.55*n1+.45*(1-rr),.42,.46)
        out.append((np.clip(g,0,1),framed(al,3))); gl.append(np.clip(band*.55+.4*np.exp(-(rr/.4)**2)-ve*.4,0,1)*al)
    save(sk,"wing",quad_sheet(out)); savec(sk,"wing_glow",np.dstack([np.concatenate([np.concatenate(gl[:2],1),np.concatenate(gl[2:],1)],0)]*3))
    # lantern paper: the village lantern in moon colours: ribs, stains, a soft shadow like a crescent; u round, v up
    N=512; y,x=np.mgrid[0:N,0:N]/N; P=mat("paper_screen","color")[60:150,40:240].mean(2); P=np.asarray(Image.fromarray((P*255).astype(np.uint8)).resize((N,N),Image.LANCZOS),float)/255; f=fbm(N,N,4,31,5,.55); rib=np.abs(((y*13)%1)-.5); sh=ss(np.hypot((x-.42)*1.5,(y-.45)*1.1),.20,.34); g=(.62+.30*rib*2)*(.78+.44*f)*(1-.55*(1-ss(.5-rib,.0,.07)))*(.72+.28*sh); col=np.dstack([g*.98,g*.93,g*1.04]); savec(sk,"lantern_color",np.clip(col*.72,0,1)); savec(sk,"lantern_normal",normal(-np.abs(rib)*0+np.sqrt(np.clip(.25-(((y*13)%1)-.5)**2,0,1))*26+f*8,.35)*.5+.5); savec(sk,"lantern_glow",np.dstack([np.clip((.35+.75*rib*2)*(.6+.6*f)*(.35+.65*sh),0,1)]*3))
if __name__=="__main__":
    for s in sys.argv[1:]: globals()[s]()
