"""looks63.py <63|64|65>: writes the look files of Stone 63, 64 and 65 for look_t63.py. White light (game 0): no colours are tuned here. Shared pieces as in the table of helper-stone-shared"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
MA, BR, DB, MU, TA, BK, LI = '#5f3944', '#574b46', '#463c38', '#9a7a48', '#989286', '#303136', '#b5ad98'; F = 'skin'
O = {'63': dict(sets=dict(v63='stone63', mistshared='mistshared', sandshared='sandshared', d3='leaf3'), shirt=('leaf3_shirt', MU), pants=('leaf43_pants', TA), skin='#d29a72',
        tint=dict(StoneSideCloak=DB, StoneSideCloakArmR=DB, StoneSideCloakHang=DB, StoneRoundTunic=MU, StoneRoundTunicFront=MU, StoneRoundTunicBack=MU, MistWaistWrap=MA, LongGloveL=BK, SandGatherHip=TA, SandGatherLegShort=TA, SandShinWrap=DB, MistCuffSandal=BK, SandFoot=F)),
     '64': dict(sets=dict(v64='stone64', mistshared='mistshared', sandshared='sandshared', stoneshared='stoneshared', v10='sand10', v09='sand09'), atlas=[2048, 1024], shirt=('leaf3_shirt', BK), pants=('leaf43_pants', DB), skin='#a9714d',
        tint=dict(StonePegJacket=BR, StoneElderClothFront=MA, StoneElderClothBack=MA, MistWaistWrap=BK, PlainSleeveR=MA, NightSleeveL=BK, SandGatherHip=DB, StoneBalloonLong=DB, SandOpenSandal=BK, SandFoot=F)),
     '65': dict(sets=dict(v65='stone65', sandshared='sandshared'), shirt=('leaf3_shirt', LI), pants=('leaf43_pants', MA), skin='#c99a70',
        tint=dict(StoneWorkShirt=LI, StoneCutterBib=DB, StoneCutterSkirt=DB, StoneLaceBoot=BR, SandGatherHip=MA, SandGatherLegShort=MA))}
VW = [[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-90, 4, 'stand'], [-28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [28, 8, 'sprint2'], [150, 8, 'sprint2'], [-50, 8, 'slide'], [30, 6, 'kick2']]
VZ = {'63': [[14, 14, 'stand', [0, .3, 0], 2.7], [168, 16, 'stand', [0, .3, 0], 2.7], [35, 12, 'sprint2', [0, -.6, 0], 4.0], [45, 14, 'stand', [.6, -.6, 0], 3.6], [70, 6, 'sprint', [0, -.6, 0], 4.0], [130, 12, 'stand', [.6, -.6, 0], 3.6]],
      '64': [[14, 14, 'stand', [0, .3, 0], 2.7], [168, 16, 'stand', [0, .3, 0], 2.7], [-14, 6, 'stand', [.35, .42, 0], 1.2], [-40, 14, 'stand', [0, -1.2, 0], 4.0], [90, 4, 'sprint', [0, -1.2, 0], 4.0], [150, 8, 'sprint2', [0, -1.2, 0], 4.0]],
      '65': [[14, 14, 'stand', [0, .3, 0], 2.7], [168, 16, 'stand', [0, .1, 0], 2.7], [-24, 16, 'stand', [0, -2.5, 0], 2.5], [150, 12, 'stand', [0, -2.5, 0], 2.5], [20, 20, 'sprint', [0, -1.6, -.4], 3.6], [90, 4, 'sprint2', [0, -1.2, 0], 4.0]]}
CP = {'63': dict(StoneSideCloak=0, StoneSideCloakArmR=0, StoneSideCloakHang=0), '65': dict(StoneCutterBib=0, StoneCutterSkirt=0)}          # and once without these
def write(nr):
    o = O[nr]; use = list(o['tint']); hide = sorted({n for t in o['sets'].values() for n in parts(t) if n not in use and not (n[-1] in 'RL' and n[:-1] in use)})
    b = dict(moving=nr, atlas=o.get('atlas', [2048, 2048]), game=0, maps={}, sets=list(o['sets']), tag=list(o['sets'].values()), shirt=o['shirt'][0] + '.png', shirt_tint=o['shirt'][1], pants=o['pants'][0] + '.png', pants_tint=o['pants'][1], skin=o['skin'], hide=hide, tint=o['tint'], size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
    w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w')); w('t' + nr, views=o.get('views', VW)); w(f't{nr}z', size=[640, 640], cols=3, small=0, views=VZ[nr])
    if nr in CP: w(f't{nr}c', hide=sorted(hide + list(CP[nr])), views=[[0, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'sprint'], [90, 4, 'stand']])
if __name__ == '__main__': [write(n) for n in sys.argv[1:]]
