"""looks24.py: writes the look files of Stone 24 for look_t24.py. White light (game 0): no colours are tuned here. Shared pieces as in the table of helper-stone-shared; the black top is StoneHighNeck of 21"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
MA, TA, BK, DB, LI = '#5f3944', '#989286', '#303136', '#463c38', '#b5ad98'
SETS = dict(v24='stone24', v21='stone21', v07='sand07', stoneshared='stoneshared', sandshared='sandshared'); OWN = ['StoneShoulderWrap', 'StoneWideSleeveR', 'StoneThongBelt', 'StoneLongClothFront', 'StoneLongClothBack']; USE = OWN + ['StoneHighNeck', 'LongWrap', 'SandGatherHip', 'StoneBalloonLong', 'SandOpenSandal', 'SandFoot']
hide = lambda use: sorted({n for t in SETS.values() for n in parts(t) if n not in use and n[:-1] not in use})
b = dict(moving='24', game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), shirt='leaf3_shirt.png', pants='leaf4_pants.png', shirt_tint=BK, pants_tint=BK, skin='#b98260', hide=hide(USE),
         tint=dict(StoneShoulderWrap=MA, StoneWideSleeveR=MA, StoneWideSleeve=MA, StoneThongBelt=DB, StoneLongClothFront=TA, StoneLongClothBack=TA, StoneHighNeck=BK, LongWrap=LI, SandGatherHip=BK, StoneBalloonLong=BK, SandOpenSandal=BK, SandFoot='skin'), size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('t24', views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-90, 4, 'stand'], [-28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [-90, 4, 'sprint2'], [-24, 6, 'slide2'], [-50, 8, 'slide'], [30, 6, 'kick2']])
w('t24z', size=[640, 640], cols=3, small=0, views=[[14, 14, 'stand', [0, .3, 0], 2.7], [168, 16, 'stand', [0, .3, 0], 2.7], [20, 12, 'sprint', [0, -1.3, 0], 3.2], [90, 4, 'stand', [0, -.6, 0], 2.9], [4, 4, 'stand', [0, -.25, 0], 1.7], [-25, 8, 'stand', [0, -1.7, 0], 2.9]])