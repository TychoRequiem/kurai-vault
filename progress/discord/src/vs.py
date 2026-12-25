import sys,subprocess
from PIL import Image,ImageDraw
# vs.py video out fps cols width [start] [dur]
v,out,fps,cols,w=sys.argv[1:6]; cols=int(cols); w=int(w); fps=float(fps)
ss=float(sys.argv[6]) if len(sys.argv)>6 else 0
t=['-t',sys.argv[7]] if len(sys.argv)>7 else []
pr=subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',v]).decode().strip().split(',')
h=int(w*int(pr[1])/int(pr[0]))//2*2
raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(ss),*t,'-i',v,'-vf',f'fps={fps},scale={w}:{h}','-f','rawvideo','-pix_fmt','rgb24','-'])
n=len(raw)//(w*h*3)
c=Image.new('RGB',(cols*w,h*((n+cols-1)//cols))); d=ImageDraw.Draw(c)
for k in range(n):
    x,y=k%cols*w,k//cols*h
    c.paste(Image.frombytes('RGB',(w,h),raw[k*w*h*3:(k+1)*w*h*3]),(x,y)); d.text((x+3,y+3),'%.2f'%(ss+k/fps),fill='yellow')
c.save(out,quality=88); print(n)
