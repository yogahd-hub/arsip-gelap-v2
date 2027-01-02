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
# =====================================================================================================================
# SIKAP BERNAMA + EKSPRESI BERNAMA (perlengkapan, lihat PERLENGKAPAN.md). Bagian di atas garis ini tidak diubah.
# from pose import sikap, wajah, tatap
#   sikap(n, 'duduk', t, kursi=k)          sikap(n, 'jalan', t, dari=(0, 3), ke=(0, 1))          sikap(n, 'berdiri', t, lanjut=('menoleh', q, dict(arah='kiri')))
#   wajah(n, 'takut', .8, t)               wajah(n, 'cemas', 1, t, lanjut=('kaget', q))          lalu n.rambut(t) seperti biasa
# Urutan tiap frame: sikap -> tatap (boleh dilewati) -> wajah -> rambut. di = (x, y[, z lantai]), hadap = titik (x, y) yang dihadapi, atau rz = radian.
# =====================================================================================================================
from kit import ease as _ease; from alat import titik as _titik; from mathutils import Matrix
_QX = lambda a: Quaternion((1, 0, 0), math.radians(a)); _QY = lambda a: Quaternion((0, 1, 0), math.radians(a)); _QZ = lambda a: Quaternion((0, 0, 1), math.radians(a))
def _baca_W(n):
    """Putaran tiap tulang utama terhadap badan berdiri (tanpa depsgraph, jadi murah)."""
    _siap(n); R = n.__dict__.setdefault('gerak_R', {b: Quaternion(q) for b, q in n.gerak_siap['rest'].items()}); P = n.r.pose.bones; W = {}
    for b in T: p = INDUK[b]; q = R[b] @ P[b].rotation_quaternion @ R[b].inverted(); W[b] = q if p is None else W[p] @ q
    return W
def _tulis_W(n, W):
    R = n.gerak_R; P = n.r.pose.bones
    for b in T: p = INDUK[b]; q = W[b] if p is None else W[p].inverted() @ W[b]; P[b].rotation_quaternion = R[b].inverted() @ q @ R[b]
def _letak_W(n, W):
    H = n.gerak_siap['kepala']; L = {'pelvis': Vector(H['pelvis']) + n.gerak_R['pelvis'] @ n.r.pose.bones['pelvis'].location}
    for b in T[1:]: p = INDUK[b]; L[b] = L[p] + W[p] @ Vector(H[b] - H[p])
    return L
def _geser_panggul(n, v): p = n.r.pose.bones['pelvis']; p.location = p.location + n.gerak_R['pelvis'].inverted() @ Vector(v)
def tapak(n, lantai=None):
    """Turunkan / naikkan tokoh sampai titik terendah telapaknya tepat di lantai."""
    W = _baca_W(n); L = _letak_W(n, W); H = n.gerak_siap['kepala']; lo = min((L[b] + W[b] @ Vector(v - H[b])).z for b, X in n.gerak_siap['telapak'].items() for v in X); n.r.location.z = (n.gerak_lantai if lantai is None else lantai) - lo * n.r.scale.z
def _naikkan(n):
    """Hanya kalau telapak tenggelam (peralihan lari ke diam): naikkan sampai pas di lantai."""
    z = n.r.location.z; tapak(n); n.r.location.z = max(z, n.r.location.z)
def _badan(n, v): return n.r.matrix_basis.to_3x3().normalized() @ Vector(v)
def tatap(n, ke, q=1, badan=.35, maks=72):
    """Kepala (dan sebagian badan) menoleh ke titik dunia (x, y, z) di atas sikap apa pun. ke juga boleh (derajat kiri, derajat bawah). q = 0..1."""
    W = _baca_W(n); L = _letak_W(n, W)
    if len(ke) == 3: d = n.r.matrix_basis.inverted() @ Vector(ke) - (L['head'] + Vector((0, 0, .06 * n.S))); z = math.degrees(math.atan2(d.x, -d.y)); x = -math.degrees(math.atan2(d.z, math.hypot(d.x, d.y)))
    else: z, x = ke
    tk = max(-40, min(45, x)); kp = max(-maks, min(maks, z * (1 - badan))); bd = max(-62, min(62, z - kp)); f = W['spine_03'].copy(); lengan = ('clavicle_l', 'clavicle_r', 'upperarm_l', 'upperarm_r', 'lowerarm_l', 'lowerarm_r', 'hand_l', 'hand_r'); W0 = {b: w.copy() for b, w in W.items()}
    for b, u in (('spine_01', .25), ('spine_02', .6), ('spine_03', 1)) + tuple((b, 1) for b in lengan): W[b] = _QZ(bd * u * q) @ W[b]
    A = _QZ(bd + kp) @ _QX(tk); W['head'] = W0['head'].slerp(A, q); W['neck_01'] = (_QZ(bd * q) @ W0['neck_01']).slerp(_QZ(bd + kp * .5) @ _QX(tk * .4), q); _tulis_W(n, W)
def _tebal_punggung(n):
    """Jarak panggul ke bagian paling belakang badan berbaju (m), dihitung sekali."""
    if 'tebal_punggung' not in n.__dict__:
        y0 = n.gerak_siap['kepala']['pelvis']; Y = [0]
        for k in ('baju', 'kulit', 'bawahan', 'celana'):
            if k in n.o: v = np.empty(len(n.o[k].data.vertices) * 3, np.float32); n.o[k].data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); v = v[(abs(v[:, 0]) < .12 * n.S) & (v[:, 2] > y0[2] - .06 * n.S) & (v[:, 2] < y0[2] + .42 * n.S)]; len(v) and Y.append(float(v[:, 1].max() - y0[1]))
        n.tebal_punggung = max(Y) + .022
    return n.tebal_punggung
def _tangan_paha(n, k, u=.40, naik=0):
    bpy.context.view_layer.update(); s = 1 if k == 'l' else -1; p = _titik(n, 'calf_' + k, False).lerp(_titik(n, 'thigh_' + k, False), u) + Vector((0, 0, (.128 * min(1, n.S * 1.06) + naik) * n.r.scale.z)); a = lambda v: _badan(n, v); n.letak(k, p, a((-.25 * s, -1, -.10)), (0, 0, -1), siku=a((.9 * s, .3, -.4))); n.rileks(k, .6)
def _lurus(n, kecuali=()):
    """Lengan bebas menggantung dekat badan memakai sudut aman tokoh ini (dari n.diam)."""
    for k, s in (('l', 1), ('r', -1)):
        if k not in kecuali: n.r.pose.bones['clavicle_' + k].rotation_quaternion = (1, 0, 0, 0); n.putar('upperarm_' + k, 4, n.ln * s); n.putar('lowerarm_' + k, 14, 6 * s); n.putar('hand_' + k); n.rileks(k)
SIKAP = {}
def _daftar(*nama):
    def f(g): [SIKAP.__setitem__(a, g) for a in nama]; return g
    return f
@_daftar('berdiri')
def _sk_berdiri(n, t, gaya='biasa', **k):
    gerak(n, {'biasa': 'idle-subtle', 'mendengar': 'idle-listening', 'bicara': 'idle-talking', 'gemetar': 'shiver'}[gaya], t); gaya == 'biasa' and _lurus(n)
def _berjalan(n, nm, t, dari, ke, detik, berhenti, mundur=0, cepat=1):
    if ke is None: gerak(n, nm, t, cepat=cepat); return 0
    dari = dari or tuple(n.r.location)[:2]; J = (Vector(ke[:2]) - Vector(dari[:2])).length; TT = detik or J / (laju(n, nm) * cepat); u = jalan(n, nm, dari, ke, t, detik=TT, mundur=mundur); q = _ease((t - TT + .22) / .40) if berhenti else 0
    if q: a = J / (TT * laju(n, nm)); r = n.r.rotation_euler.z; gerak(n, nm, min(t, TT) * a, ke=('idle-subtle', t, q)); n.r.rotation_euler.z = r
    _naikkan(n); return u
@_daftar('jalan')
def _sk_jalan(n, t, dari=None, ke=None, detik=None, gaya='biasa', berhenti=True, **k): return _berjalan(n, {'biasa': 'walk', 'santai': 'walk-relaxed', 'perempuan': 'walk-female', 'hati-hati': 'walk-cautious', 'mengendap': 'walk-stealth', 'pincang': 'walk-injured', 'membawa': 'walk-carry'}[gaya], t, dari, ke, detik, berhenti)
@_daftar('lari')
def _sk_lari(n, t, dari=None, ke=None, detik=None, gaya='biasa', berhenti=True, **k): return _berjalan(n, {'biasa': 'jog', 'kencang': 'sprint'}[gaya], t, dari, ke, detik, berhenti)
@_daftar('mundur takut', 'mundur')
def _sk_mundur(n, t, dari=None, ke=None, detik=None, kuat=1, berhenti=True, tangan=True, **k):
    """Badan menghadap arah asal (yang ditakuti), kaki melangkah mundur, tangan terangkat di depan dada, badan condong ke belakang."""
    u = _berjalan(n, 'walk-backwards', t, dari, ke, detik, berhenti, 1); W = _baca_W(n); g = .8 * math.sin(t * 31) * kuat
    for b, a in (('spine_01', -3), ('spine_02', -6), ('spine_03', -8), ('neck_01', -2), ('head', 2)): W[b] = _QX(a * kuat + g * .3) @ W[b]
    _tulis_W(n, W)
    if tangan:
        bpy.context.view_layer.update()
        for a, s in (('l', 1), ('r', -1)): b = _titik(n, 'upperarm_' + a, False); z = n.r.scale.z * n.S; n.letak(a, b + _badan(n, (-.03 * s * z, (-.30 - .03 * (s > 0)) * z, (-.10 + .05 * (s > 0)) * z + .003 * math.sin(t * 29 + s))), _badan(n, (-.30 * s, -.25, 1)), _badan(n, (0, -1, -.15)), siku=_badan(n, (.75 * s, .1, -1))); n.rileks(a, .8)
    return u
@_daftar('duduk')
def _sk_duduk(n, t, kursi=None, di=None, z=None, rz=None, tangan='paha', geser=0, maju=0, **k):
    """kursi = Benda dari perabot.py (atau di + z + rz untuk dudukan lain). geser = ke samping di bangku/sofa. Telapak selalu dibuat menapak, juga di kursi yang agak tinggi."""
    tp = .23
    if kursi is not None: p = kursi.titik(geser, 0, 0); x, y = p.x, p.y; z = p.z + getattr(kursi, 'duduk', kursi.atas) + .022; rz = math.radians(kursi.putar); tp = getattr(kursi, 'tepi', kursi.kotak[1] / 2)
    else: x, y = di[:2]; z = tinggi_duduk(n) if z is None else z; rz = n.r.rotation_euler.z if rz is None else rz
    zl = kursi.titik(0, 0, 0).z if kursi is not None else n.z - n.m['sol']; n.__dict__.setdefault('gerak_lantai', n.z - n.m['sol']); duduk_tepi(n, 'sitting-idle', t, x, y, z, rz, tepi=tp); W = _baca_W(n); L = _letak_W(n, W); sd = getattr(kursi, 'sandar', None)
    if sd is not None: d = Vector((math.sin(rz), -math.cos(rz), 0)); pg = n.r.matrix_basis @ L['pelvis']; n.r.location += d * max(0, (Vector((x, y, 0)) - pg).dot(d) + _tebal_punggung(n) * n.r.scale.z - sd)      # punggung tidak menembus sandaran
    H = n.gerak_siap['kepala']; s = n.r.scale.z
    for q in 'lr':   # telapak ke lantai: paha diturunkan (kursi tinggi) atau lutut diangkat (kursi rendah)
        tel = [(b, Vector(v - H[b])) for b, X in n.gerak_siap['telapak'].items() if b.endswith(q) for v in X[::4]]; lp = (L['calf_' + q] - L['thigh_' + q]).length
        for i in range(6):   # sedikit turun dari paha, lalu tumit terangkat (orang pendek), sisanya paha lagi
            L = _letak_W(n, W); dz = n.r.location.z + s * min((L[b] + W[b] @ v).z for b, v in tel) - zl
            if abs(dz) < .001 or (i == 0 and dz > .13): break      # kursi jauh lebih tinggi dari kakinya (anak kecil): kaki menggantung
            if i == 1 and dz > 0: a = min(26, math.degrees(math.asin(min(.9, dz / (.135 * n.S * s))))); W['foot_' + q] = _QX(a) @ W['foot_' + q]; W['ball_' + q] = _QX(a * .25) @ W['ball_' + q]; continue
            a = math.degrees(max(-.5, min(.5, dz / (lp * s)))); a = min(a, 6) if i == 0 else a; W['thigh_' + q] = _QX(a) @ W['thigh_' + q]
    if maju: [W.__setitem__(b, _QX(maju * u) @ W[b]) for b, u in [('spine_01', .5), ('spine_02', .8), ('spine_03', 1), ('neck_01', .8), ('head', .5)] + [(f'{a}_{q}', 1) for a in ('clavicle', 'upperarm', 'lowerarm', 'hand') for q in 'lr']]
    _tulis_W(n, W)
    ln = getattr(kursi, 'lengan', None)
    if ln and tangan == 'paha':   # kursi berlengan: tangan di sandaran lengan supaya siku tidak menembusnya
        bpy.context.view_layer.update()
        for q, s in (('l', 1), ('r', -1)): n.letak(q, kursi.titik(s * ln[0], ln[1], ln[2] + .044), _badan(n, (-.10 * s, -1, -.12)), (0, 0, -1), siku=_badan(n, (.7 * s, .85, -.25))); n.rileks(q, 1.3)
    elif tangan == 'paha': [_tangan_paha(n, q) for q in 'lr']
def _kaki_W(n, W, paha, betis, buka=0):
    for q, s in (('l', 1), ('r', -1)): W['thigh_' + q] = _QZ(buka * s) @ _QX(paha); W['calf_' + q] = _QZ(buka * s) @ _QX(betis); W['foot_' + q] = _QZ(buka * .8 * s); W['ball_' + q] = _QZ(buka * .8 * s)
@_daftar('jongkok')
def _sk_jongkok(n, t, kuat=1, tangan='lutut', **k):
    """Jongkok penuh, telapak rata di lantai. kuat .5 = setengah jongkok. tangan: 'lutut', 'lantai', None."""
    gerak(n, 'idle-subtle', t); _lurus(n); W = _baca_W(n); c = kuat; _kaki_W(n, W, -103 * c, 33 * c, 15 * c); b = 1.2 * math.sin(t * 1.7)
    for x, a in (('pelvis', 14), ('spine_01', 24), ('spine_02', 32), ('spine_03', 38 + b), ('neck_01', 24), ('head', 10)): W[x] = _QX(a * c)
    _tulis_W(n, W); n.r.pose.bones['pelvis'].location = (0, 0, 0); tapak(n); bpy.context.view_layer.update()
    for q, s in (('l', 1), ('r', -1)):
        if tangan == 'lutut': p = _titik(n, 'calf_' + q, False); n.letak(q, p + _badan(n, (-.035 * s * n.S, -.105 * n.S, .062 * n.S)), _badan(n, (-.75 * s, -1, -.30)), _badan(n, (0, -.25, -1)), siku=_badan(n, (1.0 * s, 0, -.6))); n.rileks(q, 1)
        elif tangan == 'lantai' and s < 0: p = _titik(n, 'foot_' + q, False); n.letak(q, Vector((p.x, p.y, n.gerak_lantai + .028)) + _badan(n, (-.02 * s, -.30, 0)), _badan(n, (-.2 * s, -1, -.10)), (0, 0, -1), siku=_badan(n, (.6 * s, .4, 0))); n.rileks(q, .3)
@_daftar('membungkuk')
def _sk_bungkuk(n, t, kuat=1, tangan=None, **k):
    """kuat 1 = badan condong sekitar 60 derajat. tangan: None (menggantung), 'lutut'."""
    gerak(n, 'idle-subtle', t); _lurus(n); W = _baca_W(n); L = _letak_W(n, W); d = .12 * n.S * kuat; lg = L['thigh_l'].z - L['foot_l'].z; e = -math.degrees(math.asin(d / lg)); b = 1.0 * math.sin(t * 1.6)
    for q in 'lr': W['thigh_' + q] = _QX(e - 7 * kuat) @ W['thigh_' + q]; W['calf_' + q] = _QX(e + 7 * kuat) @ W['calf_' + q]
    for x, a in (('pelvis', 27), ('spine_01', 40), ('spine_02', 52), ('spine_03', 62 + b), ('neck_01', 47), ('head', 28)): W[x] = _QX(a * kuat) @ W[x]
    for q in 'lr': W['clavicle_' + q] = _QX(62 * kuat) @ W['clavicle_' + q]; [W.__setitem__(f'{x}_{q}', _QX(-6 * kuat) @ W[f'{x}_{q}']) for x in ('upperarm', 'lowerarm', 'hand')]
    _tulis_W(n, W); _geser_panggul(n, (0, d, 0)); tapak(n)
    if tangan == 'lutut': bpy.context.view_layer.update(); [(n.letak(q, _titik(n, 'calf_' + q, False).lerp(_titik(n, 'thigh_' + q, False), .10) + _badan(n, (.0, -.100 * n.S, .02)), _badan(n, (-.35 * s, -.45, -1)), _badan(n, (0, 1, -.35)), siku=_badan(n, (1.0 * s, .3, 0))), n.rileks(q, .8)) for q, s in (('l', 1), ('r', -1))]
@_daftar('menoleh')
def _sk_menoleh(n, t, arah='kiri', kuat=1, **k):
    """arah: 'kiri', 'kanan' (tokoh), 'belakang', 'belakang kanan', 'atas', 'bawah', atau titik dunia (x, y, z)."""
    _sk_berdiri(n, t); A = {'kiri': (62, 2), 'kanan': (-62, 2), 'belakang': (122, 4), 'belakang kanan': (-122, 4), 'atas': (0, -38), 'bawah': (0, 36)}; tatap(n, A[arah] if isinstance(arah, str) else arah, kuat, badan=.42)
@_daftar('mengintip')
def _sk_intip(n, t, sisi='kanan', kuat=1, tepi=None, **k):
    """Berdiri di balik dinding, badan condong ke samping, satu tangan di tepi dinding. sisi = arah condong menurut tokoh. tepi = titik dunia tepi dinding setinggi dada (bawaan: 30 cm di depan)."""
    gerak(n, 'idle-subtle', t); q = 'l' if sisi == 'kiri' else 'r'; s = 1 if q == 'l' else -1; _lurus(n); W = _baca_W(n); L = _letak_W(n, W); d = .11 * n.S * kuat; lg = L['thigh_l'].z - L['foot_l'].z; e = -math.degrees(math.asin(d / lg)) * s; b = .8 * math.sin(t * 1.3)
    for a in 'lr': [W.__setitem__(f'{x}_{a}', _QY(e) @ W[f'{x}_{a}']) for x in ('thigh', 'calf')]
    for x, a in (('pelvis', 0), ('spine_01', 9), ('spine_02', 15), ('spine_03', 20), ('neck_01', 21), ('head', 15)): W[x] = _QY((a + (x == 'spine_03') * b) * s * kuat) @ _QX((6 if x != 'pelvis' else 2) * kuat) @ W[x]
    for a in 'lr': [W.__setitem__(f'{x}_{a}', _QY(20 * s * kuat * (.35 if x != 'clavicle' else 1)) @ W[f'{x}_{a}']) for x in ('clavicle', 'upperarm', 'lowerarm', 'hand')]
    _tulis_W(n, W); _geser_panggul(n, (d * s, 0, 0)); tapak(n); bpy.context.view_layer.update(); b0 = n.ambil(q); p = Vector(tepi) if tepi is not None else _titik(n, 'upperarm_' + q, False) + _badan(n, (.015 * s, -.31 * n.S, -.06)); n.letak(q, p, _badan(n, (.30 * s, -.05, 1)), _badan(n, (0, -1, 0)), siku=_badan(n, (.5 * s, .3, -1))); n.rileks(q, .7); n.pasang_pose(q, b0, n.ambil(q), min(1, kuat * 1.2))
@_daftar('mengetuk')
def _sk_ketuk(n, t, pintu=None, titik=None, tangan='r', ketukan=(.40, .72, 1.04), kuat=1, **k):
    """Buku jari tepat mengenai daun pintu di setiap waktu pada ketukan. pintu = Benda pintu (sisi ditentukan dari posisi tokoh) atau titik dunia. Tokoh berdiri 45-65 cm dari pintu (lihat berdiri_di)."""
    _sk_berdiri(n, t); s = 1 if tangan == 'l' else -1; bpy.context.view_layer.update(); f = _badan(n, (0, -1, 0)); bahu = _titik(n, 'upperarm_' + tangan, False)
    if pintu is not None: lok = pintu.matriks().inverted() @ n.r.location; sisi = 'depan' if lok.y < 0 else 'belakang'; T0 = Vector(pintu.ketuk(sisi)); f = pintu.arah(0, 1 if sisi == 'depan' else -1, 0); T0 += f.cross(Vector((0, 0, 1))) * ((bahu - T0).dot(f.cross(Vector((0, 0, 1)))) * .6); T0.z = bahu.z - .02 * n.S
    else: T0 = Vector(titik) if titik is not None else bahu + f * .46 * n.S + Vector((0, 0, .02))
    d = min([.085] + [.085 * min(1, abs(t - m) / .13) ** 1.3 if t < m else .085 * _ease((t - m) / .16) for m in ketukan]) * kuat; F = (f * .80 + Vector((0, 0, .60))).normalized(); N = (f * .60 - Vector((0, 0, .80))).normalized(); p = T0 - f * (d + .058 * n.S) - Vector((0, 0, .030)); n.letak(tangan, p, F, N, siku=_badan(n, (.55 * s, .25, -1))); [n.tekuk(tangan, j, 74, 92, 50) for j in ('index', 'middle', 'ring', 'pinky')]; n.jempol(tangan, 42, 6, 44); return d
@_daftar('memegang hp', 'hp')
def _sk_hp(n, t, hp=None, tangan='r', gaya='melihat', kursi=None, jari=None, tinggi=0, **k):
    """hp = Benda hp() atau empty. gaya: 'melihat' (di depan dada, kepala menunduk ke layar), 'telepon' (di telinga). kursi = sambil duduk. jari = 0..1 posisi jempol di layar (bawaan: menggeser pelan)."""
    _sk_duduk(n, t, kursi, **k) if kursi is not None else _sk_berdiri(n, t); s = 1 if tangan == 'l' else -1; e = getattr(hp, 'e', hp); z = n.S * n.r.scale.z
    if gaya == 'telepon': tatap(n, (-7 * s, 3), 1, 0); bpy.context.view_layer.update()
    else: tatap(n, (0, 30 if kursi is None else 36), 1, 0); bpy.context.view_layer.update()
    pb = n.r.pose.bones['head']; Mk = n.r.matrix_world @ pb.matrix @ pb.bone.matrix_local.inverted(); H = n.m; M3 = Mk.to_3x3().normalized()
    if gaya == 'telepon': x0 = H['a'] + .030; p = Mk @ Vector((s * x0, H['cy'] - .030, H['ez'] - .045)); zz = M3 @ Vector((-s, -.16, .10)); yy = M3 @ Vector((0, .42, 1))
    else: mt = Mk @ Vector((0, H['cy'] - H['b'], H['ez'])); p = mt + _badan(n, (.030 * s, -.20 * z, 0)) + Vector((0, 0, (-.285 + tinggi) * z)); zz = mt - p; yy = Vector((0, 0, 1)) + _badan(n, (0, -.4, 0))
    if gaya == 'telepon' and hasattr(hp, 'nyala'): hp.nyala(.04)      # layar menempel di pipi
    zz.normalize(); yy = (yy - zz * zz.dot(yy)).normalized(); P = Matrix((yy.cross(zz), yy, zz)).transposed().to_4x4(); P.translation = p + Vector((0, 0, .002 * math.sin(t * 1.9)))
    if e is None: e = bpy.data.objects.get('hp_kosong') or bpy.data.objects.new('hp_kosong', None); e.name in bpy.context.scene.collection.objects or bpy.context.scene.collection.objects.link(e)
    n.pegang(tangan, e, P, 'hp', siku=_badan(n, (.55 * s, .25, -1) if gaya != 'telepon' else (.7 * s, -.35, -1)))
    if gaya == 'telepon': n.jempol(tangan, 4, 4, 8)
    else: n.ketik_hp(tangan, .5 + .45 * math.sin(t * 2.6) if jari is None else jari)
@_daftar('berlutut')
def _sk_lutut(n, t, **k): gerak(n, 'kneel', 1.45 + .02 * math.sin(t)); _lurus(n); [_tangan_paha(n, 'l', .15, .0)]
@_daftar('meringkuk')
def _sk_ringkuk(n, t, **k): gerak(n, 'sit-ground-crying', t)
@_daftar('duduk lantai')
def _sk_dlantai(n, t, **k): gerak(n, 'sit-ground-idle', t)
@_daftar('gemetar')
def _sk_gemetar(n, t, kuat=1, **k): gerak(n, 'idle-subtle', t, ke=('shiver', t, kuat))
@_daftar('menutup mulut')
def _sk_mulut(n, t, tangan='r', kuat=1, **k):
    _sk_berdiri(n, t); tatap(n, (0, 6), 1, 0); bpy.context.view_layer.update(); b0 = n.ambil(tangan); pb = n.r.pose.bones['head']; Mk = n.r.matrix_world @ pb.matrix @ pb.bone.matrix_local.inverted(); H = n.m; M3 = Mk.to_3x3().normalized(); s = 1 if tangan == 'r' else -1; F = (M3 @ Vector((s, 0, .45))).normalized(); n.letak(tangan, Mk @ Vector((0, H['cy'] - H['b'] - .024, H['mz'] - .004)) - F * .012, F, M3 @ Vector((0, 1, 0)), siku=_badan(n, (-.5 * s, -.6, -1))); n.jari(tangan, 14, 10); n.pasang_pose(tangan, b0, n.ambil(tangan), kuat)
@_daftar('menunjuk')
def _sk_tunjuk(n, t, titik=None, tangan='r', kuat=1, **k):
    """Lengan dan telunjuk mengarah ke titik dunia (bawaan: lurus ke depan)."""
    _sk_berdiri(n, t); bpy.context.view_layer.update(); s = 1 if tangan == 'l' else -1; b = _titik(n, 'upperarm_' + tangan, False); g = Vector(titik) if titik is not None else b + _badan(n, (0, -2, .1)); d = (g - b).normalized(); b0 = n.ambil(tangan); n.letak(tangan, b + d * .54 * n.S * n.r.scale.z, d, Vector((0, 0, -1)) - d * d.dot(Vector((0, 0, -1))), siku=_badan(n, (.6 * s, .2, -1))); n.tunjuk(tangan); n.pasang_pose(tangan, b0, n.ambil(tangan), kuat); titik is not None and tatap(n, tuple(titik), kuat, .1)
@_daftar('tidur')
def _sk_tidur(n, t, kasur=None, di=None, z=None, miring=0, geser=0, **k):
    """Berbaring telentang, kepala ke arah +Y kasur. miring = derajat (55 = menghadap kanan kasur). geser = ke samping di kasur lebar."""
    if kasur is not None: p = kasur.titik(geser, 0, 0); x, y = p.x, p.y; z = p.z + kasur.atas; a = math.radians(kasur.putar); u = kasur.ukuran[1] / 2 - .20
    else: x, y = (di or tuple(n.r.location))[:2]; z = n.z - n.m['sol'] if z is None else z; a = n.r.rotation_euler.z; u = .80
    n.__dict__.setdefault('gerak_lantai', n.z - n.m['sol']); gerak(n, 'laytoidle', 0, _f=0); C = n.__dict__.setdefault('sikap_tidur', {}); n.r.rotation_euler = (0, 0, 0)
    if miring not in C:   # titik terendah badan dan letak kepala, dihitung sekali
        n.r.rotation_euler = (0, math.radians(miring), 0); n.r.location = (0, 0, 0); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); lo = 9
        for q in ('kulit', 'baju', 'celana', 'bawahan'):
            if q in n.o: o = n.o[q].evaluated_get(dg); me = o.to_mesh(); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); M = np.array(o.matrix_world); lo = min(lo, float(np.percentile(v.reshape(-1, 3) @ M[2, :3] + M[2, 3], .2))); o.to_mesh_clear()
        C[miring] = lo, n.r.matrix_world.to_3x3() @ n.r.pose.bones['head'].head
    lo, hd = C[miring]; from mathutils import Euler; R = Euler((0, math.radians(miring), a)); f = Vector((-math.sin(a), math.cos(a), 0)); hz = Euler((0, 0, a)).to_matrix() @ hd; n.r.rotation_mode = 'XYZ'; n.r.rotation_euler = R; n.r.location = Vector((x, y, z - lo - .012)) + f * u - Vector((hz.x, hz.y, 0))
    if kasur is not None and kasur.bantal:   # kepala terangkat oleh bantal, bantal tertekan kepala
        W0 = _baca_W(n); H = n.m; K0 = n.gerak_siap['kepala']['head']; dekat = [e for e in kasur.bantal if abs(e.location.x - geser) < .30]; [setattr(e.scale, 'z', .62) for e in dekat]; zt = z + .054; Mb = Matrix.LocRotScale(n.r.location, n.r.rotation_euler, n.r.scale); a_, b_ = 0., 1.6
        for _ in range(9 if dekat else 0):   # cari angkatan leher yang membuat belakang kepala tepat di bantal
            g = (a_ + b_) / 2; W = {b: w.copy() for b, w in W0.items()}; [W.__setitem__(b, W0['pelvis'] @ _QX(v * g) @ W0['pelvis'].inverted() @ W0[b]) for b, v in (('spine_03', 7), ('neck_01', 24), ('head', 20), *((f'clavicle_{q}', 7) for q in 'lr'))]; h = _letak_W(n, W)['head']; lo = min((Mb @ (h + W['head'] @ (Vector(v) - Vector(K0)))).z for v in ((0, H['cy'] + H['b'], H['ez']), (H['a'], H['cy'], H['ez']), (-H['a'], H['cy'], H['ez']))); a_, b_ = (g, b_) if lo < zt else (a_, g)
        dekat and _tulis_W(n, W)
def berdiri_di(n, benda, jarak=.55, sisi='depan', geser=0):
    """Taruh tokoh di depan benda (pintu, lemari, meja, jendela), menghadap benda itu."""
    s = -1 if sisi == 'depan' else 1; d = benda.kotak[1] / 2 * (benda.nama != 'pintu'); p = benda.titik(geser, s * (d + jarak), 0); n.r.location.x, n.r.location.y = p.x, p.y; f = benda.arah(0, -s, 0); n.r.rotation_euler.z = math.atan2(f.x, -f.y)
def _potret(n): return {b.name: b.rotation_quaternion.copy() for b in n.r.pose.bones}, n.r.pose.bones['pelvis'].location.copy(), n.r.location.copy(), n.r.rotation_euler.to_quaternion()
def _sepuh(n, k):
    """Punggung orang tua sedikit membungkuk, kepala tetap melihat ke depan. Lengan ikut bahu tapi tetap menggantung."""
    W = _baca_W(n); kd = 'kerudung' in n.m['pakai']      # kerudung ikut dada dan kepala: selisih sudutnya harus kecil supaya tidak menutup wajah
    for b, a in (('spine_01', 5), ('spine_02', 9), ('spine_03', 12), ('neck_01', 11), ('head', 9), *((f'clavicle_{q}', 12) for q in 'lr'), *((f'{x}_{q}', 3) for x in ('upperarm', 'lowerarm', 'hand') for q in 'lr')) if kd else (('spine_01', 5), ('spine_02', 12), ('spine_03', 20), ('neck_01', 15), ('head', 3), *((f'clavicle_{q}', 20) for q in 'lr'), *((f'{x}_{q}', 4) for x in ('upperarm', 'lowerarm', 'hand') for q in 'lr')): W[b] = _QX(a * k) @ W[b]
    _tulis_W(n, W)
_BADAN = {'duduk', 'tidur', 'meringkuk', 'duduk lantai'}
def sikap(n, nama, t=0, lanjut=None, di=None, hadap=None, rz=None, **k):
    """Pasang sikap bernama pada tokoh Manusia. lanjut = (sikap berikutnya, q 0..1[, dict pilihannya]) untuk perpindahan halus; q sudah dihaluskan sendiri. Kembalikan nilai sikapnya (jalan/lari/mundur: 0..1 = sudah sampai mana)."""
    assert nama in SIKAP, f'sikap {nama!r} tidak ada. Pilihan: {", ".join(SIKAP)}'
    n.__dict__.setdefault('gerak_lantai', n.z - n.m['sol']); n.r.rotation_euler.x = n.r.rotation_euler.y = 0
    if di is not None:
        n.r.location.x, n.r.location.y = di[:2]
        if len(di) > 2: n.z = di[2] + n.m['sol']; n.gerak_lantai = di[2]
    if hadap is not None: n.r.rotation_euler.z = math.atan2(hadap[0] - n.r.location.x, -(hadap[1] - n.r.location.y))
    if rz is not None: n.r.rotation_euler.z = rz
    if nama == 'duduk' and di is not None: k['di'] = di
    if nama == 'tidur' and di is not None: k['di'] = di
    v = SIKAP[nama](n, t, **k)
    if n.r.scale.z != 1 and nama not in _BADAN: tapak(n)
    if getattr(n, 'bungkuk_tua', 0) and nama in ('berdiri', 'jalan', 'menoleh'): _sepuh(n, n.bungkuk_tua)
    if lanjut and lanjut[1] > 0:
        A = _potret(n); b = lanjut[0]; q = _ease(lanjut[1]); sikap(n, b, t, **(lanjut[2] if len(lanjut) > 2 else {}))
        if q < 1:
            B = _potret(n)
            for x, a in A[0].items(): w = B[0][x]; n.r.pose.bones[x].rotation_quaternion = a.slerp(w if a.dot(w) >= 0 else -w, q)
            n.r.pose.bones['pelvis'].location = A[1].lerp(B[1], q); n.r.location = A[2].lerp(B[2], q); n.r.rotation_euler = A[3].slerp(B[3], q).to_euler('XYZ', n.r.rotation_euler)
            if not {nama, b} & _BADAN: tapak(n)
    return v
MUKA = {'biasa': {}, 'senyum': dict(senyum=.85), 'kaget': dict(kaget=.95, takut=.15), 'takut': dict(takut=1, kaget=.28), 'cemas': dict(takut=.50, sedih=.40), 'marah': dict(marah=1), 'sedih': dict(sedih=.95), 'kosong': dict(kedip=.30), 'teriak': dict(teriak=1), 'tertawa': dict(tertawa=1), 'menangis': dict(sedih=1, kedip=.55, teriak=.12), 'jijik': dict(jijik=1), 'tidur': dict(kedip=1)}
def wajah(n, nama='biasa', kuat=1, t=None, lanjut=None, bicara=None, **tambah):
    """Ekspresi bernama. t = berkedip sendiri dengan irama tiap tokoh. lanjut = ('kaget', q). bicara = 0..1 bukaan mulut, atau True = mulut bergerak menurut t. tambah: nama bentuk asli (takut=.2)."""
    assert nama in MUKA, f'ekspresi {nama!r} tidak ada. Pilihan: {", ".join(MUKA)}'; E = {a: b * kuat for a, b in MUKA[nama].items()}
    if lanjut: q = _ease(lanjut[1]); F = MUKA[lanjut[0]]; k2 = lanjut[2] if len(lanjut) > 2 else 1; E = {a: E.get(a, 0) * (1 - q) + F.get(a, 0) * k2 * q for a in {*E, *F}}
    if t is not None and max(E.get('kaget', 0), E.get('teriak', 0)) < .7: f = sum(map(ord, n.n)) % 17 * .31; u = (t + f) % 3.7; u = min(abs(u - 1.2), abs(u - 3.1)); E['kedip'] = max(E.get('kedip', 0), max(0, 1 - u / .085))
    if bicara is not None: E['bicara'] = max(0, .55 * math.sin((t or 0) * 17) + .45 * math.sin((t or 0) * 29 + 1)) ** .7 if bicara is True else bicara
    n.ekspresi(**{**E, **tambah})
