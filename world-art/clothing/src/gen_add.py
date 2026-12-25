"""gen_add.py <outfit n> <set> <model> <colour> <normal> <rough> <metal> [replace]: writes checks/add_<n>.luau (header for studio/kit_add.luau), printed short"""
import sys, json, os
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); n, s, model, *m = sys.argv[1:]
SLOT = json.load(open(W + '/src/slots.json')); d = json.load(open(f'{W}/models/leaf{n}_parts.json'))
rows = ', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], SLOT[k if k in SLOT else k[:-1]], *v['center']) for k, v in d.items())
print(f'local SET, MODEL, REPLACE = "{s}", "{model}", {"true" if "replace" in m else "false"}\nlocal MAPS = {{"{m[0]}","{m[1]}","{m[2]}","{m[3]}"}}\nlocal PARTS = {{ {rows} }}')
