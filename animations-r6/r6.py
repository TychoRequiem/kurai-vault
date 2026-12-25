"""R6 joint maths and .rbxmx read/write. Roblox axes: +X right, +Y up, -Z forward.
part1 = part0 * C0 * Transform * C1^-1   (Transform = Pose.CFrame in the file)
A transform is (R 3x3, p 3)."""
import numpy as np, xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

_ROOT = [[-1, 0, 0], [0, 0, 1], [0, 1, 0]]
_R = [[0, 0, 1], [0, 1, 0], [-1, 0, 0]]
_L = [[0, 0, -1], [0, 1, 0], [1, 0, 0]]
# joint: (part0, part1, C0 pos, C1 pos, rotation shared by C0 and C1) - the stock R6 values
JOINTS = {
    'RootJoint':      ('HumanoidRootPart', 'Torso', (0, 0, 0), (0, 0, 0), _ROOT),
    'Neck':           ('Torso', 'Head', (0, 1, 0), (0, -.5, 0), _ROOT),
    'Right Shoulder': ('Torso', 'Right Arm', (1, .5, 0), (-.5, .5, 0), _R),
    'Left Shoulder':  ('Torso', 'Left Arm', (-1, .5, 0), (.5, .5, 0), _L),
    'Right Hip':      ('Torso', 'Right Leg', (1, -1, 0), (.5, 1, 0), _R),
    'Left Hip':       ('Torso', 'Left Leg', (-1, -1, 0), (-.5, 1, 0), _L),
}
PARTS = [j[1] for j in JOINTS.values()]
# the game holds every weapon on an extra part in the fist (StarterCharacter.Grip / LeftGrip); identity = blade straight forward (-Z), edge down (-Y).
# Weapon clips must key it: a run or idle underneath may hold it turned, and that shows through a clip that leaves it out.
_I = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
GRIP = .7      # KuraiGrip 2026-12-22: the handle runs through the middle of the fist (was 1.0 = on the end face of the arm)
JOINTS['Grip'] = ('Right Arm', 'Grip', (0, -GRIP, 0), (0, 0, 0), _I); JOINTS['LeftGrip'] = ('Left Arm', 'LeftGrip', (0, -GRIP, 0), (0, 0, 0), _I)
HELD = {'Right Arm': 'Grip', 'Left Arm': 'LeftGrip'}
BY_PART = {j[1]: k for k, j in JOINTS.items()}
SIZE = {'Torso': (2, 2, 1), 'Head': (1.2, 1.2, 1.2), 'Right Arm': (1, 2, 1), 'Left Arm': (1, 2, 1),
        'Right Leg': (1, 2, 1), 'Left Leg': (1, 2, 1)}
HRP_Y = 3.0                       # HumanoidRootPart centre above the ground when standing
PRIORITY = {'Idle': 0, 'Movement': 1, 'Action': 2, 'Action2': 3, 'Action3': 4, 'Action4': 5, 'Core': 1000}
STYLE = {'Linear': 0, 'Constant': 1}
I3 = np.eye(3)


def mul(a, b): return a[0] @ b[0], a[0] @ b[1] + a[1]
def inv(a): return a[0].T, -a[0].T @ a[1]
def _c(joint, i): j = JOINTS[joint]; return np.array(j[4], float), np.array(j[2 + i], float)
C0 = {k: _c(k, 0) for k in JOINTS}
C1 = {k: _c(k, 1) for k in JOINTS}


def rx(d): a = np.radians(d); c, s = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(d): a = np.radians(d); c, s = np.cos(a), np.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rz(d): a = np.radians(d); c, s = np.cos(a), np.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def q_of(R):
    """matrix -> quaternion (w,x,y,z)"""
    m = R; t = np.trace(m)
    if t > 0:
        s = np.sqrt(t + 1) * 2; q = [s / 4, (m[2, 1] - m[1, 2]) / s, (m[0, 2] - m[2, 0]) / s, (m[1, 0] - m[0, 1]) / s]
    else:
        i = int(np.argmax(np.diag(m))); j, k = (i + 1) % 3, (i + 2) % 3
        s = np.sqrt(max(1e-12, m[i, i] - m[j, j] - m[k, k] + 1)) * 2
        q = [0] * 4; q[0] = (m[k, j] - m[j, k]) / s; q[i + 1] = s / 4
        q[j + 1] = (m[j, i] + m[i, j]) / s; q[k + 1] = (m[k, i] + m[i, k]) / s
    q = np.array(q); return q / np.linalg.norm(q)


def m_of(q):
    w, x, y, z = q / np.linalg.norm(q)
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                     [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def slerp(a, b, u):
    d = float(a @ b)
    if d < 0: b, d = -b, -d
    if d > .9995:
        q = a + (b - a) * u; return q / np.linalg.norm(q)
    th = np.arccos(d); return (np.sin((1 - u) * th) * a + np.sin(u * th) * b) / np.sin(th)


def lerp(a, b, u): return m_of(slerp(q_of(a[0]), q_of(b[0]), u)), a[1] + (b[1] - a[1]) * u
def angle(A, B): return np.degrees(np.arccos(np.clip((np.trace(A.T @ B) - 1) / 2, -1, 1)))


def fk(pose, root=(I3, np.array([0, HRP_Y, 0.]))):
    """pose {joint: Transform} -> {part: world CFrame}. Missing joints = identity."""
    w = {'HumanoidRootPart': root}
    for k, (p0, p1, *_r) in JOINTS.items():
        w[p1] = mul(mul(mul(w[p0], C0[k]), pose.get(k, (I3, np.zeros(3)))), inv(C1[k]))
    return w


def transform_for(joint, part0, part1):
    """Transform that puts part1 where we want it, given part0."""
    return mul(mul(inv(mul(part0, C0[joint])), part1), C1[joint])


# ---------------------------------------------------------------- .rbxmx
def write_rbxmx(path, name, frames, loop, priority):
    """frames: [(time, {joint: (R, p)}, [marker names], easing)]. Joints that are absent get Weight 0
    (kept only for the hierarchy), so whatever plays underneath shows through."""
    n = [0]; out = ['<roblox version="4">']
    def item(cls, props):
        n[0] += 1; out.append(f'<Item class="{cls}" referent="RBX{n[0]}"><Properties>{props}</Properties>')
    s = lambda k, v: f'<string name="{k}">{escape(v)}</string>'
    item('KeyframeSequence', s('Name', name) + f'<bool name="Loop">{str(loop).lower()}</bool><token name="Priority">{PRIORITY[priority]}</token><float name="AuthoredHipHeight">0</float>')
    f = lambda v: f'{v:.5f}'.rstrip('0').rstrip('.') if abs(v) > 5e-6 else '0'
    def pose(part, tr, easing):
        on = tr is not None; R, p = tr if on else (I3, np.zeros(3))
        cf = ''.join(f'<{a}>{f(v)}</{a}>' for a, v in zip('XYZ', p)) + \
             ''.join(f'<R{i}{j}>{f(R[i, j])}</R{i}{j}>' for i in range(3) for j in range(3))
        item('Pose', s('Name', part) + f'<CoordinateFrame name="CFrame">{cf}</CoordinateFrame><token name="EasingDirection">0</token>'
             f'<token name="EasingStyle">{STYLE[easing]}</token><float name="Weight">{int(on)}</float>')
    for t, joints, marks, easing in frames:
        item('Keyframe', s('Name', 'Keyframe') + f'<float name="Time">{t:.6f}</float>')
        pose('HumanoidRootPart', None, easing); pose('Torso', joints.get('RootJoint'), easing)
        for part in PARTS[1:]:
            if BY_PART[part] in joints:
                pose(part, joints[BY_PART[part]], easing); g = HELD.get(part)
                if g in joints: pose(g, joints[g], easing); out.append('</Item>')
                out.append('</Item>')
        out.append('</Item></Item>')
        for m in marks: item('KeyframeMarker', s('Name', m) + s('Value', '')); out.append('</Item>')
        out.append('</Item>')
    out.append('</Item></roblox>')
    open(path, 'w', encoding='utf-8').write('\n'.join(out))


class Clip:
    """An animation as Roblox would play it, read back from the exported file."""
    def __init__(self, path):
        ks = ET.parse(path).getroot().find('Item'); P = lambda it: {c.get('name'): c for c in it.find('Properties')}
        p = P(ks); self.name = p['Name'].text; self.loop = p['Loop'].text == 'true'
        self.priority = [k for k, v in PRIORITY.items() if v == int(p['Priority'].text)][0]
        self.tracks = {}; self.marks = []; self.nkeys = 0
        def walk(it, t):
            q = P(it); part = q['Name'].text
            if part in BY_PART and float(q['Weight'].text) > 0:
                c = {e.tag: float(e.text) for e in q['CFrame']}
                R = np.array([[c[f'R{i}{j}'] for j in range(3)] for i in range(3)])
                self.tracks.setdefault(BY_PART[part], []).append((t, q_of(R), np.array([c['X'], c['Y'], c['Z']]), int(q['EasingStyle'].text)))
            for ch in it.findall('Item'): walk(ch, t)
        for kf in ks.findall('Item'):
            t = float(P(kf)['Time'].text); self.nkeys += 1
            for ch in kf.findall('Item'):
                if ch.get('class') == 'Pose': walk(ch, t)
                else: self.marks.append((t, P(ch)['Name'].text))
            self.length = t
        for tr in self.tracks.values(): tr.sort(key=lambda k: k[0])

    def pose(self, t):
        t = t % self.length if self.loop else min(max(t, 0), self.length); out = {}
        for j, tr in self.tracks.items():
            i = max(0, np.searchsorted([k[0] for k in tr], t, 'right') - 1); a = tr[i]
            if i + 1 >= len(tr) or a[3] == 1: out[j] = (m_of(a[1]), a[2]); continue
            b = tr[i + 1]; u = (t - a[0]) / (b[0] - a[0])
            out[j] = (m_of(slerp(a[1], b[1], u)), a[2] + (b[2] - a[2]) * u)
        return out
