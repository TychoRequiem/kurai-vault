"""every other screen, same three materials"""
from ui import *
LAB='font-weight:400;opacity:.76'
DIM='<div class="a" style="inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,.10),rgba(0,0,0,.45))"></div>'
def ink(t,x,y,w,size,al='left',st=''):return tx(t,x,y,w,size,'serif ink',st,al)
def small(t,x,y,w,size=22,al='left',st=''):return tx(t,x,y,w,size,'ink',LAB+';'+st,al)
def lt(t,x,y,w,size,al='left',st=''):return tx(t,x,y,w,size,'serif',LT+';'+st,al)
def nm(t,x,y,w,size,al='left',st=''):return tx(t,x,y,w,size,'num',st,al)
def rule(x,y,w,c='#2a1f18',o=.38):return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:1.5px;background:{c};opacity:{o}"></div>'
def gold(x,y,w):return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:2px;background:{GOLD}"></div>'
def btn(t,x,y,w,h=70,size=31):return slice9('plate_small',x,y,w,h,(80,110),(23,32))+tx(t,x,y+(h-size*1.15)/2-1,w,size,'serif','color:#ddd3bd;letter-spacing:1.5px;text-shadow:0 -1px 1px #000,0 2px 6px #000','center')
def quiet(t,x,y,w,size=27,al='center',paper=False):return tx(t,x,y,w,size,'serif'+(' ink' if paper else ''),'opacity:.72' if paper else 'color:#8f887a;letter-spacing:1px;text-shadow:0 2px 6px #000',al)
def bar(x,y,w,p,c,h=None):
    k=w/532;return im('stat_bar',x,y,w,59*k if h is None else h)+fill(x+26.5*k,y+20.4*k,479*k,18.6*k,p,c,0,'#d9cfb8')

def creation():
    b=im('sheet_plain',230,92,604,896);X=302;w=458
    b+=ink('Who are you?',X,176,w,56)+small('Write your name',X,276,w)
    b+=ink('Ren Kurose',X,318,w,47)+rule(X,380,w,o=.7)+small('10 / 10',X,390,w,21,'right')
    b+=ink('Male',X,452,130,36)+f'<div class="a" style="left:{X}px;top:498px;width:72px;height:3px;background:#1d1612;border-radius:2px"></div>'+ink('Female',X+170,452,160,36,st='opacity:.5')
    b+=rule(X,556,w)+ink('Born in the Leaf',X,584,w,35)+ink('of the Akafura',X,630,w,28,st='opacity:.78')
    return page(b+btn('Set out',X+72,786,300,82,36),'bg_creation')

def training():
    b=im('hanging',300,86,620,914)
    b+=lt('Training',372,132,300,40)
    for i,(k,n,m) in enumerate((('G','Launch','No modifier'),('V','Strike','Heavy'),('C','Empty',''))):
        y=212+i*132;sel=i==1
        b+=slice9('plate_small',360,y,490,112,(80,110),(28,38))+nm(k,400,y+29,60,45,'center','color:#d9b469' if sel else 'color:#cfc9bd')
        b+=tx(n,486,y+(21 if m else 35),300,33,'serif',OW+(';opacity:.55' if not m else ''))+(tx(m,487,y+62,300,22,'',OW+';font-weight:400;opacity:.85') if m else '')
        if sel:b+=gold(486,y+94,330)
    b+=lt('Heavy Strike',372,630,300,36)+nm('35<s> chakra</s>',372,686,200,27)+nm('7<s> seconds</s>',560,686,200,27)
    b+=btn('Practise',360,764,240)+quiet('Set aside',620,782,210)
    b+=im('sheet_wide',884,170,772,540)
    X=952
    b+=ink('Action',X,226,200,32)
    a='Strike Kick Charge Launch Sweep Grab Counter Air_Strike Quake Blink Anchor'.split()
    for i,n in enumerate(a):
        x=X+(i//6)*160;y=280+(i%6)*56;b+=ink(n.replace('_',' '),x,y,150,28,st='' if n=='Strike' else 'opacity:.72')
        if n=='Strike':b+=f'<div class="a" style="left:{x}px;top:{y+35}px;width:76px;height:3px;background:#6b0f0c"></div>'
    b+=f'<div class="a" style="left:1262px;top:236px;width:1.5px;height:380px;background:#2a1f18;opacity:.35"></div>'
    b+=ink('Modifier',1290,226,200,32)+small('1 of 1',1470,234,116,21,'right')
    m='Heavy Quick Rising Diving Spin Flurry Chakra_Burst Wall-splat Crush Afterimage Absorb'.split()
    for i,n in enumerate(m):
        x=1290+(i//6)*152;y=280+(i%6)*56;no=n in('Quick','Flurry');b+=ink(n.replace('_',' '),x,y,150,28,st='opacity:.28;text-decoration:line-through' if no else '' if n=='Heavy' else 'opacity:.72')
        if n=='Heavy':b+=f'<div class="a" style="left:{x}px;top:{y+35}px;width:74px;height:3px;background:#6b0f0c"></div>'
    return page(b+small('Struck out: does not fit this action.',1290,618,320,20),'menu_blur',DIM)

def pack():
    b=im('hanging',900,86,640,941)+im('sheet_plain',338,70,634,941);X=412;w=474
    b+=ink('Pack',X,140,200,46)+small('Search',X+254,160,220,22,'right')+rule(X+300,190,w-300)
    it=(('Katana',1,1),('Kunai',24,2),('Shuriken',40,0),('Seal Tag',6,3),('Smoke Bomb',3,0),('Rice',5,4),('Water',2,0),('Bandage',8,5),('Pills',4,0),('Chakra Paper',1,0),('Scroll',1,8),('Herb',12,0),('Antidote',2,0),('Map',1,0),('Firewood',9,0))
    for i,(n,c,s) in enumerate(it):
        y=222+i*44;sel=n=='Kunai';b+=ink(n,X,y,300,28,st='' if sel else 'opacity:.8')+(tx(c,X+w-150,y+3,60,24,'ink','','right') if c>1 else '')+(tx(s,X+w-40,y+3,40,24,'ink','color:#6b0f0c','right') if s else '')
        if sel:b+=f'<div class="a" style="left:{X}px;top:{y+34}px;width:{w}px;height:2.5px;background:#6b0f0c"></div>'
    b+=small('Red: the slot it hangs in.',X,890,w,20)
    b+=f'<div class="a" style="left:1040px;top:180px;width:420px;height:420px;background:url({A}item_kunai.png) 0 0/100% 100%"></div>'
    b+=lt('Kunai',1050,640,400,44,'center')+nm('24',1050,700,400,30,'center')+lt('Hangs in slot 2',1050,752,400,24,'center','opacity:.7')
    return page(b,'menu_blur',DIM)

def members(x=44,y=44):
    b=''
    for i,(n,p) in enumerate((('Sana',.82),('Daigo',.34))):b+=tx(n,x,y+i*56,200,25,'serif',OW)+f'<div class="a" style="left:{x}px;top:{y+34+i*56}px;width:170px;height:5px;background:rgba(6,6,7,.75)"></div><div class="a" style="left:{x}px;top:{y+34+i*56}px;width:{170*p}px;height:5px;background:{RED}"></div>'
    return b
def squad():
    b=members()+im('sheet_wide',560,190,800,560);X=636
    b+=ink('Squad',X,250,300,46)
    for i,(n,q) in enumerate((('Ren Kurose','leads'),('Sana Miyajima',''),('Daigo',''))):b+=ink(n,X,330+i*54,360,31)+small(q,X+400,337+i*54,248,22,'right')+rule(X,374+i*54,648)
    b+=ink('Sana M<span style="opacity:.38">iyajima</span>',X,528,400,31)+rule(X,570,380,o=.7)+small('Write a name you know',X,578,400,20)
    b+=btn('Invite',X+430,516,210,66,29)+quiet('Leave the squad',X,644,300,25,'left',True)
    return page(b,'menu_blur',DIM)
def invite():
    b=members()+im('cast_strip',590,30,740,127)+ink('Sana Miyajima',590,52,740,33,'center')+ink('asks you to join their squad',590,94,740,25,'center','opacity:.86')
    b+=tx('Join',790,170,160,31,'serif',OW,'center')+tx('Turn away',970,172,180,28,'serif',OW+';opacity:.75','center')
    return page(b+hud(H1),'bg_night')

def board_list():
    rows=(('Ren Kurose','Leaf','Genin'),('Sana Miyajima','Leaf','Chunin'),('???','Leaf','Genin'),('Ibuki Rai','Cloud','Chunin'),('???','Sand','Jonin'),('???','Sand','Kage'),('???','Mist','Genin'),('???','Stone','Academy'),('???','Whirlpool','Genin'),('???','Snow','Jonin'),('???','???','???'))
    b=im('hanging',1420,20,480,560)+lt('Shinobi',1462,48,200,30)+lt('11 here',1660,53,196,22,'right','opacity:.7')
    for i,(n,v,r) in enumerate(rows):
        y=100+i*39;o='opacity:.62;' if n=='???' else '';b+=lt(n,1462,y,190,24,st=o)+tx(v,1650,y+3,100,20,'',LT+';font-weight:400;opacity:.85')+tx(r,1756,y+3,100,20,'',LT+';font-weight:400;opacity:.85','right')
    return page(b+hud(H1),'bg_day')

def settings():
    b=im('hanging',878,70,700,960)+im('sheet_plain',330,70,634,941);X=404;w=474
    b+=ink('Settings',X,140,300,46)
    for i,(n,v) in enumerate((('Low graphics',0),('No shadows',1),('No combo meter',1),('Outlines',1),('Tips',0))):
        y=236+i*62;b+=ink(n,X,y,300,30)+ink('On' if v else 'Off',X+w-100,y,100,30,'right','color:#6b0f0c' if v else 'opacity:.5')+rule(X,y+46,w)
    for i,(n,p) in enumerate((('Music',.55),('Sound',.8))):y=590+i*110;b+=ink(n,X,y,200,30)+bar(X-12,y+32,498,p,'#77736a')
    K=(('Light strike','M1'),('Heavy strike','M2'),('Push','E'),('Block','F'),('Dash','Q'),('Handsigns','Z'),('First move','G'),('Second move','V'),('Third move','C'),('Break free','X'),('Training','K'),('Record','M'),('Introduce','H'),('Squad mark','press a key'),('Slot 8','8'),('Slot 9','9'),('Slot 0','0'))
    b+=lt('Keys',1016,112,200,34)
    for i,(n,k) in enumerate(K):y=170+i*43;b+=lt(n,1016,y,300,26)+nm(k,1240,y,260,25,'right','color:#d9b469;font-style:normal' if k=='press a key' else '')+rule(1016,y+36,484,'#c9c2b3',.12)
    return page(b+quiet('Reset keys',1016,918,484,27),'menu_blur',DIM)

def shop():
    b=im('hanging',900,86,660,941)+im('sheet_plain',338,70,634,941);X=412;w=474
    b+=ink('Village shop',X,140,400,46)
    for i,(n,s,p) in enumerate((('Chakra Paper','3 left','500'),('Kunai','20 left','40'),('Seal Tag','11 left','120'),('Rice','20 left','15'),('Bandage','18 left','30'),('Pills','none left','85'))):
        y=244+i*78;o='' if i==0 else 'opacity:.8' if i<5 else 'opacity:.36';b+=ink(n,X,y,300,32,st=o)+small(s,X,y+37,300,20,st='opacity:.6')+tx(p,X+w-120,y+4,120,28,'ink',o,'right')+rule(X,y+69,w,'#6b0f0c' if i==0 else '#2a1f18',.95 if i==0 else .3)
    b+=small('You carry',X,770,200)+ink('1,240 Ryo',X+174,764,300,31,'right')
    b+=im('slip_blank',1110,170,240,316,'transform:rotate(-2deg)')
    b+=lt('Chakra Paper',1030,520,410,42,'center')+nm('500<s> Ryo</s>',1030,580,410,30,'center')+btn('Buy',1125,640,220,74,34)
    b+=tx('&ldquo;Hold it in your hand and it will tell<br>you what you are made of.<br>One each, mind.&rdquo;',1010,768,450,26,'serif',LT+';line-height:1.35','center')
    return page(b,'menu_blur',DIM)
def dialogue():
    s='<div class="a" style="left:0;top:560px;width:1920px;height:520px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.78) 60%,rgba(0,0,0,.92))"></div>'
    b=tx('???',560,658,800,32,'serif',OW,'center')+im('cast_strip',470,700,980,150)+ink('&ldquo;You walk like someone who has not slept. Sit, if you are staying.&rdquo;',470,752,980,31,'center')
    for i,n in enumerate(('Sit by the fire','Ask about the forest','Walk on')):b+=nm(i+1,770,874+i*50,30,25,'left','color:#d9b469')+tx(n,812,871+i*50,400,29,'serif',OW)
    return page(s+b,'bg_creation')

def missions():
    b=im('board',290,60,1340,914,'box-shadow:0 14px 40px #000')
    M=(('F','Clear the refuse',60),('F','Carry water',60),('F','Sweep the streets',80),('E','Mend the antenna',180),('E','Forest patrol',220),('D','The dojo',400),('C','Subdue',900))
    for i,(r,n,p) in enumerate(M):
        y=112+i*116;dx=(0,14,-6,8,-10,10,0)[i];ro=(-.8,.6,-.3,.9,-.6,.4,-.5)[i];sel=i==6
        b+=f'<div class="a" style="left:0;top:0;width:1920px;height:1080px;transform:rotate({ro}deg);transform-origin:{620+dx}px {y+50}px">'+im('paper_strip',350+dx,y,520,104,'' if sel else 'filter:brightness(.93)')+ink(r,388+dx,y+31,40,34,'center','color:#6b0f0c')+ink(n,448+dx,y+32,300,31)+tx(p,700+dx,y+36,120,26,'ink','','right')+(f'<div class="a" style="left:{448+dx}px;top:{y+72}px;width:80px;height:3px;background:#6b0f0c"></div>' if sel else '')+im('nail',598+dx,y+2,24,24)+'</div>'
    b+=im('sheet',930,84,590,876)+im('nail',1212,104,34,34);X=1000;w=440
    b+=ink('Subdue',X,170,w,54)+small('Two squads. One mark.',X,240,w,24)+rule(X,288,w)
    b+=tx('A rogue is hiding outside the walls.<br>Bring them back breathing. Another<br>village has sent its own people.',X,312,w,25,'ink','font-weight:400;line-height:1.36')
    for i,(k,v) in enumerate((('Rank','C'),('Squad','3 of 3'),('Village','Leaf only'),('Reward','900 Ryo'))):y=452+i*58;b+=small(k,X,y+6,200,23)+ink(v,X+140,y,300,31,'right')+rule(X,y+46,w)
    return page(b+btn('Take it',X+90,744,260,78,34),'menu_blur',DIM)
def exam():
    b=im('sheet_wide',300,80,1320,925);X=420
    b+=ink('Chunin Exam',X,164,700,58)+small('Hosted by the Stone. Year 41.',X+3,236,600,24)
    for c,(t,rows,tot) in enumerate((('Scroll stage',(('Scrolls held','2 of 2',25),('Reached the tower','Day 3',12),('Squad standing','2 of 3',6)),43),('Duel stage',(('Won','1 of 2',20),('Wounds dealt','640',9),('Technique','',6)),35))):
        x=X+c*560;b+=ink(t,x,316,300,37)+rule(x,366,500,o=.7)
        for i,(n,v,p) in enumerate(rows):y=384+i*58;b+=small(n,x,y+5,260,24)+ink(v,x+230,y,170,29,'right')+tx(p,x+420,y+2,80,27,'ink','','right')+rule(x,y+46,500)
        b+=ink(f'{tot}<span style="opacity:.55;font-size:25px"> of 50</span>',x+240,568,260,39,'right')
    b+=rule(X,652,1060,o=.7)+ink('Total',X,692,200,40)+ink('78',X+180,676,160,64)+small('60 to pass',X+300,708,240,23)
    b+=bar(X-10,756,820,.78,'#a5823f')+f'<div class="a" style="left:{X-10+41+738*.6:.0f}px;top:770px;width:3px;height:62px;background:#1d1612"></div>'+small('60',X+423,836,100,20,'center')
    b+=im('seal',1268,664,210,210,'transform:rotate(-9deg)')+ink('Passed',1268,862,210,38,'center','color:#6b0f0c')
    return page(b,'menu_blur',DIM)

def learned():
    s='<div class="a" style="inset:0;background:radial-gradient(ellipse 620px 300px at 50% 130px,rgba(0,0,0,.72),rgba(0,0,0,0) 100%)"></div>'
    b=im('slip_fire',912,14,96,126,'transform:rotate(-2deg)')+tx('Fire Ball',460,142,1000,46,'serif',OW,'center')+tx('The fire keeps its shape now. You felt it settle.',460,200,1000,26,'serif',OW+';opacity:.85','center')
    return page(b+hud(H1),'bg_night',s)
def introduce():
    b=tx('???',1300,196,300,28,'serif',OW,'center')+nm('H',900,560,40,28,'left','color:#d9b469')+tx('Introduce yourself',938,557,320,29,'serif',OW)
    return page(b+hud(H1),'bg_creation')
def death():
    s='<div class="a" style="inset:0;background:#000;opacity:.80"></div><div class="a" style="inset:0;background:radial-gradient(ellipse at 50% 46%,rgba(60,6,4,.20),rgba(0,0,0,.85) 72%)"></div>'
    b=im('plate',620,394,680,160,'filter:brightness(.62)')+im('plate_blood',620,394,680,160,'filter:brightness(.9)')+tx('Ren Kurose',692,417,300,26,'serif eng','color:#8d867a;text-shadow:0 0 4px #000,0 1px 2px #000')
    b+=tx('The ink runs dry.',460,610,1000,47,'serif','color:#b9b09e;text-shadow:0 2px 8px #000','center')+tx('You will wake in the village',460,684,1000,27,'serif','color:#857e71;text-shadow:0 2px 8px #000','center')+nm('12',460,730,1000,36,'center','color:#b9b09e')
    return page(b,'bg_night',s)
def lost():
    s='<div class="a" style="left:0;top:520px;width:1920px;height:560px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.80) 55%,rgba(0,0,0,.94))"></div>'
    b=tx('Ren Kurose',460,756,1000,60,'serif','color:#cfc5b0;text-shadow:0 2px 10px #000','center')+tx('Genin of the Leaf',460,832,1000,27,'serif','color:#8f887a;text-shadow:0 2px 8px #000','center')
    b+=tx('This life is over.',460,876,1000,27,'serif','color:#9b2a22;text-shadow:0 2px 8px #000','center')
    return page(b+btn('Begin another',800,936,320,78,31),'fallen',s)
def admin():
    f=lambda x,y,w,h,c,i='':f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c}">{i}</div>'
    t=lambda s,x,y,w,z=22,c='#d8d5ce',al='left':tx(s,x,y,w,z,'','color:'+c,al)
    b=f(500,190,920,700,'rgba(17,17,18,.97)')+f(500,190,200,700,'#0d0d0e')+t('Admin',528,212,150,28)+t('F2',1360,216,40,18,'#77736a','right')
    for i,n in enumerate(('Player','Stats','Weapons','Jutsu','Server')):b+=(f(500,270+i*52,200,52,'#1d1d1f')+f(500,270+i*52,3,52,GOLD) if i==1 else '')+t(n,528,283+i*52,160,22,'#e9e4d8' if i==1 else '#8f8b83')
    b+=t('Player',736,214,100,20,'#8f8b83')+f(830,206,300,42,'#222224')+t('ren',844,214,200)+t('Ren Kurose, Leaf',1150,215,240,19,'#8f8b83')
    for i,(n,v,c) in enumerate((('Health',18,24),('Chakra',31,40),('Strength',9,24),('Dexterity',14,24),('Ninjutsu',40,40),('Handsign Speed',26,40))):
        y=290+i*70;b+=t(n,736,y+4,200)+f(930,y+14,260,8,'#2a2a2c')+f(930,y+14,260*v/c,8,'#8d8a83')+t(v,1204,y+4,50,22,'#e9e4d8','right')+f(1276,y-2,44,40,'#262628')+t('-',1276,y+3,44,24,'#d8d5ce','center')+f(1330,y-2,44,40,'#262628')+t('+',1330,y+3,44,24,'#d8d5ce','center')
    b+=f(736,736,190,54,'#4a3f28')+t('Apply',736,749,190,22,'#efe6cf','center')+f(942,736,190,54,'#262628')+t('Max all',942,749,190,22,'#d8d5ce','center')+f(1148,736,190,54,'#262628')+t('Reset',1148,749,190,22,'#d8d5ce','center')+t('Stats saved for Ren Kurose',736,822,500,19,'#8f8b83')
    return page(b,'menu_blur')
P={'01-hud':lambda:page(hud(H1),'bg_night'),'01-hud-combat':lambda:page(hud(HC),'bg_night'),'01b-hud-bright':lambda:page(hud(HB),'bg_day'),'02-load-menu':menu,'03-player-menu':player,'04-character-creation':creation,'06-training':training,'07-inventory':pack,'08-squad':squad,'08b-squad-invite':invite,'09-leaderboard':board_list,'10-settings':settings,'11-shop':shop,'11b-dialogue':dialogue,'12-mission-board':missions,'12b-exam-score':exam,'13-learned':learned,'13b-introduce':introduce,'13c-death':death,'13d-character-lost':lost,'14-admin':admin}

