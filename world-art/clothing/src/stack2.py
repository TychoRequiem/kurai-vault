import sys; from PIL import Image
r=r'C:\Users\matvo\Documents\Claude Game\world-art\clothing\checks'; n=sys.argv[2:]; b=Image.new('RGB',(990*2,450*((len(n)+1)//2)))
for i,k in enumerate(n): b.paste(Image.open(r+'/look_%s.jpg'%k),(990*(i%2),450*(i//2)))
b.save(r+'/'+sys.argv[1])