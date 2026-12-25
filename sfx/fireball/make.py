# Kurai Fireball: own sounds, built from nothing (no samples). python make.py -> in/go/fly/hit .wav + .ogg
import numpy as np, subprocess, os, sys
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
SR = 48000
here = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(1217)

def T(s): return np.arange(int(s * SR)) / SR
def white(n): return rng.standard_normal(n)
def colored(n, slope):  # slope 1 = pink, 2 = brown
    f = np.fft.rfftfreq(n, 1 / SR); f[0] = f[1]
    x = np.fft.irfft(np.fft.rfft(white(n)) * f ** (-slope / 2), n)
    return x / np.std(x)
def filt(x, lo=None, hi=None, order=2):
    if lo and hi: s = butter(order, [lo, hi], 'band', fs=SR, output='sos')
    elif lo: s = butter(order, lo, 'high', fs=SR, output='sos')
    else: s = butter(order, hi, 'low', fs=SR, output='sos')
    return sosfilt(s, x)
def sweep_lp(x, cut):  # low pass whose edge moves: cut = array in Hz. Crossfades between fixed filters
    edges = np.geomspace(120, 16000, 22)
    bank = [filt(x, hi=e, order=3) for e in edges]
    p = np.clip(np.interp(np.log(cut), np.log(edges), np.arange(len(edges))), 0, len(edges) - 1.001)
    i = p.astype(int); f = p - i
    b = np.stack(bank)
    n = np.arange(len(x))
    return b[i, n] * (1 - f) + b[i + 1, n] * f
def tone(freq, phase=0.0, rough=.16):  # a deep push of air, not a clean note: pitch and strength shiver
    n = len(freq); j = filt(white(n), hi=55); j /= np.std(j); g = filt(white(n), hi=42); g /= np.std(g)
    return np.sin(2 * np.pi * np.cumsum(freq * (1 + rough * j)) / SR + phase) * np.clip(1 + rough * 1.8 * g, .2, 1.8)
def curve(t, *pts):  # smooth line through (time, value)
    x = np.interp(t, [p[0] for p in pts], [p[1] for p in pts])
    return x
def flicker(n, rate, depth, power=1.6):  # the way a flame flutters: slow noise, never regular
    m = 8 * SR
    e = np.abs(sosfiltfilt(butter(2, rate, 'low', fs=SR, output='sos'), white(n + 2 * SR))[SR:SR + n])
    e = (e / np.mean(e)) ** power
    e = np.minimum(e / np.mean(e), 3.2)
    return (1 - depth) + depth * e
def crackle(n, density, bright=1.0):  # density = array, snaps per second. Every snap has its own size, pitch and length
    out = np.zeros(n + SR // 4)
    hits = np.nonzero(rng.random(n) < density / SR)[0]
    for h in hits:
        L = int(SR * rng.uniform(.002, .014)); t = np.arange(L) / SR
        f = rng.uniform(900, 5200) * bright
        a = rng.pareto(2.6) * .35 + .12
        g = np.exp(-t * rng.uniform(300, 1100))
        out[h:h + L] += min(a, 1.6) * g * (.55 * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) + .6 * white(L))
    return filt(out[:n], lo=500)
def room(x, time, mix, dark=3200):  # the open air giving a little back
    n = int(time * SR); t = np.arange(n) / SR
    ir = white(n) * np.exp(-t * 6.9 / time) * np.clip(t / .012, 0, 1)
    ir = filt(filt(ir, hi=dark), lo=140); ir /= np.sqrt(np.sum(ir ** 2))
    y = np.concatenate([x, np.zeros(n)])
    return y + mix * fftconvolve(y, ir)[:len(y)]
def drive(x, k): return np.tanh(x * k) / np.tanh(k)
def fades(x, a, b):
    x = x.copy(); i, o = int(a * SR), int(b * SR)
    if i: x[:i] *= np.sin(np.linspace(0, np.pi / 2, i)) ** 2
    if o: x[-o:] *= np.cos(np.linspace(0, np.pi / 2, o)) ** 2
    return x
def save(name, x, peak=-1.0):
    x = filt(x - np.mean(x), lo=28)
    if name != 'fly':  # cut the silence behind it
        e = np.nonzero(np.abs(x) > np.max(np.abs(x)) * .0015)[0][-1]; x = fades(x[:e], 0, .06)
    x = x / np.max(np.abs(x)) * 10 ** (peak / 20)
    import wave
    p = os.path.join(here, name + '.wav')
    with wave.open(p, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767 + rng.uniform(-.5, .5, len(x))).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-c:a', 'libvorbis', '-q:a', '7', p[:-4] + '.ogg'], check=True)
    print(name, round(len(x) / SR, 3), 's')

def breath():  # 0.34 s of air drawn in, then it catches
    t = T(.62); n = len(t); C = .30
    air = sweep_lp(white(n), curve(t, (0, 500), (C, 4200), (C + .05, 2600), (.62, 500)))
    air = filt(air, lo=260) * curve(t, (0, 0), (.10, .20), (C - .02, .85), (C + .04, .35), (.62, 0)) ** 1.4
    air *= 1 + .25 * tone(np.full(n, 31.0)) * (t < C)
    catch = np.clip((t - C) / .012, 0, 1) * np.exp(-np.maximum(t - C, 0) * 11)
    low = tone(curve(t, (0, 70), (C, 78), (C + .07, 118), (.62, 62))) * catch
    fire = filt(colored(n, 1.2), lo=140, hi=2600) * catch * flicker(n, 26, .5)
    x = air * 1.0 + low * .34 + fire * .95 + crackle(n, curve(t, (0, 0), (C, 10), (C + .05, 120), (.62, 20))) * .5
    return fades(drive(x, 1.1), .01, .12)

def launch():  # the ball leaves: a deep push, then fire tearing away
    t = T(1.25); n = len(t)
    push = tone(curve(t, (0, 165), (.05, 104), (.22, 58), (1.25, 40))) * np.clip(t / .006, 0, 1) * np.exp(-t * 6.2)
    push = drive(push, 1.8)
    rush = sweep_lp(colored(n, .7), curve(t, (0, 2200), (.05, 7500), (.30, 2600), (1.25, 420)))
    rush *= np.clip(t / .022, 0, 1) * (.75 * np.exp(-t * 5.0) + .25 * np.exp(-t * 2.4)) * flicker(n, 24, .55)
    roar = filt(colored(n, 1.6), lo=70, hi=700) * np.clip(t / .03, 0, 1) * np.exp(-t * 3.6) * flicker(n, 17, .6)
    x = push * .62 + rush * 1.0 + roar * .95 + crackle(n, 95 * np.exp(-t * 2.2)) * .5
    return fades(room(drive(x, 1.15), .55, .16), .001, .35)

def fly():  # 2.4 s that joins up with itself: the ball's own roar
    L, X = 2.4, .5; n = int((L + X) * SR)
    body = filt(colored(n, 1.5), lo=65, hi=620) * flicker(n, 15, .42, 1.3)
    tongue = filt(colored(n, .9), lo=420, hi=3400) * flicker(n, 22, .6, 1.5)
    hiss = filt(white(n), lo=3500, hi=9500) * flicker(n, 12, .5) * .10
    x = body * .85 + tongue * .42 + hiss + crackle(n, np.full(n, 34.0)) * .42
    x = drive(x * .55, 1.3)
    m, k = int(L * SR), int(X * SR)
    out = x[:m].copy(); w = np.linspace(0, np.pi / 2, k)
    out[:k] = x[:k] * np.sin(w) + x[m:m + k] * np.cos(w)
    return out

def hit():  # crack, boom, a body of fire, and the shreds that burn out until 1.43 s
    t = T(2.0); n = len(t)
    crack = filt(white(n), lo=900) * np.exp(-t * 95) + .5 * filt(white(n), lo=250, hi=2400) * np.exp(-t * 38)
    boom = tone(curve(t, (0, 150), (.035, 88), (.16, 50), (.5, 36), (2, 32))) * np.clip(t / .003, 0, 1) * np.exp(-t * 4.6)
    boom += .45 * tone(curve(t, (0, 230), (.05, 122), (.25, 71), (2, 60)), .7) * np.clip(t / .004, 0, 1) * np.exp(-t * 7.5)
    boom = drive(boom, 2.4)
    blast = sweep_lp(colored(n, .8), curve(t, (0, 9000), (.08, 5200), (.35, 1900), (.9, 900), (2, 380)))
    blast *= np.clip(t / .004, 0, 1) * (.8 * np.exp(-t * 6.5) + .32 * np.exp(-t * 2.3)) * flicker(n, 18, .3, 1.2)
    burn = filt(colored(n, 1.0), lo=180, hi=2100) * curve(t, (0, 0), (.12, .5), (.45, .62), (.85, .42), (1.2, .16), (1.45, .03), (1.6, 0), (2, 0)) * flicker(n, 15, .6, 1.3)
    bits = crackle(n, curve(t, (0, 60), (.2, 170), (.8, 120), (1.2, 45), (1.45, 10), (2, 0)))
    x = crack * .75 + boom * 1.05 + blast * .75 + burn * .60 + bits * curve(t, (0, .5), (.8, .5), (1.45, .22), (2, .1))
    return fades(room(drive(x, 1.35), .9, .20, 2400), 0, .7)

for name, f in dict(**{'in': breath}, go=launch, fly=fly, hit=hit).items(): save(name, f())
