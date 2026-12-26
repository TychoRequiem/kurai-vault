"""dry_c70.py [film]: dry_c66.py with the entries of Cloud 70 (the real cloth script on disk, own copy in the temp folder)"""
import os, sys
sys.argv[1:1] = ['70']; f = os.path.dirname(os.path.abspath(__file__)) + '/dry_c66.py'; t = open(f, encoding='utf8').read(); a = "ENTRIES = {"; assert t.count(a) == 1
E = '''	CloudSlitSkirtFront = { Bones = "NSF_c%d_r%d", Side = -1, Follow = 1, Edge = 0.05, Margin = 0.24 },
	CloudSlitSkirtBack = { Bones = "NSB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95, Edge = 0.05, Margin = 0.24 },
'''
__file__ = f; exec(compile(t.replace(a, a + "'70': " + repr(E) + ', '), f, 'exec'))
