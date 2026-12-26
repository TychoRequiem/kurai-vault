"""dry_t63.py <63|64|65> [film]: the real cloth script (on disk) with the entries of Stone 63, 64 and 65 on their real meshes: own copy of cloth-motion and dry-test in the temp folder, the shared files are not changed.
Says per movement how deep a bare leg comes through below the hinge zone"""
import os, sys, shutil, subprocess, json, tempfile
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(H) + '/models'; T = tempfile.gettempdir() + '/cloth-dry63'; C = T + '/a/b/c/d/cloth-motion'; nr = sys.argv[1]
ENTRIES = {'63': '''	StoneRoundTunicFront = { Bones = "SMF_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Edge = 0.15, Margin = 0.13 },
	StoneRoundTunicBack = { Bones = "SMB_c%d_r%d", Side = 1, Rows = 3, Follow = 1, Air = 0.95, Edge = 0.15, Margin = 0.13 },
	StoneSideCloakHang = { Bones = "SC_c%d_r%d", Sides = { -1, 1 }, Rows = 3, Follow = 1, Edge = 0, Margin = 0.27, Tail = 0.73 },
''', '64': '''	StoneElderClothFront = { Bones = "ELF_c%d_r%d", Side = -1, Follow = 1, Margin = 0.24 },
	StoneElderClothBack = { Bones = "ELB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95, Margin = 0.24 },
''', '65': '''	StoneCutterSkirt = { Bones = "CS_c%d_r%d", Side = -1, Follow = 1, Margin = 0.22, Stiff = 20, Damp = 1, Air = 0.55, Swing = 0.4, Sway = 0.006, Flutter = 0.015 },
'''}
if __name__ == '__main__':
    shutil.rmtree(T, ignore_errors=True); shutil.copytree(H + '/studio/cloth-motion', C); p = C + '/ClothMotion.luau'; s = open(p, encoding='utf8').read(); a = 'ClothMotion.Garments = {\n'; assert s.count(a) == 1; open(p, 'w', encoding='utf8').write(s.replace(a, a + ENTRIES[nr]))
    D = json.load(open(f'{M}/stone{nr}_bones.json')); p = C + '/dry-test/garments.js'; s = open(p, encoding='utf8').read(); a = 'const SETS = [\n'; assert s.count(a) == 1; open(p, 'w', encoding='utf8').write(s.replace(a, a + f"\t['Stone {nr}', 'stone{nr}_bones.json', " + json.dumps({d['part']: d['file'] for d in D}) + '],\n'))
    e = dict(os.environ, CLOTH_LIB=C + '/dry-test/roblox.js', PYTHONDONTWRITEBYTECODE='1', CLOTH_CLIPS=T + '/clips.json'); r = lambda *x: subprocess.run(x, env=e, check=True, capture_output=True, text=True, encoding='utf8').stdout
    r(sys.executable, C + '/dry-test/luau2js.py', C + '/ClothMotion.luau', T + '/cm.js'); r(sys.executable, C + '/dry-test/clips.py', os.path.abspath(H + '/../../../animations-r6'), T + '/clips.json')
    try: print(r('node', C + '/dry-test/garments.js', T + '/cm.js', M + '/sand07_bones.json', M, T + '/film.json' if 'film' in sys.argv else '', f'Stone {nr}'))
    except subprocess.CalledProcessError as x: print(x.stdout, x.stderr[-1500:])
