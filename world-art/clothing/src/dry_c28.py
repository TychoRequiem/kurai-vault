"""dry_c28.py <29|30> [film], copy of dry_c26.py: the real cloth script (on disk) with the entries of Cloud 29 and 30 on their real meshes: own copy of cloth-motion and dry-test in the temp folder, the shared files are not changed.
Says per movement how deep a bare leg comes through below the hinge zone"""
import os, sys, shutil, subprocess, json, tempfile
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(H) + '/models'; T = tempfile.gettempdir() + '/cloth-dryc28'; C = T + '/a/b/c/d/cloth-motion'; nr = sys.argv[1]
ENTRIES = {'29': '''	CloudCrossTunicFront = { Bones = "XTF_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Edge = 0.05 },
	CloudCrossTunicBack = { Bones = "XTB_c%d_r%d", Side = 1, Rows = 3, Follow = 1, Air = 0.95, Edge = 0.05 },
''', '30': '''	CloudLongCoatFrontR = { Bones = "LCR_c%d_r%d", Side = -1, Columns = 2, Rows = 4, Follow = 1, Edge = 0.05 },
	CloudLongCoatFrontL = { Bones = "LCL_c%d_r%d", Side = -1, Columns = 2, Rows = 4, Follow = 1, Edge = 0.05 },
	CloudLongCoatBack = { Bones = "LCB_c%d_r%d", Side = 1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1, Air = 0.95, Edge = 0.05 },
'''}
if __name__ == '__main__':
    shutil.rmtree(T, ignore_errors=True); shutil.copytree(H + '/studio/cloth-motion', C); p = C + '/ClothMotion.luau'; s = open(p, encoding='utf8').read(); a = 'ClothMotion.Garments = {\n'; assert s.count(a) == 1; open(p, 'w', encoding='utf8').write(s.replace(a, a + ENTRIES[nr]))
    D = json.load(open(f'{M}/cloud{nr}_bones.json')); p = C + '/dry-test/garments.js'; s = open(p, encoding='utf8').read(); a = 'const SETS = [\n'; assert s.count(a) == 1; open(p, 'w', encoding='utf8').write(s.replace(a, a + f"\t['Cloud {nr}', 'cloud{nr}_bones.json', " + json.dumps({d['part']: d['file'] for d in D}) + '],\n'))
    e = dict(os.environ, CLOTH_LIB=C + '/dry-test/roblox.js', PYTHONDONTWRITEBYTECODE='1', CLOTH_CLIPS=T + '/clips.json'); r = lambda *x: subprocess.run(x, env=e, check=True, capture_output=True, text=True, encoding='utf8').stdout
    r(sys.executable, C + '/dry-test/luau2js.py', C + '/ClothMotion.luau', T + '/cm.js'); r(sys.executable, C + '/dry-test/clips.py', os.path.abspath(H + '/../../../animations-r6'), T + '/clips.json')
    try: print(r('node', C + '/dry-test/garments.js', T + '/cm.js', M + '/sand07_bones.json', M, T + '/film.json' if 'film' in sys.argv else '', f'Cloud {nr}'))
    except subprocess.CalledProcessError as x: print(x.stdout, x.stderr[-1500:])

