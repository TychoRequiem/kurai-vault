"""zz.py <check.jpg>: five views small on top, first and third large below -> scratch z.jpg"""
import sys; from PIL import Image
i=Image.open('../checks/'+sys.argv[1]).convert('RGB'); v=[int(a) for a in sys.argv[2].split(',')] if len(sys.argv)>2 else [0,2]
q=Image.new('RGB',(1500,356+760)); q.paste(i.crop((0,150,2400,720)).resize((1500,356),Image.LANCZOS),(0,0))
for n,k in enumerate(v): q.paste(i.crop((480*k,150,480*k+480,720)).resize((640,760),Image.LANCZOS),(n*650,358))
q.save(r'C:\Users\matvo\AppData\Local\Temp\claude\s\745885510228\scratchpad\z.jpg',quality=88)
