from PIL import Image
import sys
d=sys.argv[1]
w=Image.new('RGB',(2048,560))
for i,k in enumerate(('nz','px','pz','nx')): w.paste(Image.open(f'{d}/{k}.png').crop((0,0,1024,560)).resize((512,280)),(i*512,0))
w.paste(Image.open(f'{d}/px.png').crop((0,200,1024,480)),(0,280)); w.paste(Image.open(f'{d}/nx.png').crop((0,200,1024,480)),(1024,280))
w.save(f'{d}/strip.png')