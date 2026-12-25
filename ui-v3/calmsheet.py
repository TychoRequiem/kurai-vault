from base import *
from theme import VILLAGES
b=''
for i,(v,t) in enumerate(list(VILLAGES.items())):
    r,g,c=t[0]; x=20+i*270
    b+=ink(x,30,260,260,f'blot{i%6}',f'rgba({r},{g},{c},.20)')+(ink(x+50,76,160,160,f'mark_{v}','rgba(220,212,195,.88)') if v!='rogue' else '')
    b+=txt(x,290,v.capitalize() if v!='rogue' else 'No village','font-family:Acc;color:#DCD4C3;font-size:38px;width:260px;text-align:center;')+ink(x+70,346,120,10,'line',f'rgb({r},{g},{c})')
page('marks','<div class="f" style="background:#0b0c10"></div>'+b)
from PIL import Image
w=960;h=540;N=['menu','hud','pack','record','jutsu','shop','missions','settings','fallen']
m=Image.open(D/'screens/marks.png').convert('RGB').crop((0,0,1920,390)); W=w*3+16; m=m.resize((W,W*390//1920),Image.LANCZOS)
S=Image.new('RGB',(W,(h+8)*3+m.height),(0,0,0))
for i,n in enumerate(N): S.paste(Image.open(D/'screens'/f'1-{n}.png').convert('RGB').resize((w,h),Image.LANCZOS),((i%3)*(w+8),(i//3)*(h+8)))
S.paste(m,(0,(h+8)*3)); S.save(D/'night-ink-calm-set.jpg',quality=90); print(S.size)
