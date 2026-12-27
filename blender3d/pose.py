"""Gerakan badan siap pakai (Mesh2Motion, CC0) untuk semua tokoh Manusia. Data: gerak.npz, 44 gerakan.
from pose import gerak, jalan, laju, lepas, duduk_di, duduk_tepi, tinggi_duduk, DAFTAR
Alur tiap frame:  gerak(...) / jalan(...)  ->  kepala / letak / pegang / tunjuk (menimpa bagian yang perlu)  ->  ekspresi  ->  rambut
  gerak(n, 'idle-listening', t)                      gerakan di tempat; diulang otomatis kalau jenisnya berulang, berhenti di pose akhir kalau sekali jalan
  gerak(n, 'knock', t, mulai=.4, cepat=1.2)          mulai dari detik ke-.4, 1,2x lebih cepat
  gerak(n, 'idle-subtle', t, ke=('shiver', t2, q))   campur dua gerakan, q 0..1 (haluskan dengan ease)
  jalan(n, 'walk-cautious', dari, ke, t)             berjalan lurus di lantai: badan menghadap arah jalan, kaki tidak menggelincir. Kembalikan 0..1 (sudah sampai mana)
  jalan(..., detik=2.5)                              paksa tiba dalam 2,5 detik (irama langkah ikut menyesuaikan)
  jalan(..., mundur=1)                               untuk walk-backwards: badan tetap menghadap ke titik asal gerak
  duduk_di(n, 'sitting-idle', t, x, y, z, rz)        panggul di dudukan setinggi z; tinggi_duduk(n) = tinggi kursi yang membuat kakinya menapak
  duduk_tepi(n, 'sitting-idle', t, x, y, z, rz)      sama, untuk KURSI/BANGKU: (x, y) = pusat kursi; lutut otomatis lewat tepi depan, betis tidak menembus dudukan
  lepas(n)                                           WAJIB sebelum kembali ke n.diam()/n.langkah(): mengembalikan panggul, leher, dan kaki
Pilihan lain: lengan=derajat (jarak lengan dari badan, bawaan otomatis supaya tidak menembus baju), atas=0..1 (berapa banyak gerakan lengan dipakai)."""
import bpy, os, json, math, numpy as np
from mathutils import Quaternion, Vector
D = os.path.dirname(os.path.abspath(__file__)); Z = np.load(D + '/gerak.npz'); I = json.loads(bytes(Z['info'])); FPS = I['fps']; T = I['tulang']; NO = {b: i for i, b in enumerate(T)}; DAFTAR = I['gerak']
INDUK = {'pelvis': None, 'spine_01': 'pelvis', 'spine_02': 'spine_01', 'spine_03': 'spine_02', 'neck_01': 'spine_03', 'head': 'neck_01', **{f'{a}_{k}': (b if '_' in b or b == 'pelvis' else f'{b}_{k}') for k in 'lr' for a, b in (('clavicle', 'spine_03'), ('upperarm', 'clavicle'), ('lowerarm', 'upperarm'), ('hand', 'lowerarm'), ('thigh', 'pelvis'), ('calf', 'thigh'), ('foot', 'calf'), ('ball', 'foot'))}}
def _kali(a, b): a, b = np.broadcast_arrays(a, b); w, x, y, z = np.moveaxis(a, -1, 0); W, X, Y, Q = np.moveaxis(b, -1, 0); return np.stack([w * W - x * X - y * Y - z * Q, w * X + x * W + y * Q - z * Y, w * Y - x * Q + y * W + z * X, w * Q + x * Y - y * X + z * W], -1)
def _konj(a): return np.asarray(a) * [1, -1, -1, -1]
def _putar(q, v): sh = np.broadcast_shapes(q.shape[:-1], np.shape(v)[:-1]); v = np.broadcast_to(v, sh + (3,)); q = np.broadcast_to(q, sh + (4,)); u = q[..., 1:]; t = 2 * np.cross(u, v); return v + q[..., :1] * t + np.cross(u, t)
def _sumbu(ax, der): h = np.radians(np.asarray(der, float)) / 2; return np.concatenate([np.cos(h)[..., None], np.sin(h)[..., None] * np.array(ax, float)], -1)
def _antara(a, b):
    a = a / np.linalg.norm(a, axis=1)[:, None]; b = b / np.linalg.norm(b, axis=1)[:, None]; q = np.concatenate([1 + (a * b).sum(1)[:, None], np.cross(a, b)], 1); return q / np.linalg.norm(q, axis=1)[:, None]
LARI = ('jog', 'sprint', 'run-stealth', 'dodge-back')   # ada saat kedua kaki melayang
def napak(nm):
    """(frame, kaki kiri/kanan) True selama telapak benar-benar menapak menurut sumber, bukan saat melayang."""
    k = h = Z[nm + '/k']
    if nm in LARI: h = k + (Z[nm + '/n'] - np.percentile(Z[nm + '/n'], 10)).clip(0)[:, None]
    return h < np.minimum(.016, .12 * k.max(0))
class _Klip:
    """Satu gerakan yang sudah disesuaikan dengan badan satu tokoh. Dihitung sekali (sekitar 0,02 detik), lalu tinggal dibaca."""
    def __init__(s, n, nm, lengan):
        i = DAFTAR[nm]; s.info = i; G = n.gerak_siap; q = Z[nm + '/q'].astype(float) / 32767; q /= np.linalg.norm(q, axis=2, keepdims=True); s.N = len(q); s.W = {b: _kali(q[:, NO[b]], G['sw'].get(b, G['satu'])) for b in T}; s.H = G['h']
        s.g = Z[nm + '/g'] * G['h']; s.naik = np.maximum(0, Z[nm + '/n'] - Z[nm + '/n'].min()) * G['h'] * .45 if i['tumpu'] == 'kaki' and nm in LARI else np.zeros(s.N)
        for k, sg in (('l', 1), ('r', -1)):   # jauhkan lengan dari badan & baju: sudut tetap sepanjang klip supaya tidak bergetar
            if lengan is None:
                for a in range(0, 25, 3):
                    if s._masuk(n, k, a * sg) < .004: break
                else: a = 9
            else: a = lengan
            if a: r = _sumbu((0, 1, 0), -a * sg); r = _kali(_kali(s.W['spine_03'], r), _konj(s.W['spine_03'])); [s.W.__setitem__(b, _kali(r, s.W[b])) for b in (f'upperarm_{k}', f'lowerarm_{k}', f'hand_{k}')]
            s.__dict__['lengan_' + k] = a
        s.nm = nm; s.P = s._maju(n); s._lokal(n); s._tumpu(n); s._kunci(n)
    def _lokal(s, n):
        R = n.gerak_siap['rest']; s.B = np.zeros((s.N, len(T), 4))
        for b in T:   # putaran dunia -> putaran lokal tulang
            p = INDUK[b]; d = s.W[b] if p is None else _kali(_konj(s.W[p]), s.W[b]); s.B[:, NO[b]] = _kali(_kali(_konj(R[b]), d), R[b])
        c = np.cumprod(np.concatenate([np.ones((1, len(T))), np.where((s.B[1:] * s.B[:-1]).sum(2) < 0, -1, 1)]), 0); s.B *= c[..., None]
    def _maju(s, n):
        K = n.gerak_siap['kepala']; P = {'pelvis': K['pelvis'] + s.g}
        for b in T[1:]: p = INDUK[b]; P[b] = P[p] + _putar(s.W[p], K[b] - K[p])
        return P
    def _masuk(s, n, k, a):
        P = s._maju(n); r = _kali(_kali(s.W['spine_03'], _sumbu((0, 1, 0), -a)), _konj(s.W['spine_03'])); u = P['upperarm_' + k]; e = u + _putar(r, P['lowerarm_' + k] - u); w = u + _putar(r, P['hand_' + k] - u); A, B = P['pelvis'], P['neck_01']; d = B - A; m = 0; S = n.S
        for p, jr in ((e, .185), (e * .67 + w * .33, .19), (e * .33 + w * .67, .185), (w, .16)): t = np.clip(((p - A) * d).sum(1) / (d * d).sum(1), 0, 1)[:, None]; m = max(m, np.percentile(jr * S - np.linalg.norm(p - A - d * t, axis=1), 90))
        return m
    def _tumpu(s, n):
        """Titik telapak -> tinggi panggul supaya menapak, dan jarak tempuh dari kaki yang sedang menapak."""
        X = [s.P[b][:, None] + _putar(s.W[b][:, None], v[None] - n.gerak_siap['kepala'][b]) for b, v in n.gerak_siap['telapak'].items()]
        if s.info['tumpu'] == 'badan': X += [s.P[f'{b}_{k}'][:, None] for k in 'lr' for b in ('calf', 'hand')]   # merangkak: lutut dan tangan yang menapak
        kaki = np.concatenate([np.full(len(v), 0 if b.endswith('l') else 1) for b, v in n.gerak_siap['telapak'].items()]); X = np.concatenate(X, 1); s.rendah = X[..., 2].min(1); s.zk = -s.rendah + s.naik; dt = np.diff(X, axis=0); z = X[..., 2]
        if s.info['tumpu'] == 'kaki':   # kaki penopang dipilih dari sumber, titik telapaknya dari tokoh: ujung kaki yang terseret tidak ikut dihitung
            K = Z[s.nm + '/k'] * s.H; z = z.copy(); [z.__setitem__((slice(None), kaki == q), z[:, kaki == q] - z[:, kaki == q].min(1, keepdims=True) + 1.5 * K[:, q:q + 1]) for q in (0, 1)]
        w = np.exp(-(z - z.min(1, keepdims=True)) / .008); w = (w[1:] * w[:-1]); w /= w.sum(1, keepdims=True); s.X, s.kaki = X, kaki; v = -(dt * w[..., None]).sum(1)[:, :2]; s.arah = -1 if v[:, 1].mean() > 0 else 1; s.v = v
        s.tempuh = np.r_[0, np.cumsum(-v[:, 1])]; j = s.tempuh[-1]; s.jarak = abs(j); s.tempuh = np.maximum.accumulate(s.tempuh * (1 if j > 0 else -1)); s.samping = np.r_[0, np.cumsum(v[:, 0] - v[:, 0].mean())]
        if s.info['tumpu'] in ('badan', 'kursi', 'melayang'): s.zk = np.zeros(s.N)
    def _kunci(s, n):
        """Pengunci telapak: selama kaki menapak, sisa geseran dihapus dengan membetulkan paha dan betis (IK dua tulang), telapaknya tidak diputar."""
        if not (s.info['ulang'] and s.info['tumpu'] == 'kaki' and s.jarak > .15 and s.nm != 'push'): return
        dy = -np.diff(s.tempuh) * s.arah; NP = napak(s.nm); M = s.N - 1; s.koreksi = 0
        for q, k in enumerate('lr'):
            X = s.X[:, s.kaki == q]; z = X[..., 2] - X[..., 2].min(1, keepdims=True); w = np.exp(-z / .006); w = w[1:] * w[:-1]; w /= w.sum(1, keepdims=True); v = (np.diff(X, axis=0) * w[..., None]).sum(1)[:, :2]; v[:, 1] += dy; m = NP[:-1, q] & NP[1:, q]
            V = np.tile(v, (3, 1)); G = np.r_[np.tile(m, 3), False]; F = []; C = []; i = 0
            while i < 3 * M:
                if not G[i]: i += 1; continue
                j = i
                while G[j]: j += 1
                c = np.concatenate([np.zeros((1, 2)), -np.cumsum(V[i:j], 0)]); F += range(i, j + 1); C.append(c - c.mean(0)); i = j + 1
            if not F: continue
            C = np.concatenate(C); d = np.stack([np.interp(np.arange(M, 2 * M + 1), F, C[:, a]) for a in (0, 1)] + [np.zeros(M + 1)], 1); d *= np.minimum(1, .16 * n.S / np.maximum(np.linalg.norm(d, axis=1), 1e-9))[:, None]; s.koreksi = max(s.koreksi, float(np.linalg.norm(d, axis=1).max()))
            a, b, c = s.P['thigh_' + k], s.P['calf_' + k], s.P['foot_' + k]; u, l = b - a, c - b; l1, l2 = np.linalg.norm(u, axis=1), np.linalg.norm(l, axis=1); e = c + d - a; L = np.linalg.norm(e, axis=1); L2 = np.clip(L, abs(l1 - l2) + .01, (l1 + l2) * .999); e = e / L[:, None]; o = c - a; o /= np.linalg.norm(o, axis=1)[:, None]
            g = u - o * (u * o).sum(1)[:, None]; g = _putar(_antara(o, e), g); g -= e * (g * e).sum(1)[:, None]; g /= np.linalg.norm(g, axis=1)[:, None] + 1e-9; x = (l1 ** 2 - l2 ** 2 + L2 ** 2) / (2 * L2); y = np.sqrt(np.maximum(1e-8, l1 ** 2 - x * x)); b2 = a + e * x[:, None] + g * y[:, None]; c2 = a + e * L2[:, None]
            s.W['thigh_' + k] = _kali(_antara(u, b2 - a), s.W['thigh_' + k]); s.W['calf_' + k] = _kali(_antara(l, c2 - b2), s.W['calf_' + k])
        s.P = s._maju(n); s._lokal(n); X = np.concatenate([s.P[b][:, None] + _putar(s.W[b][:, None], v[None] - n.gerak_siap['kepala'][b]) for b, v in n.gerak_siap['telapak'].items()], 1); s.rendah = X[..., 2].min(1); s.zk = -s.rendah + s.naik
    def baca(s, f):
        i = int(min(max(f, 0), s.N - 1)); j = min(i + 1, s.N - 1); w = f - i; r = s.B[i] * (1 - w) + s.B[j] * w; r /= np.linalg.norm(r, axis=1)[:, None]; return r, s.g[i] * (1 - w) + s.g[j] * w, s.zk[i] * (1 - w) + s.zk[j] * w
def _siap(n):
    if hasattr(n, 'gerak_siap'): return
    B = n.r.data.bones; R = {b: np.array(B[b].matrix_local.to_quaternion()) for b in T}; K = {b: np.array(B[b].head_local) for b in T}; sw = {}; uj = {'upperarm': 'lowerarm', 'lowerarm': 'hand', 'hand': 'middle_01', 'thigh': 'calf', 'calf': 'foot'}
    for b, v in I['arah'].items(): a, k = b.rsplit('_', 1); d = B[f'{uj[a]}_{k}'].head_local - B[b].head_local; sw[b] = np.array(d.normalized().rotation_difference(Vector(v)))
    tp = {}; ob = [o for q, o in n.o.items() if q.split('_')[0] in ('sol', 'sepatu', 'laras', 'sandal')] or [n.o['kulit']]
    for o in ob:   # titik bawah sol/telapak yang benar-benar menyentuh lantai
        gr = [g.name for g in o.vertex_groups]; X = {}
        for v in o.data.vertices:
            w = max(((g.weight, gr[g.group]) for g in v.groups), default=(0, ''))[1]
            if w.startswith(('foot', 'ball')): X.setdefault(w, []).append(tuple(v.co))
        for b, x in X.items(): tp.setdefault(b, []).extend(x)
    lo = min(z for x in tp.values() for _, _, z in x); tp = {b: np.array([q for q in x if q[2] < lo + .02 * n.S]) for b, x in tp.items()}; tp = {b: x[::max(1, len(x) // 24)] if len(x) > 40 else x for b, x in tp.items() if len(x)}
    n.gerak_siap = dict(telapak=tp, rest=R, kepala=K, sw=sw, satu=np.array([1., 0, 0, 0]), h=float(K['pelvis'][2] + n.m['sol'])); n.klip = {}
PANJANG = {'sarung', 'rok', 'gamis'}; PENDEK = {'gaun'}   # sudah dilihat di lembar uji: kain rok ikut dua paha, jadi beberapa gerakan merusaknya
JANGAN = {'crawl': PANJANG | PENDEK}; HATI = {**{k: PENDEK for k in ('crouch-idle', 'crouch-walk', 'pick-up', 'sleeping', 'sit-ground-idle', 'zombie-idle', 'laytoidle')}, 'sprint': PANJANG}
def klip(n, nm, lengan=None):
    _siap(n); assert nm in DAFTAR, f'{nm} tidak ada. Pilihan: {", ".join(DAFTAR)}'
    p = set(n.m['pakai']); assert not JANGAN.get(nm, set()) & p, f'{nm} merusak rok/sarung {n.n}; pakai crouch-walk atau pilih tokoh bercelana'
    if HATI.get(nm, set()) & p and (nm, lengan) not in n.klip: print(f'HATI-HATI: {n.n} memakai {sorted(p & (PANJANG | PENDEK))}, {nm} memperlihatkan bagian dalam rok. Bingkai dari pinggang ke atas.')
    if (nm, lengan) not in n.klip: n.klip[nm, lengan] = _Klip(n, nm, lengan); DAFTAR[nm]['tumpu'] == 'badan' and _alas(n, n.klip[nm, lengan])
    return n.klip[nm, lengan]
def laju(n, nm): """Kecepatan alami (m/detik) supaya kaki tidak menggelincir."""; k = klip(n, nm); return k.jarak / ((k.N - 1) / FPS)
def _pasang(n, r, g, z):
    P = n.r.pose.bones
    for b, i in NO.items(): P[b].rotation_quaternion = r[i]
    P['pelvis'].location = n.r.data.bones['pelvis'].matrix_local.to_quaternion().inverted() @ Vector((float(g[0]), float(g[1]), float(g[2]))); n.r.location.z = n.gerak_lantai + float(z)
def _alas(n, k):
    """Gerakan yang bertumpu pada badan: tinggi akar diambil dari titik terendah kulit+baju, dihaluskan."""
    n.__dict__.setdefault('gerak_lantai', n.z - n.m['sol']); F = np.unique(np.linspace(0, k.N - 1, min(k.N, 13)).round().astype(int)); L = []; O = [o for q, o in n.o.items() if q not in ('mata', 'iris', 'pupil', 'gigi', 'bulumata')]; z0 = n.r.location.z; A = np.eye(3)
    for f in F:
        _pasang(n, k.B[f], k.g[f], 0); n.r.location.z = 0; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); lo = 9
        for o in O: e = o.evaluated_get(dg); me = e.to_mesh(); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); M = np.array(e.matrix_world); lo = min(lo, float(np.percentile(v.reshape(-1, 3) @ M[2, :3] + M[2, 3], .15))); e.to_mesh_clear()
        L.append(-lo)
    k.zk = np.interp(np.arange(k.N), F, L)
    if k.nm in ('sit-ground-idle', 'sit-ground-crying'):   # panggul tokoh lebih tebal dari sumber: turunkan kaki sampai menyentuh lantai
        W0 = dict(k.W); e = 0; R = n.gerak_siap['rest']
        for _ in range(12):
            h = float((k.rendah + zkk).mean()) if (zkk := k.zk.copy()) is not None else 0
            if abs(h) < .002: break
            e += math.degrees(h / (.62 * n.S)); q = _sumbu((1, 0, 0), e); [k.W.__setitem__(f'{b}_{s}', _kali(q, W0[f'{b}_{s}'])) for s in 'lr' for b in ('thigh', 'calf', 'foot', 'ball')]; k.P = k._maju(n); k._tumpu(n); k.zk = zkk
        k._lokal(n)
    n.r.location.z = z0
def _waktu(k, t, cepat, mulai): f = (t * cepat + mulai) * FPS; return f % (k.N - 1) if k.info['ulang'] else min(max(f, 0), k.N - 1)
def gerak(n, nm, t, cepat=1, mulai=0, ke=None, lengan=None, atas=1, tangan=True, _f=None):
    """Pasang gerakan di tempat. ke = (nama, t, q) untuk campuran. tangan=True melemaskan jari."""
    n.__dict__.setdefault('gerak_lantai', n.z - n.m['sol']); k = klip(n, nm, lengan); r, g, z = k.baca(_waktu(k, t, cepat, mulai) if _f is None else _f)
    if ke and ke[2] > 0:
        k2 = klip(n, ke[0], lengan); r2, g2, z2 = k2.baca(_waktu(k2, ke[1], 1, 0)); q = min(1, ke[2]); r = r * (1 - q) + r2 * np.where((r * r2).sum(1) < 0, -1, 1)[:, None] * q; r /= np.linalg.norm(r, axis=1)[:, None]; g = g * (1 - q) + g2 * q; z = z * (1 - q) + z2 * q
    if atas < 1:
        L = [NO[f'{a}_{q}'] for q in 'lr' for a in ('upperarm', 'lowerarm', 'hand')]; d0 = klip(n, 'idle-subtle', lengan).B[0][L]; x = r[L] * np.where((r[L] * d0).sum(1) < 0, -1, 1)[:, None] * atas + d0 * (1 - atas); r = r.copy(); r[L] = x / np.linalg.norm(x, axis=1)[:, None]
    _pasang(n, r, g, z)
    if tangan: n.rileks('l'); n.rileks('r')
    return k
def jalan(n, nm, dari, ke, t, detik=None, mundur=0, mulai=0, **a):
    """Berjalan dari titik ke titik di lantai. Jarak tempuh dibaca dari kaki yang menapak, jadi telapak tidak menggelincir."""
    k = klip(n, nm, a.get('lengan')); A, B = Vector(dari[:2]), Vector(ke[:2]); d = B - A; J = d.length; c = J / (detik * laju(n, nm)) if detik else a.pop('cepat', 1); a.pop('cepat', None); T1 = k.N - 1; f0 = mulai * FPS; f = f0 + t * FPS * c; sm = lambda f: (f // T1) * k.jarak + np.interp(f % T1, np.arange(k.N), k.tempuh); j = sm(f) - sm(f0)
    if j >= J: lo, hi = f0, f; [(lo := (lo + hi) / 2) if sm((lo + hi) / 2) - sm(f0) < J else (hi := (lo + hi) / 2) for _ in range(22)]; f = hi; j = J
    gerak(n, nm, 0, _f=f % T1, **a); p = A + d * (j / J if J else 1); rz = math.atan2(d.x, -d.y) + (math.pi if mundur else 0); n.r.rotation_euler.z = rz; n.r.location.x, n.r.location.y = p; return j / J if J else 1
def duduk_di(n, nm, t, x, y, z, rz=0, **a):
    """Panggul di dudukan. Saat duduk penuh, pantat tepat di tinggi z; saat berdiri (enter/exit), kaki menapak lantai."""
    k = gerak(n, nm, t, **a); f = _waktu(k, t, a.get('cepat', 1), a.get('mulai', 0)); g = np.interp(f, np.arange(k.N), k.g[:, 2]); zd = z + .098 * n.S - k.H - g; zk = -float(np.interp(f, np.arange(k.N), k.rendah)); e = zd - zk; n.r.location = (x, y, n.gerak_lantai + zk + .5 * (e + math.sqrt(e * e + .0004))); n.r.rotation_euler.z = rz; return k
def duduk_tepi(n, nm, t, x, y, z, rz=0, tepi=.23, sela=.085, **a):
    """duduk_di yang lututnya selalu lewat tepi depan dudukan, supaya betis tidak menembus kursi. (x, y) = pusat kursi, rz = arah kursi, tepi = jarak pusat ke tepi depan (bangku() = .23), sela = lutut di depan tepi."""
    k = duduk_di(n, nm, t, x, y, z, rz, **a); bpy.context.view_layer.update(); d = Vector((math.sin(rz), -math.cos(rz), 0)); M = n.r.matrix_world; P = n.r.pose.bones
    m = min((M @ P['calf_' + q].head - Vector((x, y, 0))).dot(d) for q in 'lr'); n.r.location += d * (tepi + sela * n.S - m); bpy.context.view_layer.update(); return k
def tinggi_duduk(n): """Tinggi dudukan yang pas: kaki tokoh ini menapak lantai waktu duduk."""; k = klip(n, 'sitting-idle'); return float(-k.rendah.mean() + k.H + k.g[:, 2].mean() - .098 * n.S)
def lepas(n):
    for b in T: n.r.pose.bones[b].rotation_quaternion = (1, 0, 0, 0)
    n.r.pose.bones['pelvis'].location = (0, 0, 0); n.r.location.z = n.z
