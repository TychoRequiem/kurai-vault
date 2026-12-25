"""vignette (dark edges) and soft (dark centre): stand-ins for radial gradients, which Roblox UI doesn't have"""
import numpy as np
from PIL import Image
A='C:/Users/matvo/Documents/Claude Game/ui-gritty/'
y,x=np.mgrid[0:256,0:256]/127.5-1;r=np.hypot(x,y)
for n,a in(('vignette',np.clip(r/1.414,0,1)),('soft',np.clip(1-r,0,1))):
    z=np.zeros((256,256,4),np.float32);z[...,3]=a*255+np.random.default_rng(1).uniform(-.5,.5,a.shape)*(a>0);z[...,:3]=0
    Image.fromarray(np.clip(z,0,255).round().astype(np.uint8)).save(A+'assets/'+n+'.png')
p=A+'work/build_head.md';t=open(p,encoding='utf-8-sig').read()
if 'vignette' not in t:
    t=t.replace("| title_1-4, fallen_1-4 |","| vignette, soft | Black with soft alpha, 256 px. Use them wherever the list says `radial-gradient` (Roblox only has linear ones). vignette, stretched to full screen: menus transparency .55, death .15 on top of the plain black frame. soft, 1240x600 centred on (960,130): behind the learned text, transparency .28 |\n| title_1-4, fallen_1-4 |")
    t=t.replace("New. Find the hook at build time: the permanent-loss path in `docs/systems/death-and-lives.md`","New. The hook still has to be found when building: start at `Services.WIPE2` and the `Lives2` count (`docs/systems/death-and-lives.md`)")
    open(p,'w',encoding='utf-8').write(t)
p=A+'NOTES.md';t=open(p,encoding='utf-8-sig').read()
if 'vignette' not in t:open(p,'w',encoding='utf-8').write(t.replace('item_scroll, item_tag','item_scroll, item_tag\n- Soft shadows: vignette, soft'))
