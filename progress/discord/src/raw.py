import glob,sys
from PIL import Image
s=r'C:\Users\matvo\AppData\Local\Temp\claude\s\984993206822\scratchpad'
c=Image.new('RGB',(6*320,5*172))
for j,d in enumerate(('g1','fr','oth','top','top2')):
    f=sorted(glob.glob(s+'\\'+d+'\\*.*'))
    for i in range(6): c.paste(Image.open(f[int((i+.5)*len(f)/6)]).convert('RGB').resize((320,172)),(i*320,j*172))
c.save('raw.jpg')
f=sorted(glob.glob(r'C:\Users\matvo\Documents\Claude Game\progress\jutsu\film-frames-v10\*.jpg'))
c=Image.new('RGB',(12*200,10*108))
for i in range(120): c.paste(Image.open(f[i*len(f)//120]).resize((200,108)),(i%12*200,i//12*108))
c.save('f10.jpg')
