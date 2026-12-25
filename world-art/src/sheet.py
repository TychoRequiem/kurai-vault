import sys; from PIL import Image
W=r"C:\Users\matvo\Documents\Claude Game\world-art\src\raw"+"\\"
suf=sys.argv[1]; ns=sys.argv[2].split(','); s=int(sys.argv[3]); c=int(sys.argv[4]); r=-(-len(ns)//c)
o=Image.new('RGB',(s*c,s*r))
for i,n in enumerate(ns): o.paste(Image.open(W+n+suf).convert('RGB').resize((s,s),Image.LANCZOS),(i%c*s,i//c*s))
o.save(W+'sheet.jpg',quality=90)
