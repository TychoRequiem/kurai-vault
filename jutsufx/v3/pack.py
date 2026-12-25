from PIL import Image,ImageDraw
import sys
names='fire bolt water blast fork gust splash rock'.split()
def sheet(n):
 im=Image.open(('../v2/' if n in names[:4]+['wind','smoke'] else '../')+n+'.png').convert('RGBA')
 assert im.size==(1024,1024)
 out=Image.new('RGBA',(512,512))
 for i,k in enumerate([1,3,5,7,9,12,15,18,21,24,28,32,36,41,46,52]):
  x,y=k%8*128,k//8*128
  out.paste(im.crop((x,y,x+128,y+128)),(i%4*128,i//4*128))
 if n in names:out.save(n+'.png')
 return out
ns=names+['wind','smoke'] if len(sys.argv)>1 else names[:1]
p=Image.new('RGB',(800,116*len(ns)),(23,26,34))
for j,n in enumerate(ns):
 im=sheet(n)
 ImageDraw.Draw(p).text((8,j*116+48),n,fill='white')
 for i in [0,2,4,7,10,13]:
  x,y=i%4*128,i//4*128
  tile=im.crop((x,y,x+128,y+128)).resize((114,114))
  p.paste(tile,(85+[0,2,4,7,10,13].index(i)*118,j*116),tile)
p.save('PICKS.jpg',quality=92)

