import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
src=open(os.path.dirname(os.path.abspath(__file__))+"/paper_door.py").read().split('if __name__=="__main__":')
exec(src[0]); body=src[1]
i=body.index("        run(s,update,a,FPS)"); exec("if 1:"+body[:i]+"        update(1.1,33); G_=globals(); G_['s']=s\n")
import time
for n,(v,l,e) in enumerate((("AgX","AgX - Very High Contrast",1.2),("Khronos PBR Neutral","None",.35),("Standard","None",.0),("Filmic","Very High Contrast",.7))):
    try: s.view_settings.view_transform=v; s.view_settings.look=l
    except TypeError as x: print("RENDERED skip",v,l,x); continue
    s.view_settings.exposure=e; s.render.filepath=f"{HERE}/out/view-{n}.png"; bpy.ops.render.render(write_still=True)
print("RENDERED views")