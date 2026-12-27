"""Benda rumah Indonesia siap panggil. Panduan dan contoh: PERLENGKAPAN.md.
from perabot import *          (atau: import perabot as P)
  p = pintu(x, y, putar=0, gaya='tua', warna='cokelat', buka=30); p.buka(60); m = meja(1, 2, gaya='tamu'); piring(*m.di(.1, 0), isi='nasi')
Aturan semua benda: (x, y, z) = tengah alas di lantai; muka menghadap -Y (sama dengan Manusia); putar = derajat; warna = nama di WARNA atau (r, g, b); ukuran = (lebar, dalam, tinggi) meter.
Hasilnya Benda: .e (empty induk), .di(x, y) = titik dunia di atas permukaannya, .titik(x, y, z) = titik dunia dari koordinat lokal, .taruh(x, y, z, putar), .atas (tinggi permukaan), .kotak (lebar, dalam) tapak lantai."""
import bpy, math, random
import numpy as np
from mathutils import Vector, Matrix, Euler
from kit import mat, mesh, empty, light, link
from alat import terang, teks
__all__ = ['WARNA', 'warna', 'bahan', 'Benda', 'pintu', 'jendela', 'gorden', 'meja', 'kursi', 'kasur', 'bantal', 'lemari', 'rak', 'piring', 'gelas', 'sandal', 'lampu', 'jam', 'pagar', 'pot', 'pohon', 'alas', 'bingkai', 'kompor', 'galon', 'ember', 'hp', 'GAYA']
pi, sin, cos = math.pi, math.sin, math.cos
KUNING, NEON, API = (1, .70, .36), (.86, .95, 1), (1, .56, .18)
WARNA = {'cokelat': (.170, .086, .040), 'cokelat tua': (.092, .048, .026), 'cokelat muda': (.300, .185, .095), 'jati': (.215, .115, .052), 'pinus': (.360, .235, .120), 'hitam': (.014, .014, .016), 'putih': (.560, .550, .520), 'putih tulang': (.480, .440, .350), 'krem': (.420, .345, .230), 'abu': (.200, .205, .205), 'abu tua': (.070, .073, .078), 'hijau': (.085, .170, .100), 'hijau tua': (.030, .075, .045), 'hijau muda': (.240, .330, .220), 'hijau toska': (.080, .240, .215), 'biru': (.055, .130, .260), 'biru tua': (.020, .042, .100), 'biru muda': (.220, .340, .420), 'merah': (.330, .040, .030), 'merah tua': (.130, .022, .018), 'merah bata': (.260, .095, .055), 'kuning': (.520, .350, .070), 'jingga': (.480, .170, .040), 'merah muda': (.500, .230, .240), 'ungu': (.130, .060, .190), 'bambu': (.330, .240, .110), 'rotan': (.290, .175, .080), 'tembikar': (.225, .095, .050), 'semen': (.170, .168, .158), 'emas': (.460, .320, .120), 'besi': (.105, .105, .110), 'karat': (.170, .075, .040), 'krom': (.430, .430, .430)}
def warna(w, bawaan='cokelat'):
    w = bawaan if w is None else w
    if isinstance(w, str): assert w in WARNA, f'warna {w!r} tidak ada. Pilihan: {", ".join(WARNA)}'; return WARNA[w]
    return tuple(float(q) for q in w)
_JENIS = dict(kayu=dict(rough=.55, gelap=.52, nscale=4, stretch=(5, 5, .6), bump=.3, bscale=26, coat=.2), kayux=dict(rough=.55, gelap=.52, nscale=4, stretch=(.6, 5, 5), bump=.3, bscale=26, coat=.2), kayuy=dict(rough=.50, gelap=.55, nscale=4, stretch=(5, .5, 5), bump=.25, bscale=24, coat=.25), catkayu=dict(rough=.5, gelap=.74, nscale=3, stretch=(4, 4, .6), bump=.18, bscale=28, coat=.25), tembok=dict(rough=.88, gelap=.72, nscale=1.5, bump=.25, bscale=24), besi=dict(rough=.42, metal=.7, gelap=.6, nscale=6, bump=.15, bscale=50), krom=dict(rough=.22, metal=1), kuningan=dict(rough=.30, metal=.9), keramik=dict(rough=.20, gelap=.86, nscale=3, coat=.7), tembikar=dict(rough=.8, gelap=.5, nscale=6, bump=.25, bscale=40), plastik=dict(rough=.38, gelap=.88, nscale=4, coat=.25), kain=dict(rough=.92, gelap=.72, nscale=6, bump=.3, bscale=90), anyam=dict(rough=.6, bump=.5, bscale=90), daun=dict(rough=.5, gelap=.62, nscale=1.6, coat=.25), kulit=dict(rough=.85, gelap=.5, nscale=5, stretch=(2, 2, .6), bump=.6, bscale=16), karet=dict(rough=.7, gelap=.75, nscale=8, bump=.15, bscale=90), kertas=dict(rough=.85), makanan=dict(rough=.75, gelap=.8, nscale=40, bump=.6, bscale=200), kaca=dict(rough=.05, coat=1, alpha=.16), cair=dict(rough=.06, coat=1))
def bahan(jenis, w=None, pola=None, **k):
    """Bahan dengan warna apa pun. Nama bahan memuat warnanya, jadi dua warna tidak pernah tertukar."""
    c = warna(w); o = dict(_JENIS[jenis]); g = o.pop('gelap', None); o.update(k)
    if g and not pola: o['color2'] = tuple(q * g for q in c)
    if jenis == 'anyam' and not pola: pola = ('kotak', tuple(q * .45 for q in c), .032)
    return mat('pk_%s_%s%s%s' % (jenis, '_'.join('%03d' % round(q * 999) for q in c), '' if not pola else '_' + pola[0] + '%d_' % round(pola[2] * 1000) + '%03d%03d%03d' % tuple(round(q * 999) for q in warna(pola[1])), ''.join(f'_{a}{b}' for a, b in sorted(k.items()))), c, pola=(pola[0], warna(pola[1]), pola[2]) if pola else None, **o)
def pijar(nama, w, kuat): return mat(nama, w, .4, emit=w, power=kuat, fog=False)
# ---------- perakit: semua potongan sebahan jadi satu mesh, supaya ringan
_S = [(a, b, c) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
def _kubus(s, bv):
    """Balok bertepi serong: 24 titik, 26 muka."""
    h = np.array(s) / 2; b = min(bv, .3 * min(s)); V = []; ix = {}
    for i, q in enumerate(_S):
        for a in range(3): v = h - b; v = v.copy(); v[a] = h[a]; ix[i, a] = len(V); V.append(v * q)
    F = []
    for a in range(3):
        o = [x for x in range(3) if x != a]
        for sg in (-1, 1): F.append([ix[_S.index(tuple(sg if x == a else (p if x == o[0] else r) for x in range(3))), a] for p, r in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        for p in (-1, 1):   # tepi sejajar sumbu a
            for r in (-1, 1): m = lambda t: _S.index(tuple(t if x == a else (p if x == o[0] else r) for x in range(3))); F.append([ix[m(-1), o[0]], ix[m(1), o[0]], ix[m(1), o[1]], ix[m(-1), o[1]]])
    F += [[ix[i, a] for a in range(3)] for i in range(8)]; V = np.array(V)
    return V, [f if np.dot(np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[1]]), V[f].mean(0)) > 0 else f[::-1] for f in F]
def _lengkung(P, n=5):
    """Catmull-Rom: titik kasar jadi garis halus."""
    P = np.array(P, float)
    if len(P) < 3: return P
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); O = []
    for i in range(1, len(Q) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): a, b, c, d = Q[i - 1:i + 3]; O.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(O + [P[-1]])
class Rakit:
    """k = balok, p = pipa, b = benda putar (bubut), o = bola, i = bantalan empuk. jadi() menyatukannya."""
    def __init__(s, e): s.e, s.K, s.L = e, {}, {}
    def _t(s, D, m, V, F): q = D.setdefault(m.name, (m, [], [], [0])); q[1].append(np.asarray(V, float)); q[2].extend([[i + q[3][0] for i in f] for f in F]); q[3][0] += len(V)
    def k(s, m, x, y, z, sx, sy, sz, r=None, bv=.004):
        V, F = _kubus((sx, sy, sz), bv)
        if r: V = V @ np.array(Euler([math.radians(q) for q in r]).to_matrix()).T
        s._t(s.K, m, V + [x, y, z], F); return s
    def p(s, m, P, r, r2=None, n=8, halus=True):
        P = _lengkung(P) if halus else np.array(P, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-12; R = np.linspace(r, r if r2 is None else r2, len(P)); u = np.cross(T[0], [0, 0, 1] if abs(T[0][2]) < .9 else [1, 0, 0]); V = []; a = np.linspace(0, 2 * pi, n, endpoint=False)
        for q, t, w in zip(P, T, R): u = u - t * (u @ t); u /= np.linalg.norm(u); v = np.cross(t, u); V.append(q + w * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * v))
        N = len(P); F = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(N - 1) for j in range(n)] + [list(range(n))[::-1], [(N - 1) * n + j for j in range(n)]]; s._t(s.L, m, np.concatenate(V), F); return s
    def b(s, m, prof, at=(0, 0, 0), n=28, ax='Z', lonjong=1):
        """prof = [(jari-jari, tinggi), ..] dari bawah ke atas."""
        a = np.linspace(0, 2 * pi, n, endpoint=False); V = np.array([[(r * cos(t), r * lonjong * sin(t), h) for t in a] for r, h in prof]).reshape(-1, 3); N = len(prof); V = {'Z': V, 'Y': V[:, [0, 2, 1]] * [1, -1, 1], 'X': V[:, [2, 1, 0]] * [1, 1, -1]}[ax]
        s._t(s.L, m, V + np.array(at), [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(N - 1) for j in range(n)]); return s
    def o(s, m, at, r, n=16): r = r if hasattr(r, '__len__') else (r,) * 3; return s.i(m, at, [2 * q for q in r], 1, 1, n)
    def i(s, m, at, uk, e1=.3, e2=.3, n=40, gembung=0):
        """Superelips: e kecil = kotak membulat (kasur, jok), e besar = bantal."""
        w = lambda x, e: np.sign(x) * np.abs(x) ** e; U, W = n, max(8, n // 2); a = np.linspace(-pi, pi, U, endpoint=False); b = np.linspace(-pi / 2 + 1e-3, pi / 2 - 1e-3, W); B, A = np.meshgrid(b, a, indexing='ij'); X = np.stack([w(np.cos(B), e1) * w(np.cos(A), e2) * uk[0] / 2, w(np.cos(B), e1) * w(np.sin(A), e2) * uk[1] / 2, w(np.sin(B), e1) * uk[2] / 2], -1)
        if gembung: X[..., 2] *= 1 - gembung * np.maximum(np.abs(X[..., 0] / uk[0] * 2), np.abs(X[..., 1] / uk[1] * 2)) ** 2.2
        s._t(s.L, m, X.reshape(-1, 3) + np.array(at), [[i * U + j, i * U + (j + 1) % U, (i + 1) * U + (j + 1) % U, (i + 1) * U + j] for i in range(W - 1) for j in range(U)] + [list(range(U))[::-1], [(W - 1) * U + j for j in range(U)]]); return s
    def m(s, m, V, F): s._t(s.L, m, V, F); return s
    def jadi(s, nama='rakit'):
        O = []
        for D, kubus in ((s.K, 1), (s.L, 0)):
            for m, V, F, _ in D.values():
                o = mesh(nama, np.concatenate(V), F, m, s.e); O.append(o)
                if kubus: o.modifiers.new('w', 'WEIGHTED_NORMAL')
                else: o.data.set_sharp_from_angle(angle=.75)
        s.K, s.L = {}, {}; return O
class Benda:
    def __init__(s, nama, x=0, y=0, z=0, putar=0, induk=None, atas=0, kotak=(0, 0), nempel=False, **k):
        s.nama = nama; s.e = empty(nama, (x, y, z), induk); s.e.rotation_euler.z = math.radians(putar); s.atas, s.kotak = atas, kotak; s.__dict__.update(k)
        if nempel: s.e['tempel'] = 1       # benda kecil / tanaman: dilewati cek_tembus.py
    def taruh(s, x, y, z=0, putar=None):
        s.e.location = (x, y, z)
        if putar is not None: s.e.rotation_euler.z = math.radians(putar)
        return s
    def matriks(s):
        M = Matrix.Identity(4); o = s.e
        while o: M = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale) @ M; o = o.parent
        return M
    def titik(s, x=0, y=0, z=0): return s.matriks() @ Vector((x, y, z))
    def di(s, x=0, y=0, naik=0): """Titik dunia di atas permukaan (meja, kasur, papan rak): piring(*m.di(.1, 0))."""; return tuple(s.titik(x, y, s.atas + naik))
    def arah(s, x=0, y=-1, z=0): return (s.matriks().to_3x3() @ Vector((x, y, z))).normalized()
    @property
    def putar(s): return math.degrees(s.matriks().to_euler().z)
GAYA = {}
def _pilih(benda, gaya, *L):
    GAYA[benda] = L; assert gaya in L, f'{benda}: gaya {gaya!r} tidak ada. Pilihan: {", ".join(L)}'
def _uk(ukuran, bawaan): return tuple(b if u is None else u for u, b in zip(list(ukuran or ()) + [None] * 3, bawaan))
# ---------- pintu dan jendela
def _isi_daun(K, gaya, w, h, m, mk, kn, x0, T=.04):
    """Satu daun pintu: x dari x0 ke x0 + w (w boleh negatif = engsel kanan), tebal y 0..T."""
    q = 1 if w > 0 else -1; W = abs(w); X = lambda u: x0 + q * u; y = T / 2; zb = .008; zt = zb + h
    if gaya == 'tua':
        n = max(4, round(W / .105)); [K.k(m, X((i + .5) * W / n), y + (.0015 if i % 2 else -.0015), zb + h / 2, W / n - .004, T - .003, h) for i in range(n)]; [K.k(mk, X(W / 2), T + .010, zb + h * z, W - .10, .020, .10) for z in (.14, .50, .86)]
    elif gaya in ('polos', 'besi', 'mandi'):
        K.k(m, X(W / 2), y, zb + h / 2, W, T, h)
        if gaya == 'besi': [K.k(mk, X(W / 2), y + s * (T / 2 - .001), zb + h * z, W - .02, .011, .05) for s in (-1, 1) for z in (.03, .50, .97)]; [K.k(mk, X(u), y + s * (T / 2 - .001), zb + h / 2, .05, .011, h - .02) for s in (-1, 1) for u in (.035, W - .035)]
        if gaya == 'mandi': [K.k(mk, X(W / 2), y + s * (T / 2 + .002), zb + .16 + i * .035, W * .62, .010, .014, (25 * s, 0, 0)) for s in (-1, 1) for i in range(6)]; [K.k(mk, X(u), y + s * (T / 2 + .002), zb + h / 2, .035, .008, h - .01) for s in (-1, 1) for u in (.022, W - .022)]
    else:
        b = .10; [K.k(m, X(u), y, zb + h / 2, b, T, h) for u in (b / 2, W - b / 2)]; Z = {'panel': (.05, .44, .97), 'kaca': (.05, .40, .97), 'krepyak': (.05, .46, .97)}[gaya]; [K.k(m, X(W / 2), y, zb + h * z, W - 2 * b + .01, T, .11) for z in Z]; L = [(zb + h * a + .055, zb + h * c - .055) for a, c in zip(Z, Z[1:])]; iw = W - 2 * b
        for i, (a, c) in enumerate(L):
            if gaya == 'krepyak': n = round((c - a) / .048); [K.k(mk, X(W / 2), y, a + (j + .5) * (c - a) / n, iw + .008, .042, .009, (38, 0, 0), .002) for j in range(n)]
            elif gaya == 'kaca' and i == 1: K.k(kn['kaca'], X(W / 2), y, (a + c) / 2, iw + .01, .005, c - a + .01, bv=.001); K.k(m, X(W / 2), y, (a + c) / 2, .028, T * .7, c - a); K.k(m, X(W / 2), y, (a + c) / 2, iw, T * .7, .028)
            else: K.k(m, X(W / 2), y, (a + c) / 2, iw + .01, T * .45, c - a + .01); K.k(mk, X(W / 2), y, (a + c) / 2, iw - .09, T * .82, c - a - .09, bv=.012)
def pintu(x=0, y=0, z=0, putar=0, gaya='panel', warna=None, buka=0, ukuran=None, daun=1, engsel='kiri', ayun='dalam', kusen=True, warna_kusen=None, tebal=.10, nomor=None, grendel=False, induk=None):
    """(x, y) = tengah lubang pintu di tengah tebal dinding; -Y = sisi ruangan. buka = derajat. ayun 'dalam' = ke arah -Y, 'luar' = ke +Y. ukuran = (lebar, tinggi). daun=2 = pintu ganda.
    .buka(derajat[, derajat kanan])  .gagang(sisi='depan'|'belakang') dan .ketuk() = titik dunia untuk tangan  .geser_grendel(0..1)"""
    _pilih('pintu', gaya, 'tua', 'panel', 'polos', 'kaca', 'krepyak', 'besi', 'mandi'); warna = warna or {'besi': 'abu tua', 'mandi': 'biru muda'}.get(gaya, 'cokelat'); w, h = _uk(ukuran, (.82 if daun == 1 else 1.30, 2.05))[:2]; T = .04; logam = gaya == 'besi'; jn = 'besi' if logam else 'plastik' if gaya == 'mandi' else 'kayu' if sum(globals()['warna'](warna)) < .75 else 'catkayu'; c = globals()['warna'](warna); m = bahan(jn, c); mk = bahan(jn, tuple(q * .72 for q in c)); kn = dict(kaca=bahan('kaca', (.10, .13, .15)))
    B = Benda('pintu', x, y, z, putar, induk, kotak=(w + .14, tebal + .04), lubang=(w + .13, h + .065), lebar=w, tinggi=h, sudut=[0, 0], daun=[]); K = Rakit(B.e); mq = bahan('kayu' if not logam else 'besi', warna_kusen or tuple(q * .66 for q in c)); sy = 1 if ayun == 'dalam' else -1; yp = -sy * (tebal / 2 + .02); D = tebal + .04
    if kusen:
        [K.k(mq, q * (w / 2 + .035), 0, (h + .07) / 2, .07, D, h + .07) for q in (-1, 1)]; K.k(mq, 0, 0, h + .035 + .012, w + .001, D, .070)
        yh = yp + sy * (T + (.026 if logam else .014)); [K.k(mq, q * (w / 2 - .007), yh, h / 2, .014, .022, h) for q in (-1, 1)]; K.k(mq, 0, yh, h + .005, w, .022, .016); K.jadi('kusen')
    lg = bahan('besi' if gaya in ('tua', 'besi') else 'krom' if gaya == 'mandi' else 'kuningan', 'besi' if gaya in ('tua', 'besi') else 'krom' if gaya == 'mandi' else 'emas'); S = [1 if engsel == 'kiri' else -1] if daun == 1 else [1, -1]
    for s in S:
        e = empty('engsel', (-s * (w / 2 - .004), yp, 0), B.e); wd = w - .008 if daun == 1 else w / 2 - .006; K = Rakit(e); K2 = Rakit(e); _isi_daun(K, gaya, s * wd, h - .012, m, mk, kn, 0, T)
        if sy < 0:   # cermin y: daun dibuat di sisi +Y
            for D_ in (K.K, K.L):
                for q in D_.values(): q[1][:] = [v * [1, -1, 1] for v in q[1]]; q[2][:] = [f[::-1] for f in q[2]]
        xg = s * (wd - .065); zg = 1.02; yt = lambda d: sy * T / 2 + d * (T / 2)     # d = -1 sisi -Y, +1 sisi +Y
        for d in (-1, 1):
            y0 = yt(d) + (d * .020 if gaya == 'tua' and d == sy else 0)
            if gaya == 'tua': K2.k(lg, xg, y0 + d * .003, zg, .045, .006, .15); K2.p(lg, [(xg, y0 + d * .004, zg + .055), (xg, y0 + d * .042, zg + .045), (xg, y0 + d * .046, zg), (xg, y0 + d * .042, zg - .045), (xg, y0 + d * .004, zg - .055)], .007)
            elif gaya in ('polos', 'kaca', 'mandi'): K2.k(lg, xg, y0 + d * .003, zg, .040, .006, .18); K2.p(lg, [(xg, y0, zg + .02), (xg, y0 + d * .052, zg + .02)], .008); K2.p(lg, [(xg + s * .006, y0 + d * .052, zg + .02), (xg - s * .11, y0 + d * .052, zg + .016)], .009, .007)
            else: K2.b(lg, [(0, 0), (.026, 0), (.026, .005), (.010, .008), (.010, .030), (.024, .038), (.027, .050), (.020, .062), (0, .066)], (xg, y0, zg), ax='Y') if d < 0 else K2.b(lg, [(0, 0), (.026, 0), (.026, -.005), (.010, -.008), (.010, -.030), (.024, -.038), (.027, -.050), (.020, -.062), (0, -.066)][::-1], (xg, y0, zg), ax='Y')
        [K2.p(lg, [(-s * .001, -sy * .003, zz - .04), (-s * .001, -sy * .003, zz + .04)], .006) for zz in (.25, 1.05, h - .22)]
        if nomor is not None and s == S[0]: K2.k(bahan('plastik', 'putih'), s * wd / 2, yt(-1) - .004, 1.72, .17, .008, .13)
        K.jadi('daun_p'); K2.jadi('gagang'); B.daun.append((e, s))
        if nomor is not None and s == S[0]: teks(str(nomor), .095, bahan('plastik', 'hitam'), e, (s * wd / 2, yt(-1) - .010, 1.72))
        if grendel and s == S[0]:
            y0 = yt(-1); K3 = Rakit(e); [K3.k(lg, xg + s * u, y0 - .008, 1.32, .020, .022, .040) for u in (-.10, .0)]; K3.jadi('kait'); g = empty('grendel', (0, 0, 0), e); K3 = Rakit(g); K3.p(lg, [(xg - s * .13, y0 - .012, 1.32), (xg + s * .045, y0 - .012, 1.32)], .0075); K3.p(lg, [(xg - s * .06, y0 - .012, 1.32), (xg - s * .06, y0 - .050, 1.32)], .006); K3.jadi('batang_g'); kait = (Rakit(B.e), s * (w / 2 + .012), yp + y0 - .012) if daun == 1 else (None, s * (wd - .020), y0 - .010); B.geser_grendel = lambda q: g.location.__setitem__(0, s * .070 * q)
    if grendel: K3 = kait[0] or Rakit(B.daun[1][0]); K3.k(lg, kait[1], kait[2], 1.32, .024, .026, .045); K3.jadi('kait_kusen')
    def _buka(a, b=None):
        for i, (e, s) in enumerate(B.daun): v = a if i == 0 or b is None else b; B.sudut[i] = v; e.rotation_euler.z = -s * sy * math.radians(max(0, min(172, v)))
    def _pt(xl, yl, zl, i=0): e, s = B.daun[i]; return B.matriks() @ Matrix.LocRotScale(e.location, e.rotation_euler, e.scale) @ Vector((s * xl, yl, zl))
    wd = w - .008 if daun == 1 else w / 2 - .006; B.buka = _buka; B.gagang = lambda sisi='depan', i=0: _pt(wd - .065, sy * T / 2 + (-1 if sisi == 'depan' else 1) * (T / 2 + .045), 1.02, i); B.ketuk = lambda sisi='depan', tinggi=1.38, i=0: _pt(wd * .55, sy * T / 2 + (-1 if sisi == 'depan' else 1) * T / 2, tinggi, i); B.buka(buka); return B
def gorden(x=0, y=0, z=0, putar=0, lebar=1.3, tinggi=1.3, warna='krem', buka=0, pola=None, rel=True, tembus=0, induk=None):
    """Dua kain di rel. (x, y, z) = tengah tepi BAWAH kain. .buka(0..1) atau .buka(kiri, kanan). tembus = seberapa terang kain disinari dari luar (0..1)."""
    c = globals()['warna'](warna); B = Benda('gorden', x, y, z, putar, induk, nempel=True, kain=[]); m = bahan('kain', c, pola, **(dict(emit=c, power=round(tembus, 2)) if tembus else {})); U, V = max(24, int(lebar * 52)), 10; hw = lebar / 2 + .02
    if rel: K = Rakit(B.e); K.p(bahan('kayu', 'cokelat tua'), [(-hw - .06, .012, tinggi + .012), (hw + .06, .012, tinggi + .012)], .010, halus=False); [K.o(bahan('kayu', 'cokelat tua'), (q * (hw + .065), .012, tinggi + .012), .018) for q in (-1, 1)]; [K.k(bahan('besi', 'besi'), q * (hw + .03), .040, tinggi + .012, .012, .056, .012) for q in (-1, 1)]; K.jadi('rel')
    for q in (1, -1):
        e = empty('kain_g', (-q * hw, 0, 0), B.e); X = np.linspace(0, hw + .012, U); Z = np.linspace(tinggi, 0, V); A, C = np.meshgrid(X, Z, indexing='ij'); P = np.stack([q * A, (.013 + .012 * (1 - C / tinggi)) * np.sin(A * 62 + .3 * np.sin(C * 4)) + .005 * np.sin(A * 23 + C * 3) - .004 * q, C], -1).reshape(-1, 3); o = mesh('gorden', P, [(i * V + j, (i + 1) * V + j, (i + 1) * V + j + 1, i * V + j + 1) for i in range(U - 1) for j in range(V - 1)], m, e); B.kain.append(e)
    def _buka(a, b=None):
        for e, v in zip(B.kain, (a, a if b is None else b)): e.scale.x = 1 - .82 * max(0, min(1, v))
    B.buka = _buka; B.buka(*(buka if hasattr(buka, '__len__') else (buka,))); return B
def jendela(x=0, y=0, z=0, putar=0, gaya='kaca', warna='cokelat', ukuran=None, sengkang=.95, buka=0, daun=2, teralis=False, tirai=None, cahaya=None, tebal=.10, induk=None):
    """(x, y) = tengah lubang di tengah tebal dinding, -Y = sisi ruangan. ukuran = (lebar, tinggi), sengkang = tinggi ambang bawah. Daun membuka ke luar (+Y).
    cahaya: None = kaca bening, 'malam' / 'siang' / 'sore' = kaca bersinar tanpa perlu halaman. tirai = warna gorden. .buka(derajat) .sibak(0..1)"""
    _pilih('jendela', gaya, 'kaca', 'kotak', 'krepyak', 'nako', 'mati'); w, h = _uk(ukuran, (1.10, 1.15))[:2]; c = globals()['warna'](warna); m = bahan('kayu' if sum(c) < .75 else 'catkayu', c); mk = bahan('kayu' if sum(c) < .75 else 'catkayu', tuple(q * .66 for q in c)); D = tebal + .05; z0 = sengkang
    kc = {None: bahan('kaca', (.10, .13, .15)), 'malam': pijar('pk_kc_malam', (.22, .38, .66), .85), 'siang': pijar('pk_kc_siang', (.92, .95, .90), 3.0), 'sore': pijar('pk_kc_sore', (1, .55, .24), 1.8)}[cahaya]
    B = Benda('jendela', x, y, z, putar, induk, lubang=(w + .13, h + .13), sengkang=z0, dasar=z0 - .065, lebar=w, tinggi=h, daun=[], kotak=(w + .14, D)); K = Rakit(B.e); [K.k(mk, q * (w / 2 + .035), 0, z0 + h / 2, .07, D, h + .14) for q in (-1, 1)]; [K.k(mk, 0, 0, z0 + h / 2 + q * (h / 2 + .035), w + .001, D, .07) for q in (-1, 1)]; K.k(mk, 0, -.012, z0 - .082, w + .24, D + .05, .026)
    if teralis: ms = bahan('besi', 'abu tua'); n = max(3, round(w / .13)); [K.p(ms, [(-w / 2 + (i + 1) * w / (n + 1), -tebal * .30, z0 - .005), (-w / 2 + (i + 1) * w / (n + 1), -tebal * .30, z0 + h + .005)], .0065, halus=False) for i in range(n)]; [K.k(ms, 0, -tebal * .30, z0 + h * u, w + .006, .012, .016) for u in (.25, .75)]
    if gaya == 'nako':
        n = max(4, round(h / .125)); e = empty('nako', (0, 0, 0), B.e); B.bilah = []
        for i in range(n): f = empty('bilah', (0, .0, z0 + (i + .5) * h / n), e); K2 = Rakit(f); K2.k(kc, 0, 0, 0, w - .03, .006, h / n + .018, bv=.001); K2.jadi('kaca_n'); B.bilah.append(f)
        lg = bahan('krom', 'krom'); [K.k(lg, q * (w / 2 - .008), 0, z0 + h / 2, .014, .034, h) for q in (-1, 1)]; B.buka = lambda a, b=None: [f.rotation_euler.__setitem__(0, math.radians(-12 - a)) for f in B.bilah]
    elif gaya == 'mati':
        K.k(kc, 0, .01, z0 + h / 2, w + .01, .006, h + .01, bv=.001); [K.k(m, (i / 3 - .5) * w, .01, z0 + h / 2, .035, .035, h) for i in (1, 2)]; K.k(m, 0, .01, z0 + h * .62, w, .033, .035); B.buka = lambda a=0, b=None: None
    else:
        S = [1, -1] if daun == 2 else [1]; wd = w / daun - .005
        for s in S:
            e = empty('engsel_j', (-s * (w / 2 - .003), tebal / 2 + .024, 0), B.e); K2 = Rakit(e); X = lambda u: s * u; T = .035; y_ = -T / 2; [K2.k(m, X(u), y_, z0 + h / 2, .055, T, h - .008) for u in (.0275, wd - .0275)]; [K2.k(m, X(wd / 2), y_, z0 + h / 2 + q * (h / 2 - .036), wd - .10, T, .062) for q in (-1, 1)]; iw, ih = wd - .11, h - .13
            if gaya == 'krepyak': n = round(ih / .042); [K2.k(mk, X(wd / 2), y_, z0 + h / 2 - ih / 2 + (j + .5) * ih / n, iw + .008, .036, .008, (38, 0, 0), .002) for j in range(n)]
            else:
                K2.k(kc, X(wd / 2), y_, z0 + h / 2, iw + .01, .005, ih + .01, bv=.001)
                if gaya == 'kotak': [K2.k(m, X(wd / 2), y_, z0 + h / 2 + ih * (u - .5), iw, .022, .022) for u in (1 / 3, 2 / 3)]
            lg = bahan('kuningan', 'emas'); K2.k(lg, X(wd - .028), -T - .006, z0 + h * .45, .016, .012, .09); K2.p(lg, [(X(wd - .028), -T - .008, z0 + h * .45), (X(wd - .028), -T - .030, z0 + h * .45), (X(wd - .028), -T - .034, z0 + h * .45 + .06)], .0045); K2.jadi('daun_j'); B.daun.append((e, s))
        def _buka(a, b=None):
            for i, (e, s) in enumerate(B.daun): e.rotation_euler.z = s * math.radians(max(0, min(165, a if i == 0 or b is None else b)))
        B.buka = _buka
    K.jadi('kusen_j'); B.buka(*(buka if hasattr(buka, '__len__') else (buka,))); B.tirai = None
    if tirai is not None: B.tirai = gorden(0, -(D / 2 + .062), z0 - .12, 0, w + .16, h + .27, tirai, tembus={None: 0, 'malam': .05, 'siang': .55, 'sore': .35}[cahaya], induk=B.e)
    B.sibak = lambda a, b=None: B.tirai and B.tirai.buka(a, b); return B
# ---------- meja, kursi, kasur
def _kaki(K, m, w, d, h, t=.05, masuk=.02, z=0): [K.k(m, a * (w / 2 - t / 2 - masuk), b * (d / 2 - t / 2 - masuk), z + h / 2, t, t, h) for a in (-1, 1) for b in (-1, 1)]
def meja(x=0, y=0, z=0, putar=0, gaya='kayu', warna=None, ukuran=None, laci=0, taplak=None, induk=None):
    """.atas = tinggi permukaan; .di(x, y) = titik dunia di atasnya."""
    _pilih('meja', gaya, 'kayu', 'tamu', 'bulat', 'belajar', 'nakas', 'plastik', 'dapur'); W = {'kayu': (1.10, .65, .74), 'tamu': (1.05, .55, .44), 'bulat': (.90, .90, .74), 'belajar': (1.10, .55, .75), 'nakas': (.44, .40, .52), 'plastik': (.80, .80, .72), 'dapur': (1.60, .58, .82)}; w, d, h = _uk(ukuran, W[gaya]); c = globals()['warna'](warna, {'plastik': 'putih tulang', 'dapur': 'krem'}.get(gaya, 'cokelat')); m = bahan('kayu' if gaya != 'plastik' else 'plastik', c); mx = bahan('kayux' if gaya != 'plastik' else 'plastik', c); mk = bahan('kayu', tuple(q * .7 for q in c)); kn = bahan('kuningan', 'emas'); B = Benda('meja', x, y, z, putar, induk, atas=h, kotak=(w, d), ukuran=(w, d, h)); K = Rakit(B.e); t = .035
    if gaya in ('kayu', 'tamu', 'belajar'):
        K.k(mx, 0, 0, h - t / 2, w, d, t, bv=.006); _kaki(K, mk, w, d, h - t, .055, .03); [K.k(mk, 0, b * (d / 2 - .058), h - t - .045, w - .17, .024, .09) for b in (-1, 1)]; [K.k(mk, a * (w / 2 - .058), 0, h - t - .045, .024, d - .17, .09) for a in (-1, 1)]
        if gaya == 'tamu': K.k(mx, 0, 0, .13, w - .13, d - .13, .022)
        if gaya == 'belajar': laci = laci or 1; K.k(mk, 0, d / 2 - .058, .30, w - .17, .022, .30)
    elif gaya == 'nakas': K.k(mx, 0, 0, h - .0125, w + .02, d + .02, .025); K.k(m, 0, .005, (h + .06) / 2, w, d - .01, h - .085); _kaki(K, mk, w, d, .07, .045, .01); laci = laci or 2
    elif gaya == 'dapur':
        ub = bahan('keramik', 'putih'); tb = bahan('tembok', c); K.k(ub, 0, 0, h - .025, w, d, .05, bv=.006); [K.k(tb, a * (w / 2 - .04), .02, (h - .05) / 2, .08, d - .05, h - .05) for a in (-1, 0, 1)]
    elif gaya == 'plastik': K.i(mx, (0, 0, h - .02), (w, d, .04), .25, .16, 48); [K.p(m, [(a * (w / 2 - .09), b * (d / 2 - .09), h - .03), (a * (w / 2 - .045), b * (d / 2 - .045), .012)], .030, .022, 10) for a in (-1, 1) for b in (-1, 1)]; [K.b(m, [(0, .0), (.026, .0), (.026, .02), (0, .02)], (a * (w / 2 - .045), b * (d / 2 - .045), 0), 12) for a in (-1, 1) for b in (-1, 1)]; [K.k(m, 0, b * (d / 2 - .06), h - .055, w - .20, .02, .05) for b in (-1, 1)]; [K.k(m, a * (w / 2 - .06), 0, h - .055, .02, d - .20, .05) for a in (-1, 1)]
    else: r = w / 2; K.b(mx, [(0, h - t), (r - .012, h - t), (r, h - t + .010), (r, h - .008), (r - .010, h), (0, h)], n=56, lonjong=d / w); K.b(mk, [(0, .10), (.045, .10), (.055, .16), (.034, .24), (.050, .42), (.034, h - .14), (.075, h - t), (0, h - t)], n=20); [K.p(mk, [(.03 * cos(a), .03 * sin(a), .17), (r * .32 * cos(a), r * .32 * sin(a), .13), (r * .62 * cos(a), r * .62 * sin(a), .018)], .026, .020) for a in np.arange(4) * pi / 2 + pi / 4]
    if laci:
        if gaya == 'nakas': hh = (h - .125) / laci; L = [(0, .085 + hh * (i + .5), w - .05, hh - .014) for i in range(laci)]; yf = -d / 2 + .004
        else: lw = min(.42, (w - .20) / laci); L = [(w / 2 - .10 - lw * (i + .5), h - t - .062, lw - .012, .105) for i in range(laci)]; yf = -d / 2 + .046
        for xx, zz, a, b in L: K.k(m, xx, yf - .008, zz, a, .018, b); K.o(kn, (xx, yf - .028, zz), .013)
    if taplak is not None:   # kain jatuh di tepi meja, berlipat kecil
        mt = bahan('kain', taplak); n = 26; g = .010; J = .17; V, F = [], []; hw, hd = w / 2 + g, d / 2 + g; P = [(-hw + 2 * hw * i / n, -hd) for i in range(n)] + [(hw, -hd + 2 * hd * i / n) for i in range(n)] + [(hw - 2 * hw * i / n, hd) for i in range(n)] + [(-hw, hd - 2 * hd * i / n) for i in range(n)]; N = len(P)
        for r_, zz in ((0, h + .003), (.35, h - .010), (.7, h - J * .55), (1, h - J)): V += [(px * (1 + (.010 + .010 * sin(i * .9)) * r_), py * (1 + (.012 + .014 * sin(i * .9)) * r_), zz + .010 * r_ * sin(i * .45)) for i, (px, py) in enumerate(P)]
        F = [[q * N + i, q * N + (i + 1) % N, (q + 1) * N + (i + 1) % N, (q + 1) * N + i][::-1] for q in range(3) for i in range(N)] + [list(range(N))]; K.m(mt, V, F); B.atas = h + .004
    K.jadi('meja'); return B
def kursi(x=0, y=0, z=0, putar=0, gaya='kayu', warna=None, ukuran=None, jok=None, induk=None):
    """Orang duduk menghadap -Y (arah kursi). Duduk: sikap(n, 'duduk', t, kursi=k). .duduk = tinggi dudukan, .tepi = jarak pusat ke tepi depan. ukuran = (lebar, dalam, tinggi dudukan). jok = warna bantalan."""
    _pilih('kursi', gaya, 'kayu', 'makan', 'tamu', 'rotan', 'plastik', 'bangku', 'bakso', 'sofa', 'kantor'); W = {'kayu': (.48, .46, .43, 'cokelat'), 'makan': (.44, .43, .44, 'jati'), 'tamu': (.64, .58, .40, 'jati'), 'rotan': (.62, .56, .41, 'rotan'), 'plastik': (.55, .47, .42, 'hijau'), 'bangku': (1.30, .40, .42, 'cokelat'), 'bakso': (.36, .36, .44, 'merah'), 'sofa': (1.70, .82, .42, 'cokelat tua'), 'kantor': (.48, .47, .45, 'hitam')}[gaya]
    w, d, h = _uk(ukuran, W[:3]); c = globals()['warna'](warna, W[3]); m = bahan('kayu', c); mx = bahan('kayux', c); mj = bahan('kain', jok or 'merah tua'); B = Benda('kursi', x, y, z, putar, induk, atas=h, kotak=(w, d), duduk=h, tepi=d / 2, gaya=gaya, sandar={'kayu': d / 2 - .031, 'makan': d / 2 - .032, 'tamu': d / 2 - .118, 'rotan': d / 2 - .02, 'plastik': d / 2 - .02, 'sofa': d / 2 - .24, 'kantor': d / 2 - .045}.get(gaya), lengan={'kayu': (w / 2 - .022, -d / 2 + .07, h + .25), 'tamu': (w / 2 - .022, -d / 2 + .08, h + .25), 'rotan': (w / 2, -d / 2 + .12, h + .225), 'plastik': (w / 2 + .006, -d / 4 + .02, h + .222)}.get(gaya)); K = Rakit(B.e); J = Rakit(B.e); t = .045      # J = dudukan: memang tertekan pantat, dilewati cek_tembus.py
    if gaya in ('kayu', 'makan', 'tamu'):
        lengan = gaya != 'makan'; tj = .055 if jok is not None or gaya == 'tamu' else 0; hs = h - tj; hb = h + (.52 if gaya != 'tamu' else .50); K.k(mx, 0, -.002, hs - .0175, w - .006, d - .010, .035, bv=.008); xb = w / 2 - t / 2
        [K.k(m, a * xb, d / 2 - t / 2, hb / 2, t, t, hb) for a in (-1, 1)]; [K.k(m, a * xb, -d / 2 + t / 2 + .005, ((h + .22) if lengan else hs - .03) / 2, t, t, (h + .22) if lengan else hs - .03) for a in (-1, 1)]; [K.k(m, a * xb, 0, .17, .024, d - .08, .035) for a in (-1, 1)]; K.k(m, 0, 0, .17, w - .08, .035, .024); [K.k(m, 0, -b * (d / 2 - .03), hs - .06, w - .09, .022, .06) for b in (-1, 1)]
        if lengan: [K.k(m, a * xb, -.008, h + .235, .062, d + .02, .030, bv=.008) for a in (-1, 1)]
        if gaya == 'tamu': [K.k(mx, 0, d / 2 - .022, zz, w - .08, .025, .07) for zz in (h + .06, hb - .03)]; [K.k(m, u, d / 2 - .022, h + .26, .035, .018, .36) for u in np.linspace(-w / 2 + .11, w / 2 - .11, 5)]
        elif gaya == 'kayu': [K.k(mx, 0, d / 2 - .020, zz, w - .08, .022, .085, bv=.008) for zz in (h + .16, h + .31, h + .46)]
        else: K.k(mx, 0, d / 2 - .020, hb - .05, w - .08, .024, .10, bv=.010); [K.k(m, u, d / 2 - .020, h + .22, .030, .016, .42) for u in np.linspace(-w / 2 + .10, w / 2 - .10, 4)]
        if tj: J.i(mj, (0, -.012, hs + tj / 2), (w - .08, d - .06, tj), .45, .2)
        if gaya == 'tamu': K.i(mj, (0, d / 2 - .075, h + .24), (w - .12, .085, .36), .4, .35)
    elif gaya == 'rotan':
        an = bahan('anyam', c); r = .016; K.k(an, 0, 0, h - .015, w - .06, d - .04, .030, bv=.012); [K.p(m, L, r) for a in (-1, 1) for L in ([(a * (w / 2 - .05), -d / 2 + .02, .003), (a * (w / 2 - .02), -d / 2 + .01, h * .7), (a * (w / 2), -d / 2 + .05, h + .19), (a * (w / 2), .06, h + .22), (a * (w / 2 - .02), d / 2 + .02, h + .44)], [(a * (w / 2 - .05), d / 2 - .02, .003), (a * (w / 2 - .04), d / 2 - .02, h), (a * (w / 2 - .035), d / 2 + .035, h + .44)])]; K.p(m, [(-w / 2 + .02, d / 2 + .02, h + .44), (-w / 4, d / 2 + .055, h + .53), (w / 4, d / 2 + .055, h + .53), (w / 2 - .02, d / 2 + .02, h + .44)], r); [K.p(m, [(a * (w / 2 - .035), -d / 2 + .02, .15), (a * (w / 2 - .045), d / 2 - .02, .15)], .011) for a in (-1, 1)]; K.p(m, [(-w / 2 + .04, -d / 2 + .02, .15), (w / 2 - .04, -d / 2 + .02, .15)], .011)
        n = 9; V = [(a * (w / 2 - .04), d / 2 - .015 + .05 * j / n + (.012 if s_ else 0), h - .01 + (.45 + .06 * (1 - a * a)) * j / n) for s_ in (0, 1) for j in range(n + 1) for a in (-1, -.5, 0, .5, 1)]; q = 5 * (n + 1); F = [[j * 5 + i, j * 5 + i + 1, j * 5 + i + 6, j * 5 + i + 5] for j in range(n) for i in range(4)]; K.m(an, V, F + [[i + q for i in f[::-1]] for f in F])
        if jok is not None: J.i(mj, (0, -.01, h + .02), (w - .12, d - .10, .05), .5, .25); B.duduk = B.atas = h + .04
    elif gaya == 'plastik':
        m = bahan('plastik', c); J.i(m, (0, 0, h - .015), (w - .06, d, .035), .35, .25, 48); [K.p(m, [(a * (w / 2 - .05), b * (d / 2 - .04), h - .02), (a * (w / 2 - .005), b * (d / 2 + .005), .012)], .024, .019, 10) for a in (-1, 1) for b in (-1, 1)]; [K.b(m, [(0, 0), (.023, 0), (.023, .02), (0, .02)], (a * (w / 2 - .005), b * (d / 2 + .005), 0), 12) for a in (-1, 1) for b in (-1, 1)]
        U, n = 13, 12; V = []
        for s_ in (0, .012):   # sandaran melengkung menerus ke lengan
            for j in range(n):
                for i in range(U): a = -1 + 2 * i / (U - 1); th = a * 1.02; v = j / (n - 1); V.append(((w / 2 - .02 + .015 * v) * sin(th) / sin(1.02), (d / 2 - .02 + .06 * v + s_) * (1 - 1.02 * (1 - cos(th))), h - .02 + v * (.44 - .20 * abs(a) ** 3)))
        q = U * n; F = [[j * U + i, j * U + i + 1, (j + 1) * U + i + 1, (j + 1) * U + i] for j in range(n - 1) for i in range(U - 1) if not (i % 2 and 2 < j < n - 3 and 1 < i < U - 2)]; K.m(m, V, F + [[i + q for i in f[::-1]] for f in F]); [K.p(m, [(a * (w / 2 - .02), .02, h + .215), (a * (w / 2 + .012), -d / 4, h + .20), (a * (w / 2 - .035), -d / 2 + .035, h - .015)], .018) for a in (-1, 1)]
    elif gaya in ('bangku', 'bakso'):
        if gaya == 'bangku': K.k(mx, 0, 0, h - .02, w, d, .04, bv=.008); _kaki(K, m, w, d, h - .04, .055, .04); [K.k(m, a * (w / 2 - .068), 0, .16, .03, d - .15, .05) for a in (-1, 1)]; K.k(mx, 0, 0, .16, w - .15, .03, .05)
        else: m = bahan('plastik', c); K.i(m, (0, 0, h - .015), (w * .86, d * .86, .03), .4, .3, 40); [K.p(m, [(a * w * .33, b * d * .33, h - .02), (a * w * .47, b * d * .47, .012)], .022, .018, 10) for a in (-1, 1) for b in (-1, 1)]; [K.b(m, [(0, 0), (.022, 0), (.022, .02), (0, .02)], (a * w * .47, b * d * .47, 0), 12) for a in (-1, 1) for b in (-1, 1)]; [K.k(m, 0, b * d * .375, h - .11, w * .70, .012, .05) for b in (-1, 1)]; [K.k(m, a * w * .375, 0, h - .11, .012, d * .70, .05) for a in (-1, 1)]
    elif gaya == 'sofa':
        mj = bahan('kain', c, bscale=70); mb = bahan('kain', jok or tuple(min(.6, q * 2.4) for q in c)); K.i(mj, (0, .02, .20), (w - .08, d - .06, .26), .2, .12, 56); K.i(mj, (0, d / 2 - .12, h + .17), (w - .10, .24, .56), .3, .22, 56); [K.i(mj, (a * (w / 2 - .11), 0, .335), (.22, d, .56), .3, .22, 48) for a in (-1, 1)]; n = max(1, round((w - .44) / .62)); jw = (w - .44) / n; [J.i(mj, (-(w - .44) / 2 + (i + .5) * jw, -.10, h - .075), (jw - .006, d - .30, .15), .3, .18, 44) for i in range(n)]; [K.k(bahan('kayu', 'cokelat tua'), a * (w / 2 - .10), b * (d / 2 - .10), .04, .055, .055, .08) for a in (-1, 1) for b in (-1, 1)]; K.i(mb, (-(w / 2 - .42), .10, h + .155), (.36, .14, .33), .75, .5, 36); B.tepi = d / 2 - .03
    else:
        m = bahan('kain', c); bs = bahan('krom', 'krom'); ht = bahan('plastik', 'hitam'); J.i(m, (0, 0, h - .035), (w, d, .08), .4, .25); K.i(m, (0, d / 2 - .01, h + .34), (w - .04, .07, .44), .45, .3); K.p(ht, [(0, d / 4, h - .06), (0, d / 2 + .05, h - .04), (0, d / 2 + .055, h + .28)], .018); K.p(bs, [(0, 0, .10), (0, 0, h - .06)], .025, halus=False, n=14)
        for a in np.arange(5) * 2 * pi / 5 + .3: K.p(ht, [(0, 0, .11), (.27 * cos(a), .27 * sin(a), .065)], .020, .015); K.o(ht, (.27 * cos(a), .27 * sin(a), .028), .028, 12)
    K.jadi('kursi'); [o.__setitem__('tempel', 1) for o in J.jadi('dudukan')]; return B
def _bantal(K, m, x, y, z, w=.58, d=.36, t=.13): K.i(m, (x, y, z + t / 2), (w, d, t), .85, .32, 44, .35)
def bantal(x=0, y=0, z=0, putar=0, warna='putih', ukuran=None, guling=False, pola=None, induk=None):
    w, d, t = _uk(ukuran, (.58, .36, .13) if not guling else (.85, .19, .19)); B = Benda('bantal', x, y, z, putar, induk, atas=t, nempel=True); K = Rakit(B.e); m = bahan('kain', warna, pola)
    K.i(m, (0, 0, t / 2), (w, d, t), .55, .9, 36) if guling and 0 else K.b(m, [(0, -w / 2), (d * .30, -w / 2 + .004), (d * .46, -w / 2 + .035), (d / 2, -w / 4), (d / 2, w / 4), (d * .46, w / 2 - .035), (d * .30, w / 2 - .004), (0, w / 2)], (0, 0, d / 2), 24, 'X') if guling else _bantal(K, m, 0, 0, 0, w, d, t); K.jadi('bantal'); return B
def kasur(x=0, y=0, z=0, putar=0, gaya='ranjang', warna=None, ukuran=None, sprei='biru muda', pola=None, jumlah_bantal=1, guling=False, selimut=None, induk=None):
    """Kepala di +Y (belakang), kaki di -Y. gaya: 'lantai' (kasur digelar), 'ranjang' (kayu), 'besi', 'dipan'. ukuran = (lebar, panjang, tinggi permukaan). .atas = permukaan kasur. selimut = warna, terlipat di sisi kaki."""
    _pilih('kasur', gaya, 'ranjang', 'lantai', 'besi', 'dipan'); w, d, h = _uk(ukuran, (1.20, 1.98, {'lantai': .16, 'ranjang': .50, 'besi': .52, 'dipan': .42}[gaya])); c = globals()['warna'](warna, {'besi': 'putih'}.get(gaya, 'cokelat')); m = bahan('kayu', c); mx = bahan('kayux', c); B = Benda('kasur', x, y, z, putar, induk, atas=h, kotak=(w + .06, d + .08), ukuran=(w, d, h)); K = Rakit(B.e); tk = min(.17, h - .002) if gaya != 'dipan' else .10; ks = bahan('kain', sprei, pola)
    J = Rakit(B.e); J.i(ks, (0, 0, h - tk / 2), (w - .02, d - .02, tk), .22, .10, 64); [o.__setitem__('tempel', 1) for o in J.jadi('kasur_k')]      # tertekan badan: dilewati cek_tembus.py
    if gaya in ('ranjang', 'dipan'):
        zb = h - tk + .03; [K.k(m, a * (w / 2 + .005), 0, zb - .05, .030, d - .04, .16) for a in (-1, 1)]; [K.k(mx, 0, b * (d / 2 + .005), zb - .05, w - .04, .030, .16) for b in (-1, 1)]; K.k(mx, 0, 0, zb - .055, w - .02, d - .02, .02); hk, hf = (h + .52, h + .03) if gaya == 'ranjang' else (zb + .03, zb + .03)
        for b, hh in ((1, hk), (-1, hf)): [K.k(m, a * (w / 2 + .002), b * (d / 2 + .008), hh / 2, .065, .060, hh) for a in (-1, 1)]
        if gaya == 'ranjang': K.k(mx, 0, d / 2 + .010, h + .22, w - .05, .028, .44); K.k(mx, 0, d / 2 + .008, h + .47, w + .10, .055, .07, bv=.012); K.k(bahan('kayux', tuple(q * .7 for q in c)), 0, d / 2 - .008, h + .24, w - .22, .014, .26, bv=.006); K.k(mx, 0, -d / 2 - .008, h - .055, w - .05, .028, .10)
    elif gaya == 'besi':
        bs = bahan('besi', c, metal=.3); r = .017; [K.p(bs, [(a * (w / 2 + .010), -d / 2, h - tk - .01), (a * (w / 2 + .010), d / 2, h - tk - .01)], r, halus=False) for a in (-1, 1)]; [K.k(bs, 0, yy, h - tk - .01, w + .01, .03, .016) for yy in np.linspace(-d / 2 + .1, d / 2 - .1, 7)]
        for b, hh in ((1, h + .50), (-1, h + .22)):
            Y = b * (d / 2 + .022); [K.p(bs, [(a * (w / 2 + .010), Y, .004), (a * (w / 2 + .010), Y, hh)], r, halus=False) for a in (-1, 1)]; [K.o(bs, (a * (w / 2 + .010), Y, hh + .012), .026) for a in (-1, 1)]; [K.p(bs, [(-w / 2 - .01, Y, zz), (w / 2 + .01, Y, zz)], .013, halus=False) for zz in (h - tk - .01, hh - .03)]; [K.p(bs, [(u, Y, h - tk - .01), (u, Y, hh - .03)], .0075, halus=False) for u in np.linspace(-w / 2 + .12, w / 2 - .12, 6)]
    bt = bahan('kain', 'putih'); B.bantal = []; L = [0] if jumlah_bantal == 1 else [-w / 4 + .005, w / 4 - .005] if jumlah_bantal == 2 else []; bw = min(.58, w / 2 - .04) if jumlah_bantal == 2 else .58; 
    for u in L: e = empty('bantal_k', (u, d / 2 - .24, h - .012), B.e); K2 = Rakit(e); _bantal(K2, bt, 0, 0, 0, bw); [o.__setitem__('tempel', 1) for o in K2.jadi('bantal')]; B.bantal.append(e)
    if guling: K.b(bahan('kain', 'krem'), [(0, -.42), (.06, -.416), (.088, -.38), (.095, -.2), (.095, .2), (.088, .38), (.06, .416), (0, .42)], (w / 2 - .14, -.06, h + .085), 24, 'Y')
    if selimut is not None: ms = bahan('kain', selimut, ('kotak', tuple(q * .5 for q in globals()['warna'](selimut)), .15)); [K.i(ms, (0, -d / 2 + .30 + .015 * i, h + .020 + .036 * i), (w - .05 - .03 * i, .46 - .03 * i, .045), .35, .18, 48) for i in range(2)]
    K.jadi('kasur'); return B
def lemari(x=0, y=0, z=0, putar=0, gaya='kayu', warna='cokelat', ukuran=None, buka=(0, 0), induk=None):
    """Lemari baju/pajang dua pintu. .buka(kiri, kanan) derajat. Bagian dalam benar-benar berongga dan bersekat."""
    _pilih('lemari', gaya, 'kayu', 'kaca', 'cermin', 'plastik', 'kecil'); w, d, h = _uk(ukuran, {'kayu': (1.0, .52, 1.85), 'kaca': (.95, .42, 1.75), 'cermin': (.95, .50, 1.85), 'plastik': (.62, .44, 1.20), 'kecil': (.72, .40, .92)}[gaya]); c = globals()['warna'](warna); j = 'plastik' if gaya == 'plastik' else 'kayu' if sum(c) < .75 else 'catkayu'; m = bahan(j, c); mk = bahan(j, tuple(q * .7 for q in c)); B = Benda('lemari', x, y, z, putar, induk, atas=h, kotak=(w + .03, d + .02), ukuran=(w, d, h), daun=[]); K = Rakit(B.e); t = .025; kk = .07
    [K.k(m, a * (w / 2 - t / 2), .010, (h + kk) / 2, t, d - .022, h - kk) for a in (-1, 1)]; K.k(mk, 0, d / 2 - .010, (h + kk) / 2, w - .01, .012, h - kk); K.k(m, 0, 0, h - .015, w + .03, d + .01, .030, bv=.008); K.k(m, 0, .010, kk + .0125, w - .04, d - .03, t); [K.k(mk, a * (w / 2 - .04), b * (d / 2 - .045), kk / 2, .055, .055, kk) for a in (-1, 1) for b in (-1, 1)]; n = max(1, round(h / .55) - 1); [K.k(mk, 0, .02, kk + (i + 1) * (h - kk) / (n + 1), w - .05, d - .07, .018) for i in range(n)]; B.papan = [kk + .025] + [kk + (i + 1) * (h - kk) / (n + 1) + .009 for i in range(n)]
    kn = bahan('kuningan', 'emas'); wd = w / 2 - .004; hd = h - kk - .036
    for s in (1, -1):
        e = empty('engsel_l', (-s * (w / 2 - .002), -d / 2 + .003, kk + .002), B.e); K2 = Rakit(e); X = lambda u: s * u; y_ = .0
        if gaya in ('kayu', 'kecil', 'plastik'): K2.k(m, X(wd / 2), y_ - .010, hd / 2, wd - .002, .020, hd); L = [(.5, .92)] if gaya != 'kayu' else [(.27, .44), (.745, .42)]; [K2.k(mk, X(wd / 2), y_ - .021, hd * a, wd - .13, .008, hd * b, bv=.003) for a, b in L]
        else:
            [K2.k(m, X(u), y_ - .010, hd / 2, .06, .022, hd) for u in (.031, wd - .031)]; [K2.k(m, X(wd / 2), y_ - .010, zz, wd - .12, .022, .07) for zz in (.035, hd - .035)]; g = bahan('kaca', (.12, .15, .16)) if gaya == 'kaca' else mat('pk_cermin', (.62, .65, .66), .03, metal=1); K2.k(g, X(wd / 2), y_ - .010, hd / 2, wd - .115, .006, hd - .13, bv=.001)
        K2.o(kn, (X(wd - .035), y_ - .032, hd * .48), .013); K2.jadi('daun_l'); B.daun.append((e, s))
    def _buka(a, b=None):
        for (e, s), v in zip(B.daun, (a, a if b is None else b)): e.rotation_euler.z = -s * math.radians(max(0, min(110, v)))
    K.jadi('lemari'); B.buka = _buka; B.buka(*(buka if hasattr(buka, '__len__') else (buka,))); return B
def rak(x=0, y=0, z=0, putar=0, gaya='kayu', warna=None, ukuran=None, susun=3, isi=False, seed=1, induk=None):
    """gaya: 'kayu', 'bambu' (sandal/teras), 'piring' (besi dapur), 'dinding' (papan gantung; z = tinggi papan). .papan = daftar tinggi papan. isi=True = benda acak dari seed."""
    _pilih('rak', gaya, 'kayu', 'bambu', 'piring', 'dinding'); w, d, h = _uk(ukuran, {'kayu': (.80, .32, 1.35), 'bambu': (1.0, .32, .80), 'piring': (.70, .30, .95), 'dinding': (.80, .20, .03)}[gaya]); c = globals()['warna'](warna, {'bambu': 'bambu', 'piring': 'krom'}.get(gaya, 'cokelat')); B = Benda('rak', x, y, z, putar, induk, kotak=(w, d), ukuran=(w, d, h)); K = Rakit(B.e); g = random.Random(seed); m, mx = bahan('kayu', c), bahan('kayux', c)
    if gaya == 'dinding': K.k(mx, 0, -d / 2, -.0125, w, d, .025); [K.k(m, a * (w / 2 - .10), -d / 2 + .02, -.085, .022, d - .06, .12) for a in (-1, 1)]; Z = [0.]; yc = -d / 2
    else:
        Z = [.10 + i * (h - .10 - (.02 if gaya == 'kayu' else .10)) / max(1, susun - 1) for i in range(susun)]; yc = 0
        if gaya == 'kayu': [K.k(mx, 0, 0, zz - .0125, w - .03, d, .025) for zz in Z]; [K.k(m, a * (w / 2 - .015), 0, h / 2, .030, d, h) for a in (-1, 1)]; [K.k(m, 0, d / 2 - .010, zz + .035, w - .05, .014, .05) for zz in Z]
        elif gaya == 'bambu': [K.p(m, [(a * (w / 2 - .02), b * (d / 2 - .02), .002), (a * (w / 2 - .02), b * (d / 2 - .02), h)], .018, halus=False) for a in (-1, 1) for b in (-1, 1)]; [K.p(m, [(-w / 2, yy, zz - .012), (w / 2, yy, zz - .012)], .012, halus=False, n=6) for zz in Z for yy in np.linspace(-d / 2 + .045, d / 2 - .045, 5)]; [K.p(m, [(a * (w / 2 - .045), -d / 2, zz - .032), (a * (w / 2 - .045), d / 2, zz - .032)], .012, halus=False, n=6) for zz in Z for a in (-1, 1)]
        else: bs = bahan('krom', c); [K.p(bs, [(a * w / 2, b * d / 2, .002), (a * w / 2, b * d / 2, h)], .010, halus=False) for a in (-1, 1) for b in (-1, 1)]; [K.p(bs, [(a * w / 2, -d / 2, zz), (a * w / 2, d / 2, zz)], .007, halus=False) for zz in Z + [h] for a in (-1, 1)]; [K.p(bs, [(-w / 2, yy, zz - .003), (w / 2, yy, zz - .003)], .0045, halus=False, n=6) for zz in Z for yy in np.linspace(-d / 2, d / 2, 7)]; [K.p(bs, [(-w / 2, b * d / 2, h), (w / 2, b * d / 2, h)], .007, halus=False) for b in (-1, 1)]
    B.papan = Z; B.atas = Z[-1]
    if isi:
        ruang_ = (Z[1] - Z[0] if len(Z) > 1 else .30) - .06; pt = bahan('keramik', 'putih')
        for zz in Z:
            u = -w / 2 + .08
            while u < w / 2 - .10:
                if gaya == 'piring': r = min(.095, ruang_ / 2, d / 2 - .02); K.b(pt, [(0, 0), (r * .55, .001), (r * .95, .012), (r, .014), (r * .95, .017), (0, .006)], (u, yc, zz + r + .001), 28, 'X'); u += .042 if g.random() < .85 else .10
                elif gaya == 'bambu': break
                else:
                    c2 = g.choice(['putih', 'krem', 'merah', 'biru', 'hijau', 'kuning', 'cokelat muda', 'abu']); q = g.random(); r = g.uniform(.030, min(.050, d / 2 - .02)); hh = min(ruang_, g.uniform(.10, .20)); u += r
                    if q < .45: K.b(bahan('plastik', c2), [(0, 0), (r, 0), (r, hh * .86), (r * .9, hh * .88), (0, hh * .88)], (u, yc, zz), 20); K.b(bahan('plastik', 'abu tua'), [(0, hh * .88), (r * 1.02, hh * .88), (r * 1.02, hh), (0, hh)], (u, yc, zz), 20)
                    elif q < .75: K.k(bahan('kertas', c2), u, yc, zz + hh / 2, r * 1.8, min(d - .05, .11), hh)
                    else: K.b(bahan('keramik', c2), [(0, 0), (r * .6, 0), (r, hh * .35), (r * .5, hh * .75), (r * .6, hh), (r * .45, hh), (0, hh * .5)], (u, yc, zz), 20)
                    u += r + g.uniform(.012, .06)
    K.jadi('rak'); return B
# ---------- benda kecil
def piring(x=0, y=0, z=0, putar=0, gaya='polos', warna='putih', ukuran=.23, isi=None, induk=None):
    """isi: None, 'nasi' (nasi + lauk), 'gorengan', 'kue', 'buah'. gaya: 'polos', 'blirik' (enamel tepi hijau), 'mangkuk'."""
    _pilih('piring', gaya, 'polos', 'blirik', 'mangkuk'); r = ukuran / 2; B = Benda('piring', x, y, z, putar, induk, atas=.010, nempel=True); K = Rakit(B.e); m = bahan('keramik', warna, ('titik', 'hijau muda', .02) if gaya == 'blirik' else None); g = np.random.default_rng(5); d0 = .010
    if gaya == 'mangkuk': r = min(r, .08); K.b(m, [(0, 0), (r * .5, 0), (r * .5, .006), (r * .8, .025), (r, .062), (r * .965, .062), (r * .76, .030), (r * .45, .013), (0, .012)], n=36); d0 = .022; r *= .62
    else: K.b(m, [(0, 0), (r * .58, 0), (r * .62, .005), (r * .97, .021), (r, .023), (r * .97, .025), (r * .64, .010), (0, .008)], n=44)
    if gaya == 'blirik': K.p(bahan('keramik', 'hijau tua'), [(r * .99 * cos(a), r * .99 * sin(a), .0235) for a in np.linspace(0, 2 * pi, 40)], .0032, n=6, halus=False)
    if isi == 'nasi': K.i(bahan('makanan', (.68, .67, .61)), (-r * .18, 0, d0 + .018), (r * 1.0, r * .95, .062), 1, 1, 28); [K.k(bahan('makanan', (.34, .19, .07)), r * .52, r * u, d0 + .011, r * .40, r * .30, .012, (0, -8, 12 * i), .003) for i, u in enumerate((.26, -.12))]; K.i(bahan('makanan', (.30, .035, .02)), (r * .30, -r * .50, d0 + .008), (r * .34, r * .26, .016), 1, 1, 16)
    elif isi == 'gorengan': [K.i(bahan('makanan', (.42, .22, .06)), (r * .42 * cos(a) * (i < 5), r * .42 * sin(a) * (i < 5), d0 + .016 + .024 * (i > 4)), (r * .60, r * .42, .030), .8, .8, 18) for i, a in enumerate(np.arange(6) * 1.257)]
    elif isi == 'kue': [K.k(bahan('makanan', [(.12, .30, .10), (.50, .20, .22), (.45, .33, .10)][i % 3]), r * .44 * cos(a), r * .44 * sin(a), d0 + .016, r * .40, r * .34, .030, (0, 0, math.degrees(a)), .003) for i, a in enumerate(np.arange(5) * 1.257)]
    elif isi == 'buah': [K.i(bahan('cair', [(.45, .16, .03), (.40, .04, .03), (.16, .26, .04)][i % 3]), (r * .46 * cos(a) * (i < 4), r * .46 * sin(a) * (i < 4), d0 + .030 + .046 * (i > 3)), (.064, .064, .060), 1, 1, 20) for i, a in enumerate(np.arange(5) * 1.571)]
    K.jadi('piring'); return B
def gelas(x=0, y=0, z=0, putar=0, gaya='bening', warna='putih', isi='teh', ukuran=None, induk=None):
    """gaya: 'bening', 'cangkir', 'blirik', 'tinggi'. isi: 'teh', 'kopi', 'air', 'susu', None. Dipegang: n.pegang('r', g.e, matriks, 'gelas') - titik asal di alas gelas."""
    _pilih('gelas', gaya, 'bening', 'cangkir', 'blirik', 'tinggi'); r, h = {'bening': (.034, .100), 'cangkir': (.040, .075), 'blirik': (.041, .085), 'tinggi': (.031, .135)}[gaya]; h = ukuran or h; B = Benda('gelas', x, y, z, putar, induk, atas=h, nempel=True); K = Rakit(B.e); bening = gaya in ('bening', 'tinggi'); m = bahan('kaca', (.18, .22, .22), alpha=.13) if bening else bahan('keramik', warna, ('titik', 'hijau muda', .02) if gaya == 'blirik' else None); a = .80 if bening else .82; t = .0025
    K.b(m, [(0, 0), (r * a, 0), (r * (a + .06), h * .3), (r, h), (r - t, h), (r * (a + .06) - t, h * .3), (r * a - t, .006), (0, .006)], n=32)
    if isi: zi = h * .80; ri = r * .965 - t; K.b(bahan('cair', dict(teh=(.24, .052, .006), kopi=(.030, .014, .008), air=(.16, .20, .21), susu=(.55, .52, .46))[isi]), [(0, .007), (r * a - t - .001, .007), (ri - .001, zi), (0, zi)], n=28)
    if not bening: K.p(m, [(r * .93, 0, h * .80), (r + .022, 0, h * .76), (r + .026, 0, h * .45), (r * .90, 0, h * .24)], .0045)
    K.jadi('gelas'); return B
def sandal(x=0, y=0, z=0, putar=0, gaya='jepit', warna='hijau', ukuran=.255, tali=None, letak='rapi', debu=False, induk=None):
    """Sepasang. Ujung jari menghadap -Y. letak: 'rapi', 'terbalik' (arah dibalik), 'berantakan', 'satu'. .kaki = [kiri, kanan] empty, bisa digerakkan sendiri-sendiri."""
    _pilih('sandal', gaya, 'jepit', 'selop'); L = ukuran; c = globals()['warna'](warna); B = Benda('sandal', x, y, z, putar + 180 * (letak != 'terbalik'), induk, nempel=True, kaki=[]); w = L * .20; h = L * .068; n = 40; m = bahan('karet', c, color2=(.23, .235, .22)) if debu else bahan('karet', c); mt = bahan('karet', tali or tuple(min(1, q * 1.6) for q in c))
    for q in (-1, 1):
        if letak == 'satu' and q > 0: continue
        e = empty('sandal_k', (q * L * .27, 0, 0), B.e); B.kaki.append(e); K = Rakit(e); P = []
        for i in range(n): a = 2 * pi * i / n; yy = sin(a); lb = w * (1.0 + .16 * yy - .12 * max(0, 1 - abs(yy + .15) * 2.2)); P.append((lb * math.copysign(abs(cos(a)) ** .8, cos(a)) - q * .10 * w * yy, L * .5 * math.copysign(abs(yy) ** .9, yy)))
        Q = [(.965, 0), (1, h * .2), (1, h * .8), (.97, h)]; V = [(a * k, b * (1 - (1 - k) * .4), zz) for k, zz in Q for a, b in P]; K.m(m, V, [list(range(n))[::-1], [3 * n + i for i in range(n)]] + [[r * n + i, r * n + (i + 1) % n, (r + 1) * n + (i + 1) % n, (r + 1) * n + i] for r in range(3) for i in range(n)]); f = (-q * .012 * L / .25, L * .27, h)
        if gaya == 'jepit': [K.p(mt, [f, (f[0] + r * w * .35, L * .20, h + L * .085), (r * w * .82, L * .05, h + L * .095), (r * w * .94, -L * .07, h - .002)], L * .018) for r in (-1, 1)]; K.p(mt, [(f[0], f[1], h * .5), (f[0], f[1], h + L * .03)], L * .012, halus=False)
        else:
            A = np.linspace(0, pi, 15); V = [(w * .97 * cos(a) * (1 + .06 * v), L * (.02 + .30 * v) , h - .004 + (L * (.215 - .045 * v)) * sin(a) ** .8 + s_) for s_ in (0, .004) for v in (0, .5, 1) for a in A]; N = 15; F = [[r * N + i, r * N + i + 1, (r + 1) * N + i + 1, (r + 1) * N + i] for r in range(2) for i in range(N - 1)]; K.m(mt, V, F + [[i + 3 * N for i in f_[::-1]] for f_ in F] + [[r * N + i, r * N + i + 1, (r + 3) * N + i + 1, (r + 3) * N + i] for r in (0, 2) for i in range(N - 1)])
        K.jadi('sandal')
    if letak == 'berantakan' and len(B.kaki) > 1: B.kaki[0].rotation_euler.z = .5; B.kaki[0].location.x -= .03; B.kaki[1].rotation_euler.z = -1.1; B.kaki[1].location = (L * .55, -L * .35, 0)
    return B
def lampu(x=0, y=0, z=None, putar=0, gaya='bohlam', kuat=1.0, cahaya=None, warna=None, panjang=.28, induk=None):
    """gaya gantung ('bohlam', 'kap', 'neon', 'gantung'): z = tinggi plafon. 'dinding', 'teplok': menempel dinding di belakangnya (+Y), z = tinggi. 'meja', 'lentera', 'tiang', 'lilin': z = alas. kuat 1 = cukup untuk satu ruangan. .nyala(0..1) tiap frame, .l = lampunya."""
    _pilih('lampu', gaya, 'bohlam', 'kap', 'gantung', 'neon', 'dinding', 'teplok', 'meja', 'tiang', 'lentera', 'lilin'); z = {'bohlam': 2.6, 'kap': 2.6, 'gantung': 2.6, 'neon': 2.6, 'dinding': 1.9, 'teplok': 1.6}.get(gaya, 0) if z is None else z; ch = cahaya or {'neon': NEON, 'teplok': API, 'lentera': API, 'lilin': API}.get(gaya, KUNING); B = Benda('lampu', x, y, z, putar, induk, nempel=True); K = Rakit(B.e); ht = bahan('plastik', 'hitam'); id_ = B.e.name; nyl = lambda k, w=ch: mat(f'pk_pijar_{id_}', w, .4, emit=w, power=k, fog=False); E, P0, r, tipe, a = 34, 14, .05, 'POINT', {}
    if gaya in ('bohlam', 'kap', 'gantung'):
        g = empty('ayun', (0, 0, 0), B.e); B.ayun = g; K2 = Rakit(g); j = panjang; K.b(ht, [(0, -.025), (.045, -.025), (.050, -.001), (0, -.001)], n=20); K2.p(ht, [(0, 0, -.02), (0, 0, -j + .05)], .0035, halus=False, n=6); K2.b(ht, [(0, -j), (.017, -j), (.017, -j + .055), (.008, -j + .065), (0, -j + .065)], n=16); K2.b(nyl(P0), [(0, -j - .095), (.018, -j - .091), (.032, -j - .076), (.036, -j - .056), (.030, -j - .034), (.016, -j - .008), (0, -j - .004)], n=20); pl = (0, 0, -j - .13)
        if gaya == 'kap': K2.b(bahan('besi', warna or 'hijau tua', metal=.2), [(.150, -j - .040), (.152, -j - .043), (.060, -j + .030), (.022, -j + .050), (.022, -j + .046), (.057, -j + .026), (.150, -j - .040)], n=36)
        if gaya == 'gantung': K2.b(bahan('anyam', warna or 'rotan'), [(.11, -j - .16), (.17, -j - .10), (.185, -j - .02), (.14, -j + .05), (.05, -j + .085), (.047, -j + .080), (.137, -j + .046), (.18, -j - .02), (.166, -j - .098), (.107, -j - .158)], n=40); pl = (0, 0, -j - .19)
        K2.jadi('lampu'); par = g
    elif gaya == 'neon': K.k(bahan('plastik', 'putih'), 0, 0, -.022, 1.24, .055, .042); [K.k(bahan('plastik', 'putih'), q * .605, 0, -.060, .022, .034, .050) for q in (-1, 1)]; K.p(nyl(8), [(-.594, 0, -.066), (.594, 0, -.066)], .014, halus=False, n=12); E, tipe, pl, a = 26, 'AREA', (0, 0, -.10), dict(sy=.05); par = B.e; r = 1.15
    elif gaya == 'dinding': mk = bahan('kuningan', warna or 'emas'); K.k(mk, 0, -.008, 0, .09, .016, .14); K.p(mk, [(0, -.01, -.02), (0, -.09, -.05), (0, -.13, -.01)], .009); K.b(bahan('keramik', 'putih tulang', emit=ch, power=1.6), [(.030, .0), (.050, .02), (.075, .10), (.072, .10), (.047, .022), (.028, .003)], (0, -.13, 0), 28); K.o(nyl(P0), (0, -.13, .045), (.022, .022, .030)); E, pl, par = 18, (0, -.17, .15), B.e
    elif gaya == 'teplok':
        bs, kg = bahan('besi', 'besi'), bahan('kuningan', warna or 'emas'); K.k(bs, 0, -.006, .03, .13, .010, .34); K.b(kg, [(0, -.10), (.045, -.092), (.05, -.05), (.022, -.022), (.018, -.01), (0, -.01)], (0, -.062, 0), 24); K.b(bahan('kaca', (.9, .85, .75), alpha=.13), [(.02, 0), (.034, .05), (.022, .10), (.018, .17)], (0, -.062, 0), 24); K.k(bs, 0, -.030, -.055, .03, .05, .008); K.i(nyl(24), (0, -.062, .050), (.017, .017, .050), 1, 1, 14); E, pl, par, r = 14, (0, -.13, .10), B.e, .03
    elif gaya == 'meja': mk = bahan('kuningan', 'emas'); K.b(bahan('kayu', 'cokelat tua'), [(0, 0), (.075, 0), (.080, .010), (.070, .024), (.020, .034), (0, .034)], n=32); K.p(mk, [(0, 0, .03), (0, 0, .30)], .008, halus=False); K.b(bahan('kain', warna or 'krem', emit=ch, power=.9), [(.125, .235), (.127, .235), (.082, .400), (.080, .400), (.125, .235)], n=36); K.o(nyl(P0), (0, 0, .305), .026); E, pl, par = 12, (0, 0, .43), B.e; B.tinggi = .40
    elif gaya == 'tiang': bs = bahan('besi', warna or 'hitam'); K.b(bs, [(0, 0), (.15, 0), (.15, .018), (.02, .030), (0, .030)], n=32); K.p(bs, [(0, 0, .02), (0, 0, 1.42)], .012, halus=False); K.b(bahan('kain', 'krem', emit=ch, power=.9), [(.20, 1.36), (.202, 1.36), (.125, 1.62), (.122, 1.62), (.20, 1.36)], n=40); K.o(nyl(P0), (0, 0, 1.46), .034); E, pl, par = 24, (0, 0, 1.66), B.e; B.kotak = (.40, .40)
    elif gaya == 'lentera': mk = bahan('plastik', warna or 'kuning'); K.b(mk, [(0, 0), (.062, .001), (.066, .006), (.064, .052), (.052, .058), (0, .062)], n=30); K.b(mk, [(0, .165), (.056, .167), (.060, .185), (.030, .205), (0, .215)], n=30); [K.p(ht, [(.050 * cos(q), .050 * sin(q), .055), (.050 * cos(q), .050 * sin(q), .172)], .003, halus=False, n=6) for q in (.5, 2.07, 3.64, 5.21)]; K.b(nyl(20), [(0, .064), (.024, .066), (.024, .162), (0, .165)], n=20); K.p(bahan('besi', 'besi'), [(.054, 0, .18), (.058, 0, .22), (0, 0, .255), (-.058, 0, .22), (-.054, 0, .18)], .003, n=6); E, pl, par, r = 14, (0, 0, .115), B.e, .022
    else: K.b(mat('pk_lilin', (.55, .50, .38), .4, sss=.2), [(0, 0), (.020, 0), (.019, .085), (.022, .098), (.014, .100), (0, .094)], n=22); K.b(bahan('keramik', 'putih'), [(0, 0), (.030, 0), (.045, .012), (.043, .013), (.028, .003), (0, .003)], n=28); f = empty('api', (0, 0, .100), B.e); K2 = Rakit(f); K2.b(nyl(16), [(0, 0), (.0055, .008), (.0062, .016), (.0035, .030), (0, .042)], n=12); K2.jadi('api'); E, pl, par, r = 2.6, (0, 0, .135), B.e, .012; B.ayun = f
    for q in K.jadi('lampu'): q.visible_shadow = gaya not in ('lentera', 'teplok', 'meja', 'tiang', 'dinding') and q.visible_shadow
    m = bpy.data.materials.get(f'pk_pijar_{id_}'); p0 = {'neon': 8, 'lentera': 20, 'teplok': 24, 'lilin': 16}.get(gaya, P0); B.l = light(tipe, pl, E * kuat, ch, r, par, gl=False, **a); B.l['asal'] = E * kuat
    def nyala(k): B.l.data.energy = E * kuat * k; terang(m, p0 * min(1.5, k))
    def api(t, k=1): """Goyangan api / kedip halus: panggil tiap frame."""; nyala(k * (1 + .10 * sin(t * 13) + .06 * sin(t * 7.3 + 1)))
    B.nyala, B.api = nyala, api; B.nyala(1 if kuat else 0); return B
def jam(x=0, y=0, z=1.9, putar=0, gaya='bulat', warna='cokelat tua', pukul='10:10', ukuran=.32, induk=None):
    """Jam dinding; belakangnya (y = 0) menempel dinding, z = tinggi pusat. .setel('02:01') atau .setel(jam_desimal). 'digital' = angka merah."""
    _pilih('jam', gaya, 'bulat', 'kotak', 'bandul', 'digital'); B = Benda('jam', x, y, z, putar, induk, nempel=True); K = Rakit(B.e); m = bahan('kayu' if gaya != 'kotak' else 'plastik', warna); r = ukuran / 2; ht = bahan('plastik', 'hitam'); mk = bahan('kertas', (.56, .53, .44)); yf = -.030
    if gaya == 'digital':
        K.k(bahan('plastik', 'hitam'), 0, -.022, 0, ukuran * 1.5, .044, ukuran * .60, bv=.010); K.jadi('jam'); md = mat(f'pk_led', (.02, 0, 0), .4, emit=(1, .10, .04), power=5, fog=False); t = teks('00:00', ukuran * .42, md, B.e, (0, -.046, 0))
        def setel(p): p = p if isinstance(p, str) else '%02d:%02d' % (int(p), int(p % 1 * 60 + .5)); t.data.body = p
    else:
        if gaya == 'bulat': K.b(m, [(0, 0), (r, 0), (r + .002, .020), (r - .006, .040), (r - .024, .042), (r - .028, .031), (0, .031)], n=56, ax='Y')
        else: K.k(m, 0, -.015, 0, 2 * r - .006, .030, 2 * r - .006, bv=.004); [K.k(m, q * (r - .012), -.020, 0, .024, .039, 2 * r - .048) for q in (-1, 1)]; [K.k(m, 0, -.020, q * (r - .012), 2 * r, .040, .024) for q in (-1, 1)]
        K.b(mk, [(0, .0312), (r - .026, .0312), (r - .026, .0322), (0, .0324)], n=48, ax='Y'); f = r - .036
        for i in range(12): a = pi / 2 - i * pi / 6; l = .022 if i % 3 == 0 else .013; K.k(ht, (f - l / 2) * cos(a), -.0332, (f - l / 2) * sin(a), l, .002, .007 if i % 3 == 0 else .004, (0, -math.degrees(a), 0), .0005)
        if gaya == 'bandul': K.k(m, 0, -.055, r + .015, 2 * r + .04, .11, .03, bv=.008); K.k(m, 0, -.006, -r - .19, 2 * r, .012, .38); [K.k(m, q * (r - .012), -.050, -r - .19, .024, .10, .38) for q in (-1, 1)]; K.k(m, 0, -.055, -r - .385, 2 * r + .03, .11, .026, bv=.006); B.bandul = g = empty('bandul', (0, -.040, -r + .01), B.e); K2 = Rakit(g); kn = bahan('kuningan', 'emas'); K2.p(kn, [(0, 0, -.02), (0, 0, -.27)], .004, halus=False, n=6); K2.b(kn, [(0, -.006), (.034, -.005), (.038, 0), (.034, .005), (0, .006)], (0, 0, -.29), 28, 'Y'); K2.jadi('bandul'); B.ayun = lambda t: g.rotation_euler.__setitem__(1, .13 * sin(t * 2 * pi / 1.4))
        K.jadi('jam'); J = [empty('jarum', (0, 0, 0), B.e) for _ in 'jm']
        for e, l, w, y_ in ((J[0], f * .58, .010, -.0355), (J[1], f * .86, .007, -.0385)): K2 = Rakit(e); K2.k(ht, 0, y_, l / 2 - .012, w, .002, l + .024, bv=.0008); K2.jadi('jarum')
        K2 = Rakit(B.e); K2.o(bahan('kuningan', 'emas'), (0, -.040, 0), (.009, .004, .009), 12); K2.jadi('poros')
        def setel(p): h = p if not isinstance(p, str) else int(p.replace('.', ':').split(':')[0]) + int(p.replace('.', ':').split(':')[1]) / 60; J[0].rotation_euler.y = h % 12 / 12 * 2 * pi; J[1].rotation_euler.y = h % 1 * 2 * pi
    B.setel = setel; B.setel(pukul); return B
# ---------- luar rumah
def pagar(x=0, y=0, z=0, putar=0, gaya='kayu', warna=None, panjang=4.0, tinggi=1.0, gerbang=0, buka=0, seed=1, induk=None):
    """Memanjang sepanjang X, (x, y) = tengahnya. gerbang = lebar pintu pagar di tengah (0 = tanpa). .buka(derajat) ke arah +Y."""
    _pilih('pagar', gaya, 'kayu', 'bambu', 'besi', 'tembok'); c = globals()['warna'](warna, {'kayu': 'putih tulang', 'bambu': 'bambu', 'besi': 'hitam', 'tembok': 'krem'}[gaya]); m = bahan({'kayu': 'kayu' if sum(c) < .75 else 'catkayu', 'bambu': 'kayu', 'besi': 'besi', 'tembok': 'tembok'}[gaya], c); g = random.Random(seed); B = Benda('pagar', x, y, z, putar, induk, kotak=(panjang, .12), atas=tinggi); H = tinggi
    def ruas(K, a, b, tiang=True, gy=None):
        L = b - a; gy = gy or gaya
        if gy == 'kayu':
            n = max(2, round(L / .155)); [K.k(m, a + (i + .5) * L / n, -.018, H / 2 + .02 + g.uniform(-.008, .008), .085, .020, H - .04) for i in range(n)]; [K.m(m, [(a + (i + .5) * L / n + u * .0425, -.018 + v * .010, H - .004 + zz) for v in (-1, 1) for u, zz in ((-1, 0), (1, 0), (0, .045))], [[0, 1, 2], [5, 4, 3], [0, 2, 5, 3], [2, 1, 4, 5]]) for i in range(n)]; [K.k(m, (a + b) / 2, .006, H * u, L, .028, .06) for u in (.26, .78)]
        elif gy == 'bambu': n = max(2, round(L / .088)); [K.p(m, [(xx, -.022 + g.uniform(-.004, .004), .01), (xx + g.uniform(-.006, .006), -.022, H + g.uniform(-.05, .05))], .019, .017, 7, False) for i in range(n) for xx in (a + (i + .5) * L / n,)]; [K.p(m, [(a, q * .016, H * u), (b, q * .016, H * u)], .018, halus=False) for u, q in ((.30, 1), (.80, 1))]
        else: n = max(2, round(L / .115)); [K.p(m, [(xx, 0, .05), (xx, 0, H - .02)], .008, halus=False, n=6) for i in range(n) for xx in (a + (i + .5) * L / n,)]; [K.b(m, [(.0, 0), (.016, .012), (.006, .034), (0, .070)], (a + (i + .5) * L / n, 0, H - .025), 6) for i in range(n)]; [K.k(m, (a + b) / 2, 0, H * u, L, .020, .030) for u in (.10, .84)]
        if tiang and gy != 'tembok': [K.k(m, xx, .030 if gy != 'besi' else 0, (H + .06) / 2, .085 if gy != 'besi' else .05, .070 if gy != 'besi' else .05, H + .06) if gy != 'bambu' else K.p(m, [(xx, .050, .0), (xx, .050, H + .10)], .038, halus=False, n=10) for xx in np.linspace(a + .043, b - .043, max(2, round(L / 1.8) + 1))]
    K = Rakit(B.e); R = [(-panjang / 2, panjang / 2)] if not gerbang else [(-panjang / 2, -gerbang / 2), (gerbang / 2, panjang / 2)]
    for a, b in R:
        if gaya == 'tembok': L = b - a; K.k(m, (a + b) / 2, 0, H * .30, L, .10, H * .60); [K.k(m, xx, 0, H / 2 + .02, .20, .20, H + .04, bv=.01) for xx in np.linspace(a + .10, b - .10, max(2, round(L / 2.2) + 1))]; [K.k(bahan('tembok', 'semen'), xx, 0, H + .065, .25, .25, .05, bv=.01) for xx in np.linspace(a + .10, b - .10, max(2, round(L / 2.2) + 1))]; K.k(bahan('tembok', 'semen'), (a + b) / 2, 0, H * .60 + .015, L, .14, .03); mb = bahan('besi', 'hitam'); n = round(L / .13); [K.p(mb, [(xx, 0, H * .62), (xx, 0, H)], .008, halus=False, n=6) for i in range(n) for xx in (a + (i + .5) * L / n,)]; K.k(mb, (a + b) / 2, 0, H - .03, L, .018, .028)
        else: ruas(K, a, b)
    K.jadi('pagar'); B.buka = lambda a: None
    if gerbang:
        e = empty('gerbang', (-gerbang / 2 + .012, 0, 0), B.e); K = Rakit(e); m = m if gaya != 'tembok' else bahan('besi', 'hitam'); ruas(K, 0, gerbang - .024, False, gaya if gaya != 'tembok' else 'besi'); [K.k(m, u, .006 if gaya in ('kayu', 'bambu') else 0, H / 2 + .02, .03, .022, H * .84) for u in (.016, gerbang - .040)]; K.jadi('gerbang'); B.buka = lambda a: e.rotation_euler.__setitem__(2, math.radians(max(0, min(110, a)))); B.buka(buka)
    return B
def _helai(P, D, W, L, l, lk=.5):
    """n daun belah ketupat sekaligus: pangkal P, arah D, lebar W (vektor satuan), panjang L, setengah lebar l."""
    M = P + D * L[:, None] * lk; return np.stack([P, M + W * l[:, None], P + D * L[:, None], M - W * l[:, None]], 1).reshape(-1, 3), [[4 * k, 4 * k + 1, 4 * k + 2, 4 * k + 3] for k in range(len(P))]
def _satuan(v): return v / (np.linalg.norm(v, axis=1)[:, None] + 1e-9)
def _pita(V, F, p, d, L, w, tk=1.1, n=7, naik=.75):
    """Daun panjang melengkung (pisang, lidah mertua, palem)."""
    d = np.array([d[0], d[1], 0.]) / (math.hypot(d[0], d[1]) + 1e-9); s_ = np.array([-d[1], d[0], 0]); j = len(V)
    for i in range(n): u = i / (n - 1); q = np.array(p) + d * L * u * .75 + [0, 0, L * (naik * u - tk * u * u)]; b = w * sin(pi * min(1, .08 + u * .92)) ** .6; V += [tuple(q - s_ * b + [0, 0, .25 * b]), tuple(q), tuple(q + s_ * b + [0, 0, .25 * b])]
    F += [[j + 3 * i + k, j + 3 * i + k + 1, j + 3 * i + k + 4, j + 3 * i + k + 3] for i in range(n - 1) for k in (0, 1)]
TINGGI_DAUN = {'puring': .70, 'lidah mertua': .62, 'palem': 1.10, 'bunga': .48, 'kering': .75}; LEBAR_DAUN = {'puring': .62, 'lidah mertua': .40, 'palem': 1.12, 'bunga': .46, 'kering': .40}      # tapak termasuk daunnya
def pot(x=0, y=0, z=0, putar=0, tanaman='puring', warna='tembikar', daun=None, ukuran=.30, tinggi=None, seed=1, induk=None):
    """ukuran = garis tengah mulut pot. tanaman: 'puring', 'lidah mertua', 'palem', 'bunga', 'kering', None."""
    _pilih('pot', tanaman, 'puring', 'lidah mertua', 'palem', 'bunga', 'kering', None); r = ukuran / 2; h = ukuran * .88; B = Benda('pot', x, y, z, putar, induk, atas=h, kotak=(max(ukuran + .02, LEBAR_DAUN.get(tanaman, 0) * (tinggi or TINGGI_DAUN.get(tanaman, 0)) / TINGGI_DAUN.get(tanaman, 1)),) * 2, nempel=True); K = Rakit(B.e); g = np.random.default_rng(seed); c = globals()['warna'](warna); K.b(bahan('tembikar' if c == WARNA['tembikar'] else 'keramik', c), [(0, 0), (r * .62, 0), (r * .66, .008), (r * .90, h * .80), (r, h * .82), (r, h), (r * .88, h), (r * .82, h * .84), (0, h * .84)], n=36); K.b(bahan('tembok', (.040, .028, .018)), [(0, h * .845), (r * .83, h * .845), (0, h * .88)], n=20); z0 = h * .86; V, F = [], []; H = tinggi or TINGGI_DAUN.get(tanaman, 0); md = bahan('daun', daun or {'puring': (.070, .125, .030), 'lidah mertua': (.055, .120, .050), 'bunga': (.045, .110, .040)}.get(tanaman, (.040, .105, .038)))
    if tanaman == 'lidah mertua':
        for i in range(13): a = i * 2.4; q = g.uniform(.1, .5) * r; l = H * g.uniform(.65, 1.05); d = np.array([cos(a), sin(a), 0]) * g.uniform(.05, .22); s_ = np.array([-sin(a + .5), cos(a + .5), 0]); j = len(V); V += [tuple(np.array([q * cos(a), q * sin(a), z0 - .01]) + d * l * u * u + [0, 0, l * u] + s_ * b * w * .030) for u, w in ((0, .7), (.3, 1), (.65, .95), (.88, .55), (1, .04)) for b in (-1, 0, 1)]; F += [[j + 3 * k + e, j + 3 * k + e + 1, j + 3 * k + e + 4, j + 3 * k + e + 3] for k in range(4) for e in (0, 1)]
        for k in range(1, len(V), 3): V[k] = (V[k][0] * .93, V[k][1] * .93, V[k][2])
        K.m(bahan('daun', daun or (.055, .120, .050), ('garis', (.21, .25, .11), .055)), V, F)
    elif tanaman in ('puring', 'bunga'):
        bt = bahan('kulit', 'cokelat tua'); T = []
        for i in range(6): a = i * 2.4; q = np.array([.55 * r * cos(a) * g.uniform(.6, 1.6), .55 * r * sin(a) * g.uniform(.6, 1.6), z0 + H * g.uniform(.5, .85)]); K.p(bt, [(.02 * cos(a), .02 * sin(a), z0 - .01), tuple(q * [.5, .5, 1] * [1, 1, .6]), tuple(q)], .007, .003, 6); T.append(q)
        n = 230; k = g.integers(0, 6, n); u = g.uniform(.35, 1.05, n)[:, None]; b0 = np.array([0, 0, z0]); P = b0 + (np.array(T)[k] - b0) * u; a = g.uniform(0, 6.28, n); D = _satuan(np.stack([np.cos(a), np.sin(a), g.uniform(-.1, .8, n)], 1)); W = _satuan(np.cross(D, g.normal(0, .3, (n, 3)) + [0, 0, 1])); q = 1 if tanaman == 'puring' else .6; X, f = _helai(P, D, W, g.uniform(.11, .20, n) * q, g.uniform(.020, .034, n) * q); K.m(md, X[:4 * (n * 2 // 3)], f[:n * 2 // 3])
        K.m(bahan('daun', (.42, .16, .035) if tanaman == 'puring' and not daun else md and (daun or (.050, .100, .035))), X[4 * (n * 2 // 3):], [[i - 4 * (n * 2 // 3) for i in y_] for y_ in f[n * 2 // 3:]])
        if tanaman == 'bunga': [K.i(bahan('kain', ['merah', 'merah muda', 'kuning'][seed % 3]), tuple(q_ + [0, 0, .02]), (.055, .055, .035), 1, 1, 12) for q_ in T]
    elif tanaman == 'palem':
        for i in range(11):
            a = i * 2.4; l = H * g.uniform(.75, 1.05); el = g.uniform(.45, .95); d = np.array([cos(a), sin(a), 0]); s_ = np.array([-sin(a), cos(a), 0]); f_ = lambda u: np.array([0, 0, z0]) + d * l * .62 * u * (1.25 - el) + [0, 0, l * (el * 1.25 * u - .55 * u * u)]; K.p(md, [tuple(f_(u)) for u in (0, .35, .7, 1)], .005, .0015, 5); U = np.linspace(.28, .99, 15); P = np.array([f_(u) for u in np.repeat(U, 2)]); sg = np.tile([-1, 1], 15)[:, None]; D = _satuan(s_ * sg + d * .55 + [0, 0, -.18]); X, f = _helai(P, D, np.tile(_satuan(np.cross(d, s_)[None] + d * .8), (30, 1)), .20 * np.sin(pi * np.clip(np.repeat(U, 2) * .86, 0, 1)) + .04, np.full(30, .011)); K.m(md, X, f)
    elif tanaman == 'kering': [K.p(bahan('kulit', 'cokelat'), [(0, 0, z0 - .01), (.04 * cos(a), .04 * sin(a), z0 + H * .4), (.13 * cos(a + .4), .13 * sin(a + .4), z0 + H * g.uniform(.6, 1))], .006, .0015, 5) for a in np.arange(8) * 2.4]
    K.jadi('pot'); return B
def pohon(x=0, y=0, z=0, putar=0, gaya='rindang', tinggi=None, warna=None, daun=1.0, seed=1, induk=None):
    """gaya: 'rindang', 'beringin', 'pisang', 'kelapa', 'bambu', 'semak', 'kering'. warna = warna daun, daun = kerapatan. .angin(t, kuat) tiap frame (murah: hanya memutar tajuk)."""
    _pilih('pohon', gaya, 'rindang', 'beringin', 'pisang', 'kelapa', 'bambu', 'semak', 'kering'); H = tinggi or {'rindang': 5.5, 'beringin': 8.0, 'pisang': 2.3, 'kelapa': 7.0, 'bambu': 6.5, 'semak': .9, 'kering': 4.5}[gaya]; B = Benda('pohon', x, y, z, putar, induk, nempel=True, tajuk=[]); g = np.random.default_rng(seed); rg = random.Random(seed); K = Rakit(B.e); kl = bahan('kulit', {'pisang': (.150, .170, .070), 'bambu': (.090, .115, .040), 'kelapa': (.180, .150, .110)}.get(gaya, (.105, .075, .050))); md = bahan('daun', warna or {'pisang': (.045, .110, .030), 'bambu': (.060, .100, .030), 'kelapa': (.040, .090, .030)}.get(gaya, (.030, .070, .026)))
    def tajuk(V, F, at=(0, 0, 0)):
        e = empty('tajuk', at, B.e); mesh('daun.helai', np.asarray(V) - np.array(at), F, md, e, False); B.tajuk.append(e)
    def rimbun(C, n, l0=.13):
        C = np.array(C); n = int(n * daun); k = g.integers(0, len(C), n); d = _satuan(g.normal(size=(n, 3))); R = C[k, 3] * g.uniform(.45, 1, n) ** .5; P = C[k, :3] + d * R[:, None] * [1.15, 1.15, .72]; a = g.uniform(0, 6.28, n); D = _satuan(np.stack([np.cos(a), np.sin(a), g.uniform(-.9, .2, n)], 1)); W = _satuan(np.cross(D, d + [0, 0, .3])); X, f = _helai(P, D, W, g.uniform(.8, 1.5, n) * l0, g.uniform(.24, .38, n) * l0); return X, f
    if gaya in ('rindang', 'kering', 'beringin'):
        r0 = H * (.030 if gaya != 'beringin' else .062); T = []
        def cab(p, d, L, r, lv):
            P = [np.array(p, float)]
            for i in range(4): d = d + np.array([rg.gauss(0, .15), rg.gauss(0, .15), .06]); d = d / np.linalg.norm(d); P.append(P[-1] + d * L / 4)
            K.p(kl, P, r, r * (.62 if lv < 2 else .2), 9 if lv == 0 else 6)
            if lv == 2: T.append(P[-1]); return
            for k in range(5 if lv == 0 else 3): a = rg.uniform(0, 1.2) + k * 2 * pi / (5 if lv == 0 else 3); v = d * .7 + np.array([cos(a), sin(a), .25]) * .85; cab(P[-1] if k < 3 else P[3], v / np.linalg.norm(v), L * .58, r * .55, lv + 1)
        cab((0, 0, -.12), np.array([0, 0, 1.]), H * .46, r0, 0); [K.p(kl, [(r0 * .5 * cos(a), r0 * .5 * sin(a), .26), (r0 * 1.5 * cos(a), r0 * 1.5 * sin(a), .06), (r0 * 2.6 * cos(a + .2), r0 * 2.6 * sin(a + .2), -.06)], r0 * .55, r0 * .15, 7) for a in np.arange(7) * .9]
        if gaya != 'kering': q0 = np.mean(T, 0); C = [(*(q0 + (p - q0) * 1.12), H * .125 * rg.uniform(.8, 1.25)) for p in T] + [(*(q0 + [H * .17 * cos(a) * u, H * .17 * sin(a) * u, H * (.10 - .13 * u)]), H * .15) for u, m_ in ((0, 1), (.8, 5)) for a in np.arange(m_) * 2 * pi / m_ + .4]; X, f = rimbun(C, 7000 if gaya == 'rindang' else 10000, .020 * H + .035); tajuk(X, f, (0, 0, H * .45))
        if gaya == 'beringin': [K.p(kl, [(q * cos(a), q * sin(a), zz), (q * cos(a) + .05, q * sin(a), zz * .5), (q * cos(a) + .02, q * sin(a) + .05, max(.02, zz * rg.uniform(.02, .45)))], .012, .004, 5) for a, q, zz in ((rg.uniform(0, 6.28), rg.uniform(.10, .27) * H, H * rg.uniform(.50, .62)) for _ in range(26))]
    elif gaya == 'semak': X, f = rimbun([(rg.gauss(0, H * .38), rg.gauss(0, H * .30), H * rg.uniform(.32, .62), H * rg.uniform(.30, .42)) for _ in range(7)], 1500, .095); X[:, 2] = np.maximum(X[:, 2], .015); [K.p(kl, [(0, 0, -.02), (H * .3 * cos(a), H * .3 * sin(a), H * .5)], .012, .004, 5) for a in np.arange(6) * 1.05]; tajuk(X, f)
    elif gaya == 'pisang':
        K.p(kl, [(0, 0, -.1), (.05, 0, H * .5), (.08, .03, H)], .13, .065, 14); V, F = [], []; [_pita(V, F, (.08, .03, H - .10), (cos(i * 2.4 + seed), sin(i * 2.4 + seed)), g.uniform(1.5, 2.2), g.uniform(.20, .27), g.uniform(.70, 1.15)) for i in range(9)]; tajuk(V, F, (.08, .03, H - .1)); [K.p(kl, [(q * .30, .18, -.05), (q * .33, .20, H * .28)], .05, .025, 9) for q in (-1, 1)]
    elif gaya == 'kelapa':
        a0 = g.uniform(-.8, .8); K.p(kl, [(0, 0, -.1), (a0 * .3, 0, H * .4), (a0, .2, H)], .17, .10, 12); K.p(kl, [(0, 0, -.05), (0, 0, .25)], .25, .17, 12); V, F = [], []; tp = np.array([a0, .2, H])
        for i in range(14):
            th = i * 2.4 + g.uniform(-.2, .2); L = g.uniform(1.9, 2.7); el = g.uniform(-.1, 1.0); d = np.array([cos(th), sin(th), 0]); w = np.array([-sin(th), cos(th), 0]); pr = tp
            for k in range(15):
                u = (k + 1) / 15; q = tp + d * L * u * cos(el * .5) + [0, 0, L * (sin(el) * u - 1.15 * u ** 2.2)]; l = .62 * sin(pi * min(1, u * .85 + .12)) + .05
                for sg in (-1, 1): j = len(V); V += [tuple(pr), tuple(q), tuple(q + w * sg * l + d * .16 + [0, 0, -.42 * l])]; F.append([j, j + 1, j + 2])
                pr = q
        tajuk(V, F, tuple(tp)); [K.o(bahan('kulit', (.09, .11, .03)), (a0 + .17 * cos(a), .2 + .17 * sin(a), H - .16), .105, 14) for a in np.arange(5) * 1.257]
    else:
        V, F = [], []
        for i in range(15):
            a = g.uniform(0, 6.28); r = g.uniform(.08, .60); l = g.uniform(.7, 1) * H; b = np.array([r * cos(a), r * sin(a), -.05]); o = np.array([cos(a), sin(a), 0]) * g.uniform(.8, 2.2); K.p(kl, [b, b + o * .25 + [0, 0, l * .5], b + o * .6 + [0, 0, l * .85], b + o + [0, 0, l * .93]], .040, .008, 8)
            for _ in range(int(24 * daun)): u = g.uniform(.35, 1); q = b + o * u ** 2 + [0, 0, l * min(.93, u * .98)]; t = g.uniform(0, 6.28); _pita(V, F, q + g.normal(0, .12, 3), (cos(t), sin(t)), g.uniform(.4, .75), .035, 1.5, 4)
        tajuk(V, F)
    K.jadi('batang'); B.angin = lambda t, kuat=1: [e.__setattr__('rotation_euler', (.018 * kuat * sin(t * 1.3 + seed), .022 * kuat * sin(t * 1.05 + seed * 2), .012 * kuat * sin(t * .8))) for e in B.tajuk]; return B
# ---------- pelengkap ruangan
def alas(x=0, y=0, z=0, putar=0, gaya='tikar', warna=None, ukuran=None, pola=None, induk=None):
    """gaya: 'tikar', 'karpet', 'keset'. Tebal di bawah 1,2 cm, tergeletak di lantai."""
    _pilih('alas', gaya, 'tikar', 'karpet', 'keset'); w, d, t = _uk(ukuran, {'tikar': (1.6, 2.0, .005), 'karpet': (2.0, 1.5, .008), 'keset': (.60, .40, .012)}[gaya]); c = globals()['warna'](warna, {'tikar': 'bambu', 'karpet': 'merah tua', 'keset': 'abu'}[gaya]); B = Benda('alas', x, y, z, putar, induk, atas=t, nempel=True); e = empty('rebah', (0, 0, 0), B.e); e.rotation_euler.x = -pi / 2; K = Rakit(e); tp = tuple(min(.6, q * 1.9 + .02) for q in c)
    K.k(bahan('anyam' if gaya == 'tikar' else 'kain', c, pola or (('kotak', tuple(q * .55 for q in c), .024) if gaya == 'tikar' else ('kotak', tp, .22) if gaya == 'karpet' else None)), 0, -t / 2, 0, w, t, d, bv=.003)
    if gaya != 'keset': [K.k(bahan('kain', tuple(q * .5 for q in c) if gaya == 'tikar' else c), 0, -t / 2 - .0006, b * (d / 2 - .03), w + .002, t, .055, bv=.003) for b in (-1, 1)]
    K.jadi('alas'); return B
def bingkai(x=0, y=0, z=1.55, putar=0, warna='cokelat tua', ukuran=None, gambar=None, warna_gambar='krem', diri=False, induk=None):
    """Foto/lukisan di dinding (belakang di y = 0, z = tinggi pusat). gambar = path foto. diri=True: berdiri miring di meja, z = alas."""
    w, h = _uk(ukuran, (.50, .38))[:2]; B = Benda('bingkai', x, y, z, putar, induk, nempel=True); e = B.e
    if diri: e = empty('miring', (0, 0, .004), B.e); e.rotation_euler.x = math.radians(-14)
    c0 = h / 2 if diri else 0; K = Rakit(e); m = bahan('kayu', warna); b = max(.014, min(w, h) * .07); [K.k(m, q * (w / 2 - b / 2), -.012, c0, b, .024, h) for q in (-1, 1)]; [K.k(m, 0, -.012, c0 + q * (h / 2 - b / 2), w - 2 * b, .024, b) for q in (-1, 1)]; K.k(m, 0, -.004, c0, w - b, .008, h - b)
    if diri: K.k(m, 0, .045, h * .30, .03, .008, h * .62, (22, 0, 0))
    if gambar:
        im = mat('pk_gbr_' + gambar, (.3, .3, .3), .35, coat=.4); nt = im.node_tree
        if not any(n.type == 'TEX_IMAGE' for n in nt.nodes): t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(gambar); nt.links.new(t.outputs[0], next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'])
        u, v = w / 2 - b, h / 2 - b; o = mesh('gambar', [(-u, -.0095, c0 - v), (u, -.0095, c0 - v), (u, -.0095, c0 + v), (-u, -.0095, c0 + v)], [(0, 1, 2, 3)], im, e, False); uv = o.data.uv_layers.new(name='uv'); [uv.data[i].__setattr__('uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
    else: c = globals()['warna'](warna_gambar); K.k(mat('pk_lukis_%d%d%d' % tuple(int(q * 999) for q in c), c, .6, color2=tuple(q * .35 for q in c), nscale=5), 0, -.0090, c0, w - 2 * b, .003, h - 2 * b, bv=0.0005)
    K.jadi('bingkai'); return B
def kompor(x=0, y=0, z=0, putar=0, warna='abu', panci=True, api=False, induk=None):
    """Kompor gas dua tungku; taruh di atas meja dapur: kompor(*m.di(.3, 0))."""
    B = Benda('kompor', x, y, z, putar, induk, atas=.105, kotak=(.68, .36), nempel=True); K = Rakit(B.e); m = bahan('krom', warna, rough=.3); ht = bahan('besi', 'hitam'); K.k(m, 0, 0, .048, .68, .36, .074, bv=.010); [K.k(ht, a * .30, b * .14, .006, .04, .04, .012) for a in (-1, 1) for b in (-1, 1)]
    for q in (-1, 1): K.b(ht, [(0, .085), (.045, .085), (.045, .098), (.03, .102), (0, .102)], (q * .17, .02, 0), 24); [K.k(ht, q * .17 + .055 * cos(a), .02 + .055 * sin(a), .097, .055, .008, .018, (0, 0, math.degrees(a))) for a in np.arange(4) * pi / 2]; K.b(ht, [(0, 0), (.020, 0), (.018, .018), (0, .018)], (q * .17, -.180, .048), 18, 'Y')
    if panci: k = bahan('krom', 'krom', rough=.35); K.b(k, [(0, .108), (.095, .108), (.102, .118), (.105, .235), (.110, .238), (.102, .236), (.098, .120), (0, .116)], (-.17, .02, 0), 36); K.b(k, [(.112, .238), (.106, .244), (.05, .262), (.012, .266), (.012, .278), (.020, .290), (0, .294)], (-.17, .02, 0), 36); [K.p(ht, [(-.17 + q * .104, -.012, .205), (-.17 + q * .135, .0, .210), (-.17 + q * .135, .04, .210), (-.17 + q * .104, .052, .205)], .005) for q in (-1, 1)]
    if api: K.b(pijar('pk_api_kompor', (.12, .35, 1), 6), [(.045, .100), (.075, .106), (.045, .104)], (.17, .02, 0), 24)
    K.jadi('kompor'); return B
def galon(x=0, y=0, z=0, putar=0, kursi_kayu=True, warna=(.14, .28, .40), induk=None):
    """Galon air di kaki kayu; kursi_kayu=False = galon berdiri di lantai."""
    B = Benda('galon', x, y, z, putar, induk, kotak=(.34, .34)); K = Rakit(B.e); m = bahan('cair', warna, rough=.12, alpha=.72); zz = 0
    if kursi_kayu: k = bahan('kayu', 'cokelat'); _kaki(K, k, .32, .32, .52, .035, 0); [K.k(k, 0, b * .13, .505, .30, .03, .05) for b in (-1, 1)]; [K.k(k, a * .13, 0, .505, .03, .24, .05) for a in (-1, 1)]; [K.k(k, 0, b * .1425, .18, .25, .02, .035) for b in (-1, 1)]; zz = .53; K.b(bahan('plastik', 'putih'), [(0, zz), (.125, zz), (.140, zz + .10), (.135, zz + .11), (0, zz + .11)], n=32); zz += .11
    P = [(0, 0), (.115, 0), (.133, .012), (.135, .06), (.129, .075), (.135, .09), (.135, .17), (.129, .185), (.135, .20), (.135, .30), (.12, .345), (.05, .385), (.028, .395), (.028, .43), (0, .43)]
    K.b(m, P if not kursi_kayu else [(r, .43 - h) for r, h in P[::-1]], (0, 0, zz - (.05 if kursi_kayu else 0)), 36); K.jadi('galon'); return B
def ember(x=0, y=0, z=0, putar=0, warna='biru', ukuran=.30, air=True, gayung=False, induk=None):
    r = ukuran / 2; h = ukuran * .92; B = Benda('ember', x, y, z, putar, induk, atas=h, kotak=(ukuran + .06,) * 2, nempel=True); K = Rakit(B.e); m = bahan('plastik', warna); K.b(m, [(0, 0), (r * .74, 0), (r * .97, h * .94), (r * 1.03, h * .95), (r * 1.03, h), (r * .96, h), (r * .72, .008), (0, .008)], n=40); K.p(bahan('besi', 'krom'), [(r * 1.02 * cos(a), -.02 - r * .80 * sin(a), h * .96 - .06 * sin(a)) for a in np.linspace(0, pi, 9)], .0028, n=6)
    if air: K.b(bahan('cair', (.05, .07, .08)), [(0, h * .70), (r * .905, h * .70)][::-1], n=36)
    if gayung: mg = bahan('plastik', 'merah'); K.b(mg, [(0, h * .66), (r * .33, h * .66), (r * .38, h * .98), (r * .35, h * .98), (r * .31, h * .68), (0, h * .68)], (r * .3, r * .2, 0), 24); K.k(mg, r * .3 + r * .72, r * .2, h * .95, r * .8, .022, .010)
    K.jadi('ember'); return B
def hp(x=0, y=0, z=0, putar=0, warna='hitam', layar=(.42, .60, .90), gambar=None, kuat=.8, cahaya=1.0, induk=None):
    """HP untuk sikap(n, 'memegang hp', t, hp=h) atau n.pegang('r', h.e, matriks, 'hp'). z = layar. gambar = path PNG 9:19. cahaya = sinar layar ke wajah. .nyala(0..1)"""
    B = Benda('hp', x, y, z, putar, induk, atas=.005, nempel=True); K = Rakit(B.e); K.k(bahan('plastik', warna, coat=.6), 0, 0, 0, .070, .146, .009, bv=.0025); K.k(bahan('cair', 'hitam'), .018, .052, -.0050, .020, .026, .002, bv=.0006); K.jadi('hp'); m = mat(f'pk_layar_{B.e.name}', (.02, .02, .03) if gambar else layar, .2, emit=(1, 1, 1) if gambar else layar, power=kuat, fog=False); u, v = .0325, .069; o = mesh('layar', [(-u, -v, .0050), (u, -v, .0050), (u, v, .0050), (-u, v, .0050)], [(0, 1, 2, 3)], m, B.e, False); uv = o.data.uv_layers.new(name='uv'); [uv.data[i].__setattr__('uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
    if gambar: nt = m.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(gambar); nt.links.new(t.outputs[0], next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Emission Color'])
    B.l = light('AREA', (0, 0, .012), .55 * cahaya, layar, .10, B.e, gl=False); B.l.rotation_euler.x = pi
    def nyala(k): terang(m, kuat * k); B.l.data.energy = .55 * cahaya * k
    B.nyala = nyala; return B
