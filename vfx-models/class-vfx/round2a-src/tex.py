"""python tex.py <skill> ...   sheets of round 2a"""
import sys
from paint3 import *
def clean(sk): [os.remove(folder(sk)+'/'+f) for f in os.listdir(folder(sk)) if f.endswith('.png')]
def _dust():
    sk="bell_body"; wall(sk); puffs(sk); flash(sk); show_sheet(sk,["wave","puff","flash"],HERE+"/out/s1.jpg",((.95,.86,.70),(.95,.86,.70),(1.,.7,.25)))
def stair_of_air():
    sk="stair_of_air"; clean(sk); packed(sk); shard_flakes(sk,"press",spots=((60,20),(300,100),(100,300),(380,330))); wind(sk); flash(sk); rolls(sk); cracks(sk)
def leaning_blade():
    sk="leaning_blade"; clean(sk); wind(sk); flash(sk); rolls(sk); cracks(sk); glint(sk); packed(sk); shard_flakes(sk,"press",spots=((60,20),(300,100),(100,300),(380,330))); os.remove(folder(sk)+"/press.png")
def scabbard_home():
    sk="scabbard_home"; clean(sk); beam(sk); scar(sk); wind(sk); flash(sk); rolls(sk); cracks(sk); glint(sk)
def trade_bolt():
    sk="trade_bolt"; clean(sk); flame(sk,"flow"); fold_paper(sk); flash(sk); rolls(sk); shard_flakes(sk,"fold",spots=((10,150),(260,150),(10,400),(260,400)))
def breath_out():
    sk="breath_out"; clean(sk); cloth(sk); wind(sk); rolls(sk); shard_flakes(sk,"sail",spots=((60,60),(300,220),(200,140),(380,60)))
def _new3():
    sk="scabbard_home"; beam(sk,"t1"); scar(sk,"t2"); fold_paper(sk,"t3"); cloth(sk,"t4"); show_sheet(sk,["t1","t2"],HERE+"/out/s1.jpg",((.72,.86,1.),(1,1,1)),size=640); show_sheet(sk,["t3","t4"],HERE+"/out/s2.jpg",((.35,.6,1.),(.25,.45,1.)),size=640)
    for f in os.listdir(folder(sk)):
        if f[0]=="t" and f[1].isdigit(): os.remove(folder(sk)+"/"+f)
def _new():
    sk='stair_of_air'; flame(sk,'t1'); wind(sk,'t2'); cracks(sk,'t3'); cracks(sk,'t4',long_=True); packed(sk,'t5'); show_sheet(sk,['t1','t2','t3'],HERE+'/out/s1.jpg',((.25,.5,1.),(.75,.88,1.),(1,1,1))); show_sheet(sk,['t4','t5'],HERE+'/out/s2.jpg',((1,1,1),(.9,.72,.5)),size=480)
    for f in os.listdir(folder(sk)):
        if f[0]=='t' and f[1].isdigit(): os.remove(folder(sk)+'/'+f)
def shards(N,seed,n=70):
    """cells of broken metal: (id value 0..1, distance to the border)"""
    r=np.random.default_rng(seed); P=np.c_[r.uniform(0,N,n),r.uniform(0,N,n)]; val=r.random(n); y,x=np.mgrid[0:N,0:N].astype(float); wx=(nz(N,N,7,seed+1)-.5)*46; wy=(nz(N,N,7,seed+2)-.5)*46; d1=np.full((N,N),1e9); d2=d1.copy(); idx=np.zeros((N,N),int)
    for i,(a,b) in enumerate(P):
        d=np.hypot(x+wx-a,(y+wy-b)); m=d<d1; d2=np.where(m,d1,np.minimum(d2,d)); idx=np.where(m,i,idx); d1=np.where(m,d,d1)
    return val[idx],P[idx][...,1]/N,(d2-d1)*.5
def bell_body():
    sk="bell_body"; N=1024; y,x=np.mgrid[0:N,0:N]; u=(x+.5)/N; z=1-(y+.5)/N; asp=3.0/2.28      # u half way round (3.0 m), z foot .. top
    ln=lambda c,w,s=.0035:1-ss(np.abs(z-c),w,w+s); H=np.zeros((N,N)); L=np.zeros((N,N))      # height of the relief, and which lines may glow
    H+=26*(1-ss(z,.085,.115))-10*ss(np.abs(z-.045),.030,.045)*(z<.10)       # thick lip
    for c,w,h in((.135,.006,9),(.158,.006,9),(.335,.007,10),(.358,.004,7),(.640,.007,10),(.660,.004,7),(.862,.010,13),(.892,.005,8),(.945,.006,8)): H+=h*ln(c,w); L=np.maximum(L,ln(c,w*.8))
    # rope belt
    q=(z-.246)/.052; tw=(u*26+.55*q)%1; rope=(np.abs(q)<1)*np.sqrt(np.clip(1-q*q,0,1))*np.sin(PI*tw)**.6; H+=17*rope; L=np.maximum(L,(np.abs(q)<1)*(1-ss(np.abs(tw-.02),.03,.07))*.7)
    # upright ribs, three thin bars each
    for c in(.25,.5,.75):
        for o,w,h in((-.018,.0035,7),(0,.006,10),(.018,.0035,7)): m=(1-ss(np.abs(u-c-o),w,w+.0025))*(z>.36)*(z<.86); H+=h*m; L=np.maximum(L,m*(o==0))
    # knobs in the upper fields
    for f in range(4):
        for i in range(3):
            for j in range(3):
                cx=.25*f+.125+(i-1)*.058; cz=.705+.055*j
                if f in(0,3) and False: continue
                r=np.hypot((u-cx)*asp,z-cz); H+=22*np.sqrt(np.clip(1-(r/.021)**2,0,1)); L=np.maximum(L,np.exp(-(r/.013)**2)*.8)
    # cast cloud curls in the lower fields
    for f in(1,2):
        for k,(ox,oz,R,sp) in enumerate(((-.045,.45,.075,1),(.052,.53,.062,-1),(.055,.42,.042,1),(-.05,.575,.040,-1))):
            X=(u-(.25*f+.125+ox))*asp; Z=z-oz; r=np.hypot(X,Z); an=np.arctan2(Z,X)*sp; sp_=np.abs(((an/(2*PI)+r/R*1.35)%1)-.5); m=(1-ss(sp_,.10,.17))*(1-ss(r,R*.93,R))*ss(r,R*.05,R*.16); H+=7*m; L=np.maximum(L,m*.8)
    # the pad that is struck: at both sides, half on each edge
    for c in(0,1):
        X=(u-c)*asp; Z=z-.485; r=np.hypot(X,Z); a_=np.arctan2(Z,X); pet=.118+.014*np.cos(a_*10); m=ss(pet-r,0,.006); H=H*(1-m)+m*(20+9*(1-ss(np.abs(r-.055),.006,.012))-12*(1-ss(r,.03,.045))*0+8*np.sqrt(np.clip(1-(r/.036)**2,0,1))); L=np.where(m>.5,np.maximum(1-ss(np.abs(r-.055),.005,.010),1-ss(np.abs(r-pet+.008),.004,.009)),L)
    n1=nz(N,N,5,3); n2=nz(N,N,26,4); n3=nz(N,N,60,6,ky=9); Hs=blur(H,1.8)+3.2*(n2-.5)+7*(n1-.5); g=light(Hs,1.15,tones=True,soft=.13)
    ao=np.clip((blur(H,16)-H)/16,0,1); g=g*(1-.42*ao); g=g*(1-.24*ss(n1,.52,.62)*ss(n2,.42,.55))+.10*ss(n3,.60,.72)*(1-g); g=g*(.74+.30*z)+.05*(1-ss(np.abs(z-.90),.0,.10)); g=g*(1-.30*(1-ss(z,.0,.05)))
    al=np.ones((N,N))
    val,cz,bd=shards(N,41,34); fall=.55*(1-0*cz)*(1-cz)*0+.62*(1-cz)+.38*val      # the top goes first
    crack=(1-ss(bd,1.2,3.2)); down=lambda a:a.reshape(512,2,512,2).mean((1,3)); C=[];Gl=[]
    r_=np.hypot((u-1)*asp,z-.485); rip=sum(k*np.exp(-((r_-c-.02*(n1-.5))/w)**2) for c,w,k in((.20,.018,1.),(.36,.015,.7),(.54,.012,.5),(.74,.010,.32)))*(.55+.45*ss(n2,.35,.6)); heart=np.exp(-(r_/.17)**2)
    halo=blur(L*255,9)/255; base=np.clip(L*(.75+.5*(n2-.3)),0,1); heat=np.clip(1.05-z*1.7-.55*(nz(N,N,6,22,ky=5)-.45)*2*(.3+z*2),0,1); vary=np.clip(.34+.95*heat+.9*(nz(N,N,9,31)-.42)+.55*np.exp(-(r_/.5)**2),.22,1.15); wide=blur(L*255,22)/255; full=np.clip(base*vary+.95*halo*vary+.9*wide*vary+.66*heat**1.3+.06,0,1)
    Gl.append((np.clip(.35+.65*heart+.3*rip,0,1),np.clip(heart*1.1+rip*.9+L*np.exp(-(r_/.55)**2)*.7+halo*np.exp(-(r_/.5)**2)*.4,0,1)))
    Gl.append((np.clip(.26+.74*L*np.clip(vary,0,1)+.50*heat**2+.35*halo*vary,0,1),full))
    big=(1-ss(bd,.5,3.0)); cg=blur(big*255,5)/255; Gl.append((np.clip(.5+.5*big,0,1),np.clip(big+.8*cg+.25*full,0,1))); Gl.append((np.ones((N,N)),np.zeros((N,N))))
    save(sk,"bell",rgba(np.clip(g,0,1),al)); save(sk,"glow",cellgrid([rgba(down(a),fade(down(b),3)) for a,b in Gl],2)); flash(sk); rolls(sk); veil(sk); shard_flakes(sk,"bell",spots=((80,120),(600,240),(360,500),(800,600)))
    show_sheet(sk,["roll","veil","glow"],HERE+"/out/s1.jpg",((.95,.86,.70),(1,1,1),(1.,.62,.20)))
if __name__=="__main__":
    for s in sys.argv[1:]: globals()[s]()
