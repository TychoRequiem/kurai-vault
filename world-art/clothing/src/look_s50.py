"""look_s50.py: look_4344.py (light of the game roughly copied, panels in the places the cloth sums worked out) for Sand 50: sand50_mesh / sand50_pose / sand50_parts. json "moving": "50"; "hide" also takes panels"""
import os
H0 = os.path.dirname(os.path.abspath(__file__)); t = open(H0 + '/look_4344.py', encoding='utf8').read().replace('leaf{nr}m_', 'sand{nr}_').replace("if n in J.get('hide', []): continue", "if n in J.get('hide', []) and n not in J.get('panels', []): continue"); __file__ = H0 + '/look_4344.py'; exec(compile(t, __file__, 'exec'))
