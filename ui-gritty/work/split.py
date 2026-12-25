t=open('screens.py',encoding='utf-8-sig').read()
i=t.index("def status(");j=t.index("def page(")
hud='''CUT='color:#b89a5c;text-shadow:0 -1px 1px #000,0 -1px 0 #000,0 1px 0 rgba(255,255,255,.16),0 0 5px rgba(0,0,0,.8)'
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
    b+=tx('Ren Kurose',472,183,300,26,'serif eng',pt)+cell('items',IT['coin'],4,2,910,181,30)+tx('1,240',942,184,68,22,'eng',pt,'right')
    if d.get('mark') is not None:b+=cell('marks_cut',d['mark'],2,1,712,181,30)
    if d.get('cd'):b+=tx(d['cd'],762,185,80,22,'serif',CUT,'center')
    b+=tx(f"{d['hp'][0]}<s> / {d['hp'][1]}</s>",800,214,202,26,'num','','right')+tx(f"{d['ck'][0]}<s> / {d['ck'][1]}</s>",800,256,202,17.5,'num','','right')
    if d.get('post'):b+=im('posture_rail',455,138,570,32)+fill(498,149.6,484,8.4,d['post'],'#b08a3e' if d['post']<.8 else '#c9943c',0,'#f0dca8')
    if d.get('cast'):
        b+=im('cast_strip',508,48,464,80)
        for i,s in enumerate(d['cast']):b+=cell('signs_ink',s,3,2,522+i*88,54,68)
    return f'<div class="a" style="left:294px;top:774px;width:1480px;height:340px;transform:scale(.9);transform-origin:0 0">{b}</div>'
'''
t=t[:i]+hud+t[j:]
i=t.index("H1=dict(");j=t.index("def menu()")
t=t[:i]+'''INV=['katana','kunai','tag','rice','bandage',0,0,'scroll',0,0]
H1=dict(hp=(286,420),ck=(312,600),sel=0,inv=INV)
HC=dict(H1,lag=.79,post=.46,cast=[4,1,3],cd='7 s',heat=1)
HB=dict(H1,hp=(92,420),lag=.31,ck=(516,600),post=.88,sel=1,held='Kunai',mark=1,heat=1)
'''+t[j:]
t=t.replace("b=tx('The Return',0,772","b=tx('The Return',0,814").replace("top:829px;width:200px","top:858px;width:200px")
body=t[t.index("RED="):t.index("P={'01-hud'")]
open('ui.py','w',encoding='utf-8').write('"""drawing helpers, HUD, load and player menu"""\nimport os\nA=\'../assets/\'\n'+body)
open('screens.py','w',encoding='utf-8').write('"""python screens.py [names] -> ui-gritty/screens, shot with headless Edge"""\nimport sys,os,subprocess\nfrom more import P\nW=os.path.dirname(os.path.abspath(__file__))\n'+t[t.index("E=r'C:"):])
