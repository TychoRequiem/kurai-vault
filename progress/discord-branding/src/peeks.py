"""The Discord sneak peeks again, without the logo plate and without outfits or gates that carry a village sign."""
import os; from brand import *
import teaser as T
D=OUT+'sneak-peeks\\'; os.makedirs(D,exist_ok=True)
def walk(sec):
    """the group from the clothing film, for the teaser"""
    c=cv2.VideoCapture(D+'peek-3-new-outfits.mp4'); c.set(1,int(11.95*30)); n=round(sec*30)
    for _ in range(n):
        ok,x=c.read(); x=cv2.cvtColor(x,cv2.COLOR_BGR2RGB).astype(np.float32)/255; yield x; yield x
def wall(): return T.grade(load(r'progress\gallery-2026-12-24\15-earth-wall-in-leaf.jpg')[60:592,372:1317],1.06,1.0,.3)
def write(name,gen,crf,mr,fade=0,total=0):
    p=T.pipe(D+name,crf,mr); n=0
    for x in gen:
        if fade and total-n<fade*T.FPS: x=x*(total-n)/(fade*T.FPS)
        p.stdin.write((np.clip(x,0,1)*255+.5).astype(np.uint8).tobytes()); n+=1
    p.stdin.close(); p.wait(); print(name,round(n/T.FPS,2),'s',os.path.getsize(D+name)//1024,'kb')
if __name__=='__main__':
    L=group(); Image.fromarray((L*255+.5).astype(np.uint8)).save(D+'peek-3-new-outfits.jpg',quality=93)
    s=calm(crop(load(STREET),42,24,1836,1032.75,1920,1080),sat=.84,red=.62,con=1.06,exp=1.2,vig=.3); Image.fromarray((s*255+.5).astype(np.uint8)).save(D+'peek-2-lantern-street.jpg',quality=93)
    w=wall(); Image.fromarray((crop(w,0,0,w.shape[1],w.shape[0],1280,720)*255+.5).astype(np.uint8)).save(D+'peek-4-earth-wall.jpg',quality=95)
    keep={'bolt','fire','wall','blast'}; S={}
    it=T.shots()
    def gen():
        P=T.P
        yield from T.vid(T.TB,18.80,1.75,1.55,T.TBOX,1.05,1.0,g=(1.08,1.05,.35),py=.75)
        yield from T.vid(P+r'\leaf\fireball-in-leaf.mp4',.81,.78,1.5,(268,45,888,499.5),1.0,1.05,T.FI,g=(1.04,1.0,.3),py=.6)
        yield from T.still(w,1.35,1.0,1.08,(.3,.55))
        yield from T.still(L,2.3,1.62,1.54,(.02,.62),(.98,.62))
        yield from T.vid(P+r'\jutsu\fireball-v12-real-sound.mp4',6.42,.85,1.35,(6,122,870,489.4),1.0,1.04,g=(1.08,1.0,.3))
        yield from T.still(s,2.6,1.0,1.10,(.5,.62))
    tot=round((1.55+1.5+1.35+2.3+1.35+2.6)*60); write('peek-1-teaser.mp4',gen(),19,'5200k',.35,tot)
    import loop as LP; T.FPS=50; write('peek-5-lightning-loop.mp4',LP.loop(),17,'9000k')
