"""Icon atlases. SVG silhouettes (white = ink) rasterised in headless Edge, then bitten with brush.roughen."""
import json, os, subprocess, sys, numpy as np
from PIL import Image
from brush import *
HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(HERE, '..', 'assets') + os.sep
TMP = os.environ.get('S', HERE) + os.sep

P = lambda d, c='w': f'<path d="{d}" class="{c}"/>'
def cap(x1, y1, x2, y2, w, gap=5):
    l = f'x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-linecap="round"'
    return f'<line {l} stroke="#000" stroke-width="{w+gap}"/><line {l} stroke="#fff" stroke-width="{w}"/>'
C = lambda x, y, r, c='w': f'<circle cx="{x}" cy="{y}" r="{r}" class="{c}"/>'
def mir(s): return s + f'<g transform="translate(100 0) scale(-1 1)">{s}</g>'
def rot(s, a, x=50, y=50, k=1): return f'<g transform="translate({x} {y}) rotate({a}) scale({k}) translate({-x} {-y})">{s}</g>'

flame = P('M52 3C56 20 84 34 84 63C84 84 69 97 50 97C31 97 16 84 16 63C16 48 26 41 29 27C36 32 40 39 40 47C47 37 55 23 52 3Z')
fire = flame + P('M54 50C58 61 68 66 68 77C68 87 60 92 50 92C40 92 32 87 32 77C32 69 39 66 41 57C46 60 48 64 48 68C52 63 55 58 54 50Z', 'k')
bolt = P('M62 2L16 55L42 57L27 98L86 39L58 38L76 2Z')
earth = P('M2 90L24 42L36 57L55 10L78 54L85 45L98 90Z') + P('M55 10L49 46L60 60L51 90M24 42L27 64L18 90M78 54L76 72L84 90', 'kl')
water = P('M3 92C2 50 24 14 58 14C82 14 96 30 95 48C94 62 82 68 73 63C79 56 76 45 65 44C52 43 46 56 53 67C60 78 78 80 97 74L97 92Z') + P('M16 88C16 58 30 32 56 28M30 88C30 66 34 52 44 42M60 88C72 91 84 89 97 84', 'kl') + C(80, 8, 4) + C(93, 17, 3)
fist = P('M20 60C16 74 24 86 34 90L34 99L72 99L72 88C82 82 86 70 84 56L84 40L20 40Z') + ''.join(cap(x, 26 + d, x, 50, 14, 6) for x, d in [(26, 3), (43, 0), (60, 1), (76, 5)]) + cap(30, 66, 62, 63, 14, 6)
taij = fist + P('M50 2L50 12M22 6L28 16M78 6L72 16M4 24L13 29M96 24L88 29', 'wl')
blade = P('M95 3C70 14 44 40 27 62L34 69C58 52 84 28 97 7Z') + P('M19 58L38 78', 'wl7') + cap(26, 72, 8, 92, 9, 4) + P('M23 71L27 77M18 77L22 83M12 83L16 89', 'kl')
kenj = blade + P('M6 14C22 28 60 66 94 94', 'wl3')
twof = cap(43, 60, 41, 20, 12) + cap(57, 60, 58, 14, 12) + P('M26 58C24 76 32 88 38 90L38 100L68 100L68 88C78 80 78 66 74 56Z') + cap(68, 60, 70, 48, 11) + cap(34, 68, 62, 72, 11)
ninj = twof + P('M50 -1C60 4 62 10 57 15C52 11 48 7 50 -1ZM14 34C8 24 14 16 20 10C20 20 28 24 24 36C22 40 17 40 14 34ZM86 34C92 24 86 16 80 10C80 20 72 24 76 36C78 40 83 40 86 34Z')
genj = P('M4 44C24 62 76 62 96 44C82 72 66 76 50 76C34 76 18 72 4 44Z') + P('M22 74L14 88M40 81L36 97M60 81L64 97M78 74L86 88', 'wl7') + P('M12 30C30 8 70 8 88 30M30 34C42 24 58 24 70 34', 'wl7')
palm = cap(28, 50, 24, 20, 13) + cap(43, 46, 42, 8, 13) + cap(59, 46, 61, 10, 13) + cap(74, 50, 79, 24, 12) + P('M21 46L81 46C82 72 76 84 70 88L70 100L34 100L34 90C24 80 21 66 21 46Z') + cap(26, 74, 8, 52, 12)
med = palm + P('M46 52H58V62H68V74H58V84H46V74H36V62H46Z', 'k')
tag = P('M24 3H76V97H24Z') + P('M31 10H69V90H31Z', 'kl') + P('M50 16V30M38 24H62M40 36C44 44 56 44 60 36M50 40V56M37 50H63M39 60L50 68L61 60M50 68V84M40 78H60', 'kl4')
emblem = P('M38 95A47 47 0 1 1 62 95L58 80A32 32 0 1 0 42 80Z') + P('M50 22L63 52L55 58L50 100L45 58L37 52Z')
ryo = C(50, 50, 47) + C(50, 50, 38, 'ko') + P('M38 38H62V62H38Z', 'k') + P('M50 17V27M50 73V83M17 50H27M73 50H83', 'kl4')
lock = P('M22 46H78V94H22Z') + P('M32 48V32C32 8 68 8 68 32V48', 'wl8') + P('M50 60V80', 'kl7')
check = P('M6 54L24 42L40 66C52 40 72 18 96 4C78 30 58 60 44 96Z')
heart = P('M50 95C20 70 4 52 6 30C8 10 34 4 50 26C62 2 92 8 94 30C96 52 80 70 50 95Z') + P('M20 32C21 24 27 20 33 21', 'kl4')
chak = flame + C(50, 70, 17, 'k') + C(50, 70, 9) + P('M50 40V48', 'kl4')
stren = P('M50 100L6 80L2 52L22 34L50 40L78 34L98 52L94 80Z') + P('M50 40L44 58L56 68L48 98M44 58L20 64M56 68L82 60', 'kl') + P('M50 2V28M26 6L34 26M74 6L66 26', 'wl7')
sandal = P('M18 62C30 50 46 58 60 48C70 40 86 44 94 56C100 66 92 74 80 74H30C18 76 12 70 18 62Z') + P('M44 54L50 73M62 46L58 73', 'kl') + P('M14 84H88', 'wl7') + P('M2 30H42M10 42H32M16 18H56', 'wl')
nin_s = P('M12 22H88V78H12Z') + P('M24 34H60M24 46H76M24 58H52', 'kl4') + cap(12, 14, 12, 86, 13) + cap(88, 14, 88, 86, 13) + P('M66 54L76 70L58 70Z', 'k')
hsp = rot(twof, 14, 58, 60, .86) + P('M2 40H28M8 56H26M2 72H24', 'wl')
main = [fire, None, bolt, earth, water, None, taij, kenj, ninj, genj, med, tag, emblem, ryo, lock, check]
stats = [heart, chak, stren, sandal, nin_s, hsp]

kunai = rot(P('M50 0L66 36L56 60H44L34 36Z') + P('M50 6V56', 'kl4') + cap(50, 62, 50, 78, 9, 3) + P('M44 66L56 70M44 73L56 77', 'kl4') + '<circle cx="50" cy="90" r="7" class="wl"/>', 45)
scroll = rot(P('M20 26H80V74H20Z') + cap(20, 20, 20, 80, 16) + cap(80, 20, 80, 80, 16) + P('M42 24V76M58 24V76', 'kl4') + C(50, 50, 12, 'k') + C(50, 50, 6), -20)
rice = P('M50 8C62 8 94 66 92 78C90 92 78 92 50 92C22 92 10 92 8 78C6 66 38 8 50 8Z') + P('M34 58H66V93H34Z', 'k') + P('M38 62H62V89H38Z')
pill = P('M28 30H72C82 42 82 84 70 94H30C18 84 18 42 28 30Z') + P('M32 8H68V24H32Z') + P('M34 50H66V78H34Z', 'k') + C(43, 64, 6) + C(57, 64, 6)
band = P('M8 50C8 24 40 20 52 34L92 34V72H52C40 88 8 78 8 50Z') + C(32, 53, 16, 'ko') + C(32, 53, 6, 'k') + P('M60 34V72M76 34V72', 'kl4')
cpaper = rot(P('M18 14H82V86H18Z') + P('M18 14L50 50L30 86M50 50L82 40', 'kl4') + P('M82 60L62 86H82Z', 'k'), 10)
gourd = P('M42 4H58V16C72 20 72 38 62 44C86 50 88 96 50 96C12 96 14 50 38 44C28 38 28 20 42 16Z') + P('M32 44C44 50 56 50 68 44', 'kl') + P('M30 72C32 62 36 58 42 56', 'kl4')
bomb = C(46, 60, 36) + P('M62 28L72 38', 'wl8') + P('M70 28C74 16 84 18 90 8', 'wl') + P('M24 54C26 44 34 38 42 38', 'kl')
herb = P('M50 98C50 70 48 50 50 34', 'wl') + P('M50 40C30 40 22 20 34 2C52 8 58 24 50 40ZM50 64C30 68 12 56 8 38C28 34 46 44 50 64ZM52 74C70 74 90 60 92 40C72 38 54 52 52 74Z')
shur = ''.join(rot(P('M50 1C54 20 60 32 66 38L50 50L34 38C44 30 48 16 50 1Z'), a) for a in (0, 90, 180, 270)) + C(50, 50, 9, 'k')
vial = P('M38 4H62V14H58V34C76 44 80 60 78 74C76 90 64 96 50 96C36 96 24 90 22 74C20 60 24 44 42 34V14H38Z') + P('M29 60C40 54 58 66 71 58C73 76 66 89 50 89C34 89 27 76 29 60Z', 'k') + P('M34 68C44 64 56 72 66 67C66 78 60 84 50 84C40 84 34 78 34 68Z')
mapi = P('M6 20L34 8L66 22L94 10V80L66 92L34 78L6 90Z') + P('M34 8V78M66 22V92', 'kl4') + P('M16 66C24 50 30 60 42 46C50 38 56 58 76 40', 'kl') + P('M72 32L84 46M84 32L72 46', 'kl4')
wood = cap(12, 74, 88, 62, 20) + cap(18, 38, 82, 78, 18) + cap(20, 62, 80, 26, 18) + C(80, 26, 5, 'k') + C(88, 62, 5, 'k')
gloves = P('M22 40H78V70C78 84 70 88 66 90V98H32V90C26 86 22 80 22 70Z') + ''.join(cap(x, 22, x, 44, 11, 5) for x in (29, 43, 57, 71)) + P('M30 60H70M34 78H66', 'kl') + C(34, 40, 3, 'k') + C(50, 40, 3, 'k') + C(66, 40, 3, 'k')
items = [blade, kunai, scroll, rice, pill, band, cpaper, tag, gourd, bomb, herb, shur, vial, mapi, wood, gloves]

gear = C(50, 50, 32) + ''.join(rot(P('M42 2H58L62 22H38Z'), a) for a in range(0, 360, 45)) + C(50, 50, 14, 'k')
close = P('M10 4C40 34 66 60 98 88L88 98C60 72 32 44 2 16Z') + P('M92 2C66 34 34 66 4 90L14 98C44 72 74 40 98 12Z')
arrow = P('M22 4L82 50L22 96L38 50Z')
flag = P('M20 2H30V100H20Z') + P('M34 8C52 0 66 20 94 8C84 24 84 36 94 54C66 64 52 44 34 54Z')
knock = P('M10 66C14 34 30 18 50 18C70 18 86 34 90 66L80 74V90H20V74Z') + P('M28 48L40 60M40 48L28 60M60 48L72 60M72 48L60 60', 'kl') + P('M38 90V78M50 90V76M62 90V78', 'kl4') + P('M50 2V10M18 12L24 18M82 12L76 18', 'wl')
sealed = P('M50 4L92 28V72L50 96L8 72V28Z') + P('M50 16L82 34V66L50 84L18 66V34Z', 'kl') + P('M20 20L80 80M80 20L20 80', 'kl7') + P('M8 8L92 92M92 8L8 92', 'wl')
combat = rot(rot(P('M50 -8L58 6V62H42V6Z') + P('M50 4V58', 'kl4') + P('M30 66H70', 'wl7') + cap(50, 72, 50, 98, 9, 3), 45), 0) + rot(P('M50 -8L58 6V62H42V6Z', 'wk') + P('M50 4V58', 'kl4') + P('M30 66H70', 'wl7') + cap(50, 72, 50, 98, 9, 3), -45)
bowl = P('M4 46H96C96 72 82 88 66 90V97H34V90C18 88 4 72 4 46Z') + P('M12 60C38 66 62 66 88 60', 'kl4') + P('M60 38L92 4M70 40L99 12', 'wl') + P('M24 36C18 28 32 24 26 12M42 36C36 28 50 24 44 12', 'wl')
mouse = P('M50 3C76 3 84 22 84 44V60C84 84 70 97 50 97C30 97 16 84 16 60V44C16 22 24 3 50 3Z') + P('M50 3V46M16 46H84', 'kl') + P('M24 40C24 22 32 12 44 10V40Z', 'k')
music = P('M34 14L88 2V70') + P('M34 14V80M88 2V68', 'wl7') + P('M34 14L88 2V20L34 32Z') + P('M40 34L82 25V60L40 70Z', 'k') + C(23, 82, 15) + C(76, 72, 15)
diam = P('M50 4L88 50L50 96L12 50Z') + P('M50 22L73 50L50 78L27 50Z', 'kl')
plus = P('M42 6L58 4L57 42L96 41V57L58 58L59 95L43 96L42 58L4 59V43L42 42Z')
person = C(50, 28, 22) + P('M8 98C8 66 28 54 50 54C72 54 92 66 92 98Z') + P('M27 24H73', 'kl') + P('M72 26L96 16M72 28L94 32', 'wl')
bow = P('M50 14A13 13 0 1 1 49.9 14Z') + P('M16 98C12 66 22 44 42 42C62 42 70 52 72 66L52 68L52 98Z') + cap(60, 60, 84, 70, 11) + C(50, 24, 13)
post = P('M8 100C8 72 28 62 50 62C72 62 92 72 92 100Z') + P('M26 34C24 12 38 4 52 4C68 4 78 16 74 36C72 54 62 66 50 66C38 66 28 54 26 34Z') + P('M26 30L18 14L34 12L40 0L52 8L66 0L68 12L82 16L74 30Z') + P('M30 34L42 24L54 34L64 24L71 34', 'kl4') + P('M34 68L50 86L66 68', 'kl')
trophy = P('M10 100C10 76 30 66 50 66C70 66 90 76 90 100Z') + P('M50 2C78 2 84 26 82 50C82 66 88 74 92 80C74 84 66 74 64 62L36 62C34 74 26 84 8 80C12 74 18 66 18 50C16 26 22 2 50 2Z') + P('M34 38C44 34 52 28 56 18C58 28 62 34 68 38C68 54 60 62 51 62C42 62 34 54 34 38Z', 'kl4') + P('M36 68L50 86L64 68', 'kl')
ui = [gear, close, arrow, flag, knock, sealed, combat, bowl, mouse, music, diam, plus, person, bow, post, trophy]

# village emblems: original marks, none taken from an existing setting
v_sand = P('M2 72C22 40 44 44 60 58C72 68 84 66 98 54V92H2Z') + P('M8 84C28 58 46 62 60 72C72 80 86 78 98 70', 'kl') + C(72, 24, 15)
v_mist = P('M50 4C62 24 76 34 76 52C76 68 64 76 50 76C36 76 24 68 24 52C24 34 38 24 50 4Z') + P('M4 60H60M40 74H98', 'kl9') + P('M4 60H56M42 74H96M14 90H74', 'wl')
v_leaf = P('M50 2C68 18 70 40 50 58C30 40 32 18 50 2ZM4 42C28 34 44 44 48 66C24 74 8 64 4 42ZM96 42C72 34 56 44 52 66C76 74 92 64 96 42Z') + P('M50 60V98', 'wl') + P('M50 18V48M18 50L40 62M82 50L60 62', 'kl4')
v_cloud = P('M20 54C2 54 2 30 20 30C22 10 50 4 58 22C74 14 88 26 82 38C102 40 98 58 82 58H20Z') + P('M58 46L34 76H48L40 100L70 66H56L66 46Z', 'wk')
v_stone = P('M10 96C4 84 14 74 50 74C86 74 96 84 90 96Z') + P('M22 68C14 56 26 46 52 46C78 46 84 56 78 68Z') + P('M34 40C26 28 36 16 52 16C68 16 74 30 66 40Z') + P('M44 6L58 8', 'wl')
v_whirl = ''.join(f'<g transform="translate({x} {y})">' + ''.join(f'<path d="M{-r} 0A{r} {r} 0 0 1 {r} 0" class="wl"/>' for r in (30, 18, 6)) + '</g>' for x, y in [(50, 40)]) + ''.join(f'<g transform="translate({x} 74)"><path d="M-34 4A34 34 0 0 1 34 4Z" class="k"/>' + ''.join(f'<path d="M{-r} 0A{r} {r} 0 0 1 {r} 0" class="wl"/>' for r in (27, 16, 5)) + '</g>' for x in (27, 73)) + P('M4 88C20 80 34 96 50 88C66 80 80 96 96 88', 'wl')
v_snow = ''.join(rot(P('M50 50V4M50 18L38 8M50 18L62 8M50 32L40 24M50 32L60 24', 'wl'), a) for a in range(0, 360, 60)) + C(50, 50, 9)
v_rogue = P('M4 26H96V74H4Z') + P('M12 34H88V66H12Z', 'kl4') + P('M58 14L46 40L58 52L42 88', 'kl9') + C(20, 50, 4, 'k') + C(80, 50, 4, 'k')
vill = [v_sand, v_mist, v_leaf, v_cloud, v_stone, v_whirl, v_snow, v_rogue]

# six hand signs, own poses (front view, sleeves at the bottom)
arm = lambda x1, y1, x2, y2: cap(x1, y1, x2, y2, 23, 5)
h1 = arm(8, 100, 36, 74) + arm(92, 100, 64, 74) + P('M28 48H72V78H28Z') + cap(45, 52, 47, 9, 10) + cap(56, 52, 54, 9, 10) + ''.join(cap(31, y, 60, y + 3, 8, 4) + cap(69, y + 7, 42, y + 9, 8, 4) for y in (52, 66))
h2 = arm(4, 98, 24, 76) + arm(96, 98, 76, 76) + mir(cap(12, 68, 34, 20, 10, 4) + cap(20, 72, 42, 15, 10, 4) + cap(28, 74, 48, 24, 10, 4) + cap(26, 80, 47, 74, 11, 4))
h3 = arm(90, 92, 72, 80) + arm(20, 104, 40, 88) + cap(18, 80, 74, 80, 11, 4) + cap(14, 71, 70, 71, 9, 4) + P('M36 38H68V68H36Z') + cap(43, 44, 43, 8, 10) + cap(55, 44, 56, 14, 10) + cap(40, 52, 64, 52, 9, 4) + cap(40, 62, 64, 62, 9, 4) + cap(68, 60, 66, 44, 9, 4)
h4 = arm(12, 94, 32, 80) + arm(88, 94, 68, 80) + cap(38, 72, 36, 22, 10, 4) + cap(62, 72, 64, 22, 10, 4) + cap(45, 78, 45, 9, 11, 4) + cap(55, 78, 55, 9, 11, 4) + cap(37, 82, 47, 58, 9, 4) + cap(63, 82, 53, 58, 9, 4)
h5 = arm(2, 96, 26, 66) + arm(98, 96, 74, 66) + P('M20 38H80V72H20Z') + ''.join(cap(24 + 15 * i, 72, 32 + 15 * i, 44, 10, 4) for i in range(4)) + ''.join(cap(76 - 15 * i, 34, 70 - 15 * i, 46, 10, 4) for i in range(4)) + cap(32, 34, 58, 22, 10, 4) + cap(68, 34, 44, 20, 10, 4)
h6 = arm(12, 102, 34, 78) + arm(88, 102, 66, 78) + mir(cap(34, 56, 20, 10, 10, 4) + cap(26, 60, 4, 34, 9, 4) + P('M26 52H50V78H34Z') + cap(32, 58, 48, 52, 10, 4) + cap(34, 69, 48, 64, 10, 4) + cap(38, 80, 48, 75, 9, 4))
signs = [h1, h2, h3, h4, h5, h6, mouse, palm]

CSS = '''body{margin:0;background:#000}svg{position:absolute;overflow:visible}.w{fill:#fff}.k{fill:#000}.wk{fill:#fff;stroke:#000;stroke-width:5}.ko{fill:none;stroke:#000;stroke-width:4}
.wl,.wl3,.wl7,.wl8,.kl,.kl4,.kl7,.kl9{fill:none;stroke-linecap:round;stroke-linejoin:round}.wl{stroke:#fff;stroke-width:6.5}.wl3{stroke:#fff;stroke-width:4}.wl7{stroke:#fff;stroke-width:8}.wl8{stroke:#fff;stroke-width:11}
.kl{stroke:#000;stroke-width:5}.kl4{stroke:#000;stroke-width:4}.kl7{stroke:#000;stroke-width:8}.kl9{stroke:#000;stroke-width:15}'''
def atlas(name, cells, cols, cell, pad=.10, amp=.42):
    rows = -(-len(cells) // cols); W, H = cols * cell, rows * cell; s = ''
    for i, c in enumerate(cells):
        if not c: continue
        z = cell * (1 - 2 * pad); s += f'<svg viewBox="0 0 100 100" style="left:{(i%cols)*cell+cell*pad}px;top:{(i//cols)*cell+cell*pad}px;width:{z}px;height:{z}px">{c}</svg>'
    f = TMP + name + '.html'; open(f, 'w', encoding='utf8').write(f'<style>{CSS}</style>{s}')
    json.dump([dict(url='file:///' + f.replace('\\', '/'), out=TMP + name + '_raw.png', w=W, h=H, scale=2)], open(TMP + 'j.json', 'w'))
    subprocess.run(['node', os.path.join(HERE, 'shot.mjs'), TMP + 'j.json'], check=True)
    a = np.asarray(Image.open(TMP + name + '_raw.png').convert('L'), np.float32) / 255
    a = roughen(a, 7, amp, 2.4)
    return cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA)
def paint(a, idx, cols, cell, fn):
    i = Ink(cell, cell); fn(i, cell / 100); x, y = (idx % cols) * cell, (idx // cols) * cell
    a[y:y+cell, x:x+cell] = i.alpha()
def wind(i, k):
    q = lambda *p: [(x * k, y * k) for x, y in p]
    i.stroke(q((8, 36), (40, 37), (62, 34), (72, 22), (62, 13), (53, 19), (57, 27)), 12 * k, 1, .4, prof=[(0, .3), (.3, 1), (.8, .8), (1, .3)])
    i.stroke(q((6, 56), (44, 57), (76, 55), (90, 66), (82, 81), (69, 78), (71, 67)), 14 * k, 2, .4, prof=[(0, .3), (.3, 1), (.8, .8), (1, .3)])
    i.stroke(q((16, 75), (36, 75), (52, 77), (55, 88), (45, 92), (40, 86)), 11 * k, 3, .4, prof=[(0, .3), (.4, 1), (1, .35)])
def unk(i, k):
    q = lambda *p: [(x * k, y * k) for x, y in p]
    i.stroke(q((28, 32), (36, 16), (58, 12), (72, 28), (64, 46), (50, 56), (49, 70)), 17 * k, 4, .55, prof=[(0, .5), (.3, 1.1), (.7, .9), (1, .5)]); i.blob(49 * k, 86 * k, 8 * k, 3, .2)

if __name__ == '__main__':
    a = atlas('main', main, 4, 256); paint(a, 1, 4, 256, wind); paint(a, 5, 4, 256, unk); save(A + 'icons_main.png', a)
    save(A + 'icons_items.png', atlas('items', items, 4, 192))
    save(A + 'icons_ui.png', atlas('ui', ui + stats, 4, 160))
    save(A + 'icons_villages.png', atlas('vill', vill, 4, 256))
    save(A + 'icons_signs.png', atlas('signs', signs, 4, 256, .08))
