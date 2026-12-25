from PIL import Image
import numpy as np
R='C:/Users/matvo/Documents/Claude Game/ui-gritty/'
S=R+'screens/'
a=np.asarray(Image.open(S+'01-hud.png').convert('RGB')).astype(int);b=np.asarray(Image.open(R+'work/approved/01-hud.png').convert('RGB')).astype(int)
d=np.abs(a-b)[940:1045,685:1240];print('plate diff vs approved',d.mean().round(2),d.max())
a=np.asarray(Image.open(S+'03-player-menu.png').convert('RGB')).astype(int);b=np.asarray(Image.open(R+'work/approved/03-player-menu.png').convert('RGB')).astype(int);print('03 diff',np.abs(a-b).max())
g=('06-training','10-settings','11-shop','09-leaderboard');c=Image.new('RGB',(1920,1080))
for i,n in enumerate(g):c.paste(Image.open(S+n+'.png').convert('RGB').resize((960,540),3),((i%2)*960,i//2*540))
c.save('raw/_s2.png')
import os
for f in os.listdir(R+'assets'):
    s=Image.open(R+'assets/'+f).size
    if max(s)>1024:print('TOO BIG',f,s)
