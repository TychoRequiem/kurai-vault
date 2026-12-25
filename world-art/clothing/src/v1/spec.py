"""Which 3D parts and tints go with which shirt + pants. python spec.py [names] -> checks/look_*.jpg"""
import sys, os
F = lambda v, dark, wrap, band=None: dict(Vest=v, Belt='#ffffff', Boots=wrap, ArmGuard=dark, Headband=band or dark, ThighPouch='#ffffff')
SPEC = {
    'fighter_leaf':  dict(title='Village fighter', village='Leaf', parts=F('#7c8a63', '#66724f', '#d9cdb0', '#4d5a4a')),
    'fighter_sand':  dict(title='Village fighter', village='Sand', parts=F('#b59c70', '#94794f', '#e3d2ac', '#7a5f42')),
    'fighter_mist':  dict(title='Village fighter', village='Mist', parts=F('#6d94be', '#557a9c', '#d2d6d6', '#3d5670')),
    'fighter_storm': dict(title='Village fighter', village='Cloud', parts=F('#8693a3', '#5c6570', '#cfcbc8', '#3a3f47')),
    'fighter_stone': dict(title='Village fighter', village='Stone', parts=F('#93705a', '#765643', '#cdb99e', '#5c4134')),
    'fighter_whirl': dict(title='Village fighter', village='Whirlpool', parts=F('#94605a', '#734843', '#d2c4ac', '#5b3733')),
    'fighter_snow':  dict(title='Village fighter', village='Snow', parts=F('#b4cbe0', '#7f95aa', '#e2e4e2', '#4c637a')),
    'fighter_falls': dict(title='Village fighter', village='Waterfall', parts=F('#698d83', '#4d6e67', '#cfccba', '#38544e')),
    'student':  dict(title='Academy student', village='Any', parts=dict(Collar='#6b665d', Belt='#ffffff', Boots='#d9cdb0', Headband='#4a463f')),
    'guard':    dict(title='Elite guard', village='Any', parts=dict(ChestArmor='#a9b6c6', ArmGuard='#8391a1', Belt='#ffffff', Boots='#77767a'), extra=dict(Mask='#f2ede0')),
    'desert':   dict(title='Desert fighter', village='Sand', parts=dict(Coat='#a98f66', CoatTailR='#a98f66', CoatTailL='#a98f66', Scarf='#94654c', Sash='#6b5138', Boots='#e3d2ac')),
    'wanderer': dict(title='Wanderer', village='Rogue', parts=dict(Cloak='#646168', CoatTailR='#646168', CoatTailL='#646168', Boots='#948a7b')),
    'medic':    dict(title='Medic', village='Any', parts=dict(Coat='#efe9dc', CoatTailR='#efe9dc', CoatTailL='#efe9dc', Belt='#ffffff', Boots='#e0dacb', Headband='#5c6b62')),
    'training': dict(title='Training wear', village='Any', parts=dict(ArmWrap='#d6cbb2', Sash='#6b5138', Boots='#d6cbb2')),
}
def tris(ms, s): return sum(ms[n].tris * (2 if ms[n].limb in ('Leg', 'Arm') else 1) for n in s['parts'])
if __name__ == '__main__':
    import numpy as np; from PIL import Image
    import parts3d_a as A, parts3d_b as B; from preview import sheet, RUN
    R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ms = {n: f() for n, f in {**A.BUILD, **B.BUILD_B}.items()}; at = {}
    for k in 'ab': im = np.asarray(Image.open(f'{R}/models/kurai_cloth_{k}_color.png'), float) / 255; at[k] = (im[..., :3], im[..., 3:])
    for n in sys.argv[1:] or SPEC:
        s = SPEC[n]; t = []
        for p, col in {**s['parts'], **s.get('extra', {})}.items(): C, T = at['a' if p in A.BUILD else 'b']; t += A.place(ms[p], C * (1 - T + T * A.rgb(col)))
        sheet(f'{R}/templates/{n}_shirt.png', f'{R}/templates/{n}_pants.png', f'{R}/checks/look_{n}.jpg', tris=t, size=(330, 450), views=(('f', 22, None), ('b', 202, None), ('run', -35, RUN))); print(n, tris(ms, s), flush=True)
