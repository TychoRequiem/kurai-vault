from PIL import Image,ImageDraw
import glob,os
fs=sorted(glob.glob('../assets/*.png'))
W=1800;x=y=0;rh=0;o=Image.new('RGB',(W,1500),(120,128,120));d=ImageDraw.Draw(o)
for f in fs:
    im=Image.open(f);im.thumbnail((440,240))
    if x+im.width>W: x=0;y+=rh+16;rh=0
    b=Image.new('RGBA',im.size,(120,128,120,255));b.alpha_composite(im);o.paste(b,(x,y+12));d.text((x+2,y),os.path.basename(f),fill=(255,255,0));x+=im.width+10;rh=max(rh,im.height)
o.crop((0,0,W,y+rh+14)).save(os.environ.get('S','.')+'/sheet.png')
