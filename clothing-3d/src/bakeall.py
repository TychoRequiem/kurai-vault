import sys,subprocess,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import village
from kit import PIECES
n=[k for k in PIECES if PIECES[k]['weld']!='-'];e=[k for k in n if k.startswith(('badge_','patch_'))];f=[k for k in n if k not in e]
VV=['vest_sand','vest_mist','vest_cloud','vest_stone','warmer_arm','warmer_leg']
drop=['vest_leaf','shoulder_pad','vest_chunin','coat','pauldron','bracer','greave','shoulder_flap','boot','scroll_back']+VV
q=[sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'q.py'),'bake.py']
BASICS='inner_torso sleeve_long sleeve_short trousers trousers_crop shorts headband arm_wrap shin_wrap thigh_wrap holster hip_pouch belt sandal boot glove armguard greave satchel pack scroll_back blade_back hip_blade throwing_knife'.split()
for a in sys.argv[1:]:
    k,*sh=a.split(',')
    if k=='v':subprocess.run(q+['1024','vestleaf','vest_leaf','shoulder_pad']+sh)
    if k=='e':subprocess.run(q+['1024','emblems']+e)
    if k=='f':subprocess.run(q+['2048','shinobi']+[x for x in f if x not in drop]+sh)
    if k=='o':subprocess.run(q+['2048','villages']+VV+sh)
    if k=='b':subprocess.run(q+['2048','basics']+BASICS+sh)
