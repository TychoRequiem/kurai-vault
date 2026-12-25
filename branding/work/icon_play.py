"""game icon from the approved play screen still: whole plate, dark soft edges above and below. python icon_play.py"""
import numpy as np,cv2
from PIL import Image
B='C:/Users/matvo/Documents/Claude Game/'
a=np.asarray(Image.open(B+'ui-gritty/work/approved/title_bg.jpg').convert('RGB')).astype(np.float32)/255
S=1680;t=330;x0=112
b=S-1080-t;H,W=1080,1920
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
wide=cv2.GaussianBlur(a,(0,0),60);e=np.zeros((S,W,3),np.float32)
e[:t]=wide[:1];e[t:t+H]=a;e[t+H:]=wide[-1:]
y=np.arange(S,dtype=np.float32)[:,None,None]
soft=cv2.GaussianBlur(e,(0,0),40);k=np.maximum(1-sm((y-t)/190),sm((y-(t+H-170))/170));e=e*(1-k)+soft*k
e*=.10+.90*sm((y+60)/(t+210));e*=.12+.88*sm((S+40-y)/(b+190))
x=np.arange(W,dtype=np.float32)[None,:,None]
# the right half of the plate sits in shadow: lift it so A and I read when small
yy=(y-t-(620+(x-960)*.055))/210;m=sm((x-880)/500)*np.exp(-yy**4);e=e*(1+.75*m)
q=e[:,x0:x0+S];q=np.clip(q*1.28,0,1)**.92
r=np.random.RandomState(3).randn(S,S,1)*.008;i=Image.fromarray((np.clip(q+r*(.4+q),0,1)*255).astype(np.uint8)).resize((512,512),3);i.save(B+'branding/roblox/v2/icon-play-512.png')
C=Image.new('RGB',(700,512),(24,25,28));C.paste(i,(0,0));C.paste(i.resize((150,150),3),(530,0));C.paste(i.resize((60,60),3),(530,170));C.save('C:/Users/matvo/AppData/Local/Temp/claude/s/295178654616/scratchpad/ip3.png')
