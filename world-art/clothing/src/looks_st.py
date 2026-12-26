"""looks_st.py <name>: writes look_<name>.json for look_stshared.py. Outfits of Stone on the plain figure, only shared pieces."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); MA, BR, DB, MU, TA, BK, LI = '#5f3944', '#574b46', '#463c38', '#8c7c4e', '#989286', '#303136', '#b5ad98'
SETS = dict(stoneshared='stoneshared', mistshared='mistshared', sandshared='sandshared', d3='leaf3', l43='leaf43low', v07='sand07', v09='sand09', v10='sand10')
CS = {'MistCuffSandal': BK, 'SandFoot': 'skin'}
def legs(leg, c, shin=None, hip='SandGatherHip'): return {leg: c, hip: c, **({'SandShinWrap': shin} if shin else {}), **CS}
O = {'20': {**legs('SandGatherLegShort', DB, DB), 'NightSleeve': DB, 'MistWaistWrap': MA},
     '22': {**legs('SandGatherLegShort', BK, LI), 'PlainSleeveR': MA, 'LongWrapL': BK, 'MistWaistWrap': MA},
     '60': {**legs('StoneBalloonLeg', MA, DB), 'PlainSleeveR': MA, 'LongGloveL': BK, 'MistWaistWrap': BR},
     '61': {**legs('StoneBalloonLeg', MU, BK), 'LongWrap': LI, 'MistWaistWrap': DB},
     '24': {'StoneBalloonLong': BK, 'SandGatherHip': BK, 'SandOpenSandal': BK, 'SandFoot': 'skin', 'LongWrap': LI, 'MistWaistWrap': DB},
     '64': {'StoneBalloonLong': DB, 'SandGatherHip': DB, 'SandOpenSandal': BK, 'SandFoot': 'skin', 'PlainSleeveR': MA, 'NightSleeveL': BK, 'MistWaistWrap': BK}}
V = {'f': [0, 4, 'stand', [0, -1, 0], 4.6], 's': [90, 4, 'stand', [0, -1, 0], 4.6], 'q': [-28, 8, 'stand', [0, -1, 0], 4.8], 'b': [180, 6, 'stand', [0, -1, 0], 4.6], 'r': [-28, 8, 'sprint', [0, -1, 0], 5.2], 'h': [200, -10, 'sprint', [0, -1.5, .3], 4.8], 'w': [-28, 8, 'walk', [0, -1, 0], 5.0], 'd': [-55, 8, 'slide', [0, -1, 0], 5.2]}
def view(k, o, body=1): return V[k] + [dict(show=list(o), body=body, tint={q: c for q, c in o.items()})]
LOOKS = {'st1': dict(cols=4, views=[view(k, O[n]) for n in ('20', '22', '60', '64') for k in 'fsbr'], sets=SETS),
         'st3': dict(cols=4, views=[view('q', {'StoneBalloonLeg': MA, 'SandGatherHip': MA}, 0), view('q', {'StoneBalloonLong': BK, 'SandGatherHip': BK}, 0), view('f', O['64']), view('h', O['64'])] + [view(k, O['61']) for k in 'fsbr'] + [view(k, O['60']) for k in 'fw'] + [view(k, O['24']) for k in 'fd'] + [view(k, O[n]) for n in ('20', '22') for k in 'fb'], sets=SETS),
         'st2': dict(cols=4, views=[view(k, O[n]) for n in ('60', '24') for k in 'fsbr'] + [view(k, O['64']) for k in 'qhwd'], sets=SETS)}
def write(n):
    L = LOOKS[n]; T = {}
    for v in L['views']: T.update(v[5]['tint'])
    json.dump({'sets': list(L['sets']), 'tag': list(L['sets'].values()), 'shirt': 'leaf3_shirt.png', 'pants': 'leaf4_pants.png', 'shirt_tint': MU, 'pants_tint': BK, 'skin': '#e0a985', 'tint': T, 'hide': [], 'skirt': 0, 'heady': 0, 'cols': L['cols'], 'size': [440, 440], 'span': 2.7, 'views': L['views'], 'game': 0}, open(f'{H}/look_{n}.json', 'w'))
if __name__ == '__main__': [write(n) for n in sys.argv[1:]]