"""Second round of sand textures (tileable, 1024): adobe2 (earth plaster with pits, rain stains, chipped brick), strata2 (thin laminated beds).
python tex_sand2.py [names] -> tex/<name>_{color,normal,roughness}.png + tex/_sheet2.jpg"""
import os, sys
import tex_sand
from tex_sand import *

def adobe2():
    """sun-dried earth plaster: soft hand-made swells, fine pits and straw, hairline cracks, stains running down, chipped spots with mud brick"""
    S=22; swell=noise(103,3,14,1.5); lump=noise(104,14,70,1.0); grit=noise(120,180,900,.15); gr2=noise(121,60,260,.6); pit=ss(1.55,2.5,noise(122,70,330,.35)); chip=ss(2.7,3.3,noise(131,26,130,.5))
    tr=noise(132,3,40,1.2,1.7,.8)
    straw=ss(2.5,2.9,noise(21,60,700,.35,1,.12))*.8+ss(2.5,2.9,noise(23,60,700,.35,.12,1))*.8
    _,_,e=cells(5,13,13,.95,noise(6,5,70,1.0)*.010,noise(7,5,70,1.0)*.010); ck=(1-ss(.0001,.0008,e))*ss(.9,1.6,noise(108,3,9,1.1))
    nf=noise(109,3,26,1.25)+.16*noise(119,30,160,.7); worn=ss(3.6,3.7,nf); rim=ss(3.3,3.6,nf)*(1-worn)
    ny,nx=30,15; v=(Y+noise(25,3,20,1)*.0012)*ny; r_=np.floor(v).astype(int)%ny; uu=X*nx+.5*(r_%2)+noise(26,3,20,1)*.012; c_=np.floor(uu).astype(int)%nx; bid=r_*nx+c_
    fx,fy=uu-np.floor(uu),v-np.floor(v); bj=np.minimum(np.minimum(fx,1-fx)*S/nx,np.minimum(fy,1-fy)*S/ny); br=ss(.02,.11,bj+noise(27,30,300,.6)*.012)
    skin=swell*.060+lump*.013+tr*.009+gr2*.0016+grit*.0013-pit*.010*ss(-.2,1.2,noise(151,2,12,1.2))-chip*.018+straw*.006-ck*.030-rim*.02
    brick=-.13+br*.06+gr2*.006+grit*.005+lump*.008; h=skin*(1-worn)+worn*brick
    c=flat((.865,.745,.590))*(1+swell[...,None]*.022+lump[...,None]*.016+gr2[...,None]*.009+grit[...,None]*.012)
    run=ss(.4,2.3,noise(111,3,60,.9,3.4,.35)); c=mix(c,(.66,.505,.355),run*.26); c=mix(c,(.93,.85,.72),ss(.5,2.2,noise(112,3,22,1.1))*.26); c=mix(c,(.72,.57,.41),ss(.4,2.2,noise(113,3,18,1.1))*.15)
    c=mix(c,(.94,.85,.64),np.clip(straw,0,1)*.45); c=mix(c,(.60,.46,.33),np.clip(pit*.07+chip*.10+rim*.20,0,1))
    bc=flat((.69,.53,.385))*rnd(bid,29,.86,1.14)[...,None]*(1+gr2[...,None]*.03); bc=mix(bc,(.47,.355,.255),1-br); w=worn[...,None]; c=c*(1-w)+bc*w; c=mix(c,(.42,.31,.22),ck*.6)
    out('adobe2',c*(.62+.38*ao(h,S))[...,None],h,.91+grit*.02,S,1.35)

def strata2():
    """layered desert sandstone: many thin beds with their own colour and hardness, drooping cross-beds, open joints, a few overhanging lips"""
    S=48; r=np.random.default_rng(77); n=34; th=r.uniform(.25,1.6,n)**1.7; ed=np.concatenate([[0],np.cumsum(th)/th.sum()])
    y=(Y+noise(130,1,5,1.7)*.012+noise(132,5,40,1.2)*.0020+noise(133,30,200,.9)*.0006)%1; b=np.clip(np.searchsorted(ed,y.ravel(),side='right')-1,0,n-1).reshape(N,N); u=(y-ed[b])/(ed[b+1]-ed[b]); tw=(ed[b+1]-ed[b])*S
    hv=r.uniform(-1,1,n); hard=hv.astype(F)[b]; top=np.clip(u*tw/.28,0,1); bot=np.clip((1-u)*tw/.55,0,1); prof=np.sqrt(np.clip(top*bot,0,1))
    lam=noise(134,30,330,.5,.05,1); lam2=noise(135,10,120,.8,.05,1); gr=noise(139,200,900,.2); lump=noise(140,8,70,1.1,1,1.3); soft=noise(141,2,12,1.4)
    jn=1-np.abs(np.clip(noise(136,4,26,1.5,1,.10)*1.7,-1,1)); jt=ss(.93,1,jn)*ss(.0,1.1,noise(137,3,14,1))*ss(-.4,.4,np.random.default_rng(9).uniform(-1,1,n).astype(F)[b])
    h=hard*.42*prof+prof*.16+lam*.020+lam2*.040+lump*.045+soft*.10-jt*.30+gr*.007
    P=np.array([(.80,.60,.42),(.74,.50,.33),(.87,.72,.53),(.68,.44,.30),(.82,.64,.46),(.90,.78,.61),(.77,.54,.36)],F); ci=r.integers(0,7,n); col=P[ci][b]
    c=col*(1+lam[...,None]*.030+lam2[...,None]*.035+gr[...,None]*.030+lump[...,None]*.020); c=c.mean((0,1))+(c-c.mean((0,1)))*.24
    c=mix(c,(.50,.33,.23),ss(.8,2.4,noise(142,4,44,.9,2.6,.25))*.34); c=mix(c,(.93,.83,.67),ss(.8,2.3,noise(143,3,40,1.0))*.24); c=mix(c,(.34,.23,.165),np.clip(jt*.7,0,1)); c=mix(c,(.40,.27,.19),(1-prof)*.42)
    out('strata2',c*(.40+.60*ao(h*.55,S))[...,None],h,.91+gr*.02,S,1.05)

ALL=dict(adobe2=adobe2,strata2=strata2)

def strata3():
    """massive wind-worn sandstone: few soft beds, slanting cross-beds, weathering pits, thin dark seams only here and there (calm from afar, rich close up)"""
    S=64; r=np.random.default_rng(31); n=13; th=r.uniform(.5,1.8,n)**1.4; ed=np.concatenate([[0],np.cumsum(th)/th.sum()])
    y=(Y+noise(230,1,4,1.7)*.016+noise(232,4,30,1.2)*.0032+noise(233,30,200,.9)*.0007)%1; b=np.clip(np.searchsorted(ed,y.ravel(),side='right')-1,0,n-1).reshape(N,N); u=(y-ed[b])/(ed[b+1]-ed[b]); tw=(ed[b+1]-ed[b])*S
    hard=r.uniform(-1,1,n).astype(F)[b]; top=np.clip(u*tw/.9,0,1); bot=np.clip((1-u)*tw/1.5,0,1); prof=np.sqrt(np.clip(top*bot,0,1))
    k=r.choice([-1,1],n); m=r.integers(2,5,n); ph=r.uniform(0,6.28,n); q=(X*(k*m).astype(F)[b]*2*np.pi+u*tw*r.uniform(1.6,3.2,n).astype(F)[b]+noise(250,3,20,1.3)*.9+ph.astype(F)[b]); cross=np.sin(q)*.5+np.sin(q*3+1.3)*.3
    lam=noise(234,20,240,.6,.22,1); lump=noise(240,6,50,1.2,1,1.2); mid=noise(243,20,140,.9); gr=noise(239,200,900,.2); soft=noise(241,2,10,1.4)
    zone=ss(.2,1.4,noise(251,2,9,1.3)); pit=ss(1.1,2.2,noise(252,26,90,.6,1,1.5))*zone; seam=(1-ss(.0,.16,np.minimum(u,1-u)*tw))*ss(.1,1.0,noise(253,2,14,1.1,1,.4))
    jn=1-np.abs(np.clip(noise(236,3,22,1.5,1,.12)*1.7,-1,1)); jt=0*jn
    h=hard*.30*prof+prof*.10+cross*.030*prof+lam*.022+lump*.085+mid*.022+soft*.14-pit*.17-jt*.26-seam*.12+gr*.007
    P=np.array([(.83,.655,.475),(.79,.60,.425),(.87,.72,.55),(.75,.555,.40),(.85,.69,.51),(.89,.76,.60),(.80,.62,.45)],F); c=P[r.integers(0,7,n)][b]; bl=np.clip(np.minimum(u,1-u)*tw/2.2,0,1)[...,None]; c=c*bl+c.mean((0,1))*(1-bl)
    c=c*(1+lam[...,None]*.022+cross[...,None]*.028+gr[...,None]*.026+lump[...,None]*.030+mid[...,None]*.020); g=c.mean((0,1)); c=g+(c-g)*.62
    c=mix(c,(.55,.38,.265),ss(.9,2.5,noise(242,4,40,1.0,3.0,.22))*.26); c=mix(c,(.94,.85,.70),ss(.6,2.2,noise(244,3,30,1.1))*.26); c=mix(c,(.44,.31,.22),np.clip(pit*.34+seam*.36,0,1))
    out('strata3',c*(.55+.45*ao(h*.6,S))[...,None],h,.92+gr*.02,S,1.0)
ALL['strata3']=strata3
if __name__=='__main__':
    for n in(sys.argv[1:] or ALL): ALL[n]()
    L=np.array([-.55,.6,.58]); L/=np.linalg.norm(L); done=[n for n in ALL if os.path.exists(f'{O}{n}_color.png')]; sh=Image.new('RGB',(1024*len(done),1024))
    for i,n in enumerate(done):
        rd=lambda s:np.asarray(Image.open(f'{O}{n}_{s}.png').convert('RGB')).astype(F)/255
        c=rd('color')**2.2; d=np.clip((rd('normal')*2-1)@L,0,1)[...,None]; im=np.clip(c*(d*np.array([1.5,1.4,1.2])+np.array([.30,.33,.38])),0,1)**(1/2.2); sh.paste(Image.fromarray((im*255).astype('uint8')),(i*1024,0))
    sh.save(O+'_sheet2.jpg',quality=88)
