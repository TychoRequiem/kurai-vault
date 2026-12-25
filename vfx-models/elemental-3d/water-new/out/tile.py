from PIL import Image
S=Image.new('RGB',(1500,750),(70,60,50))
for i,n in enumerate(('real','wave')):
    c=Image.open(n+'_color.png'); bg=Image.new('RGBA',c.size,(70,60,50,255)); bg.alpha_composite(c); S.paste(bg.convert('RGB').resize((750,750)),(750*i,0))
S.save('out/real.jpg',quality=92)
