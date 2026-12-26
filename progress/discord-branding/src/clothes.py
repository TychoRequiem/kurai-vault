"""Clothing sneak peek: cuts the filmed shots (src/framelog.py) into one film. python clothes.py <scratch folder>"""
import sys,subprocess
from brand import *
from framelog import read
D=OUT+'sneak-peeks\\'; s=sys.argv[1]
def grade(a,v=.3):
    return calm(a,sat=.90,red=.84,con=1.07,exp=1.0,vig=v)
def shots():
    A,_=read(open(s+'/log1.txt',encoding='utf-8-sig').read(),s+'/frames'); B,m=read(open(s+'/log2.txt',encoding='utf-8-sig').read(),s+'/frames2'); print('missing',m)
    return [('senior',A['senior']),('travel',A['travel']),('desert',B['desert']),('wound',B['wound']),('dress',B['dress']),('guard',A['guard']),('all',B['all'][:-m or None])]
def pic(f): return np.asarray(Image.open(f).convert('RGB').crop((80,196,1272,866)).resize((1280,720),Image.LANCZOS),np.float32)/255
if __name__=='__main__':
    L=shots(); n=sum(len(f) for _,f in L); i=0
    S=Image.new('RGB',(5*400,7*225))
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',D+'peek-3-new-outfits.mp4'],stdin=subprocess.PIPE)
    for r,(k,F) in enumerate(L):
        pick={int(c*(len(F)-1)/4):c for c in range(5)}
        for j,f in enumerate(F):
            x=grade(pic(f)); fade=min(1,(i+1)/8,(n-i)/14); b=(np.clip(x*fade,0,1)*255+.5).astype(np.uint8); p.stdin.write(b.tobytes()); i+=1
            if j in pick: S.paste(Image.fromarray(b).resize((400,225)),(pick[j]*400,r*225))
    p.stdin.close(); p.wait(); S.save(s+'/f2.png'); print(n/30,'s')
