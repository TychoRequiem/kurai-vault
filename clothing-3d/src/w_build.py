"""python w_build.py piece... ; no names = everything"""
from w_kit import *
import importlib
for m in('w_a','w_b','w_c','w_d'):
    if os.path.exists(f'{ROOT}/src/{m}.py'):
        importlib.import_module(m)
if __name__=='__main__':
    a=sys.argv[1:];main([k for k in PIECES if INFO[k]['atlas'] in a or k in a] if a else None)
