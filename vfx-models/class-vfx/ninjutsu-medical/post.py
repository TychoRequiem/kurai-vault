"""EXR -> graded PNG (bloom, soft highlight shoulder), plus contact sheets and video.
post.py <dir> [sheet cols] | post.py <dir> video <out.mp4> <fps>"""
import os, sys, glob
os.environ['OPENCV_IO_ENABLE_OPENEXR'] = '1'
import cv2, numpy as np
def grade(im):
    h, w = im.shape[:2]; k = h / 720; im = np.nan_to_num(np.maximum(im, 0)); im = np.minimum(im, 12)
    lum = im.max(2, keepdims=True); b = im * np.clip((lum - 0.75) / 1.2, 0, 1); out = im.copy()
    for s, a in ((4, .10), (11, .075), (30, .05), (80, .028)):
        q = max(1, int(s * k / 4)); sm = cv2.resize(b, (max(1, w // q), max(1, h // q)), interpolation=cv2.INTER_AREA)
        out += a * cv2.resize(cv2.GaussianBlur(sm, (0, 0), s * k / q), (w, h), interpolation=cv2.INTER_LINEAR)
    y = out.max(2, keepdims=True) + 1e-6
    white = np.clip((y - 1.0) / 5.0, 0, 1) ** 0.8; out = out * (1 - white * .55) + y * white * .55      # hot goes white
    out = np.where(out < .55, out, .55 + .45 * (1 - np.exp(-(out - .55) / .45)))
    yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)); out *= (1 - .20 * np.clip(r - .45, 0, 1) ** 1.5)[..., None]
    s = np.where(out <= .0031308, out * 12.92, 1.055 * np.maximum(out, 1e-9) ** (1 / 2.4) - .055)
    return s
def png(p, dith=True):
    im = grade(cv2.imread(p, cv2.IMREAD_UNCHANGED)[..., :3].astype(np.float32)) * 255
    im += (np.random.RandomState(1).rand(*im.shape[:2], 1) - .5)
    return np.clip(im + .5, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    d = sys.argv[1]; fs = sorted(glob.glob(os.path.join(d, '*.hdr')))
    if len(sys.argv) > 2 and sys.argv[2] == 'video':
        import subprocess
        h, w = png(fs[0]).shape[:2]
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', sys.argv[4], '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'slow', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sys.argv[3]], stdin=subprocess.PIPE)
        for f in fs: p.stdin.write(png(f).tobytes())
        p.stdin.close(); print(p.wait(), len(fs))
    else:
        c = int(sys.argv[2]) if len(sys.argv) > 2 else 3; W = int(sys.argv[3]) if len(sys.argv) > 3 else 640; ims = []
        for f in fs:
            i = png(f); i = cv2.resize(i, (W, W * 9 // 16), interpolation=cv2.INTER_AREA); cv2.putText(i, os.path.basename(f)[:4], (6, 16), 0, .45, (200, 200, 200), 1, cv2.LINE_AA); ims.append(i)
        while len(ims) % c: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(d.rstrip('/\\') + '.jpg', np.vstack([np.hstack(ims[i:i + c]) for i in range(0, len(ims), c)]), [1, 92])
