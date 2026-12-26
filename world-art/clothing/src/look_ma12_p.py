"""look_ma12_p.py: look_m59.py, but a pose without worked-out panels (raised arms) takes the panels of the standing pose"""
import os
RAISE, STAND = 'raise', 'stand'; H9 = os.path.dirname(os.path.abspath(__file__)); t9 = open(H9 + '/look_4344.py', encoding='utf8').read().replace('leaf{nr}m', 'mist{nr}').replace("Q[f'{ps}|{n}|V'], Q[f'{ps}|{n}|N']", "Q[f'{ps if ps != RAISE else STAND}|{n}|V'], Q[f'{ps if ps != RAISE else STAND}|{n}|N']"); __file__ = H9 + '/look_4344.py'; exec(compile(t9, __file__, 'exec'))
