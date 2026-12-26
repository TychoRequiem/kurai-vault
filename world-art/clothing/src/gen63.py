"""gen63.py <63|64|65> [slots]: part list for KuraiClothTool_Add; "slots" also adds the slots to slots.json (Studio step)"""
import json, os, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); nr = sys.argv[1]
S = {'63': dict(StoneSideCloak='Shoulders', StoneSideCloakArmR='Shoulders', StoneSideCloakHang='Shoulders', StoneRoundTunic='Chest', StoneRoundTunicFront='Chest', StoneRoundTunicBack='Chest'), '64': dict(StonePegJacket='Chest', StoneElderClothFront='Waist', StoneElderClothBack='Waist'), '65': dict(StoneWorkShirt='Chest', StoneCutterBib='Chest', StoneCutterSkirt='Waist', StoneLaceBootR='Feet', StoneLaceBootL='Feet')}[nr]
if 'slots' in sys.argv: p = json.load(open(W + '/src/slots.json')); p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
d = json.load(open(f'{W}/models/stone{nr}_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S[k], *v['center']) for k, v in d.items()))
