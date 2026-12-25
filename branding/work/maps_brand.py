"""surface maps for the brand set, built with the UI map tools. python maps_brand.py"""
import sys,os;sys.dont_write_bytecode=True
W=os.path.dirname(os.path.abspath(__file__));BR=os.path.dirname(W);U=os.path.join(os.path.dirname(BR),'ui-gritty','work');sys.path[:0]=[W,U]
import maps;maps.D=W+'/maps'
from maps import *;import maps2,json,flat;from PIL import Image,ImageDraw,ImageFont
D=W+'/maps'
def title(st=.080,th=.050):
    s=open(U+'/titlemap.py',encoding='utf-8-sig').read();s=s.replace("metal('title0',w,h,77,sc=3.2,rust=.7)","").replace('st=.060;th=.033',f'st={st};th={th}').replace('from maps import *','');g=dict(globals());exec(s,g);cv2.imwrite(D+'/letters.png',(g['o']*255).clip(0,255).astype(np.uint8))
def tag(name,w,h,size,text='The Return',track=.16,ppu=500,seed=41,fray=(.16,.16,.16,.04)):
    """dark cloth with the subtitle painted on, paint broken by the weave"""
    maps2.cloth(name,w,h,seed,pitch=.026,ppu=ppu,fray=fray,base=(.022,.024,.029),dust=(.075,.07,.06))
    c=cv2.imread(f'{D}/{name}_c.png').astype(np.float32)/255;hh=cv2.imread(f'{D}/{name}_h.png',-1).astype(np.float32)/65535;H,W_=hh.shape
    f=ImageFont.truetype(BR+'/fonts/AccanthisADFStd-Regular.otf',int(size*ppu));im=Image.new('L',(W_,H),0);d=ImageDraw.Draw(im);tr=track*size*ppu;tw=sum(f.getlength(k)+tr for k in text)-tr;x=(W_-tw)/2
    for k in text:d.text((x,H*.47),k,font=f,fill=255,anchor='lm',stroke_width=int(size*ppu*.012));x+=f.getlength(k)+tr
    m=np.array(im,np.float32)/255;m=m*(.80+.20*ss(hh,.15,.5))*(.80+.20*ss(fbm(H,W_,70,5,3),.25,.55));c=c*(1-m[...,None])+m[...,None]*np.array((.62,.72,.77),np.float32)
    cv2.imwrite(f'{D}/{name}_c.png',(c*255).clip(0,255).astype(np.uint8))
def shards():
    o=(flat.mark_a()>.5).astype(np.uint8);cs,_=cv2.findContours(o,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);out=[]
    for c in cs:
        if cv2.contourArea(c)<500:continue
        p=cv2.approxPolyDP(c,3,True)[:,0].astype(float);out.append(((p-1024)/(2048*.4)*[1,-1]).round(4).tolist())
    json.dump(out,open(W+'/mark.json','w'));print(len(out),[len(p) for p in out])
if __name__=='__main__':title();tag('tag',5.2,1.05,.56);tag('tagb',5.8,1.6,.80,track=.10,seed=43,fray=(.18,.26,.18,.04));shards()
