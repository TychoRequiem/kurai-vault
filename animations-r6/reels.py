"""What goes into each video and contact sheet. A segment = (label, seq, seconds shown, options)."""
import os
import render
W, H = 1280, 720
CIDLE, KIDLE = [(0, 'CombatIdle', 0, 0)], [(0, 'KatanaIdle', 0, 0)]


def chain(names, step, t0, base): return base + [(t0 + i * step, n, 0, .1 if i else .05) for i, n in enumerate(names)]
FISTS = chain([f'Fist{i}' for i in range(1, 6)], .40, .4, CIDLE); KATS = chain([f'Katana{i}' for i in range(1, 6)], .45, .4, KIDLE)
def signs(order, step, t0, base): return base + [(t0 + i * step, f'Sign{n}', 0, .06) for i, n in enumerate(order)]
one = lambda name, base=CIDLE, t0=.3: base + [(t0, name, 0, .08)]
fists = lambda **k: ('Fist string' + (' - slow' if k else ''), FISTS, 3.2, k); kats = lambda **k: ('Katana string' + (' - slow' if k else ''), KATS, 3.4, dict(sword=True, **k))

NOTES = {1: 'peak', 2: 'cross', 3: 'bolt', 4: 'root', 5: 'river', 6: 'half seal'}
SIGNLABEL = lambda t: f'Handsign {min(6, int(max(0, t - .2) / .5) + 1)} - ' + NOTES[min(6, int(max(0, t - .2) / .5) + 1)]
def act_(label, name, dur, base=CIDLE, **o): return (label, base + [(.25, name, 0, .07)], dur, o)
def two(label, names, dur, base=CIDLE, **o):                # clips one after another: [(name, start)]
    return (label, base + [(.25 + t, n, 0, .07) for n, t in names], dur, o)
def string(fam, step, sw, heavy, slow=None):
    base = [(0, fam + 'Idle', 0, 0)]; q = chain([f'{fam}{i}' for i in range(1, 6)], step, .4, base); end = .4 + step * 4 + 1.0
    return [(fam + ' - idle and string', q, end, dict(sword=sw)), (fam + ' - slow', q, end, dict(sword=sw, slow=.5)), (fam + ' - heavy', base + [(.3, heavy, 0, .08)], 1.7, dict(sword=sw))]
IDL = [(0, 'Idle', 0, 0)]; K = dict(sword=True); loop_ = lambda label, n, dur, **o: (label, [(0, n, 0, 0)], dur, o)
REELS = {
    'combat': [loop_('Idle', 'Idle', 4, cams=('q', 'front')), ('Fist string', FISTS, 3.0, {}), ('Katana string', KATS, 3.2, K), act_('Katana heavy', 'KatanaHeavy', 1.4, KIDLE, **K), two('Block, two flinches', [('Block', 0), ('BlockFlinch1', .5), ('BlockFlinch2', .9)], 1.5), loop_('Katana block', 'KatanaBlock', .8, **K),
               act_('Parry counter', 'ParryCounter', .9), act_('Katana parry counter', 'KatanaParryCounter', .9, KIDLE, **K), act_('Recoil', 'Recoil', 1.2), act_('Push', 'Push', 1.1), act_('Guard break', 'GuardBreak', 1.5), act_('Dash back', 'DashBack', .8), act_('Dash left', 'DashLeft', .8), act_('Dash right', 'DashRight', .8),
               act_('Substitution', 'Substitution', .9), act_('Throw', 'Throw', .9), act_('Hit 1', 'HitReact1', .9), act_('Hit 2', 'HitReact2', .9), act_('Hit 3', 'HitReact3', .9), act_('Heavy hit', 'HitHeavy', 1.1), two('Knocked down and up', [('KnockedFall', 0), ('Knocked', .65), ('GetUp', 2.0)], 3.2), act_('Grip finisher', 'GripFinisher', 1.9), act_('Grip victim', 'GripVictim', 1.9, []),
               ('Carry', IDL + [(0, 'Carry', 0, 0)], 1.2, {}), loop_('Carried', 'Carried', 1.2)],
    'movement': [loop_('Idle', 'Idle', 4, cams=('q', 'front')), loop_('Combat idle', 'CombatIdle', 2), loop_('Jog (16 studs/s)', 'Walk', 2.4, speed=16), loop_('Sprint (32 studs/s)', 'Sprint', 2.4, speed=32), ('Sprint with katana', [(0, 'Sprint', 0, 0), (0, 'KatanaCarry', 0, 0)], 1.6, dict(speed=32, sword=True)), ('Dash forward', one('DashForward'), 1.2, dict(dash=.35)),
                 ('Jump, fall, land', IDL + [(.3, 'Jump', 0, .04), (.7, 'Fall', 0, .1), (1.6, 'Land', 0, .04), (1.95, 'Idle', 0, .1)], 2.5, {}), ('Jump, fall, land - slow', IDL + [(.3, 'Jump', 0, .04), (.7, 'Fall', 0, .1), (1.3, 'Land', 0, .04), (1.65, 'Idle', 0, .1)], 1.9, dict(slow=.5)), act_('Tree jump', 'TreeJump', 1.0), loop_('Wall run', 'WallRun', 1.6, speed=32), loop_('Climb', 'Climb', 2.4, cams=('q', 'back')), loop_('Swim', 'Swim', 3), loop_('Swim idle', 'SwimIdle', 2), loop_('Campfire', 'CampfireRest', 5.6), loop_('Meditate', 'Meditate', 3)],
    'class-moves': [act_('Release: throw', 'ReleaseThrow', 1.0), act_('Release: raise', 'ReleaseRaise', 1.2), act_('Release: push', 'ReleasePush', 1.1), act_('Release: ground slam', 'ReleaseGroundSlam', 1.3), loop_('Charge hold', 'ChargeHold', 1),
                    act_('Taijutsu: kick', 'Kick', 1.1), loop_('Taijutsu: charge', 'Charge', 1.2, speed=32), act_('Taijutsu: launch', 'LaunchKick', 1.1), act_('Taijutsu: sweep', 'Sweep', 1.1), act_('Taijutsu: grab and throw', 'GrabThrow', 1.4), act_('Throw victim', 'GrabThrowVictim', 1.4), act_('Taijutsu: counter stance', 'CounterStance', 1.0), loop_('Air strike', 'AirStrike', .6), loop_('Air spike', 'AirSpike', .7), loop_('Taijutsu: flurry', 'Flurry', 1.6),
                    act_('Kenjutsu: draw cut', 'DrawCut', 1.0, KIDLE, **K), act_('Draw cut - slow', 'DrawCut', .9, KIDLE, sword=True, slow=.4), act_('Kenjutsu: spin slash', 'SpinSlash', 1.2, KIDLE, **K), act_('Kenjutsu: riposte stance', 'RiposteStance', 1.0, KIDLE, **K), act_('Fuinjutsu: place seal', 'PlaceSeal', 1.2), act_('Fuinjutsu: palm seal', 'PalmSeal', 1.0), act_('Fuinjutsu: open scroll', 'OpenScroll', 1.3),
                    act_('Genjutsu: glare', 'Glare', 1.0), act_('Genjutsu: illusion', 'IllusionCast', 1.3), loop_('Genjutsu: melody', 'Melody', 2.4), loop_('Genjutsu victim', 'GenjutsuVictim', 1.8), loop_('Medical: heal', 'HealTouch', 1.6), loop_('Medical: kneeling heal', 'KneelHeal', 1.6)],
    'weapons': string('HeavyBlade', .60, 'great', 'HeavyBladeHeavy') + string('Dual', .45, 'dual', 'DualHeavy') + string('Staff', .45, 'staff', 'StaffHeavy'),
    'showreel': [('Idle', [(0, 'Idle', .2, 0)], 2.8, {}), ('Combat idle', CIDLE, 1.6, {}), ('Walk (16 studs/s)', [(0, 'Walk', 0, 0)], 2.4, dict(speed=16)),
                 ('Sprint (32 studs/s)', [(0, 'Sprint', 0, 0)], 2.4, dict(speed=32)), ('Dash forward', one('DashForward'), 1.2, dict(dash=.35)),
                 fists(), fists(slow=.4), ('Heavy', one('Heavy'), 1.6, {}), ('Block', CIDLE + [(.3, 'Block', 0, .08), (1.5, 'CombatIdle', 0, .12)], 1.9, {}),
                 ('Hit reaction', one('HitReact1'), 1.1, {}), ('Katana idle', KIDLE, 1.3, dict(sword=True)), kats(), kats(slow=.4),
                 (SIGNLABEL, signs(range(1, 7), .5, .2, [(0, 'Idle', 0, 0)]), 3.6, dict(cams=('q', 'front'))), ('Release: ground slam', one('ReleaseGroundSlam'), 1.5, {})],
    'fists-combo': [fists(), fists(), fists(slow=.25), ('Heavy', one('Heavy'), 1.6, {}), ('Heavy - slow', one('Heavy'), 1.5, dict(slow=.3))],
    'katana-combo': [kats(), kats(), kats(slow=.25)],
    'sprint': [('Sprint (32 studs/s)', [(0, 'Sprint', 0, 0)], 4, dict(speed=32)), ('Sprint - slow', [(0, 'Sprint', 0, 0)], .8, dict(speed=32, slow=.2)),
               ('Sprint - back and front', [(0, 'Sprint', 0, 0)], 2, dict(speed=32, cams=('back', 'front'))), ('Walk (16 studs/s)', [(0, 'Walk', 0, 0)], 2.4, dict(speed=16))],
    'handsigns': [(SIGNLABEL, signs(range(1, 7), .5, .2, [(0, 'Idle', 0, 0)]), 3.7, dict(cams=('q', 'front'))),
                  ('1 1 1 at 0.35 s', signs([1, 1, 1], .35, .3, [(0, 'Idle', 0, 0)]), 1.9, dict(cams=('q', 'front'))),
                  ('3 4 2 at 0.20 s', signs([3, 4, 2], .2, .3, [(0, 'Idle', 0, 0)]), 1.6, dict(cams=('q', 'front'))),
                  ('2 6 4 4 at 0.12 s (max Handsign Speed)', signs([2, 6, 4, 4], .12, .3, [(0, 'Idle', 0, 0)]), 1.5, dict(cams=('q', 'front'))),
                  ('5 6 5 3 while sprinting', signs([5, 6, 5, 3], .3, .3, [(0, 'Sprint', 0, 0)]), 2.4, dict(speed=32))],
}


def jobs(segs, fps=30):
    out = []
    for label, seq, dur, o in segs:
        slow = o.get('slow', 1); t0 = .35 if slow < 1 and len(seq) > 1 else 0; n = int(round((dur - t0) / slow * fps))
        for i in range(n):
            t = t0 + i / fps * slow; sc = o.get('speed', 0) * t
            if 'dash' in o: u = min(max(t - o['dash'], 0), .3); sc = 60 * (u - u * u / .6)     # ~9 stud dash, easing out
            out.append(dict(seq=seq, t=t, label=label(t) if callable(label) else label, sword=o.get('sword', False), scroll=sc, cams=o.get('cams', ('q', 'side')), W=W, H=H, ss=2))
    return out


def videos(al, names, pl, out):
    for n in names or REELS: j = jobs(REELS[n]); render.video(j, os.path.join(out, n + '.mp4'), pl); print(n, f'{len(j) / 30:.1f}s')


def sheet(al, names, pl, out, cols=8, size=(210, 200), per=10):
    """one sheet per 10 animations, in file order (or only the modules / names given)"""
    import importlib, glob
    mods = [os.path.basename(f)[:-3] for f in sorted(glob.glob(os.path.join(render.HERE, 'anims', '*.py'))) if 'common' not in f]
    for m in mods:
        ns = [a.name for a in importlib.import_module(m).ANIMS if not names or m in names or a.name in names]
        for g in range(0, len(ns), per):
            cells = []
            for n in ns[g:g + per]:
                a = al[n]; hit = [k[0] for k in a.marks if k[1] in ('Hit', 'Release', 'Sign')]
                ts = [a.length * i / cols for i in range(cols)] if a.loop or not hit or hit[0] < .06 else sorted([hit[0] * x for x in (.45, .8)] + [hit[0]] + [hit[0] + (a.length - hit[0]) * x for x in (.12, .3, .5, .75, 1)])
                base = [(0, 'Idle', 0, 0)] if a.joints else []
                cells += [(base + [(0, n, 0, 0)], t, f'{n} {t:.2f}', a.sword, a.speed * t) for t in ts]
            render.sheet(cells, os.path.join(out, f'sheet-{m}-{g // per + 1}.png'), pl, cols=cols, tile=size)
