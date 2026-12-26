"""looks_cl.py <name>: writes look_<name>.json for look_clshared.py. Outfits of Cloud on the plain figure, only shared pieces (dyes: CLOUD block of OUTFIT-BRIEF)."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); WH, GR, BK, CH, CR, GD = '#d0cfcb', '#9a9b9b', '#2b2b2e', '#434346', '#5f3944', '#5c5d62'
SETS = dict(cloudshared='cloudshared', mistshared='mistshared', sandshared='sandshared', stoneshared='stoneshared', d3='leaf3', v07='sand07', v09='sand09', v10='sand10', v57='mist57', v46='leaf46hd')
CUFF = {'MistCuffSandal': BK, 'SandFoot': 'skin'}; OPEN = {'SandOpenSandal': BK, 'SandFoot': 'skin'}
def legs(leg, c, hip='SandGatherHip'): return {leg: c, hip: c}
GU = {'CloudShinGuard': GR, 'MistPlainShin': BK}
O = {'25': {**legs('SandGatherLegShort', CH), **GU, **CUFF, 'LongGlove': BK, 'MistWaistWrap': CR},
     '26': {**legs('CloudPleatLeg', BK, 'CloudPleatHip'), **OPEN, 'CloudStripeArm': CR},
     '27': {**legs('StraightShort', GR, 'StraightHip'), 'SandShinWrap': WH, **CUFF},
     '28': {**legs('StoneBalloonLeg', BK), 'CloudCordShin': WH, **CUFF, 'CloudArmGuard': GR, 'MistWaistWrap': BK},
     '29': {**legs('SandGatherLegShort', CH), 'SandShinWrap': WH, **CUFF, 'LongWrap': BK},
     '30': {**legs('CloudPleatLeg', GR, 'CloudPleatHip'), **OPEN, 'PlainSleeve': GR},
     '66': {**legs('WideShort', CR, 'WideHip'), **GU, **CUFF, 'CloudStripeSleeve': CR},
     '67': {**legs('StoneBalloonLong', BK), **OPEN, 'NightSleeve': BK, 'CloudArmGuard': GD, 'MistWaistWrap': CR},
     '69': {**legs('StoneBalloonLeg', WH), 'SandShinWrap': BK, **CUFF, 'CloudArmGuard': GR, 'MistWaistWrap': CR},
     '70': {**legs('SandGatherLegShort', CH), 'CloudAshShin': CH, 'CloudAshArm': CH, **CUFF},
     '71': {**legs('SeamLeg', GR, 'SeamHip'), **CUFF}}
C0 = [0, -1, 0]; V = {'f': [0, 4, 'stand', C0, 4.6], 's': [90, 4, 'stand', C0, 4.6], 'q': [-28, 8, 'stand', C0, 4.8], 'b': [180, 6, 'stand', C0, 4.6], 'r': [-28, 8, 'sprint', C0, 5.2], 'h': [200, -10, 'sprint', [0, -1.5, .3], 4.8], 'S': [90, 4, 'sprint', C0, 5.2], 'w': [-28, 8, 'walk', C0, 5.0], 'd': [-55, 8, 'slide', C0, 5.2],
     'zl': [-24, 8, 'stand', [0, -2.35, 0], 2.5], 'zb': [205, 8, 'stand', [0, -2.35, 0], 2.5], 'za': [-40, 8, 'stand', [1.3, -.3, 0], 2.3], 'zf': [0, 4, 'stand', [1.3, -.3, 0], 2.3], 'zo': [-90, 8, 'stand', [1.3, -.3, 0], 2.3], 'zu': [180, 8, 'stand', [1.3, -.3, 0], 2.3]}
CL = dict(walk=dict(WR=[[-9, -11, -10], [-17, -22, -24]], WL=[[17, 22, 24], [9, 11, 10]]), sprint=dict(WR=[[-13, -15, -14], [-32, -44, -50]], WL=[[30, 40, 44], [13, 14, 13]]), slide=dict(WR=[[-13, -15, -14], [-38, -54, -60]], WL=[[-8, -10, -9], [-14, -17, -17]]))          # angles of Sand 49
def view(k, n): o = O[n]; return V[k] + [dict(show=list(o), body=1, tint=dict(o))]
L_ = lambda s: [view(k, q.split(':')[0]) for q in s.split() for k in (q.split(':')[1].split(','))]
LOOKS = {'cl3': dict(cols=4, views=L_('28:f,b,zl,zb 28:s,r,w,d')),
         'cl1': dict(cols=4, views=L_('25:f,b,zl,zb 28:f,za,s,b 66:f,s,b,zl 67:f,b,za,zu')),
         'cl2': dict(cols=4, views=L_('26:f,s,b,q 26:w,r,S,d 30:f,s,r,h 70:f,q,b,zl 69:f,s,b,r 25:r,d 28:r,d 27:f,b 29:f,b 71:f,b 66:r,d'))}
def write(n):
    L = LOOKS[n]; T = {}
    for v in L['views']: T.update(v[5]['tint'])
    for k in ('CloudPleatLeg', 'CloudPleatHip'): T.setdefault(k, BK)
    T.update(CloudPleatLegR=T['CloudPleatLeg'], CloudPleatLegL=T['CloudPleatLeg'])
    json.dump({'sets': list(SETS), 'tag': list(SETS.values()), 'shirt': 'leaf3_shirt.png', 'pants': 'leaf4_pants.png', 'shirt_tint': WH, 'pants_tint': BK, 'skin': '#c68a63', 'tint': T, 'hide': [], 'heady': 0, 'cols': L['cols'], 'size': [440, 440], 'span': 2.7, 'views': L['views'], 'game': 0,
               'bones': 'cloudshared_bones.json', 'stem': 'cloudshared', 'panels': ['CloudPleatLegR', 'CloudPleatLegL'], 'cloth': CL}, open(f'{H}/look_{n}.json', 'w'))
if __name__ == '__main__': [write(n) for n in sys.argv[1:]]
