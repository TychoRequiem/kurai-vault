import json
P = ['TownDressFront', 'TownDressBack', 'TownVestFront', 'TownVestBack']; both = lambda n: [n + 'R', n + 'L']
SH = sum((both(n) for n in ('SandOpenSandal', 'SandShinWrap', 'SandGatherLeg', 'SandGatherLegShort')), ['SandGatherHip'])
OC, LI, DK = '#857661', '#d0cfcb', '#463c38'
b = dict(sets=['v50', 'sandshared'], tag=['sand50', 'sandshared'], shirt='sand50_shirt.png', pants='sand50_pants.png', shirt_tint=LI, pants_tint=LI, skin='#c68a63', tint={'TownDress': LI, 'TownDressFront': LI, 'TownDressBack': LI, 'TownDressVeil': LI, 'TownDressSleeve': LI, 'TownVest': OC, 'TownVestFront': OC, 'TownVestBack': OC, 'TownSash': DK, 'SandCrossSandal': '#574b46', 'SandFoot': 'skin'}, hide=SH + P, panels=P, moving='50', size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
def w(n, **k): d = dict(b); d.update(k); json.dump(d, open(f'look_{n}.json', 'w'))
w('s50', views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-35, 10, 'stand'], [-28, 8, 'walk'], [90, 4, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [-90, 4, 'sprint'], [-55, 8, 'slide'], [90, 4, 'slide']])
V = ['TownVest', 'TownVestFront', 'TownVestBack']; w('s50d', hide=SH + P + V, panels=P[:2], views=[[0, 4, 'stand'], [160, 6, 'stand'], [-28, 8, 'sprint'], [90, 4, 'sprint']])
w('s50z', size=[640, 640], cols=3, views=[[0, 6, 'stand', [0, .55, 0], 2.6], [35, 14, 'stand', [0, .4, 0], 3.], [180, 14, 'stand', [0, .5, 0], 3.], [90, 4, 'sprint', [0, -1, 0], 3.4], [0, 4, 'stand', [0, -1.6, 0], 3.], [160, 8, 'sprint', [0, -1, 0], 3.6]])
