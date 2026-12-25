"""Sand village textures (tileable, 1024): adobe, strata (layered cliff), dune (ground).
python tex_sand.py [names] -> tex/<name>_{color,normal,roughness}.png + tex/_sheet.jpg"""
import os, sys
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W+'/../leaf')
import hd
from hd import *
W=os.path.dirname(os.path.abspath(__file__)); O=W+'/tex/'; os.makedirs(O,exist_ok=True); hd.O=O

def adobe():
    """hand-smeared mud plaster: broad palm strokes, straw flecks, fine drying cracks, worn patches showing mud brick"""
    S=22; wx,wy=noise(1,2,9,1.2)*.014,noise(2,2,9,1.2)*.014; base=noise(3,2,7,1.4); m0=noise(4,3,8,1); sw=np.zeros((N,N),F)
    for i,(ax,ay) in enumerate(((1,4),(3.4,1.2),(1.3,3.2))): sw+=warp(noise(10+i,7,90,.8,ax,ay),wx,wy)*ss(-.8,.8,np.roll(m0,i*700,1))
    sw/=sw.std(); grit=noise(20,200,900,.2)
    straw=ss(2.35,2.8,noise(21,60,700,.35,1,.10))*ss(-.6,.8,noise(22,3,12,1))+ss(2.4,2.85,noise(23,60,700,.35,.10,1))*ss(-.4,.9,noise(24,3,12,1))
    _,_,e=cells(5,9,9,.95,noise(6,4,60,1.1)*.010,noise(7,4,60,1.1)*.010); ck=(1-ss(.0002,.0011,e))*ss(.8,1.5,noise(8,2,7,1.2))
    # worn patches: courses of mud brick below the skin
    worn=ss(9,9.1,noise(9,2,40,1.15)+.12*noise(19,40,200,.5)); ny,nx=26,13; v=(Y+noise(25,3,20,1)*.0012)*ny; r_=np.floor(v).astype(int)%ny; uu=X*nx+.5*(r_%2)+noise(26,3,20,1)*.012; c_=np.floor(uu).astype(int)%nx; bid=r_*nx+c_
    fx,fy=uu-np.floor(uu),v-np.floor(v); bj=np.minimum(np.minimum(fx,1-fx)*S/nx,np.minimum(fy,1-fy)*S/ny); br=ss(.03,.12,bj+noise(27,30,300,.6)*.01)
    h=base*.05+sw*.008+grit*.002+straw*.006-ck*.03; h=h*(1-worn)+worn*(-.11+br*.05+grit*.004+noise(28,20,200,.7)*.006)
    c=flat((.86,.755,.60))*(1+base[...,None]*.018+sw[...,None]*.014+grit[...,None]*.014)
    c=mix(c,(.72,.575,.415),ss(.2,2.2,noise(11,2,30,.95,2.6,.6))*.42); c=mix(c,(.93,.86,.74),ss(.5,2.1,noise(12,2,16,1.1))*.40); c=mix(c,(.93,.83,.60),np.clip(straw,0,1)*.55)
    bc=flat((.70,.55,.40))*rnd(bid,29,.88,1.12)[...,None]; bc=mix(bc,(.52,.40,.29),1-br); c=c*(1-worn[...,None])+bc*worn[...,None]; c=mix(c,(.45,.34,.24),ck*.65)
    out('adobe',c*(.50+.50*ao(h,S))[...,None],h,.90+grit*.02-sw*.01,S,1.5)

def strata():
    """wind-cut sandstone: beds of different hardness and colour, thin laminae, vertical flutes and joints"""
    S=48; r=np.random.default_rng(31); n=15; th=r.uniform(.3,1.7,n)**1.6; ed=np.concatenate([[0],np.cumsum(th)/th.sum()])
    y=(Y+noise(30,1,6,1.6)*.010+noise(32,5,50,1.1)*.0022)%1; b=np.clip(np.searchsorted(ed,y.ravel(),side='right')-1,0,n-1).reshape(N,N); u=(y-ed[b])/(ed[b+1]-ed[b]); tw=(ed[b+1]-ed[b])*S
    hard=r.uniform(-.7,.7,n).astype(F)[b]; edge=np.minimum(u,1-u)*tw; rd=1-np.exp(-edge/.35); lam=noise(33,20,260,.6,.12,1); lam2=noise(34,8,90,.8,.08,1)
    fl=noise(35,3,40,1.3,1.4,.5); jt=1-np.abs(np.clip(noise(36,3,24,1.5,1,.10)*1.6,-1,1)); jt=ss(.90,1,jt)*ss(.1,1.2,noise(37,3,14,1)); jt=jt*ss(-.3,.5,np.random.default_rng(4).uniform(-1,1,n).astype(F)[b]+noise(38,2,9,1)*.5)
    gr=noise(39,220,900,.2); lump=noise(40,4,60,1.1); pit=ss(1.9,2.8,noise(41,40,260,.5))*(hard<0)
    h=hard*.80*rd+lam*.014+lam2*.05+fl*.16*rd+lump*.20+noise(44,8,40,1.2)*.12-jt*.38-pit*.09+gr*.006-(1-rd)*.10
    P=np.array([(.86,.70,.50),(.80,.58,.38),(.90,.78,.60),(.72,.49,.33),(.84,.66,.45),(.88,.74,.56)],F); ci=r.integers(0,6,n); cj=np.roll(ci,-1); col=P[ci][b]*(1-.25*u[...,None])+P[cj][b]*.25*u[...,None]
    c=col*(1+lam[...,None]*.014+lam2[...,None]*.03+gr[...,None]*.03+lump[...,None]*.03); c=mix(c,(.60,.40,.27),ss(.9,2.4,noise(42,2,24,1.2,1.5,.6))*.30); c=mix(c,(.95,.87,.72),ss(.8,2.2,noise(43,3,40,.9))*.30); c=mix(c,(.36,.24,.17),np.clip(jt*.75+pit*.35,0,1))
    c=c.mean((0,1))+(c-c.mean((0,1)))*.48
    out('strata',c*(.42+.58*np.exp(-1.0*np.clip((blur(h,1.0/S*N)-h)/.9,0,1.3))*ao(h*.4,S))[...,None],h,.90+gr*.02,S,.95)

def dune():
    """fine sand: wind ripples that split and fade, footworn soft spots, a few grains of grit"""
    S=18; w=noise(50,2,9,1.4)*.035+noise(51,6,40,1.2)*.004; a=(Y*17+X*3+w*17); p=a-np.floor(a); rip=np.where(p<.68,p/.68,(1-p)/.32); rip=blur((rip*rip*(3-2*rip)).astype(F),5); am=ss(-1.1,.7,noise(52,2,7,1.2)); low=noise(53,1,6,1.4); gr=noise(54,300,1000,.1); md=noise(55,20,200,.8)
    ids,d,_=cells(56,150,150,.95); on=rnd(ids,57)>.985; peb=np.where(on,np.sqrt(np.clip(1-(d*S/(.05*rnd(ids,58,.5,1.1)))**2,0,1)),0).astype(F)
    h=rip*.055*am+low*.05+gr*.0028+md*.004+peb*.03; c=flat((.885,.765,.575))*(1+(rip-.5)[...,None]*am[...,None]*.075+low[...,None]*.018+gr[...,None]*.030+md[...,None]*.012)
    c=mix(c,(.79,.64,.45),ss(.3,2.2,noise(59,2,20,1.1))*.34); c=mix(c,(.95,.86,.70),ss(.6,2.2,noise(60,2,14,1.1))*.35); c=mix(c,(.62,.50,.38),np.clip(peb*3,0,1)*.7)
    out('dune',c*(.62+.38*ao(h,S))[...,None],h,.93+gr*.02,S,1.25)

ALL=dict(adobe=adobe,strata=strata,dune=dune)
if __name__=='__main__':
    for n in(sys.argv[1:] or ALL): ALL[n]()
    L=np.array([-.55,.6,.58]); L/=np.linalg.norm(L); done=[n for n in ALL if os.path.exists(f'{O}{n}_color.png')]; sh=Image.new('RGB',(700*len(done),700))
    for i,n in enumerate(done):
        rd=lambda s:np.asarray(Image.open(f'{O}{n}_{s}.png').convert('RGB')).astype(F)/255
        c=rd('color')**2.2; d=np.clip((rd('normal')*2-1)@L,0,1)[...,None]; im=np.clip(c*(d*np.array([2.1,1.95,1.7])+np.array([.40,.44,.52])),0,1)**(1/2.2); sh.paste(Image.fromarray((im*255).astype('uint8')).resize((700,700),Image.LANCZOS),(i*700,0))
    sh.save(O+'_sheet.jpg',quality=90)
