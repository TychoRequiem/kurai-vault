"""Leaves 7 (2026-12-23): crown clumps rounder, same trees and same triangle count; more corners in the puff itself, a few loose leaves fewer. Leaf meshes only, trunks and branches stay as in trees6.
heavy.ps1 blender photoround/leaves7.py <log> prev|export [share] [names]"""
import sys,os
D7=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A=sys.argv[sys.argv.index('--')+1:]; SH=float([x for x in A if x.replace('.','').isdigit()][0]) if any(x.replace('.','').isdigit() for x in A) else .56
s=open(D7+'/trees6.py',encoding='utf-8-sig').read(); __file__=D7+'/trees6.py'
def r7(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r7("from mathutils.bvhtree import BVHTree","""if SH>.35:
    rep("nv=max(15,int(T*(.34 if core else .46)/2)+2)","nv=max(19,int(T*SH/2)+2)")
    rep("NL=max(6,(T-(2*nv-4))//4)","NL=max(8,(T-(2*nv-4))//4)")
    rep("r=math.sqrt(1-cz*cz); a=i*2.39996+u_(-.25,.25); e=V((r*math.cos(a),r*math.sin(a),cz)).normalized(); P.append((e,)+at(e,.95))","r=math.sqrt(1-cz*cz); a=i*2.39996+u_(-.25,.25)*.25; e=V((r*math.cos(a),r*math.sin(a),cz)).normalized(); P.append((e,)+at(e,.95))")
    rep("(.56,.74)))","(.70,.88)))")
from mathutils.bvhtree import BVHTree""")
r7("k=FN[n](); join(k,n);","k=FN[n](); (join(k,n) if n not in('bush','shrub') else None);")
r7("pos_trees6.json","photoround/leaves7_pos.json")
r7("export([o for n in want for o in Rs[n] if n!='x'],D6+'/trees6.glb',False)","export([o for n in want for o in Rs[n] if o.name.endswith('__leaf')],D6+'/photoround/leaves7.glb',False)")
r7("['tree_a','tree_b','tree_c','giant_a'","['bush','shrub','tree_a','tree_b','tree_c','giant_a'")
s=s.replace("/chk_t6_{t}_","/photoround/chk_l7_{SH}_{t}_")
exec(compile(s,D7+'/trees6.py','exec'))

