"""Several exports/previews in ONE Blender run (one slot in the queue). Jobs in batch.json: [[script.py, [args]], ...]. A failed job does not stop the rest."""
import sys, os, json, runpy, traceback, gc, time
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
for f, a in json.load(open(D + '/' + (sys.argv[-1] if sys.argv[-1].endswith('.json') else 'batch.json'))):
    for m in ('sand', 'sand2', 'sand3', 'sand4', 'sand5', 'sand6', 'sand7', 'finish'): sys.modules.pop(m, None)
    sys.argv = sys.argv[:1] + ['--'] + a; os.environ['CAM'] = '0,-52,12,0,-10,8'; t = time.time()
    try: runpy.run_path(f'{D}/{f}', run_name='__main__'); print('JOB ok', f, a[:2], round(time.time() - t), 's', flush=True)
    except BaseException: traceback.print_exc(file=sys.stdout); print('JOB FAILED', f, a[:2], flush=True)
    gc.collect()
