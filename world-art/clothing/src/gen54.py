"""part list of Mist 54 for KuraiClothTool_Add; "python gen54.py slots" also adds its slots to slots.json (Studio step)"""
import json, os, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = dict(TieJacket='Chest', TieSleeve='Arms', TieHood='Head', CloseNeck='Chest', PanelWrap='Waist', WrapPanel='Waist', WrapPanelBack='Waist')
if 'slots' in sys.argv: p = json.load(open(W + '/src/slots.json')); p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
d = json.load(open(f'{W}/models/mist54_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S.get(k) or S[k[:-1]], *v['center']) for k, v in d.items()))
