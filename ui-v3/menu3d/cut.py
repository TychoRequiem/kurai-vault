"""cuts the finished picture into 8 pieces of 860 x 720 and gives the feet piece soft edges"""
import os,sys
from PIL import Image,ImageFilter,ImageDraw
D=os.path.dirname(os.path.abspath(__file__));O=D+'/up';os.makedirs(O,exist_ok=True)
old=os.path.exists(D+'/menu_wide.png')  # an earlier full picture: new quarters are laid over it
a=Image.open(D+'/menu_wide.png').convert('RGB') if old else Image.new('RGB',(2580,1080))
g=Image.linear_gradient('L').rotate(90).resize((48,1080))
for i in range(4):
    if not os.path.exists(D+f'/menu_part{i}.png'):continue
    x0,x1=max(0,645*i-24),min(2580,645*i+669);p=Image.open(D+f'/menu_part{i}.png').convert('RGB');assert p.size==(x1-x0,1080),p.size
    m=Image.new('L',p.size,255)
    if i:m.paste(g,(0,0))
    if old and i<3:m.paste(g.rotate(180),(p.width-48,0))
    a.paste(p,(x0,0),m)
a.save(D+'/menu_wide.png')
if a.size!=(3440,1440):a=a.resize((3440,1440),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,45,2))
for r in range(2):
    for c in range(4):a.crop((c*860,r*720,c*860+860,r*720+720)).save(f'{O}/menu_{r*4+c+1}.png')
if os.path.exists(D+'/menu_feet.png'):
    f=Image.open(D+'/menu_feet.png').convert('RGB').resize((1014,694),Image.LANCZOS);m=Image.new('L',f.size,0);ImageDraw.Draw(m).rectangle((44,44,970,693),fill=255);m=m.filter(ImageFilter.GaussianBlur(18));f.putalpha(m);f.save(O+'/menu_feet.png')
a.resize((1032,432),Image.LANCZOS).save(O+'/menu_base.png');a.resize((1720,720),Image.LANCZOS).save(D+'/_look.jpg',quality=88);print('ok')
