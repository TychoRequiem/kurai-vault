"""Which 3D parts and tints go with which shirt + pants. python spec.py [names] -> checks/look_*.jpg"""
import sys, os
W = '#ffffff'
SPEC = {  # part or 'Part:R' / 'Part:L' for one side only
    'fighter_leaf':  dict(title='Village fighter', village='Leaf', parts={'Vest': '#5c6452', 'Belt': W, 'Boots': '#b9ae95', 'ArmGuard': '#5c6350', 'Headband': '#454d42', 'ThighPouch': W}),
    'fighter_sand':  dict(title='Dune runner', village='Sand', parts={'ShoulderCloth': '#8a6a4c', 'Scarf': '#77503d', 'Sash': '#5c4a38', 'Boots': '#bfae8d', 'ArmWrap': '#bfae8d', 'Headband': '#5f4b37'}),
    'fighter_mist':  dict(title='Tide watcher', village='Mist', parts={'CropVest': '#48657c', 'Belt': W, 'Boots': '#98a5ad', 'LegWrap': '#98a5ad', 'ArmGuard': '#48606f', 'Headband': '#3a4750', 'ThighPouch': W}),
    'fighter_storm': dict(title='Ridge guard', village='Cloud', parts={'HalfVest': '#6f7485', 'Belt': W, 'Boots': '#93949c', 'ArmGuard:L': '#5b5b61', 'ArmWrap:R': '#93949c', 'Headband': '#36363c', 'ThighPouch': W}),
    'fighter_stone': dict(title='Quarry fighter', village='Stone', parts={'Tunic': '#7a5f4e', 'SkirtR': '#6b5344', 'SkirtL': '#6b5344', 'Sash': '#4b3a2f', 'Boots': '#a8967f', 'ArmGuard:L': '#64503f', 'ArmWrap:R': '#a8967f', 'Headband': '#4b382d'}),
    'fighter_whirl': dict(title='Village fighter', village='Whirlpool', parts={'Vest': '#654645', 'Sash': '#4b3a35', 'HipCloth': '#7d5a4e', 'Boots': '#b0a28d', 'ArmWrap': '#b0a28d', 'Headband': '#4a302d'}),
    'fighter_snow':  dict(title='Village fighter', village='Snow', parts={'Vest': '#7d909c', 'FurCollar': '#c9c4b8', 'Belt': W, 'Boots': '#babdbb', 'ArmGuard': '#6b757b', 'Headband': '#465159'}),
    'fighter_falls': dict(title='Village fighter', village='Waterfall', parts={'Vest': '#44675f', 'ReedsR': '#827a64', 'ReedsL': '#827a64', 'Sash': '#4d4536', 'Boots': '#a8a797', 'ArmGuard:L': '#4a5c57', 'ArmWrap:R': '#a8a797', 'Headband': '#34463f'}),
    'student':  dict(title='Academy student', village='Any', parts={'Collar': '#58544c', 'Belt': W, 'Boots': '#b9ae95', 'Headband': '#403d37'}),
    'guard':    dict(title='Elite guard', village='Any', parts={'ChestArmor': '#98a2ab', 'ArmGuard': '#6c747b', 'Belt': W, 'Boots': '#66656a'}, extra={'Mask': '#d9d2c0'}),
    'desert':   dict(title='Desert fighter', village='Sand', parts={'Coat': '#7b6a50', 'CoatTailR': '#7b6a50', 'CoatTailL': '#7b6a50', 'Scarf': '#77503d', 'Sash': '#5c4a38', 'Boots': '#bfae8d'}),
    'wanderer': dict(title='Wanderer', village='Rogue', parts={'Cloak': '#565358', 'CoatTailR': '#565358', 'CoatTailL': '#565358', 'Boots': '#7f776a'}),
    'medic':    dict(title='Medic', village='Any', parts={'Coat': '#a39f95', 'CoatTailR': '#a39f95', 'CoatTailL': '#a39f95', 'Belt': W, 'Boots': '#b8b2a3', 'Headband': '#4e5b53'}),
    'shopkeeper': dict(title='Shopkeeper', village='Any', parts={'RobeKneeR': '#5a6268', 'RobeKneeL': '#5a6268', 'ApronR': '#8f8470', 'ApronL': '#8f8470', 'TiedSleeve': '#5a6268', 'Sash': '#6d665a', 'StrawSandal': W}),
    'shopkeeper_b': dict(title='Shopkeeper', village='Any', parts={'RobeKneeR': '#6e5848', 'RobeKneeL': '#6e5848', 'ApronR': '#79806f', 'ApronL': '#79806f', 'TiedSleeve': '#6e5848', 'Sash': '#5a5f58', 'StrawSandal': W}),
    'cook': dict(title='Cook', village='Any', parts={'RobeHipR': '#b4afa2', 'RobeHipL': '#b4afa2', 'ApronR': '#a39e92', 'ApronL': '#a39e92', 'TiedSleeve': '#b4afa2', 'HeadCloth': '#a9a497', 'Sash': '#8a857a', 'StrawSandal': W}),
    'elder': dict(title='Village elder', village='Any', parts={'RobeLongR': '#5a5347', 'RobeLongL': '#5a5347', 'RobeKneeR': '#6d6657', 'RobeKneeL': '#6d6657', 'WideSleeve': '#6d6657', 'Shawl': '#86795f', 'Sash': '#5a5347', 'StrawSandal': W}),
    'elder_b': dict(title='Village elder', village='Any', parts={'RobeLongR': '#47434c', 'RobeLongL': '#47434c', 'RobeKneeR': '#5b5662', 'RobeKneeL': '#5b5662', 'WideSleeve': '#5b5662', 'Shawl': '#7a7274', 'Sash': '#47434c', 'StrawSandal': W}),
    'villager_a': dict(title='Villager in a robe', village='Any', parts={'RobeKneeR': '#7f7354', 'RobeKneeL': '#7f7354', 'WideSleeve': '#7f7354', 'Sash': '#4b4434', 'StrawSandal': W}),
    'villager_a2': dict(title='Villager in a robe', village='Any', parts={'RobeKneeR': '#586a6c', 'RobeKneeL': '#586a6c', 'WideSleeve': '#586a6c', 'Sash': '#3a4546', 'StrawSandal': W}),
    'villager_a3': dict(title='Villager in a robe', village='Any', parts={'RobeKneeR': '#7b594e', 'RobeKneeL': '#7b594e', 'WideSleeve': '#7b594e', 'Sash': '#4a3732', 'StrawSandal': W}),
    'villager_b': dict(title='Villager in work clothes', village='Any', parts={'RobeHipR': '#596a5e', 'RobeHipL': '#596a5e', 'LooseLeg': '#6b614d', 'Belt': W, 'StrawSandal': W}),
    'villager_b2': dict(title='Villager in work clothes', village='Any', parts={'RobeHipR': '#78634a', 'RobeHipL': '#78634a', 'LooseLeg': '#535659', 'Belt': W, 'StrawSandal': W}),
    'child': dict(title='Child', village='Any', parts={'RobeHipR': '#907d52', 'RobeHipL': '#907d52', 'Shorts': '#5d574b', 'Sash': '#5a4a3a', 'StrawSandal': W}),
    'child_b': dict(title='Child', village='Any', parts={'RobeHipR': '#617884', 'RobeHipL': '#617884', 'Shorts': '#5b5349', 'Sash': '#4a3f38', 'StrawSandal': W}),
    'training': dict(title='Training wear', village='Any', parts={'ArmWrap': '#b4aa94', 'Sash': '#54433a', 'Boots': '#b4aa94'}),
}
def tris(ms, s): return sum(ms[n.split(':')[0]].tris * (2 if ms[n.split(':')[0]].limb in ('Leg', 'Arm') and ':' not in n else 1) for n in s['parts'])
if __name__ == '__main__':
    import numpy as np; from PIL import Image
    import parts3d_a as A, parts3d_b as B, parts3d_d as C_, parts3d_e as E_; from preview import sheet, RUN
    R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BL = {**A.BUILD, **B.BUILD_B, **C_.BUILD_C, **E_.BUILD_E}; ms = {n: f() for n, f in BL.items()}; at = {}
    for k in 'abc': im = np.asarray(Image.open(f'{R}/models/kurai_cloth_{k}_color.png'), float) / 255; at[k] = (im[..., :3], im[..., 3:])
    for n in sys.argv[1:] or SPEC:
        s = SPEC[n]; t = []
        for q, col in {**s['parts'], **s.get('extra', {})}.items():
            p, _, sd = q.partition(':'); C, T = at['a' if p in A.BUILD else 'b' if p in B.BUILD_B else C_.TEX_C.get(p, 'c')]; g = A.place(ms[p], C * (1 - T + T * A.rgb(col))); t += [g[0 if sd == 'R' else 1]] if sd else g
        sheet(f'{R}/templates/{n}_shirt.png', f'{R}/templates/{n}_pants.png', f'{R}/checks/look_{n}.jpg', tris=t, size=(330, 450), views=(('f', 22, None), ('b', 202, None), ('run', -35, RUN))); print(n, tris(ms, s), flush=True)
