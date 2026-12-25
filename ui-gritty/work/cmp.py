from PIL import Image
R='C:/Users/matvo/Documents/Claude Game/ui-gritty/'
c=Image.new('RGB',(1240,560))
c.paste(Image.open(R+'work/approved/01-hud.png').convert('RGB').crop((650,910,1270,1050)).resize((1240,280),3),(0,0))
c.paste(Image.open(R+'screens/01-hud.png').convert('RGB').crop((650,910,1270,1050)).resize((1240,280),3),(0,280));c.save('raw/_cmp.png')
