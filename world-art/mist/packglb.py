"""Packs single-mesh GLB files into one upload. python packglb.py <out.glb> <in.glb> ..."""
import sys, json, struct, os
out = dict(asset=dict(version='2.0'), scene=0, scenes=[dict(nodes=[])], nodes=[], meshes=[], accessors=[], bufferViews=[], buffers=[]); buf = b''
for f in sys.argv[2:]:
    r = open(f, 'rb').read(); n = struct.unpack('<I', r[12:16])[0]; j = json.loads(r[20:20 + n]); b = r[28 + n:]; nm = os.path.basename(f)[:-4]
    while len(buf) % 4: buf += b'\0'
    o = len(buf); buf += b; bv = len(out['bufferViews']); ac = len(out['accessors'])
    for v in j['bufferViews']: v = dict(v); v['buffer'] = 0; v['byteOffset'] = v.get('byteOffset', 0) + o; out['bufferViews'].append(v)
    for a in j['accessors']: a = dict(a); a['bufferView'] += bv; out['accessors'].append(a)
    assert len(j['nodes']) == 1 and len(j['meshes']) == 1; m = j['meshes'][0]; P = []
    for p in m['primitives']: P.append(dict(attributes={k: v + ac for k, v in p['attributes'].items()}, indices=p['indices'] + ac))
    out['meshes'].append(dict(name=nm, primitives=P)); out['scenes'][0]['nodes'].append(len(out['nodes'])); out['nodes'].append(dict(name=nm, mesh=len(out['meshes']) - 1)); assert not any(k in j['nodes'][0] for k in ('translation', 'rotation', 'scale')), nm
while len(buf) % 4: buf += b'\0'
out['buffers'] = [dict(byteLength=len(buf))]; s = json.dumps(out).encode(); s += b' ' * (-len(s) % 4)
open(sys.argv[1], 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(s) + len(buf)) + struct.pack('<I', len(s)) + b'JSON' + s + struct.pack('<I', len(buf)) + b'BIN\0' + buf); print(len(out['nodes']), 'meshes', len(buf) // 1024, 'kB')
