"""Prints the MiscHandler patch (new village pools) from ids.json."""
import json, os
ID = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ids.json')))
V = dict(Leaf='leaf', Sand='sand', Mist='mist', Cloud='storm', Stone='stone', Whirlpool='whirl', Snow='snow', Waterfall='falls')
L = ['	-- KuraiClothing 2026-12-22: new set. The shirts of the previous pools count as retired, so everyone moves over once.', '	local retired = {}', '	for _, pool in pairs(ClothingPools) do', '		for _, pair in ipairs(pool) do', '			table.insert(retired, tonumber(string.match(pair[1], "%d+$")))', '		end', '	end', '	LegacyClothing["Set20261220"] = retired', '	ClothingPools = {']
for v, k in V.items():
    s = ['fighter_' + k] + (['desert'] if v == 'Sand' else []) + ['student', 'training']
    L.append("		['%s'] = {%s}," % (v, ', '.join('{A(%s), A(%s)}' % (ID[n + '_shirt'], ID[n + '_pants']) for n in s)))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'patch_pools.luau'), 'w', newline='\n').write('\n'.join(L) + '\n	}\n\n')