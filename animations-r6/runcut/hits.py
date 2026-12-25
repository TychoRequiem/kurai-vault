"""python hits.py FRAMEDIR OUT.jpg BASE [BASE2]   sheet around the five hits: BASE = first frame number - 1 of a combo shot; two bases = rows alternate old / new"""
import sys, os, cv2, numpy as np
d, out, bases = sys.argv[1], sys.argv[2], list(map(int, sys.argv[3:])); rows = []; OFF = (-7, -4, -2, 0, 2, 5, 12)
def get(n):
    for k in (0, 1, -1):
        p = f'{d}/{n + k:04d}.jpg'
        if os.path.exists(p): return cv2.imread(p)
for h in range(5):
    for b in bases:
        c = b + 1 + round((.25 + .47 * h + .2) * 60); row = []
        for o in OFF:
            im = cv2.resize(get(c + o)[60:640, 130:830], (286, 237), interpolation=cv2.INTER_AREA); cv2.putText(im, f'hit {h + 1} {o:+d}' + ('' if len(bases) < 2 else ' old' if b == bases[0] else ' new'), (6, 18), 0, .5, (255, 255, 255), 1, cv2.LINE_AA); row.append(im)
        rows.append(np.hstack(row))
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 90])
