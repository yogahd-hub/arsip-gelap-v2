"""Meringkas animasi Mesh2Motion (CC0) menjadi gerak.npz untuk pose.py. Hanya perlu dijalankan ulang kalau menambah gerakan.
1) git clone --depth 1 https://github.com/Mesh2Motion/mesh2motion-app
2) npm i @gltf-transform/core @gltf-transform/extensions meshoptimizer; node buka_gerak.mjs <repo>/static/assets/human/animations/   -> folder an/
3) python3 blender3d/buat_gerak.py an
Isi: putaran dunia tiap tulang TERHADAP pose diam sumber (30 fps, int16), geseran panggul, dan arah tulang diam sumber. Tidak terikat bentuk badan tokoh."""
import sys, os, json, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); FPS = 30
T = ['pelvis', 'spine_01', 'spine_02', 'spine_03', 'neck_01', 'head'] + [f'{a}_{k}' for k in 'lr' for a in ('clavicle', 'upperarm', 'lowerarm', 'hand', 'thigh', 'calf', 'foot', 'ball')]
UJ = {'upperarm': 'lowerarm', 'lowerarm': 'hand', 'hand': 'middle_01', 'thigh': 'calf', 'calf': 'foot'}   # tulang yang arahnya disamakan dengan sumber
# nama: (ulang?, tumpuan) ; tumpuan: kaki = kaki menapak lantai, badan = berbaring/duduk di lantai/merangkak, kursi = panggul di dudukan
P = {'walk': (1, 'kaki'), 'walk-cautious': (1, 'kaki'), 'walk-stealth': (1, 'kaki'), 'walk-backwards': (1, 'kaki'), 'walk-relaxed': (1, 'kaki'), 'walk-carry': (1, 'kaki'), 'walk-female': (1, 'kaki'), 'walk-injured': (1, 'kaki'), 'texting-walk': (1, 'kaki'), 'zombie-walk': (1, 'kaki'),
     'jog': (1, 'kaki'), 'run-stealth': (1, 'kaki'), 'sprint': (1, 'kaki'), 'crouch-idle': (1, 'kaki'), 'crouch-walk': (1, 'kaki'), 'crawl': (1, 'badan'),
     'idle-subtle': (1, 'kaki'), 'idle-listening': (1, 'kaki'), 'idle-lantern': (1, 'kaki'), 'idle-torch': (1, 'kaki'), 'idle-talking': (1, 'kaki'), 'idle-talkingphone': (1, 'kaki'), 'shiver': (1, 'kaki'), 'levitate-idle': (1, 'melayang'), 'zombie-idle': (1, 'kaki'),
     'knock': (0, 'kaki'), 'open-door': (0, 'kaki'), 'interact': (0, 'kaki'), 'pick-up': (0, 'kaki'), 'pickup-table': (0, 'kaki'), 'push': (1, 'kaki'), 'help-two-arms': (0, 'kaki'), 'kneel': (0, 'kaki'), 'dodge-back': (0, 'kaki'),
     'turn-left-90': (0, 'kaki'), 'turn-right-90': (0, 'kaki'), 'turn-left-180': (0, 'kaki'),
     'sitting-enter': (0, 'kursi'), 'sitting-idle': (1, 'kursi'), 'sitting-exit': (0, 'kursi'), 'sit-ground-idle': (1, 'badan'), 'sit-ground-crying': (1, 'badan'), 'sleeping': (1, 'badan'), 'laytoidle': (0, 'badan')}
def kali(a, b):   # w x y z
    a, b = np.broadcast_arrays(a, b); w, x, y, z = np.moveaxis(a, -1, 0); W, X, Y, Z = np.moveaxis(b, -1, 0); return np.stack([w * W - x * X - y * Y - z * Z, w * X + x * W + y * Z - z * Y, w * Y - x * Z + y * W + z * X, w * Z + x * Y - y * X + z * W], -1)
def konj(a): return a * [1, -1, -1, -1]
def putar(q, v): v = np.broadcast_to(v, q.shape[:-1] + (3,)); u = q[..., 1:]; t = 2 * np.cross(u, v); return v + q[..., :1] * t + np.cross(u, t)
def ambil(tk, o, t, q):
    i = np.clip(np.searchsorted(tk, t, 'right') - 1, 0, max(0, len(tk) - 2)); j = np.minimum(i + 1, len(tk) - 1); w = np.clip((t - tk[i]) / np.maximum(tk[j] - tk[i], 1e-9), 0, 1)[:, None]; a, b = o[i], o[j]
    if q: b = b * np.where((a * b).sum(1) < 0, -1, 1)[:, None]
    r = a * (1 - w) + b * w; return r / np.linalg.norm(r, axis=1)[:, None] if q else r
def dunia(N, an, t):
    n = len(t); C = {(c['b'], c['p']): c for c in an['c']} if an else {}; W = {}
    def h(b):
        if b in W: return W[b]
        d = N[b]; tr = np.tile(np.array(d['t'], float), (n, 1)); r = np.tile(np.roll(np.array(d['r'], float), 1), (n, 1)); sk = np.array(d['s'], float)
        for p in ('rotation', 'translation'):
            c = C.get((b, p))
            if c:
                assert c['i'] in ('LINEAR', 'STEP'), c['i']; k = 4 if p == 'rotation' else 3; o = np.array(c['o'], float).reshape(-1, k)
                if c['k']: o = np.maximum(o / {5120: 127, 5122: 32767, 5121: 255, 5123: 65535}[c['y']], -1)
                if k == 4: r = ambil(np.array(c['t']), np.roll(o, 1, 1), t, 1)
                else: tr = ambil(np.array(c['t']), o, t, 0)
        if d['p'] is None: W[b] = (tr, r, sk)
        else: a, q, s = h(d['p']); W[b] = (a + putar(q, tr * s), kali(q, r), s * sk)
        return W[b]
    for b in N: h(b)
    return W
yz = lambda v: np.stack([v[..., 0], -v[..., 2], v[..., 1]], -1)   # glTF (Y atas) -> Blender (Z atas)
if __name__ == '__main__':
    out = {}; info = {}; A = sys.argv[1]
    for nm, (u, tp) in P.items():
        d = json.load(open(f'{A}/{nm}.json')); N = d['nodes']; an = max(d['A'], key=lambda a: len(a['c'])); L = max(c['t'][-1] for c in an['c']); n = max(2, round(L * FPS) + 1); W0 = dunia(N, None, np.zeros(1)); W = dunia(N, an, np.linspace(0, L, n)); Q = []
        for b in T:
            q = kali(W[b][1], konj(W0[b][1])); q = np.concatenate([q[:, :1], yz(q[:, 1:])], 1); s = np.cumprod(np.r_[1, np.where((q[1:] * q[:-1]).sum(1) < 0, -1, 1)]); Q.append(q * s[:, None])
        g = yz(W['pelvis'][0] - W0['pelvis'][0]); hp = yz(W0['pelvis'][0])[0]; f = {b: yz(W[b][0]) for b in ('foot_l', 'foot_r', 'ball_l', 'ball_r')}; f0 = {b: yz(W0[b][0])[0] for b in f}
        X = []   # tinggi telapak sebenarnya (tumit, pangkal jari, ujung jari), bukan tinggi pergelangan
        for k in 'lr': qa, qb = (np.concatenate([q[:, :1], yz(q[:, 1:])], 1) for q in (kali(W[f'{c}_{k}'][1], konj(W0[f'{c}_{k}'][1])) for c in ('foot', 'ball'))); h = f0[f'foot_{k}'][2]; X += [f[f'foot_{k}'] + putar(qa, np.array([0, .065, -h])), f[f'ball_{k}'] + putar(qb, np.array([0, 0, -f0[f'ball_{k}'][2]])), f[f'ball_{k}'] + putar(qb, np.array([0, -.07, -f0[f'ball_{k}'][2]]))]
        kk = np.stack([np.min([x[:, 2] for x in X[i:i + 3]], 0) for i in (0, 3)], 1); naik = kk.min(1); out[nm + '/k'] = ((kk - kk.min(1, keepdims=True)) / hp[2]).astype(np.float32)   # kaki mana yang menapak menurut sumber
        out[nm + '/q'] = np.round(np.stack(Q, 1) * 32767).astype(np.int16); out[nm + '/g'] = (g / hp[2]).astype(np.float32); out[nm + '/n'] = (naik / hp[2]).astype(np.float32); info[nm] = dict(ulang=u, tumpu=tp, detik=round(L, 3))
        sb = {b: yz(W0[b][0])[0] for b in W0}
    ar = {}
    for a, c in UJ.items():
        for k in 'lr': v = sb[f'{c}_{k}'] - sb[f'{a}_{k}']; ar[f'{a}_{k}'] = (v / np.linalg.norm(v)).round(5).tolist()
    out['info'] = np.frombuffer(json.dumps(dict(fps=FPS, tulang=T, arah=ar, gerak=info, sumber='Mesh2Motion, CC0 1.0, https://github.com/Mesh2Motion/mesh2motion-app 342da14')).encode(), np.uint8)
    np.savez_compressed(D + '/gerak.npz', **out); print(len(P), 'gerakan', round(os.path.getsize(D + '/gerak.npz') / 1e3), 'KB'); print(ar)
