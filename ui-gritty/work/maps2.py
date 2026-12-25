"""cloth + paper maps"""
from maps import *
def cloth(name,wu,hu,seed,pitch=.03,ppu=520,fray=(.0,.22,.0,.18),base=(.026,.029,.036),dust=(.13,.12,.105),wob=.10):
    """fray = left,bottom,right,top fringe length in units (0 = clean cut hidden by something)"""
    W,H=int(wu*ppu),int(hu*ppu);p=pitch*ppu;r=np.random.RandomState(seed);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    dx=(fbm(H,W,90,4,seed)-.5)*p*1.1+(fbm(H,W,11,2,seed+30)-.5)*p*.55;dy=(fbm(H,W,90,4,seed+1)-.5)*p*1.1+(fbm(H,W,11,2,seed+31)-.5)*p*.55;x=(xx+dx)/p;y=(yy+dy)/p
    i=np.floor(x).astype(int);j=np.floor(y).astype(int);nx=i.max()+4;ny=j.max()+4;fx=x-i-.5;fy=y-j-.5
    ww=.40+.09*r.rand(nx+4);wh=.40+.09*r.rand(ny+4);tx=r.rand(nx+4);ty=r.rand(ny+4);i2=np.clip(i,0,nx);j2=np.clip(j,0,ny)
    px=np.sqrt(np.clip(1-(fx/ww[i2])**2,0,1));py=np.sqrt(np.clip(1-(fy/wh[j2])**2,0,1));par=((i+j)%2)*2-1;tw=lambda u,v:.80+.20*np.cos(2*np.pi*(v*3.2+u*1.6))
    hx=px*(.62+.38*par*np.cos(np.pi*fy))*tw(fx,y);hy=py*(.62-.38*par*np.cos(np.pi*fx))*tw(fy,x)
    # fringe: weft gone below its line, warp threads hang on by their own length
    L,B,R,T=[f*ppu for f in fray];n=lambda s,m:(fbm(1,m,70,5,s,.6)[0]-.35)
    ragb=np.interp(np.arange(W),np.arange(W),n(seed+2,W));ragt=n(seed+3,W);ragl=n(seed+4,H);ragr=n(seed+5,H)
    lx=(r.rand(nx+4)**1.5)*1.0;ly=(r.rand(ny+4)**1.5);lx2=(r.rand(nx+4)**1.5);ly2=(r.rand(ny+4)**1.5)
    weft=np.ones((H,W),bool);warp=np.ones((H,W),bool)
    if B:yb=H-B*(1.0+.9*ragb[None,:]);weft&=yy<yb;warp&=yy<yb+B*.95*lx[i2]
    if T:yt=T*(1.0+.9*ragt[None,:]);weft&=yy>yt;warp&=yy>yt-T*.95*lx2[i2]
    if R:xr=W-R*(1.0+.9*ragr[:,None]);warp&=xx<xr;weft&=xx<xr+R*.95*ly[j2]
    if L:xl=L*(1.0+.9*ragl[:,None]);warp&=xx>xl;weft&=xx>xl-L*.95*ly2[j2]
    hx=np.where(warp&(np.abs(fx)<ww[i2]),hx,0);hy=np.where(weft&(np.abs(fy)<wh[j2]),hy,0);h=np.maximum(hx,hy)
    fl=np.zeros((H,W),np.float32)
    for q in range(int(420*wu)):
        X0,Y0=r.rand()*W,r.rand()*H
        if weft[int(Y0),int(X0)] and warp[int(Y0),int(X0)]:continue
        an=r.rand()*6.28;Lh=(.02+.10*r.rand()**2)*ppu;b=r.randn()*1.6;pt=np.array([(X0+np.cos(an+b*s)*Lh*s,Y0+np.sin(an+b*s)*Lh*s) for s in np.linspace(0,1,8)]);cv2.polylines(fl,[(pt*16).astype(np.int32)],False,.9,1,cv2.LINE_AA,4)
    a=(((warp&(np.abs(fx)<ww[i2]))|(weft&(np.abs(fy)<wh[j2])))|(warp&weft)).astype(np.float32);near=cv2.GaussianBlur(a,(0,0),.03*ppu)>.12;a=np.maximum(a,fl*near)
    th=np.where(hx>hy,tx[i2],ty[j2]);fuzz=fbm(H,W,3,2,seed+6);stain=fbm(H,W,260,6,seed+7,.6);wear=ss(fbm(H,W,200,6,seed+8,.68),.46,.98)
    c=np.array(base)[None,None]*(.55+.8*th[...,None])*(.6+.8*stain[...,None]);mixw=(wear*.55*(.4+.6*h)*(.5+.5*fuzz))[...,None];c=c*(1-mixw)+np.array(dust)*mixw
    c*=(.25+.75*np.clip(h*1.4,0,1))[...,None]
    c=np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-6,1)**(1/2.4)-.055)
    save(name+'_c',np.dstack([c[...,0],c[...,1],c[...,2]]).astype(np.float32));save(name+'_a',cv2.GaussianBlur(a,(0,0),.7));save(name+'_h',cv2.GaussianBlur((h*.8+fuzz*.2).astype(np.float32),(0,0),.8))
def paper(name,wu,hu,seed,ppu=300,margin=.07,rough=.05,folds=(),burn=0.,blood=(),dark=1.,rings=1,grain=1.):
    """folds: list of (axis,pos0..1). burn: 0..1 scorch from the lower right"""
    W,H=int(wu*ppu),int(hu*ppu);r=np.random.RandomState(seed);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u=ppu/300
    n1=fbm(H,W,130*u,7,seed,.60)-.5;n2=fbm(H,W,16*u,4,seed+1,.6)-.5
    d=np.minimum(np.minimum(xx,W-xx),np.minimum(yy,H-yy))-margin*ppu;edge=d+n1*rough*2.2*ppu+n2*rough*.5*ppu
    if burn:
        q=((xx/W)*.75+(yy/H)*1.0);bn=fbm(H,W,70*u,7,seed+20,.62)-.5;bd=(1.75-burn-q)*ppu*.9+bn*ppu*.55;edge=np.minimum(edge,bd)
    a=ss(edge,0,1.6*u);cv=lambda c:np.array(c,np.float32)
    core=ss(edge+n2*22*u,16*u,3*u)*(fbm(H,W,60*u,3,seed+2)>.38)
    st=fbm(H,W,240*u,7,seed+3,.6);st2=ss(fbm(H,W,110*u,6,seed+4,.68),.56,1.0);mott=fbm(H,W,7*u,4,seed+5,.7)
    c=cv((.50,.405,.285))*(1-.0)+0*xx[...,None];c=c*(.62+.62*st[...,None])*(.86+.28*mott[...,None]*grain);c=c*(1-.42*st2[...,None]*cv((.7,1,1.3)))
    e=ss(d,0,.42*ppu);c*= (.50+.50*e[...,None]**.8)
    fox=ss(fbm(H,W,9*u,3,seed+6),.80,.92)*ss(fbm(H,W,120*u,4,seed+7),.45,.7);c=c*(1-fox[...,None]*.55*cv((.5,.9,1.2)))
    h=.5+.16*mott+.10*(fbm(H,W,30*u,4,seed+8)-.5)
    # fibres
    f=np.zeros((H,W),np.float32);g=np.zeros((H,W),np.float32)
    for t in range(int(W*H/(1500*u*u))):
        x,y=r.rand()*W,r.rand()*H;an=r.rand()*6.28;L=(6+r.rand()*26)*u;b=r.randn()*.9;pts=np.array([(x+np.cos(an+b*s)*L*s,y+np.sin(an+b*s)*L*s) for s in np.linspace(0,1,6)]);cv2.polylines(f if r.rand()<.6 else g,[(pts*16).astype(np.int32)],False,float(.3+.7*r.rand()),1,cv2.LINE_AA,4)
    c=c*(1+.20*f[...,None]-.34*g[...,None]);h=h+.10*f+.05*g
    for ax,pos in folds:
        q=(xx-pos*W+ (n1*10*u)) if ax=='x' else (yy-pos*H+(n1*10*u));ln=np.exp(-(q/(1.6*u))**2);wd=np.exp(-(q/(9*u))**2);cr=.35+.65*fbm(H,W,24*u,3,seed+9)
        c=c*(1-.20*wd[...,None])+ (ln*cr*.20)[...,None]*cv((1,.86,.66));h=h-.28*ln*cr-.12*wd
    for k in range(rings):
        cx,cy,R=r.rand()*W,r.rand()*H,(.35+.5*r.rand())*ppu;rr=np.sqrt((xx-cx)**2+((yy-cy)*1.1)**2)+n1*60*u;ring=np.exp(-((rr-R)/(5*u))**2)*.5+ss(rr,R,R*.6)*.10;c=c*(1-ring[...,None]*cv((.35,.5,.65)))
    for bx,by,bs in blood:
        s=np.zeros((H,W),np.float32)
        for t in range(150):
            an=-.75+r.randn()*(.18+.5*r.rand());ds=(r.rand()**.8)*bs*ppu*2.4;sz=max(.7*u,bs*ppu*.085*np.exp(-t/16)*(.5+r.rand())+r.rand()**4*3.2*u);el=1+ds/ppu*.9*r.rand();cv2.ellipse(s,(int(bx*W+np.cos(an)*ds),int(by*H+np.sin(an)*ds)),(int(sz*el+1),int(sz+.5)),float(np.degrees(an)),0,360,1.,-1,cv2.LINE_AA)
        s=ss(cv2.GaussianBlur(s,(0,0),2.2*u)+(fbm(H,W,9*u,3,seed+40)-.5)*.35*(cv2.GaussianBlur(s,(0,0),3*u)>.03),.38,.62)
        s=cv2.GaussianBlur(s,(0,0),1.1*u)*(.72+.28*mott);rim=np.clip(cv2.GaussianBlur(s,(0,0),1)-cv2.GaussianBlur(s,(0,0),4*u),0,1);c=c*(1-s[...,None])+s[...,None]*(cv((.085,.016,.010))*(1-rim[...,None]*1.2)+.0)
    c=c*(1-core[...,None])+core[...,None]*(cv((.60,.52,.40))*(.7+.4*mott[...,None]));h=h-core*.22+core*mott*.12
    so=ss(fbm(H,W,200*u,6,seed+11,.62),.5,.85)*(1-e)*.8;c=c*(1-so[...,None]*.7)
    if burn:
        ch=ss(bd+n2*30*u,.055*ppu,.0);br=ss(bd+n2*40*u,.42*ppu,.03*ppu);c=c*(1-br[...,None]*cv((.55,.80,.95)));c=c*(1-ch[...,None])+ch[...,None]*cv((.010,.009,.008))*(.6+mott[...,None]);h=h+ch*(mott-.5)*.6
    c=np.clip(c*dark,0,1);c=np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-6,1)**(1/2.4)-.055)
    save(name+'_c',c);save(name+'_a',a);save(name+'_h',h)
if __name__=='__main__':
    cloth('band',4.2,1.36,5,pitch=.024,ppu=640,fray=(.30,.12,0,.10))
    cloth('patch',.78,.78,9,pitch=.020,ppu=1200,fray=(.05,.05,.05,.05),base=(.014,.015,.018),dust=(.10,.092,.08))
    cloth('hang',7.0,9.2,14,ppu=300,pitch=.030,fray=(.10,.34,.10,0),base=(.020,.022,.027),dust=(.085,.08,.072))
    paper('strip',2.5,.50,31,ppu=600,margin=.05,rough=.045,folds=[('x',.62)],rings=1)
    paper('cast',5.6,.96,32,ppu=420,margin=.05,rough=.05,folds=[('x',.2),('x',.4),('x',.6),('x',.8)],rings=2)
    paper('sheet',6.0,8.9,33,ppu=300,margin=.08,rough=.075,folds=[('y',.335),('y',.668),('x',.5)],blood=[(.035,.955,.42)],rings=3)
    paper('chak',.95,1.25,34,ppu=800,margin=.04,rough=.02,rings=0)
    paper('chakb',.95,1.25,35,ppu=800,margin=.04,rough=.02,rings=0,burn=.36)




def blood(w=3200,h=640):
    """splash over the left end of the plate: pooled, flicked and run down. mask only"""
    r=np.random.RandomState(8);s=np.zeros((h,w),np.float32);yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    f=fbm(h,w,150,6,60,.6);f2=fbm(h,w,26,4,61);pool=ss(f*.8+f2*.25-.60*(xx/w/.30)-.05*np.abs(yy/h-.45),.12,.16)
    for i in range(420):
        d=r.rand()**1.8;x=60+d*w*.62;y=h*(.42+r.randn()*.20)+(r.rand()-.5)*d*h*.7;sz=max(1.2,(1-d)**2*24*r.rand()**2+r.rand()**6*9);cv2.ellipse(s,(int(x),int(y)),(int(sz*(1+d*2.6*r.rand())+1),int(sz+1)),float(-14+r.randn()*12),0,360,1.,-1,cv2.LINE_AA)
    for i in range(9):
        x=r.uniform(120,1100);y=r.uniform(120,330);L=r.uniform(90,300)
        for k in range(int(L)):
            q=k/L;cv2.circle(s,(int(x+5*np.sin(k*.03+i)),int(y+k)),int(max(2,6*(1-.45*q)+(3.5 if q>.94 else 0))),1.,-1,cv2.LINE_AA)
    m=ss(cv2.GaussianBlur(np.maximum(s,pool),(0,0),2.6)+(f2-.5)*.18*(cv2.GaussianBlur(np.maximum(s,pool),(0,0),4)>.05),.40,.62)
    save('blood',m);save('blood_h',cv2.GaussianBlur(m,(0,0),6))
def board():
    W,H=2200,1500;o=np.zeros((H,W),np.float32);c=np.zeros((H,W,3),np.float32);hh=o.copy();y=0;r=np.random.RandomState(3);k=0
    while y<H:
        ph=min(H-y,int(r.uniform(195,250)));gr=fbm(ph,W,120,7,70+k,.66,ax=6.,ay=.16);fi=fbm(ph,W,9,3,90+k,.6,ax=14.,ay=.5);ch=ss(fbm(ph,W,150,6,110+k,.6),.45,.8);t=r.uniform(.75,1.15)
        yy=np.arange(ph)[:,None];e=ss(np.minimum(yy,ph-yy)+(fbm(ph,W,40,3,130+k)-.5)*10,2,13);b=np.array((.105,.070,.046))*t;v=(.35+.95*gr*(.6+.6*fi))[...,None]*b;v=v*(1-ch[...,None]*.80)+ch[...,None]*np.array((.012,.011,.010))*(.6+fi[...,None]);c[y:y+ph]=v*(.12+.88*e[...,None]);hh[y:y+ph]=(.35*gr+.25*fi-ch*.12*fi)*e+e*.5;y+=ph;k+=1
    c=np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-6,1)**(1/2.4)-.055);save('board_c',c.astype(np.float32));save('board_h',hh);save('board_a',np.ones((H,W),np.float32))
