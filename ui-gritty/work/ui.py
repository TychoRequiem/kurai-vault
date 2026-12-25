"""drawing helpers, HUD, load and player menu"""
import os
A='../assets/'
RED='#8a1713';BLUE='#3a6580';GOLD='#8f7440'
def im(n,x,y,w,h,st='',inner=''):return f'<div class="im" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url({A}{n}.png);{st}">{inner}</div>'
def tx(t,x,y,w,size,cls='',st='',al='left'):return f'<div class="a {cls}" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;line-height:1.15;text-align:{al};white-space:nowrap;{st}">{t}</div>'
def fill(x,y,w,h,p,col,lag=0,edge='#d9c9a8'):
    s=''
    if lag:s+=f'<div class="a" style="left:{x}px;top:{y}px;width:{w*lag:.1f}px;height:{h}px;background:#6b5842;opacity:.7"></div>'
    return s+f'<div class="fill" style="left:{x}px;top:{y}px;width:{w*p:.1f}px;height:{h}px"><i style="width:{w}px;background-color:{col}"></i></div><div class="a" style="left:{x+w*p-1:.1f}px;top:{y}px;width:2px;height:{h}px;background:{edge};opacity:.75"></div>'
def cell(n,k,cols,rows,x,y,s,st=''):
    px=100*(k%cols)/(cols-1) if cols>1 else 0;py=100*(k//cols)/(rows-1) if rows>1 else 0
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;background:url({A}{n}.png) {px}% {py}%/{cols*100}% {rows*100}% no-repeat;{st}"></div>'
IT=dict(kunai=0,katana=1,rice=2,bandage=3,scroll=4,coin=5,tag=6)
def slice9(n,x,y,w,h,sl,out,st=''):
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-style:solid;border-width:{out[0]}px {out[1]}px;border-image:url({A}{n}.png) {sl[0]} {sl[1]} fill stretch;{st}"></div>'
CUT='color:#dcb96e;text-shadow:0 -1px 1px #000,0 -1px 0 #000,0 1px 0 rgba(255,255,255,.16),0 0 5px rgba(0,0,0,.8)'
LT='color:#c9c2b3;text-shadow:0 1px 4px #000'
OW='color:#ddd4c0;text-shadow:0 0 5px #000,0 1px 3px #000,0 0 14px rgba(0,0,0,.8)'
def hud(d):
    """the plate and a strap. everything else appears only while it is true"""
    b=im('strap',20,204,440,72)+im('strap',1020,204,440,72,'transform:scaleX(-1)')
    for i,n in enumerate(d['inv']):
        if n:
            x=(86+i*66) if i<5 else (1080+(i-5)*66);b+=tx(str((i+1)%10),x,225,30,22 if i==d['sel'] else 20,'num','color:%s'%('#d9b469' if i==d['sel'] else '#a39c8e'),'center')
    if d.get('held'):b+=tx(d['held'],71+d['sel']*66,176,200,21,'serif',OW)
    b+=im('plate',400,160,680,160)
    low=d['hp'][0]/d['hp'][1]<.3
    if low:b+=im('plate_blood',400,160,680,160)
    b+=fill(470,214.5,540,31,d['hp'][0]/d['hp'][1],'#5c0d0b' if low else RED,d.get('lag',0))+fill(470,257.5,540,18,d['ck'][0]/d['ck'][1],BLUE,0,'#b9ccd4')
    if d.get('heat'):b+=im('plate_heat',400,160,680,160)
    pt='color:#e2d9c6;text-shadow:0 0 4px #000,0 1px 2px #000,0 0 9px rgba(0,0,0,.7)'
    b+=tx('Ren Kurose',472,183,300,26,'serif eng',pt)+im('coin',910,181,30,30)+tx('1,240',942,184,68,22,'eng',pt,'right')
    if d.get('mark') is not None:b+=cell('marks_cut',d['mark'],2,1,712,181,30)
    if d.get('cd'):b+=tx(d['cd'],762,185,80,22,'serif',CUT,'center')
    b+=tx(f"{d['hp'][0]}<s> / {d['hp'][1]}</s>",800,214,202,26,'num','','right')+tx(f"{d['ck'][0]}<s> / {d['ck'][1]}</s>",800,256,202,17.5,'num','','right')
    if d.get('post'):b+=im('posture_rail',455,138,570,32)+fill(498,149.6,484,8.4,d['post'],'#b08a3e' if d['post']<.8 else '#c9943c',0,'#f0dca8')
    if d.get('cast'):
        b+=im('cast_strip',508,48,464,80)
        for i,s in enumerate(d['cast']):b+=cell('signs_ink',s,3,2,522+i*88,54,68)
    return f'<div class="a" style="left:294px;top:774px;width:1480px;height:340px;transform:scale(.9);transform-origin:0 0">{b}</div>'
def page(body,bg,scrim=''):return f'<!doctype html><meta charset=utf-8><link rel=stylesheet href=ui.css><body><img class=a src="bg/{bg}.jpg" style="left:0;top:0;width:1920px;height:1080px">{scrim}{body}'
INV=['katana','kunai','tag','rice','bandage',0,0,'scroll',0,0]
H1=dict(hp=(286,420),ck=(312,600),sel=0,inv=INV)
HC=dict(H1,lag=.79,post=.46,cast=[4,1,3],cd='7 s',heat=1)
HB=dict(H1,hp=(92,420),lag=.31,ck=(516,600),post=.88,sel=1,held='Kunai',mark=1,heat=1)
def menu():
    s='<div class="a" style="left:0;top:560px;width:1920px;height:520px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.72) 62%,rgba(0,0,0,.9))"></div>'
    b=tx('The Return',0,814,1920,34,'serif','letter-spacing:13px;color:#a89a7c;text-shadow:0 2px 8px #000;text-indent:13px','center')
    b+=f'<div class="a" style="left:860px;top:858px;width:200px;height:1px;background:linear-gradient(90deg,transparent,{GOLD},transparent)"></div>'
    b+=slice9('plate_small',820,862,280,86,(80,110),(26,36))+tx('Play',820,882,280,38,'serif','color:#ddd3bd;letter-spacing:3px;text-shadow:0 -1px 1px #000,0 2px 6px #000','center')
    b+=tx('Settings',820,966,280,28,'serif','color:#8f887a;letter-spacing:2px;text-shadow:0 2px 6px #000','center')
    return page(b,'title',s)
def player():
    b=im('hanging',878,86,716,941)+im('sheet',318,70,634,941);X=392
    b+=tx('Ren Kurose',X,146,480,62,'serif ink')+tx('Genin of the Leaf',X+3,222,480,27,'serif ink','opacity:.78')
    ln=lambda y,w=478:f'<div class="a" style="left:{X}px;top:{y}px;width:{w}px;height:1.5px;background:#2a1f18;opacity:.38"></div>'
    y=286;lab='font-weight:400;opacity:.74'
    for k,v in(('Village','Leaf'),('Clan','Akafura'),('Age','12'),('Rank','Genin'),('Ryo','1,240')):
        b+=tx(k,X,y+6,200,23,'ink',lab)+tx(v,X+178,y+1,300,31,'serif ink','','right')+ln(y+46);y+=54
    b+=tx('Class',X,606,200,23,'ink',lab)+tx('Ninjutsu',X+178,601,300,31,'serif ink','','right')+tx('No specialisation yet',X+178,640,300,21,'ink',lab,'right')+ln(676)
    b+=tx('Passive',X,692,200,23,'ink',lab)+tx('Chakra Control',X+178,687,300,31,'serif ink','','right')
    b+=tx('Jutsu cost 15% less chakra and take two<br>modifiers. The first sign of every jutsu<br>has no delay.',X,738,480,22,'ink','font-weight:400;line-height:1.32')
    lt='color:#c9c2b3;text-shadow:0 1px 4px #000'
    for i,(n,v,c) in enumerate((('Health',18,24),('Chakra',31,40),('Strength',9,24),('Dexterity',14,24),('Ninjutsu',40,40),('Handsign Speed',26,40))):
        yy=150+i*85;mx=v==c
        b+=tx(n,1010,yy,300,27,'serif',lt)+tx(f'{v}<s> / {c}</s>',1300,yy,222,25,'num','color:%s'%('#d2ad62' if mx else '#e2dccd'),'right')
        b+=im('stat_bar',1000,yy+22,532,59)+fill(1026.5,yy+42.4,479,18.6,v/c,{0:RED,1:BLUE}.get(i,'#a5823f' if mx else '#77736a'),0,'#d9cfb8')
    b+=tx('Elements',1010,668,300,27,'serif',lt)
    b+=im('slip_fire',1010,712,150,197,'transform:rotate(-1.6deg)')+tx('Fire',1010,776,140,33,'serif ink','','center')
    b+=im('slip_blank',1186,714,150,197,'transform:rotate(1.2deg);filter:brightness(.62)')+tx('???',1186,778,150,33,'serif ink','opacity:.8','center')
    return page(b,'menu_blur','<div class="a" style="inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,.10),rgba(0,0,0,.45))"></div>')

