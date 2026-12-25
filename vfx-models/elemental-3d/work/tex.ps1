$w='C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d'
$ps=foreach($j in 0,1,2,3,4,5,6,7,8,'cracks'){ Start-Process python -ArgumentList "`"$w\models\make_textures.py`"",$j -NoNewWindow -PassThru -RedirectStandardError "$w\work\tex_$j.err" }
$ps | Wait-Process; Get-Content "$w\work\tex_*.err"
python -c "
from PIL import Image
w=r'$w'
a=Image.open(w+r'\textures\puff0.png');bg=Image.new('RGBA',a.size,(60,62,90,255));bg.alpha_composite(a);bg=bg.convert('RGB').resize((1000,1000))
b=Image.open(w+r'\textures\puff4.png');bg2=Image.new('RGBA',b.size,(60,62,90,255));bg2.alpha_composite(b);bg2=bg2.convert('RGB').resize((1000,1000))
c=Image.open(w+r'\textures\puff6.png');bg3=Image.new('RGBA',c.size,(60,62,90,255));bg3.alpha_composite(c);c=bg3.convert('RGB').resize((1000,1000))
o=Image.new('RGB',(3000,1000));o.paste(bg,(0,0));o.paste(bg2,(1000,0));o.paste(c,(2000,0));o.resize((2100,700)).save(w+r'\work\tex.jpg')"
