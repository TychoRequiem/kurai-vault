import sys
from PIL import Image
S=r'C:\Users\matvo\AppData\Local\Temp\claude\s\745885510228\scratchpad'
i=Image.open('../checks/'+sys.argv[1]).convert('RGB'); w=int(sys.argv[2]) if len(sys.argv)>2 else 1800
i.resize((w,i.height*w//i.width),Image.LANCZOS).save(S+r'\z.jpg',quality=88)
