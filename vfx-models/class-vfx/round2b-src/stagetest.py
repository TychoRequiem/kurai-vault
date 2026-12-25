import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../fuinjutsu-genjutsu/src')
from leafstage import *
import time
sc,cam=street("day",30,60,16); a=Actor("hero"); b=Actor("foe")
RUN=dict(torso=(16,0,0),head=(-10,0,0),armR=(50,0,0),armL=(-60,0,0),legR=(-50,0,0),legL=(45,0,0))
a.pose({},(-4,2,0),math.radians(30)); b.pose(RUN,(4,1,0),math.radians(-70))
from kit import look
look(cam,(0,-19,6.2),(0,2,3.4),30); sc.render.filepath=HERE+"/out/stage.png"; t=time.time(); bpy.ops.render.render(write_still=True); print("RENDERED %.1f"%(time.time()-t)); t=time.time(); sc.render.filepath=HERE+"/out/stage2.png"; bpy.ops.render.render(write_still=True); print("RENDERED %.1f"%(time.time()-t))
