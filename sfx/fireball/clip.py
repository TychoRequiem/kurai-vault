# Fireball clip with its own sounds: three real-speed shots of fireball-v10b.mp4, breath and flight sped up to the new values (0.34 s, 58 studs/s). python clip.py
import cv2,numpy as np,wave,subprocess,os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(H)); SR=48000
c=cv2.VideoCapture(R+'/progress/jutsu/fireball-v10b.mp4'); F=[]
while True:
    ok,f=c.read()
    if not ok or len(F)>60*9.5: break
    F.append(f)
S=[cv2.resize(f,(64,34)).astype(float) for f in F]; d=[0]+[np.abs(S[i]-S[i-1]).mean() for i in range(1,len(S))]
cuts=[0]; 
for i in sorted(np.argsort(d)[-12:]):
    if d[i]>25 and i-cuts[-1]>90: cuts.append(int(i))
print('cuts',cuts,[round(d[i]) for i in cuts])
W={n:(lambda w:np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.)(wave.open(f'{H}/{n}.wav')) for n in('in','go','fly','hit')}
def at(x,rate): return np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x)
out=[]; A=np.zeros(SR*12); t0=0; hits=[]
for k,T in enumerate((36,34,34)):
    a=cuts[k]; b=cuts[k+1]; oc,of=.4,(T-3)/48; nc,nf=.34,(T-3)/58; N=int(((b-a)/60-oc-of+nc+nf)*60)
    for i in range(N):
        t=i/60; s=t*oc/nc if t<nc else oc+(t-nc)*of/nf if t<nc+nf else oc+of+(t-nc-nf)
        out.append(F[min(a+int(round(s*60)),b-1)])
    def put(x,t,v): i=int((t0+t)*SR); A[i:i+len(x)]+=x*v
    put(at(W['in'],.3/nc),0,.5); put(W['go'],nc,.8)
    m=int((nf+.22)*SR); r=np.resize(W['fly'],m); e=np.minimum(np.arange(m)/SR/.15,1)*np.minimum((m-np.arange(m))/SR/.22,1); put(r*e,nc,.55)
    put(W['hit'],nc+nf,.9); hits.append(len(out)-N+int((nc+nf)*60)); t0+=N/60
A=A[:int(len(out)/60*SR)]; A=np.tanh(A*.95)
print('peak',abs(A).max().round(2),'sec',round(len(out)/60,2),'hit frames',hits)
w=wave.open(H+'/mix.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((A*32000).astype('<i2').tobytes()); w.close()
h,wd=F[0].shape[:2]; O=R+'/progress/jutsu/fireball-v10c-sound.mp4'
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{wd}x{h}','-r','60','-i','-','-i',H+'/mix.wav','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-movflags','+faststart',O],stdin=subprocess.PIPE)
for f in out: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); os.remove(H+'/mix.wav')
rows=[np.hstack([cv2.resize(out[min(x+o,len(out)-1)],(300,160)) for o in(-30,-6,-2,1,4,12)]) for x in hits]
cv2.imwrite(R+'/sfx/fireball/_check.jpg',np.vstack(rows))
