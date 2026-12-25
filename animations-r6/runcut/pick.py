"""python pick.py OUTDIR a.mkv [b.mkv]   screen recordings of film2.luau -> one picture per numbered frame (13 bits at the bottom of the viewport)"""
import sys, os, cv2
cv2.setNumThreads(2)
DX = int(os.environ.get('PICKDX', 0))      # viewport centre minus 959 (side panels of Studio open: -243)
out = sys.argv[1]; os.makedirs(out, exist_ok=True); last = -1; got = set()
for src in sys.argv[2:]:
    cap = cv2.VideoCapture(src)
    while True:
        ok, f = cap.read()
        if not ok: break
        n = 0; good = f[930:952, 1420 + DX:1442 + DX].mean() > 200
        for q in range(12):
            x = int(488 + DX + q * 78.6); v = f[930:952, x - 12:x + 12].mean()
            if v > 200: n |= 1 << q
            elif v > 60: good = False
        if good and n and n != last:
            cv2.imwrite(f'{out}/{n:04d}.jpg', f[197:913, 480 + DX:1440 + DX], [cv2.IMWRITE_JPEG_QUALITY, 93]); got.add(n); last = n
N = max(got); miss = [i for i in range(1, N + 1) if i not in got]; print(len(got), 'of', N, 'missing', len(miss), miss[:40])
