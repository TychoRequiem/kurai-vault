import subprocess, sys, os
h = os.path.dirname(os.path.abspath(__file__)); s, out, cols, w = sys.argv[1:5]; rest = sys.argv[5:]
d = os.path.join(h, 'frames', out)
if os.path.isdir(d) and '--keep' not in rest: [os.remove(os.path.join(d, x)) for x in os.listdir(d) if x.endswith('.hdr')]
rest = [r for r in rest if r != '--keep']
log = open(os.path.join(h, 'frames', out + '.log'), 'w+', encoding='utf8', errors='replace')
subprocess.call([sys.executable, os.path.join(h, '..', '..', 'render-queue', 'gpu_run.py'), 'nin-med', r'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe', '--factory-startup', '-b', '--python', os.path.join(h, s), '--', '--out', out] + rest, stdout=log, stderr=log)
log.seek(0); t = [l.rstrip() for l in log if any(k in l for k in ('Error', 'File "', 'frames ', 'error', 'Traceback', 'Warning'))]
print('\n'.join(t[-14:]))
if cols != '0': subprocess.call([sys.executable, os.path.join(h, 'post.py'), d, cols, w])
