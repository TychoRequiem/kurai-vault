"""looks_c26.py: writes the look files of Cloud 26 for look_c26.py. White light (game 0): no colours are tuned here. Shared pieces as in the table of helper-cloud-shared"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
WH, BK, CR = '#d0cfcb', '#2b2b2e', '#5f3944'
SETS = dict(v26='cloud26', cloudshared='cloudshared', sandshared='sandshared'); USE = ['CloudWrapTop', 'CloudRopeBelt', 'CloudRopeEnds', 'CloudStripeArm', 'CloudPleatHip', 'SandOpenSandal', 'SandFoot']          # the legs come as parts with bones
hide = sorted({n for t in SETS.values() for n in parts(t) if n not in USE and n[:-1] not in USE} | {'CloudRopeEnds'} - {'CloudRopeEnds'})
R_, L_ = [[-9, -11, -10], [-17, -22, -24]], [[17, 22, 24], [9, 11, 10]]; SR, SL = [[-13, -15, -14], [-32, -44, -50]], [[30, 40, 44], [13, 14, 13]]; DR, DL = [[-13, -15, -14], [-38, -54, -60]], [[-8, -10, -9], [-14, -17, -17]]
C = dict(walk=dict(WR=R_, WL=L_), walk2=dict(WR=L_, WL=R_), sprint=dict(WR=SR, WL=SL), sprint2=dict(WR=SL, WL=SR), slide=dict(WR=DR, WL=DL), slide2=dict(WR=DL, WL=DR), kick=dict(WR=DR, WL=DL), kick2=dict(WR=DL, WL=DR))          # angles of Sand 49
b = dict(moving='26', sheet=[2048, 1024], game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), shirt='cloud26_shirt.png', pants='leaf43_pants.png', shirt_tint=WH, pants_tint=BK, skin='#d9a273', hide=hide, bones='cloudshared_bones.json', stem='cloudshared', panels=['CloudPleatLegR', 'CloudPleatLegL'], cloth=C,
         tint=dict(CloudWrapTop=WH, CloudRopeBelt=WH, CloudRopeEnds=WH, CloudStripeArm=CR, CloudPleatHip=BK, CloudPleatLeg=BK, CloudPleatLegR=BK, CloudPleatLegL=BK, SandOpenSandal=BK, SandFoot='skin'), size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('c26', views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-90, 4, 'stand'], [28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [-90, 4, 'sprint2'], [150, 12, 'sprint2'], [-50, 8, 'slide'], [30, 6, 'kick2']])
w('c26z', size=[640, 640], cols=3, small=0, views=[[10, 10, 'stand', [0, .25, 0], 2.7], [170, 12, 'stand', [0, .25, 0], 2.7], [40, 24, 'stand', [0, .3, 0], 2.8], [0, 4, 'stand', [0, -.55, 0], 1.6], [-50, 10, 'sprint', [0, -.3, 0], 2.7], [30, 50, 'stand', [0, .7, 0], 2.6]])
