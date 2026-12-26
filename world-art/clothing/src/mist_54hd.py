"""Mist 54 in HD (54-hd.png): short crossed jacket with a large hood, closed at the side with three ties; close high neck under it; dark waist wrap with three hip panels, open in front. Everything for everyone. Sheet v54.
Parts: TieJacket (torso, with collar, bands and ties), TieSleeveR/L, TieHood (goes with the head), CloseNeck (high neck of the undershirt); PanelWrap (waist wrap with cord), WrapPanelR/L and WrapPanelBack (moved by bones: skirt_54.py; layout "two fronts, one back" of Sand 12).
Drawn: mist54_shirt (grey, long sleeves). Reused: SandGatherHip, SandGatherLegR/L, LongWrapR/L (7), shin wrap and sandal of the shared Mist pieces.
Hood: way of working of NightHood (leaf_45hd): it ends in a ball round the neck joint (head space 0, -.5, 0) inside the jacket collar. New here: open in front down to the neckline, edge far back at the cheeks, so the face is free from the side too.
Wrap, trims, ties and cords have their own painted colour (no dye); jacket, hood and panels take the dye."""
from hd import *
import leaf_45hd as L45, cloth as CL
S, K9 = 'v54', 4.9; TOP = 1.02; V = lambda y: (TOP - y) * 64
BOT, SLE = -.46, -.20                 # lower edge of the jacket (under the wrap); end of the sleeve (arm)
YT, YJ, YB = -.60, -.70, -1.70        # panels: still top edge (under the wrap), hinge, hem
WY = -.20                             # top of the wrap
SF, SB = .32, .52; TA, TB = SF - .02, 4 - SB - .04          # side panels reach back to SF, the back panel forward to SB: they overlap .2 at the side
def asdye(h):
    """painted colour that ends up the same in the game as white cloth with dye h (undoes pre() of cloth.py)"""
    li = lambda v: np.where(v > .04045, ((v + .055) / 1.055) ** 2.4, v / 12.92); f = np.array([1.0, .985, .945]); q = np.clip(li(CL.pre(rgb(CLO))) * li(rgb(h)), 0, 1); q = np.where(q > .0031308, 1.055 * q ** (1 / 2.4) - .055, 12.92 * q); q = (q / f) ** (1 / CL.GAM); l = (q * [.30, .59, .11]).sum(); q = np.clip(l + (q - l) / CL.SAT, 0, 1); return '#%02x%02x%02x' % tuple(int(round(v * 255)) for v in q)
DARK, TRIM, CORD = '#1a2d50', '#0a1b38', '#0a1b38'          # KuraiMistSet11: bluer than asdye('#363f50') and asdye('#2b3444'), which came out brown in the game (as 18).   waist wrap (as the trousers); bands and edges; ties and cords (dyes of sets 9 and 10). Painted cloth: c.Cl = 1, or hq.put makes it smooth as leather and it shines brown in the sun (as 18)
at_ = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
XO = lambda y: at_([(YT, .555), (YJ, .565), (YB, .665)], y)          # half of the opening in front
OF = lambda y: at_([(YT, .100), (YJ, .108), (-1.0, .158), (-1.4, .200), (YB, .236)], y)          # side panels: distance in front, and at the side
OFS = lambda y: at_([(YT, .096), (YJ, .106), (-1.0, .178), (-1.4, .262), (YB, .325)], y)
OB = lambda y: at_([(YT, .092), (YJ, .100), (-1.0, .146), (-1.4, .184), (YB, .216)], y); STEP_, XF = .028, .70; OBS = lambda y: OFS(y) - at_([(YT, .022), (YJ, .030), (-1.0, .052), (YB, .056)], y)
UF = lambda t: 64 * (np.asarray(t, float) - TA); UBK = lambda t: 64 * (np.asarray(t, float) - TB); UE = lambda y: 64 * (2 - XO(y) - TA)
SLF = lambda t: .075 * S01((np.asarray(t, float) - .9) / .5)          # the hem of a side panel hangs lower at the front edge
LOW = .045; HU = 74.                              # painted height of the panels
def calm(c, k=.12):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def dash(c, d, q, m=1.):
    g = np.exp(-(d / .34) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def turned(c, e, w, q, m=1., st=1.6, col=CLO, tint=1):
    """turned edge: e = distance from the edge, w = its width"""
    k = sstep(w + .2, w - .2, e) * m; T0 = c.T.copy(); c.layer(k, col, 1.0, tint=tint, keep=.6, shadow=.55, sr=1.7)
    if not tint: c.T = lerp(T0, 0., sstep(w - .35, w - .85, e) * m); c.Cl = np.maximum(getattr(c, 'Cl', 0), k)          # the dye stops inside the dark: no undyed rim
    c.D *= 1 - .38 * np.exp(-((e - w - .1) / .45) ** 2) * m; dash(c, e - w + st, q, m)
def soft(c, x, y0, y1, d, a, w=3.0):
    q = S01((c.y - y0) / (y1 - y0)); g = np.sin(np.pi * q ** .75) ** 1.2; z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * g * np.exp(-(z / w) ** 2)
WB = lambda t: np.interp(np.asarray(t, float) % 6, [0, 1.0, 1.5, 1.85, 2.3, 3.0, 4.0, 5.0, 6], [34, 35, 38.5, 41, 37.5, 34.5, 34, 35.5, 34])          # lower edge of the wrap, units under its top
# ---------------------------------------------------------------- paint
def paint_jacket():
    H = V(BOT); J, c = split('jkt', S, [(18, 8), (680, 8), (1342, 8)], 384, H, K9, 5401); c.ripple(.16, 10, 7)
    ov = c.poly([(200, -4), (153, 2), (128, V(.50)), (84, V(-.12)), (80, H + 4), (200, H + 4)], .3) * (c.x < 192.5); c.layer(ov, CLO, 1.0, keep=1, shadow=.55, sr=1.9)          # wearer's left half lies on top
    for q in ((186, V(.50), 164, V(.36), 1.4), (188, V(.22), 176, V(.10), 1.0), (70, V(.44), 92, V(.26), 1.4), (68, V(.10), 80, V(-.04), 1.1), (166, V(.34), 142, V(.26), 1.2), (166, V(.10), 136, V(.05), 1.2), (262, V(.46), 290, V(.26), 1.5), (378, V(.46), 350, V(.26), 1.5), (264, V(.10), 292, V(-.02), 1.2), (376, V(.10), 348, V(-.02), 1.2)): crease(c, *q, 2.9, .11)
    r = np.random.default_rng(54); yw = V(WY) - 1          # bags over the wrap
    for x in np.linspace(5, 384, 18, endpoint=False) + r.uniform(-5, 5, 18): c.fold((x, yw + 3), (x + r.uniform(-3, 3), yw - r.uniform(7, 14)), w=2.5, amp=.9 * r.uniform(.5, 1.2), taper=(.42, .05))
    c.D *= 1 - .16 * np.exp(-((c.y - yw - 2) / 5.) ** 2)
    seamline(c, [(320, 4), (320, H)], (1.8,), .5, .8, .42); seamline(c, [(182, V(1.02)), (177, V(.62)), (170, V(.20)), (168, H)], (1.7,), .55, .9, .48)          # middle of the back; edge of the flap that the ties close
    for x in (32, 224): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .36)
    turned(c, H - c.y, 5.6, c.x); calm(c, .4); fine(J, 1.04, .96, celshade=.27, dirt=.02, wear=.38)
    h = (1 - SLE) * 64; A, c = split('slv', S, [(18, 500), (680, 500)], 256, h, K9, 5402, 2.3); c.ripple(.16, 9, 6)
    for x, y0, x1, y1, a in ((14, 14, 40, 30, 1.4), (76, 12, 98, 30, 1.6), (134, 16, 156, 36, 1.4), (204, 14, 218, 36, 1.5), (236, 20, 248, 40, 1.4), (92, 44, 114, 54, 1.4), (40, 50, 20, 60, 1.2), (222, 48, 200, 58, 1.3), (150, 52, 172, 60, 1.2), (74, 60, 94, 64, 1.0)): crease(c, x, y0, x1, y1, a, 2.7, .10)
    seamline(c, [(-2, 5), (258, 5)], (1.6,), .5, .7, .4); seamline(c, [(160, 0), (160, h)], (1.6,), .5, .7, .4); turned(c, h - c.y, 6., c.x * 257.4 / 256); calm(c, .4); fine(A, 1.05, .95, celshade=.27, dirt=.02, wear=.38)
    T, c = pnt('slt', S, 1740, 520, 74, 74, 3.5, 5416, smooth=2.4); c.ripple(.10, 11, 8); [crease(c, *q) for q in ((12, 22, 34, 30, 1.0, 3.0, .08), (60, 50, 40, 44, 1.0, 3.0, -.08))]; calm(c, .4); fine(T, 1.05, 1.05, celshade=.2, dirt=.01, wear=.3)          # top of the sleeve, normal scale
def paint_panels():
    F, c = pnt('fr', S, 1342, 500, 74, HU, K9, 5403, smooth=2.4); c.ripple(.08, 9, 6)          # wearer's right side panel: 0 back edge, ~45 corner, 72 front edge
    for x, y0, y1, d, a in ((14, 6, 60, -2, 1.4), (30, 10, 66, -2, 1.5), (52, 8, 62, -2, 1.4)): soft(c, x, y0, y1, d, a)
    m = c.poly([(22, 32), (27, HU + 4), (16, HU + 4)], .6); c.shade(m, .90); yy = YT - c.y / 64
    ue = np.interp(-yy, [-YT, -YJ, -YB], [UE(YT), UE(YJ), UE(YB)]); e = ue - c.x; tt = c.x / 64 + TA; hem = (YT - YB + SLF(tt)) * 64; turned(c, hem - c.y, 5.6, c.x); turned(c, c.x - 64 * (SF - TA), 4.4, c.y); turned(c, e, 5.4, c.y, col=TRIM, tint=0)
    calm(c, .4); fine(F, 1.03, .96, celshade=.26, dirt=.02, wear=.40)
    wb = UBK(6 + SB) + 2.6; B_, c = pnt('bk', S, 18, 915, wb, HU, K9, 5404, smooth=2.4); c.ripple(.08, 9, 6); x_ = lambda x: UBK(5 + x)
    for x, y0, y1, d, a in ((-.86, 8, 62, -2, 1.4), (-.40, 10, 66, -2, 1.5), (.34, 8, 60, 2, 1.4), (.80, 10, 64, 2, 1.5), (-1.25, 10, 60, -1, 1.1), (1.25, 10, 60, 1, 1.1)): soft(c, x_(x), y0, y1, d, a)
    for x, y0, d in ((-.60, 30, 1), (.56, 36, -1)): m = c.poly([(x_(x), y0), (x_(x) + 7 * d, HU + 4), (x_(x) - 3 * d, HU + 4)], .6); c.shade(m, .90)
    ax = np.abs(c.x - x_(0)); fl = sstep(64 * XF + .25, 64 * XF - .25, ax); c.D *= 1 - .50 * np.exp(-(np.clip(ax - 64 * XF, 0, 99) / 2.2) ** 2) * (1 - fl)          # middle flap on top, its shadow on the two side pieces
    seamline(c, [(x_(0), 0), (x_(0), HU)], (1.7,), .5, .8, .44); turned(c, (YT - YB + LOW) * 64 - c.y, 5.6, c.x, 1 - fl); turned(c, (YT - YB) * 64 - c.y, 5.6, c.x, fl); turned(c, 64 * XF - ax, 5.0, c.y, fl, col=TRIM, tint=0)
    for e in (c.x - UBK(4 - SB), UBK(6 + SB) - c.x): turned(c, e, 4.4, c.y)
    calm(c, .4); fine(B_, 1.03, .96, celshade=.26, dirt=.02, wear=.40)
def paint_hood():
    """half of the hood: u 0 = front edge, 150 = middle of the back; v 0 = tip, 112 = in the collar"""
    A, c = pnt('hood', S, 1030, 915, 150, 112, 6.3, 5405, smooth=2.6); c.ripple(.14, 14, 11)
    for q in ((14, 70, 50, 92, 2.0, 3.2, .12), (147, 84, 100, 97, 2.2, 3.0, -.10), (62, 98, 104, 91, 1.4, 2.6, .10), (26, 40, 66, 62, 1.5, 3.2, .10), (146, 60, 112, 78, 1.5, 3.0, -.08)): crease(c, *q)
    for p_ in ([(148, 87), (122, 92), (100, 99), (124, 97)], [(14, 72), (30, 84), (52, 97), (26, 88)]): c.shade(c.poly(p_, .6), .84)
    turned(c, c.x, 7.4, c.y, sstep(108, 102, c.y), 2.0); seamline(c, [(149.4, -2), (149.4, 114)], (-1.8,), .7, .9, .45); c.D *= 1 - .35 * sstep(100, 107, c.y); calm(c, .4); fine(A, 1.05, .95, celshade=.25, wear=.35, dirt=.02)
    I, c = pnt('hlin', S, 890, 1750, 60, 60, 4, 5406, smooth=2.2, col='#8b8d8d'); c.ripple(.4, 8, 5); [crease(c, *q) for q in ((10, 30, 30, 48, 1.6, 2.8), (44, 20, 50, 50, 1.2, 2.8))]; seamline(c, [(6, -1), (6, 61)], (1.4,), .5, .6, .3); calm(c, .4); I.done(weave=.02, dirt=0, wear=0, sun=.06, shade=lerp(.92, .52, sstep(4, 34, c.x)), pad=12)
def paint_wrap():
    W, c = split('wrp', S, [(18, 1290), (18, 1520)], 384, 42, 4.95, 5407, 1.7, DARK, 0); c.Cl = 1; t = c.x / 64; c.ripple(.10, 4, 14); vb = WB(t); w1 = np.cos((t - 1.7) * np.pi / 3)          # waves close round the body
    for v0, sl, ph, up in ((30, 4.0, 0, .9), (23, -4.6, .5, .9), (15, 3.8, -.4, .9), (8, -2.6, .3, .8)):          # from below: each turn lies over the one under it
        q = v0 + sl * np.cos((t - 1.7) * np.pi / 3 + ph) + .8 * np.cos((t - 1.7) * np.pi * 2 / 3 + ph); d = c.y - q; m = sstep(.25, -.25, d); c.layer(m, DARK, up, tint=0, keep=.55, shadow=.34, sr=1.8); c.H += .9 * np.exp(-((d + 1.2) / .9) ** 2); c.D *= (1 - .55 * np.exp(-((d - .3) / .5) ** 2)) * (1 + .22 * np.exp(-((d + 1.0) / .7) ** 2))
    for u, v, du, dv, a in ((92, 27, 40, 5, .9), (150, 20, -34, 5, .8), (270, 11, 44, 3, .8), (350, 22, -42, 4, .9), (290, 28, 46, -3, .8), (128, 34, 40, -4, .8), (20, 14, 36, 4, .7), (200, 26, 36, 3, .7)): crease(c, u, v, u + du, v + dv, a, 1.5, .06)
    e = vb - c.y; c.H += .6 * np.exp(-((e - .8) / .7) ** 2); dash(c, e - 2.6, c.x); calm(c, .3); fine(W, 1.05, .95, twill=.022, celshade=.22, wear=.3, dirt=.02)
def paint_small():
    L, c = pnt('lap', S, 18, 1970, 130, 13, 4.7, 5408, smooth=1.3, col=TRIM, tint=0); c.Cl = 1; c.ripple(.18, 3, 8); c.H += .7 * np.sin(np.pi * S01(c.y / 13)) ** .5; [stitches(c, [(0, y), (130, y)], (0,)) for y in (2.0, 11.0)]; calm(c, .4); fine(L, 1.08, 1.02)
    N, c = pnt('neck', S, 18, 1750, 200, 24, 4.2, 5409, smooth=1.7); c.ripple(.2, 5, 9); c.H += 1.3 * np.sin(np.pi * S01(c.y / 12)) ** .7 * (c.y < 12); d = c.y - 12.2; c.D *= 1 - .36 * np.exp(-(d / .8) ** 2); [crease(c, x, 20, x + q, 14, 1.0, 2.2) for x, q in ((20, 12), (66, -10), (92, 12), (118, -11), (160, 12))]; calm(c, .3); fine(N, 1.06, .94, celshade=.2, dirt=.01)
    C, c = pnt('collar', S, 18, 1870, 200, 25, 3.5, 5410, smooth=1.6); c.ripple(.2, 4, 9); c.H += .9 * np.sin(np.pi * S01(c.y / 25)) ** .8; [crease(c, x, 22, x + q, 10, 1.1, 2.2) for x, q in ((24, 12), (70, -10), (128, 12), (172, -12))]; dash(c, c.y - 3.4, c.x); seamline(c, [(100, 0), (100, 25)], (1.6,), .5, .6, .4); calm(c, .4); fine(C, 1.05, .95)
    I, c = pnt('collarin', S, 1330, 1650, 200, 20, 3.2, 5411, smooth=2, col='#b0aeac'); c.ripple(.4, 3, 7); fine(I, .95, .62, twill=0, celshade=.15)
    T, c = pnt('should', S, 1150, 1650, 42, 60, 3.6, 5412, smooth=2); c.ripple(.2, 7, 6); stitches(c, [(39.4, 0), (39.4, 60)], (0,)); calm(c, .4); fine(T, 1.04, 1.04); lining(S, 1730, 1810, 5413, '#7b7e80')
    C, c = pnt('cord', S, 1330, 1740, 96, 8, 5, 5414, smooth=1., col=CORD, tint=0); c.Cl = 1; c.D *= .90; c.H += .9 * np.sin(np.pi * S01(c.y / 8)) ** .7; calm(c, .3); fine(C, 1.1, 1.0, celshade=0, wear=.3, dirt=0)
    N, c = pnt('knot', S, 1330, 1810, 24, 24, 6, 5415, smooth=1.4, col=CORD, tint=0); c.Cl = 1; c.D *= .92; c.H += 1.4 * np.sin(np.pi * S01(c.x / 24)) + 1.0 * np.sin(np.pi * S01(c.y / 24)); [c.fold((q, 12), (12 + (q - 12) * .1, 12 + s_ * 8), w=1.8, amp=1.0, taper=(.3, .1)) for q in (2, 22) for s_ in (1, -1)]; fine(N, 1.1, .98, celshade=.2, wear=.3, dirt=0)
def paint_v54(): paint_jacket(); paint_panels(); paint_hood(); paint_wrap(); paint_small()
# ---------------------------------------------------------------- jacket
JP = [(1.02, .058, .060), (.72, .110, .098), (.42, .120, .098), (.12, .112, .096), (-.05, .132, .112), (-.14, .134, .112), (-.225, .076, .072), (BOT, .062, .062)]
full = surf(JP, .036); md = neckmod(1.0, .985); GN = lambda y: .85 * float(S01((np.mean(y) + .62) / .3))
FR = [.02, .5, .97, 1.03, 1.14, 1.30, 1.48, 1.66, 1.84, 2.0]; FL = [2.0001, 2.16, 2.34, 2.52, 2.70, 2.86, 2.97, 3.03, 3.5, 3.97, 4.0]; BK = [3.975, 4.03, 4.33, 4.67, 5.0, 5.33, 5.67, 5.97, 6.02]
def bow(M, c, sd=1, l=.20, w=.062, two_=True, k=1., n=(0, .04, -1)):
    """small tied bow: two loops, two ends, a knot; c = its middle on the cloth"""
    c = A3(*c); z = -1 if n[2] < 0 else 1; P3 = lambda x, y, u: c + A3(x * k, y * k, z * u); N = [n] * 4
    for s in (1, -1):
        strip3(M, 'cord', [P3(.010 * s, .006, .020), P3(.080 * s, .048, .040), P3(.140 * s, .012, .036), P3(.125 * s, -.045, .018), P3(.050 * s, -.026, .010)], [n] * 5, w * k * .62, .015, sub=0, ends=False)
        strip3(M, 'cord', [P3(.012 * s, -.015, .020), P3(.045 * s + .01 * sd, -l * .5, .022), P3(.055 * s + .02 * sd, -l * (1 + .10 * s), .012)], N[:3], w * k * .8, .013, sub=0)
    pillow(M, P['knot'], P3(0, 0, .014), (.082 * k, .086 * k, .050), np.eye(3) if z < 0 else rot_y(180), (3, 3), .4, edge=.66)
def collar54(M, n=19):
    """soft low collar behind and beside the neck; its open front runs into the bands. Behind it goes on as a fold down to the back: the ball of the hood (radius .668 round y 1) turns under it"""
    c, ci = P['collar'], P['collarin']; q = np.array([0, .10, .32, .55, .78, 1.]); cu = np.linspace(2, 198, n); a = np.radians(np.sign(np.linspace(-1, 1, n)) * np.abs(np.linspace(-1, 1, n)) ** .92 * 141.); g = (1 - np.cos(a)) / 2; w = S01((np.cos(a) + .12) / 1.12); top = 1.135 - .085 * g ** 1.5; base = lerp(.985 - .035 * g ** 2, .655, w); rl = lambda k: c.rel(cu, np.full(n, k * 25)) * .7 - MED(c) * .7
    def pt(k, d, dy=0):
        y = lerp(top + dy, base, k); b = np.interp(-y, [-1.135, -1.05, -.95, -.85, -.75, -.655], [.708, .722, .728, .712, .670, .592]); rx = lerp(.752, .800, k ** .8) + .022 * np.sin(np.pi * k); rz = lerp(lerp(lerp(.700, .665, g), lerp(.640, .700, g), k ** .8) + .022 * np.sin(np.pi * k), b, w); cz = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** lerp(1., .50, w * S01(k * 1.6)); return np.stack([np.sin(a) * (rx - d), y, cz * (rz - d)], 1)
    O = [pt(k, -rl(k)) for k in q]; I = [pt(k, .036) for k in (0, .45)]; X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 25)[1]); M.grid([O[0], pt(0, .018, .014), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, np.array([1, 19.]))[1], flip=True)
def band(M, side, x0, y1, x1, up, wd=.115, th=.030):
    f = lambda y: lerp(side * x0, x1, np.clip((.95 - y) / (.95 - y1), 0, 1) ** .96); ys = np.linspace(.90, y1, 8); pts = [(side * .530, 1.030, -.450), (side * .475, 1.008, -.545)] + [on(full, f(y), y, up) for y in ys]; strip3(M, 'lap', pts, [(side * .5, .6, -.6), (side * .3, .5, -.8)] + [(0, .06, -1)] * len(ys), [wd, wd, wd], th, sub=2)
TIES = [(.40, -.66), (.185, -.67), (-.03, -.67)]
def tiejacket():
    M = Mesh('TieJacket', 'Torso'); p = P['jkt']; ys = [1.02, .90, .74, .58, .42, .24, .08, -.05, -.14, -.22, BOT + .012, BOT]; vn = vneck(.50, .40)
    for T, w in ((FR, vn), (FL, vn), (BK, None)): sheet(M, p, 1, .5, T, ys, arm_side(full), TOP, w, GN, .034, 2, tuck=(1, 0), mod=md, lp=P['lin'])
    tops(M, x0=.36, x1=1.015, lift=-.004, z=.568); collar54(M); band(M, 1, .43, .44, .0, -.004); band(M, -1, .43, -.21, .72, .006)
    for y, x in TIES:
        z = lambda x, y, u=.0: on(full, x, y, u + .008); strip3(M, 'cord', [z(x + .30, y + .020), z(x + .15, y + .010, .004), z(x, y, .004)], [(0, .04, -1)] * 3, .052, .018, sub=0); bow(M, z(x, y), sd=-1, l=.150, w=.060, k=1.05)
    return M.finish(56)
SLP = [(1.012, .052), (.90, .060), (.60, .078), (.25, .100), (-.05, .122), (SLE + .10, .132), (SLE + .012, .138), (SLE, .124)]
def tiesleeve(M):
    p, off = P['slv'], limb_off(SLP, .42); G = limb2(M, p, LT2, [1.012, .92, .70, .44, .18, SLE + .095, SLE + .012, SLE], off, 1.0, gain=lambda y: .85 * float(S01((1.0 - y) / .14)), line=3, lp=P['lin'], th=.036); r = G[0]; q = np.array([r, r * [.90, 1, .90] + [0, .030, 0], r * [.0005, 1, .0005] + [0, .042, 0]]); face(M, q, *P['slt'].uv(37 + q[..., 0] * 64, 37 + q[..., 2] * 64), (0, 1, 0))          # own piece of the sheet: seen in every sprint
    T = np.array(LT2 + [4.02]); o = np.maximum(off(T, 0.) - .040, .012); a, b = outline(T, .5, .5, o), outline(T, .5, .5, 0 * T + .004); q = P['lin']; face(M, [np.stack([k[0], 0 * T + d, k[1]], 1) for k, d in ((a, -.02), (b, 0.))], q.uv(15 + 12 * np.sin(np.linspace(0, 6, len(T))), 0)[0], q.uv(0, np.array([6, 24]))[1], (0, -1, 0))          # dark ring: nobody looks up into the sleeve
def closeneck():
    """close high neck, stands inside the ball of the hood"""
    M = Mesh('CloseNeck', 'Torso'); c, ci = P['neck'], P['collarin']; n = 21; q = np.array([0, .10, .32, .50, .56, 1.]); cu = np.linspace(.5, 199.5, n); a = np.linspace(-np.pi, np.pi, n); top = 1.135 - .045 * ((1 - np.cos(a)) / 2) ** 1.4
    rg = lambda k, d, dy=0: np.stack([np.sin(a) * (lerp(.632, .612, k) - d), lerp(top + dy, .90, k), np.cos(a) * (lerp(.632, .600, k) - d)], 1); O = [rg(k, -b) for k, b in zip(q, (.004, .014, .018, .008, 0, 0))]; I = [rg(k, .034) for k in (0, 1.)]
    X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 24)[1]); M.grid([O[0], rg(0, .015, .012), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, np.array([1, 19.]))[1], flip=True); return M.finish(56)
# ---------------------------------------------------------------- hood (head space: the head is a round body, radius .6, y -.6 to .6)
#        y     side  back  edge x  edge z
KH = [(-.460, .690, .672, .430, -.535), (-.390, .800, .690, .520, -.500), (-.280, .900, .722, .610, -.440), (-.140, .930, .785, .665, -.395), (.040, .898, .858, .680, -.375), (.220, .835, .895, .640, -.415), (.380, .755, .868, .555, -.500), (.520, .655, .790, .430, -.595), (.650, .540, .680, .260, -.675), (.770, .415, .565, .000, -.720), (.885, .305, .440, .000, -.575), (.990, .165, .290, .000, -.400), (1.050, .000, .100, .000, -.200)]
HS, Z0, section = L45.HS, L45.Z0, L45.section; HX, HY, HN = .490, .400, .45
def underhood(M):
    """close dark inner hood (as leaf_45hd): over the forehead to just above the eyebrows and down beside the face"""
    l = P['hlin']; a = np.radians([0, 14, 32, 52, 70, 90]); x = np.r_[HX * np.sin(a) ** HN, HX * .985, HX * .90]; y = np.r_[-.05 + (HY + .05) * np.cos(a) ** HN, -.26, -.44]; R0 = .645
    r = np.where(y > 0, R0 * (1 - (np.clip(y, 0, .67) / .67) ** 4) ** .25, R0); e = np.stack([x, y, -np.sqrt(r ** 2 - x ** 2)], 1); d0 = e / np.linalg.norm(e, axis=1, keepdims=True); k = np.linspace(0, 1, len(x)); w = np.radians(lerp(0, 90, k ** 1.1)); b = np.stack([np.sin(w), np.r_[.82 * np.cos(w[:-2]), -.20, -.52], lerp(.55, .10, k)], 1); d1 = b / np.linalg.norm(b, axis=1, keepdims=True); G = []
    for t, h in ((0, -.055), (0, .012), (.05, .026), (.17, .034), (.32, .034), (.55, .012), (1, 0)): q = lerp(d0, d1, t); q /= np.linalg.norm(q, axis=1, keepdims=True); up = np.clip(q[:, 1], 0, 1); R_ = ((np.hypot(q[:, 0], q[:, 2]) / R0) ** 4 + (up / .67) ** 4) ** -.25; G.append(q * (R_ * (1 + h / R0))[:, None])
    G = np.array(G); X = l.uv(np.array([31, 32.5, 35, 39, 43, 50, 56.]), 0)[0]; Y = l.uv(0, 4 + k * 52)[1]
    for sg in (1, -1): face(M, G * A3(sg, 1, 1), np.repeat(X[:, None], len(k), 1), np.repeat(Y[None], len(X), 0), (sg * .6, .5, -.7))
def tiehood():
    M = Mesh('TieHood', 'Head'); p, l = P['hood'], P['hlin']; K = np.array(KH); G = np.array([section(k, HS) for k in K]); u = HS * 149.6; v = np.interp(K[:, 0], [-.46, .10, .55, .80, .94], [103, 62, 30, 14, .8]); md_ = MED(p)
    for j in range(len(K)): n = G[j] * [1, 0, 1] - [0, 0, Z0]; n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; w = (p.rel(u, np.full(len(u), v[j])) - md_) * .9; w[0] = 0; G[j] += n * w[:, None]; G[j][-1, 0] = 0; G[j][0, 0] = K[j, 3]
    a0 = np.arctan2(.430, .535); an = np.interp(HS, [0, .5, 1], [a0, np.pi / 2, np.pi]); ba = [np.stack([r * np.cos(e) * np.sin(an), -.5 + r * np.sin(e) + 0 * an, -r * np.cos(e) * np.cos(an)], 1) for r, e in ((.668, np.radians(-8)), (.660, np.radians(-30)), (.63, np.radians(-52)), (.60, np.radians(-74)))]          # ball round the neck joint, open in front
    A = np.concatenate([G[::-1], ba]); A[:, -1, 0] = -.005; W_ = np.r_[v[::-1], 106, 108, 110, 111.5]; q = K[:, 0]; J = np.nonzero(q <= .78)[0]; e = G[J, 0]; c_ = A3(0, .05, 0); d = (c_ - e) * [1, 1, 0]; d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; lip = e + d * .024 + [0, 0, .020]; inn = e + d * .012 + [0, 0, .062]
    si = np.array([0, .18, .38, .6, .8, 1.]); I = np.array([section(k, si, .045) for k in K[:-1]]); I[J, 0] = inn; bi = [np.stack([(np.linalg.norm(b[:, [0, 2]], axis=1) - .03) * np.sin(t_), b[:, 1], -(np.linalg.norm(b[:, [0, 2]], axis=1) - .03) * np.cos(t_)], 1) for b, t_ in ((np.array([np.interp(si, HS, r[:, i]) for i in range(3)]).T, np.interp(si, [0, .5, 1], [a0, np.pi / 2, np.pi])) for r in ba[:2])]; I = np.concatenate([bi[::-1], I])
    for sg in (1, -1):
        m = A3(sg, 1, 1); X, Y = p.uv(u, 0)[0], p.uv(0, W_)[1]; face(M, A * m, X, Y, 'c'); x3 = p.uv(np.array([.6, 2.4, 4.6]), 0)[0]; R_ = np.stack([e, lip, inn], 1) * m; P0 = np.cross(R_[4, 1] - R_[4, 0], R_[5, 0] - R_[4, 0]) @ A3(-sg, 0, -.6); M.grid(R_, x3, p.uv(0, v[J])[1], flip=P0 > 0)          # the rolled edge looks to the face
        g = I * m; h = np.cross(g[7, 2] - g[7, 1], g[8, 1] - g[7, 1]) @ A3(-sg, 0, 0); M.grid(g, l.uv(1 + si * 57, 0)[0], l.uv(0, np.linspace(58, 2, len(g)))[1], flip=h > 0)
        s0 = np.array([ba[0][0], ba[1][0]]); s1 = np.array([bi[0][0], bi[1][0]]); face(M, np.stack([np.r_[G[0][:1], s0], np.r_[I[2][:1], s1]], 1) * m, x3[:2], p.uv(0, np.array([103, 106, 108]))[1], (-sg * .8, 0, -.6))          # thickness of the front edge down in the collar
    underhood(M); return M.finish(60)
# ---------------------------------------------------------------- waist wrap and hip panels
WO = lambda t: np.interp(np.asarray(t, float) % 6, [0, .5, 1.0, 1.35, 2.0, 2.65, 3.0, 3.5, 4.0, 4.4, 5.0, 5.6, 6.0], [.132, .134, .134, .150, .152, .150, .134, .134, .132, .144, .148, .144, .132])
def panelwrap():
    M = Mesh('PanelWrap', 'Torso'); p = P['wrp']; Q = [0, .03, .24, .48, .74, .97, 1.]; o = lambda t, y: WO(t) - .020 * (y in (0, 1.)) - .030 * max(0, .5 - y); TF, TK = [.02, .5, .97, 1.03, 1.3, 1.6, 1.85, 2.1, 2.4, 2.7, 2.97, 3.03], [2.99, 3.03, 3.5, 3.97, 4.03, 4.35, 4.68, 5.0, 5.32, 5.65, 5.97, 6.02]
    for T in (TF, TK): sheet(M, p, 1, .5, T, Q, o, WY, gain=.9, tuck=(1, 1), yf=lambda t, q: WY - q * WB(t) / 64, uf=lambda t: 64 * np.asarray(t, float), med=MED(p))
    yc = lambda t: -.440 - .022 * np.cos((np.asarray(t, float) - 2) * np.pi / 3); T = np.r_[.02, .5, .97, 1.03, 1.5, 2.0, 2.5, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02]; c = P['cord']
    sheet(M, c, 1, .5, T, [.036, .026, 0, -.026, -.036], lambda t, y: WO(t) + (.024 if abs(y) < .03 else -.004) - .012 - .024 * side6(np.asarray(t, float) % 6), 0, gain=0, yf=lambda t, y: yc(t) + y, uf=lambda t: np.abs((np.asarray(t, float) * 64 / 95 + 1) % 2 - 1) * 94 + 1, med=MED(c), kv=0, v0=4.)
    bow(M, (.0, float(yc(2)), -.5 - float(WO(2)) - .008), l=.33, w=.066, k=1.12); bow(M, (.0, float(yc(5)), .5 + float(WO(5)) + .008), l=.20, w=.066, k=1.05, n=(0, .04, 1)); return M.finish(56)
FQ = np.arange(7.)
def wF(T, y): e = 2 - XO(y); return np.interp(T, FQ, [SF, .64, .97, 1.03, lerp(1.03, e - .10, .52), e - .10, e])
GP = lambda y: .62 * float(S01((YJ - np.mean(y)) / .30)); LP = lambda: P['lin']
def sidepanel(name, left):
    """one side panel, 6 columns by 9 rows, one closed skin: from the opening in front round the corner to behind the middle of the side"""
    M = Mesh(name, 'Torso'); f = P['fr']; ys = np.r_[YT, YJ, np.linspace(YJ, YB, 9)[1:]]; sheet(M, f, 1, .5, FQ, ys, lambda t, y: np.where(np.asarray(t, float) < 1, OFS(y), OF(y)), YT, wF, GP, .030, 10, ends=(1, 1), uf=UF, med=MED(f), lp=LP(), yf=lambda t, y: y - SLF(t) * (YT - y) / (YT - YB))
    if left: M.v = [q * [-1, 1, 1] for q in M.v]; M.f = [q[:, ::-1] for q in M.f]
    return M.finish(56)
def backpanel():
    M = Mesh('WrapPanelBack', 'Torso'); b = P['bk']; T = [4 - SB, 3.72, 3.97, 4.03, 5 - XF - .012, 5 - XF, 4.65, 5.0, 5.35, 5 + XF, 5 + XF + .012, 5.97, 6.03, 6.28, 6 + SB]; fl = lambda t: np.abs(np.asarray(t, float) - 5) < XF + .004; ys = np.r_[YT, YJ, np.linspace(YJ, YB, 9)[1:]]
    sheet(M, b, 1, .5, T, ys, lambda t, y: np.where(side6(np.asarray(t, float) % 6), OBS(y), OB(y) - .012 + STEP_ * fl(t)), YT, None, GP, .030, 10, ends=(1, 1), uf=lambda t: UBK(np.asarray(t, float)), med=MED(b), lp=LP(), yf=lambda t, y: y - LOW * (~fl(t)) * (YT - y) / (YT - YB)); return M.finish(56)
B54 = dict(TieJacket=(tiejacket, S), **two(S, 'TieSleeve', 'Arm', tiesleeve), TieHood=(tiehood, S), CloseNeck=(closeneck, S), PanelWrap=(panelwrap, S), WrapPanelR=(lambda: sidepanel('WrapPanelR', 0), S), WrapPanelL=(lambda: sidepanel('WrapPanelL', 1), S), WrapPanelBack=(backpanel, S))
def shirt54(t, l):
    """plain close shirt with long sleeves, for under the jacket; the high neck itself is CloseNeck"""
    m = t.rect(-9, -9, 400, 140); t.layer(m, CLO, 0); t.ripple(.3, 9, 6)
    for q in ((74, 44, 96, 58), (182, 44, 160, 58), (78, 74, 104, 84), (178, 74, 152, 84), (262, 44, 292, 58), (378, 44, 348, 58), (266, 78, 296, 88), (374, 78, 344, 88)): crease(t, *q, 1.4, 2.6)
    t.seam([(192 * 0 + 32, 0), (32, 128)], .5, .4, True, 1.4); t.seam([(224, 0), (224, 128)], .5, .4, True, 1.4); k = t.rect(-9, 121, 400, 140); t.hem(k, 1., .6)
    m = l.rect(-9, -9, 300, 104); l.layer(m, CLO, 0); l.ripple(.3, 9, 6); [crease(l, *q, 1.3, 2.4) for q in ((70, 30, 92, 42), (120, 50, 98, 62), (200, 30, 222, 44), (30, 56, 10, 66), (150, 60, 172, 72))]; k = l.rect(-9, 98, 300, 104); l.hem(k, 1., .6)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('mist54', shirt54)
    ms = run('mist54', {S: (2048, 2048)}, [paint_v54], B54, [])
    import skirt_54; skirt_54.write(ms, S)
