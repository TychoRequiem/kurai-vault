# Lightning films with REAL recordings, for listening only. Everything about the sounds is read from sounds.json; the recordings in real/ are Roblox Creator Store ones
# (Pro Sound Effects), kept for previews only, never upload. python clip.py <folder for the mix> [only this move]
import cv2,numpy as np,wave,subprocess,os,sys,json,glob
from scipy.signal import lfilter
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(H)); SR=48000; J=json.load(open(H+'/sounds.json'))
TB,FA='thunderbolt-aftermath','lightning-family'
# film, first frame of a real-speed take, frames (50 per second); day, night
TAKES={'Thunderbolt':[(TB,0,113),(TB,676,113)],'Forked Bolt':[(FA,0,55),(FA,310,55)],'Thunder Needle':[(FA,618,45),(FA,883,45)],'Storm Pearl':[(FA,1148,68),(FA,1559,68)]}
def rec(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),'<i2')/32767.
def piece(s):  # as FX.sound plays it, without its random 5% in pitch
    p=glob.glob(f"{H}/real/{s['sound']}_*.wav")[0]; x=rec(p); n=int((s['hold']+s['fade'])*SR); t=np.arange(n)/SR
    i=(s['from']-float(p.split('_from')[1][:-4]))*SR+np.arange(n)*s['speed']; assert i[0]>=-1 and i[-1]<len(x),(s['part'],'recording too short')
    v=np.clip(1-(t-s['hold'])/s['fade'],0,1)
    if s['rise']: v=v*np.clip(t/s['rise'],0,1)
    return np.interp(i,np.arange(len(x)),x)*v*s['volume']
def ear(x):  # K weighting (ITU-R BS.1770), 48 kHz
    x=lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585],x); return lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],x)
def loud(x,win): # loudest stretch of win seconds, LUFS
    c=np.concatenate([[0],np.cumsum(np.pad(ear(x)**2,(0,int(win*SR))))]); k=int(win*SR); return -.691+10*np.log10(((c[k:]-c[:-k])/k).max()+1e-12)
def fire():  # the approved hit of the Fireball, as in fireball/clip_real.py
    x=rec(glob.glob(R+'/sfx/fireball/real/hit1_*.wav')[0]); t=np.arange(int(1.43*SR))/SR
    return np.interp(.12*SR+t*SR*.88,np.arange(len(x)),x)*np.clip(t/.003,0,1)*np.clip(1-(t-.7)/.73,0,1)*.7
if __name__=='__main__':
    out,only=sys.argv[1],sys.argv[2] if len(sys.argv)>2 else None; f=fire(); ref=[loud(f,.4),loud(f,.1)]
    print('Fireball hit      LUFS 0.4s %.1f  0.1s %.1f  peak %.2f'%(*ref,abs(f).max()))
    caps={}; F=[]; marks=[]; A=np.zeros(SR*40)
    for name,m in J['moves'].items():
        if only and name!=only: continue
        mix=np.zeros(SR*3); print(name)
        for s in m['sounds']:
            x=piece(s); i=int(round(s['at']*SR)); mix[i:i+len(x)]+=x
            print('   %-8s %-5s %.2f-%.2f s  in the recording %.3f-%.3f  LUFS 0.1s %.1f  peak %.2f'%(s['part'],s['sound'],s['at'],s['at']+len(x)/SR,s['from'],s['from']+(s['hold']+s['fade'])*s['speed'],loud(x,.1),abs(x).max()))
        print('   whole: LUFS 0.4s %.1f (%+.1f against Fireball)  0.1s %.1f (%+.1f)  peak %.2f'%(loud(mix,.4),loud(mix,.4)-ref[0],loud(mix,.1),loud(mix,.1)-ref[1],abs(mix).max()))
        for film,a,n in TAKES[name]:
            c=caps.setdefault(film,cv2.VideoCapture(f'{R}/progress/jutsu/{film}.mp4')); c.set(cv2.CAP_PROP_POS_FRAMES,a); t0=len(F)/50
            for _ in range(n): F.append(cv2.imencode('.jpg',c.read()[1],[1,95])[1])
            F+=[F[-1]]*20; i=int(t0*SR); A[i:i+len(mix)]+=mix; marks.append((name,t0,t0+m['strike'],t0+n/50))
    n=int(len(F)/50*SR); A=A[:n]; print('sec',round(n/SR,2),'highest sample',round(float(abs(A).max()),3)); assert abs(A).max()<.98,'clips'
    w=wave.open(out+'/mix.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((A*32767).astype('<i2').tobytes()); w.close()
    json.dump(marks,open(out+'/marks.json','w'))
    O=out+'/one.mp4' if only else R+'/progress/jutsu/lightning-sound.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','50','-i','-','-i',out+'/mix.wav','-c:v','libx264','-preset','veryfast','-threads','2','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-movflags','+faststart',O],stdin=subprocess.PIPE)
    for q in F: p.stdin.write(cv2.imdecode(q,1).tobytes())
    p.stdin.close(); p.wait(); print(O,os.path.getsize(O)//1024,'KB')
