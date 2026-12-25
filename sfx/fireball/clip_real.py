# Fireball film (same as clip.py) with REAL recordings, for listening only. The sounds are Roblox Creator Store ones (Pro Sound Effects), recorded from Studio's own output;
# kept in real/ for previews only (never upload). python clip_real.py <folder for the mix>
import cv2,numpy as np,wave,subprocess,os,sys
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(H)); SR=48000; NAME='fireball-v12-real-sound'
import glob
def seg(n,start,sec,speed=1):  # from second start of the sound, sec seconds of listening; speed = PlaybackSpeed (lower = deeper and slower)
    p=glob.glob(f'{H}/real/{n}_*.wav')[0]; w=wave.open(p); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32767.
    i=(start-float(p.split('_from')[1][:-4]))*SR; return np.interp(i+np.arange(int(sec*SR))*speed,np.arange(len(x)),x)
c=cv2.VideoCapture(R+'/progress/jutsu/fireball-v10b.mp4'); F=[]
while True:
    ok,f=c.read()
    if not ok or len(F)>60*9.5: break
    F.append(f)
S=[cv2.resize(f,(64,34)).astype(float) for f in F]; d=[0]+[np.abs(S[i]-S[i-1]).mean() for i in range(1,len(S))]
cuts=[0]
for i in sorted(np.argsort(d)[-12:]):
    if d[i]>25 and i-cuts[-1]>90: cuts.append(int(i))
def fade(x,a,b,t0=None):  # in over a seconds; out over b seconds from t0 (default: at the end)
    t=np.arange(len(x))/SR; t0=len(x)/SR-b if t0 is None else t0
    return x*np.clip(t/a,0,1)*np.clip(1-(t-t0)/b,0,1)
W={'in':fade(seg('in1',.33,.75),.005,.1)*2.2,'go':fade(seg('go2',.26,.55),.003,.1)*1.1,'hit':fade(seg('hit1',1.72,1.43,.88),.003,.73,.70)*.7}
fly=seg('fly1',5.15,2.5)*1.2
out=[]; A=np.zeros(SR*12); layers={n:np.zeros(SR*12) for n in('in','go','fly','hit')}; t0=0; hits=[]; marks=[]
for k,T in enumerate((36,34,34)):
    a=cuts[k]; b=cuts[k+1]; oc,of=.4,(T-3)/48; nc,nf=.34,(T-3)/58; N=int(((b-a)/60-oc-of+nc+nf)*60)
    for i in range(N):
        t=i/60; s=t*oc/nc if t<nc else oc+(t-nc)*of/nf if t<nc+nf else oc+of+(t-nc-nf)
        out.append(F[min(a+int(round(s*60)),b-1)])
    def put(n,x,t): i=int((t0+t)*SR); x=x[:len(A)-i]; A[i:i+len(x)]+=x; layers[n][i:i+len(x)]+=x
    put('in',W['in'],0); put('go',W['go'],nc); m=int((nf+.22)*SR); put('fly',fade(fly[:m],.15,.22),nc); put('hit',W['hit'],nc+nf)
    marks.append((t0,t0+nc,t0+nc+nf)); hits.append(len(out)-N+int((nc+nf)*60)); t0+=N/60
n=int(len(out)/60*SR); print('sum peak before limit',abs(A[:n]).max().round(2)); A=np.tanh(A[:n]*.95)
print('sec',round(len(out)/60,2),'hit frames',hits,'marks',np.round(marks,2).tolist())
np.savez(sys.argv[1]+'/layers.npz',marks=marks,**{k:v[:n] for k,v in layers.items()})
mix=sys.argv[1]+'/mix.wav'
w=wave.open(mix,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((A*32000).astype('<i2').tobytes()); w.close()
h,wd=F[0].shape[:2]; O=R+f'/progress/jutsu/{NAME}.mp4'
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{wd}x{h}','-r','60','-i','-','-i',mix,'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-movflags','+faststart',O],stdin=subprocess.PIPE)
for f in out: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
