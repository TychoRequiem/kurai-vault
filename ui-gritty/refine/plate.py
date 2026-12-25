"""HUD plate for the 2026-12-22 refine: narrower, with a third thin groove for hunger. python plate.py"""
import numpy as np
from PIL import Image,ImageFilter
R=r'C:\Users\matvo\Documents\Claude Game\ui-gritty\work\raw\\';OUT=r'C:\Users\matvo\Documents\Claude Game\ui-gritty\refine\out\\'
def grade(a,sat=.75,gain=1.):
    a=a.astype(np.float32)/255;l=a[...,:3].mean(-1,keepdims=True);a[...,:3]=np.clip((l+(a[...,:3]-l)*sat)*gain,0,1);return Image.fromarray((a*255+.5).astype(np.uint8))
def shadow(i,off=(3,6),blur=7,op=.75):
    a=i.split()[3];s=Image.new('L',i.size,0);s.paste(a,off);s=s.filter(ImageFilter.GaussianBlur(blur)).point(lambda v:int(v*op));b=Image.new('RGBA',i.size,(0,0,0,0));b.putalpha(s);b.alpha_composite(i);return b
def fit(i,w,h=None):
    h=h or round(i.height*w/i.width);p=i.convert('RGBa').resize((w,h),Image.LANCZOS).convert('RGBA');rgb=p.convert('RGB').filter(ImageFilter.UnsharpMask(.8,55,2));rgb.putalpha(p.split()[3]);return rgb
def cutx(a,x0,x1,b=90):
    """remove columns x0..x1, cross-fading b columns over the seam"""
    l=a[:,:x0+b].astype(np.float32);r=a[:,x1-0:].astype(np.float32);t=np.linspace(0,1,b)[None,:,None];t=t*t*(3-2*t)
    m=l[:,x0:]*(1-t)+r[:,:b]*t;return np.concatenate([l[:,:x0],m,r[:,b:]],1)
def cuty(a,y0,y1,b=14):return cutx(a.transpose(1,0,2),y0,y1,b).transpose(1,0,2)
A=r'C:\Users\matvo\Documents\Claude Game\ui-gritty\assets\\';M=r'C:\Users\matvo\Documents\Claude Game\ui-gritty\work\maps\\'
def surgery(a,dark=True):
    a=cutx(a,760,960).astype(np.float32);W=a.shape[1]
    g=np.asarray(Image.fromarray(np.clip(a[278:360],0,255).astype(np.uint8)).resize((W,38),Image.LANCZOS)).astype(np.float32);y=364
    fx=np.clip(np.minimum(np.arange(W)-176,1664-np.arange(W))/14,0,1);fy=np.clip(np.minimum(np.arange(38)+1,38-np.arange(38))/5,0,1);k=(fy[:,None]*fx[None])[...,None]
    a[y:y+38,:,:3]=a[y:y+38,:,:3]*(1-k)+g[...,:3]*k
    if dark:                                    # floors of the grooves nearly black, so an emptied bar reads at once
        for y0,y1 in((156,258),(290,346),(368,392)):
            yy=np.arange(a.shape[0]);v=np.clip(np.minimum(yy-y0,y1-yy)/5,0,1)[:,None]*np.clip(np.minimum(np.arange(W)-206,1634-np.arange(W))/6,0,1)[None]
            a[...,:3]*=(1-.62*v)[...,None]
    if dark:                                    # calmer steel behind the name and the money
        yy=np.arange(a.shape[0]);v=np.clip(np.minimum(yy-62,150-yy)/16,0,1)[:,None]*np.clip(np.minimum(np.arange(W)-170,1670-np.arange(W))/60,0,1)[None];a[...,:3]*=(1-.36*v)[...,None]
    return cuty(a,96,112)[30:]
def vn(h,w,cell,seed,oc=4):
    r=np.random.RandomState(seed);o=np.zeros((h,w),np.float32);amp=1.;s=0
    for i in range(oc):
        c=max(cell/2**i,1.5);n=Image.fromarray(r.rand(int(h/c)+3,int(w/c)+3).astype(np.float32)).resize((w,h),Image.BICUBIC);o+=np.asarray(n)*amp;s+=amp;amp*=.55
    return o/s
def heat(a,rim,hot,reach,out,seed=9):
    """glow that creeps in from the rim of a plate"""
    import cv2
    pl=a/255.;al=pl[...,3];lum=pl[...,:3].mean(-1);h,w=al.shape;d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5);n=vn(h,w,60,seed);n2=vn(h,w,9,seed+1)
    n=np.clip((n-.5)*1.8+.5,0,1);e=np.exp(-d/(reach*(.35+1.3*n)))*(al>.5)*(.55+.45*n2)*(.6+1.1*np.clip(lum*2.2,0,1));o=cv2.GaussianBlur((al>.5).astype(np.float32),(0,0),13)*(al<=.5)*.42*(.5+n)
    k=np.clip(np.exp(-d/5.)*(n>.45)*1.1,0,1)[...,None];c=np.array(rim)*(1-k)+np.array(hot)*k;z=np.zeros((h,w,4),np.float32);z[...,:3]=np.where((al>.5)[...,None],c,np.array(rim)*.9);z[...,3]=np.clip(np.where(al>.5,e*.8,o*out),0,1)*235
    return Image.fromarray(np.clip(z,0,255).astype(np.uint8))
def save(i,n):i.save(OUT+n+'.png',optimize=True);print(n,i.size)
if __name__=='__main__':
    import cv2
    raw=np.asarray(Image.open(R+'plate.png').convert('RGBA'));a=surgery(raw)
    save(fit(shadow(grade(a)),1024),'hud_plate')
    save(fit(heat(surgery(raw,False),(104,10,6),(158,30,12),15,.8),1024),'hud_heat')
    b=np.asarray(grade(np.asarray(Image.open(R+'platebl.png').convert('RGBA')),1.1,1.55)).astype(np.float32).copy();m=cv2.imread(M+'blood.png',-1).astype(np.float32)/65535;pad=np.zeros((480,2040),np.float32);pad[48:432,60:1980]=cv2.resize(m,(1920,384),interpolation=cv2.INTER_AREA);b[...,3]*=pad*.96
    save(fit(Image.fromarray(np.clip(surgery(b,False),0,255).astype(np.uint8)),1024),'hud_blood')
    # play button: the small plate, lower and calmer, plus a lantern-warm rim for hover
    v=np.asarray(Image.open(R+'vplate.png').convert('RGBA'));print('v',v.shape)
    v=cuty(v,int(v.shape[0]*.40),int(v.shape[0]*.40)+86,30);bt=shadow(grade(v,.75,1.12),(5,10),11,.8);w,h=bt.size
    save(fit(bt,640),'play_plate');save(fit(heat(v,(150,66,18),(236,138,62),26,.55,3),640),'play_warm')
    # cloth banner for the place name: torn at both ends
    s=np.asarray(Image.open(A+'strap.png').convert('RGBA')).astype(np.float32);l=s[:,:572];r=s[::-1,::-1][:,-572:];t=np.linspace(0,1,120)[None,:,None];save(Image.fromarray(np.concatenate([l[:,:-120],l[:,-120:]*(1-t)+r[:,:120]*t,r[:,120:]],1).astype(np.uint8)),'banner')
    # slot: a stitched pocket in the cloth
    S=256;y,x=np.mgrid[0:S,0:S]+.5;q=np.maximum(np.abs(x-128),np.abs(y-128));n=vn(S,S,40,5);f=vn(S,S,5,6)
    al=np.clip((118+4*(n-.5)-q)/3,0,1);c=np.stack([13+9*f,14+9*f,16+10*f],-1);shade=np.clip((118-q)/26,0,1);top=np.clip((y-10)/60,0,1);c*=(.45+.55*shade*(.6+.4*top))[...,None]
    im=Image.fromarray(np.dstack([c,al*(205+0*x)]).astype(np.uint8));from PIL import ImageDraw;d=ImageDraw.Draw(im);rs=np.random.RandomState(2)
    for side in range(4):
        p=20.
        while p<S-30:
            L=13+rs.rand()*4;o=13+rs.rand()*2-1;sk=rs.rand()*2-1;g=int(92+rs.rand()*34);p0,p1=(p,o),(p+L,o+sk)
            if side==1:p0,p1=[(S-b2,a2) for a2,b2 in(p0,p1)]
            if side==2:p0,p1=[(a2,S-b2) for a2,b2 in(p0,p1)]
            if side==3:p0,p1=[(b2,a2) for a2,b2 in(p0,p1)]
            d.line([(p0[0]+1,p0[1]+2),(p1[0]+1,p1[1]+2)],(0,0,0,210),4);d.line([p0,p1],(g,int(g*.96),int(g*.86),255),3);p+=L+9
    save(im.resize((128,128),Image.LANCZOS),'slot')
    save(grade(np.asarray(Image.open(A+'coin.png').convert('RGBA')),1.15,2.3),'coin')
    W=Image.new('RGB',(1040,1180),(150,150,155));y=6
    for n in('hud_plate','hud_heat','hud_blood','play_plate','play_warm','banner','slot'):i=Image.open(OUT+n+'.png');W.paste(i,(8,y),i);y+=i.height+4
    W.save(OUT+'_sheet.png')

