"""Angkat Kakimu: set dasar semua part.
Tokoh (akk1/tokoh.blend, jangan dibuat ulang): vina(sandal=True), nenek(), ratna(), tono(), deni(), dokter(), suster2(), suster3(), penunggu('w1'|'w2'|'w3'), istri().
SUSTER NGESOT: ngesot() lalu salah satu gerakan: merayap(n, t, dari, ke, ..) Part 1-2 | berlutut(n, t, dari, ke) Part 3 | berdiri_miring(n, t) Part 4 | timpang(n, t, dari, ke, sembuh) Part 5. Semua fungsi murni dari t.
TanganP('l'|'r') = tangan pucat lepas dengan lengan panjang untuk close-up: ujung(jari, titik) menaruh ujung jari tepat di satu titik.
Kaki: naik(n, t, kursi, 'peluk'|'sila'), duduk_t (kaki di lantai), selonjor(...), kaki_ik. sol_(n, q, u, v) = titik dunia di telapak kaki (u 0 tumit .. 1 ujung jempol). telanjang(n) = alas kaki dilepas, sandal_(n) = sepasang sandal lepas.
Bangsal (A: x -3.6..3.6, y 0..10.4; pintu di y=0; ranjang kiri/kanan di y 3.0, 5.7, 8.4; kursi di y ranjang - 1.06), Lorong (B: x -1.35..1.35, y 0..27; pintu bangsal y=0, pintu keluar y=27, genset kanan y=24.2, bangsal lama kiri y=21.5)."""
import os, sys, math, random, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DA = os.path.join(B, 'akk1')
def _muat(nama, set_, berkas='scenes'):
    if nama not in sys.modules: sp = importlib.util.spec_from_file_location(nama, f'{B}/{set_}/{berkas}.py'); m_ = importlib.util.module_from_spec(sp); sys.modules[nama] = m_; sp.loader.exec_module(m_)
    return sys.modules[nama]
_muat('dasar_sim', 'sim1', 'dasar'); from dasar_sim import *; import dasar_sim as SD; from dasar_sim import _sela, _Nd, _nm, _orang, _bobot
import jd1_dasar as JD; import pose as PO; from pose import _QX, _QY, _QZ, _baca_W, _tulis_W, _letak_W, _lurus, duduk_tepi, tapak
from mathutils.bvhtree import BVHTree; from perabot import Benda, pijar
NE = (.80, .93, 1.0); BM = (.34, .58, .98); KN_ = (.66, .47, .03); V = Vector
def klem(x, a=0., b=1.): return max(a, min(b, x))
# ---------- kaki: IK dan telapak
def _rangka(d, k):
    d = V(d).normalized(); k = V(k); k = (k - d * k.dot(d)).normalized(); return Matrix((d, k, d.cross(k))).transposed()
def kaki_W(n, W, q, tuju, lutut, jari=None, atas=(0, 0, 1)):
    """Kaki q: mata kaki ke tuju (ruang badan), lutut menunjuk ke arah lutut. jari = arah ujung kaki, atas = arah punggung kaki."""
    H = n.gerak_siap['kepala']; L = _letak_W(n, W); h = L['thigh_' + q]; va, vb = V(H['calf_' + q] - H['thigh_' + q]), V(H['foot_' + q] - H['calf_' + q]); a, b = va.length, vb.length; d = V(tuju) - h; D = klem(d.length, abs(a - b) + .02, (a + b) * .998); u = d.normalized(); k = V(lutut); k = (k - u * k.dot(u)).normalized(); x = (a * a - b * b + D * D) / (2 * D); K = h + u * x + k * math.sqrt(max(0, a * a - x * x)); F = h + u * D; R0 = lambda v: _rangka(v, (0, -1, 0)).inverted()
    W['thigh_' + q] = (_rangka(K - h, k) @ R0(va)).to_quaternion(); W['calf_' + q] = (_rangka(F - K, k) @ R0(vb)).to_quaternion(); f = V(jari) if jari is not None else V((0, -1, 0)); W['foot_' + q] = (_rangka(f, atas) @ _rangka((0, -1, 0), (0, 0, 1)).inverted()).to_quaternion(); W['ball_' + q] = W['foot_' + q].copy(); return K, F
def ke_badan(n, p): return n.r.matrix_basis.inverted() @ V(p)
def dari_badan(n, p): return n.r.matrix_basis @ V(p)
def _sol_data(n):
    if 'sol_data' in n.__dict__: return n.sol_data
    o = n.o['kulit']; v = V3(o); F = [tuple(p.vertices) for p in o.data.polygons]; T = BVHTree.FromPolygons([V(q) for q in v], F); D = {}
    for q, s in (('l', 1), ('r', -1)):
        a = v[(v[:, 2] < .05 * n.S) & (v[:, 0] * s > 0)]; y0, y1 = a[:, 1].max(), a[:, 1].min(); D[q] = dict(y0=y0, y1=y1, s=s, v=a, T=T)
    n.sol_data = D; return D
def sol_(n, q, u, v=0., dunia=True):
    """Titik di kulit telapak: u = 0 tumit .. 1 ujung jempol; v = -1 tepi luar .. 1 tepi dalam."""
    D = _sol_data(n)[q]; y = D['y0'] + (D['y1'] - D['y0']) * klem(u, .03, .97); a = D['v']; b = a[np.abs(a[:, 1] - y) < .012]; xs = b[:, 0] * D['s']; lo, hi = xs.min(), xs.max(); x = D['s'] * ((lo + hi) / 2 - v * (hi - lo) / 2 * .8); h = D['T'].ray_cast(V((x, y, -.1)), V((0, 0, 1)))[0]; r = V((x, y, h.z if h else 0)); upd(); H = n.r.data.bones; bn = ('ball_' if y < H['ball_' + q].head_local.y else 'foot_') + q; M = n.r.matrix_world @ n.r.pose.bones[bn].matrix @ H[bn].matrix_local.inverted(); return M @ r if dunia else r
def telanjang(n, ya=True):
    for k, o in n.o.items():
        if k.split('_')[0] in ('sepatu', 'sol', 'tali'): o.hide_render = bool(ya)
def sandal_(n, warna=None, nm='sandal'):
    """Sepasang sandal lepas, sama bentuknya dengan yang dipakai n. Hasil {'l': empty, 'r': empty}; titik nol = tengah alas, ujung ke -Y."""
    O = {}
    for q in 'lr':
        e = empty(f'{nm}_{q}'); P = [n.o[k] for k in n.o if k in (f'sol_{q}', f'tali_{q}', f'sepatu_{q}')]; A = np.concatenate([V3(o) for o in P]); c = np.array([(A[:, 0].min() + A[:, 0].max()) / 2, (A[:, 1].min() + A[:, 1].max()) / 2, A[:, 2].min()]); k = n.r.scale.x
        for o in P:
            me = o.data.copy(); w = bpy.data.objects.new(e.name + '_b', me); bpy.context.scene.collection.objects.link(w); v = (V3(o) - c) * k; tulis(w, v); w.parent = e
            if warna: me.materials.clear(); me.materials.append(mat(f'{nm}_{len(bpy.data.materials)}', tuple(g * (1 if 'sol' in o.name else .6) for g in warna), .5))
        O[q] = e
    return O
def acuan_sandal():
    """Sepasang sandal seperti milik Vina tanpa orangnya."""
    A = set(bpy.data.objects); S = sandal_(vina(loc=(0, -9, 0)), nm='acuan'); K = {o for q in 'lr' for o in S[q].children}; [setattr(o, 'hide_render', o not in K) for o in set(bpy.data.objects) - A]; return S
def taruh_sandal(S, x, y, rz=0, jarak=.055, acak=0, z=.001):
    """Berdampingan; acak > 0 = berantakan."""
    for q, s in (('l', 1), ('r', -1)): a = rz + s * acak * .5 + acak * .15; d = V((cos(rz), sin(rz), 0)) * s * (jarak + acak * .05); f = V((-sin(rz), cos(rz), 0)) * s * acak * .07; S[q].location = (x + d.x + f.x, y + d.y + f.y, z); S[q].rotation_euler = (0, 0, a)
# ---------- tokoh
def orang(nama, loc=(0, 0, 0), rz=0, **k): return _nm(_orang(nama, loc, rz, berkas=DA, **k))
def vina(loc=(0, 0, 0), rz=0, sandal=True, **k): n = orang('vina', loc, rz, **k); telanjang(n, not sandal); return n
def _sanggul(n, warna, warna2, besar=1.0):
    H = n.m; e = empty('sanggul'); m = mat('sanggul_' + n.n, warna, .5, color2=warna2, nscale=80, stretch=(1, 9, 1), bump=.7, bscale=130); y, z = H['cy'] + H['b'] * .98, H['ez'] - .002; b = besar; ball((0, y + .014, z), (.034 * b, .026 * b, .030 * b), m, e, 4); [torus((.024 - .007 * i) * b, .0085 * b, m, e, (0, y + .026 * b + .008 * i, z), 'Y', 28, 9) for i in range(2)]; SD.DSk(n, e); return n
def nenek(loc=(0, 0, 0), rz=0, **k): n = orang('nenek', loc, rz, tua=False, **k); beruban(n, .60, (.46, .45, .43)); kerut(n, .80); _sanggul(n, (.16, .157, .15), (.44, .43, .41), .86); telanjang(n); return n
def ratna(loc=(0, 0, 0), rz=0, **k): n = orang('ratna', loc, rz, **k); kerut(n, .16); return _sanggul(n, (.012, .011, .010), (.030, .025, .021), 1.25)
def tono(loc=(0, 0, 0), rz=0, **k):
    n = orang('tono', loc, rz, **k); kerut(n, .34); s = n.S / .936   # perut buncit
    for k_ in ('baju', 'kulit', 'bawahan'):
        v = V3(n.o[k_]); d = v - np.array([0, -.085, .97 * s]); r = np.sqrt((d[:, 0] / .165) ** 2 + (d[:, 2] / .150) ** 2); w = np.where(r < 1.9, np.cos(np.clip(r / 1.9, 0, 1) * pi / 2) ** 1.5, 0) * np.clip((-v[:, 1] + .015) / .06, 0, 1); v[:, 1] -= w * .075 * s * (1 if k_ != 'kulit' else .55); tulis(n.o[k_], v)
    return n
def deni(loc=(0, 0, 0), rz=0, **k): return orang('deni', loc, rz, **k)
def istri(loc=(0, 0, 0), rz=0, **k): return orang('istri', loc, rz, **k)
def penunggu(nm, loc=(0, 0, 0), rz=0, **k): return orang(nm, loc, rz, **k)
dokter = lambda *a, **k: orang('dokter', *a, **k); suster2 = lambda *a, **k: orang('suster2', *a, **k); suster3 = lambda *a, **k: orang('suster3', *a, **k)
# ---------- suster ngesot
def _poni_tepi(n):
    """Rambut depan tersibak ke dua sisi: dahi dan pelipis tertutup, wajah terlihat."""
    for sisi in (1, -1):
        A = set(bpy.data.objects); HT.poni(n, 900, (.20, .36), 1, sisi)
        for o in set(bpy.data.objects) - A:
            if o.type != 'CURVES': continue
            a = o.data.attributes['position']; v = np.empty(len(a.data) * 3, np.float32); a.data.foreach_get('vector', v); v = v.reshape(-1, 16, 3); x = np.abs(v[:, -1, 0]) / n.m['a']; h = x < .80; v[h] = v[h][:, :1] * 0 + np.array([0, n.m['cy'], n.m['ez']], np.float32); a.data.foreach_set('vector', v.ravel())
def _r_lama(n):
    """Perawat model lama: seragam putih kusam tanpa darah, topi kecil bergaris biru, mata pucat."""
    cekung(n, (.060, .062, .078), .62, 1.05); HT.urat(n, (.10, .13, .19), .34); HT.kuku(n, (.16, .17, .17), .010); HT.poni(n, 1100, (.34, .50), 2) if n.tutup else _poni_tepi(n); h = n.m; s = h['hS']; q = next(x for x in n.o['iris'].data.materials[0].node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); q.inputs['Base Color'].default_value = (.34, .40, .44, 1); q.inputs['Emission Color'].default_value = (.5, .6, .7, 1); q.inputs['Emission Strength'].default_value = .05
    for o in ('baju', 'bawahan'): noda(n.o[o], (.215, .210, .165), 5, .52, .55)
    zp = n.r.data.bones['spine_01'].head_local.z + .035 * n.S
    for o in ('baju', 'bawahan'): _sela(n.o[o], (.030, .050, .120), lambda q, v: q.antara(q.xyz(v)[2], zp - .019, zp + .019))      # sabuk biru tua
    _sela(n.o['baju'], (.16, .165, .15), lambda q, v: (lambda X: q.m('MULTIPLY', q.m('MAXIMUM', q.antara(X[0], .010, .0135), q.antara(X[0], -.0135, -.010)), q.m('LESS_THAN', X[1], 0)))(q.xyz(v)))      # lajur kancing
    e = empty('topi_s'); K = Rakit(e); m = bahan('kain', (.43, .43, .40)); z = h['top'] - .050 * s; y = h['cy'] - h['b'] * .50; K.k(m, 0, y, z + .024 * s, .135 * s, .060 * s, .050 * s, (-24, 0, 0), .012); K.k(m, 0, y - .016 * s, z + .040 * s, .155 * s, .010 * s, .060 * s, (-30, 0, 0), .004); K.k(bahan('kain', (.035, .065, .16)), 0, y - .024 * s, z + .052 * s, .150 * s, .006 * s, .009 * s, (-30, 0, 0), .001); K.jadi('topi_s'); pasang(n, 'head', e)
HT.RESEP['suster lama'] = _r_lama
def ngesot(loc=(0, 0, 0), rz=0, tutup=True):
    """tutup = rambut menutupi wajah; False = tersibak (Part 1 s19, Part 2 s16-s17)."""
    asli = HT.orang
    def f(*a, **k): n = _nm(asli(*a, **k)); n.tutup = tutup; return n
    HT.orang = f
    try: n = HT.hantu('ngesot', loc, rz, berkas=DA, jenis='suster lama')
    finally: HT.orang = asli
    n.r['tokoh'] = 1; return n
def seret_maju(t, T=1.25, L=.40, f0=.44):
    """Jarak dan fase merayap: 0..f0 dua tangan bergantian menjangkau, lalu badan ditarik."""
    k = math.floor(t / T); f = t / T - k; return L * (k + ease((f - f0) / (1 - f0 - .06))), k, f
def merayap(n, t, dari, ke=None, T=1.25, L=.40, rendah=0., mulai=0., dongak=0., lengkung=0., henti=None):
    """Perut di lantai: kedua tangan menapak diam lalu menarik badan, kaki ikut terseret lemas. dari/ke = titik lantai panggul. rendah 1 = nyaris rata (lewat kolong). dongak = kepala terangkat (derajat)."""
    A = V((*dari[:2], 0)); d = (V((*ke[:2], 0)) - A) if ke is not None else V((0, -1, 0)); J = d.length; d.normalize(); rz = math.atan2(d.x, -d.y); f0 = .44; s, k, f = seret_maju(t + mulai * T, T, L, f0); s0 = seret_maju(mulai * T, T, L, f0)[0]; s -= s0; c = klem((f - f0) / (1 - f0)); tarik = sin(pi * c)
    lepas(n) if 0 else None; gerak(n, 'idle-subtle', 0); W = _baca_W(n); r = rendah; g = sin(2 * pi * f); up = 1 - r; sw = 5 * sin(2 * pi * (f - .12)) + 2 * sin(t * 1.3)
    for x, a in (('pelvis', 88), ('spine_01', 84 - 4 * up), ('spine_02', 80 - 12 * up - 3 * tarik), ('spine_03', 78 - 24 * up - 5 * tarik), ('neck_01', 62 - 30 * up - dongak * .5), ('head', 52 - 36 * up - dongak)): W[x] = _QZ((3.5 * g) * (1 if x != 'pelvis' else -.8)) @ _QX(a)
    for q, z_ in (('l', 1), ('r', -1)):
        W['clavicle_' + q] = W['spine_03'].copy(); lg = sw * (1 if z_ > 0 else .6); W['thigh_' + q] = _QZ(5 * z_ + lg * .5) @ _QX(88.5); W['calf_' + q] = _QZ(3 * z_ + lg * 1.3) @ _QX(91.5); W['foot_' + q] = _QZ(14 * z_ + lg * 1.4) @ _QX(168); W['ball_' + q] = W['foot_' + q].copy()
    _tulis_W(n, W); n.r.pose.bones['pelvis'].location = (0, 0, 0); n.r.rotation_euler = (0, 0, rz); zs = n.r.scale.z; L_ = _letak_W(n, W); P = A + d * s; n.r.location = (P.x, P.y, .128 * n.S * zs - L_['pelvis'].z * zs); upd(); lat = V((cos(rz), sin(rz), 0))
    for q, z_, a0 in (('l', 1, .02), ('r', -1, .22)):
        u = klem((f - a0) / .20); pk = (k - 1 + ease(u)) * L - s0; b = titik(n, 'upperarm_' + q, False); bd = (b - P).dot(d); mk = .37 - .03 * r; h = A + d * (pk + bd + mk) + lat * ((b - P).dot(lat) + z_ * .050); h.z = .034 + .055 * sin(pi * u) * (1 - .4 * r); tgn(n, q, h, d + lat * (-.16 * z_) + UP * (.10 * sin(pi * u)), (0, 0, -1), siku=lat * z_ * 1.0 - d * .35 + UP * (.45 - .35 * r)); [n.tekuk(q, j, 10 + 16 * tarik, 12 + 22 * tarik, 10) for j in ('index', 'middle', 'ring', 'pinky')]; n.jempol(q, 12, 8)
    n.panggul_ = P; return P
def _kaki_lutut(n, W, t, langkah=0, fase=0):
    g = sin(fase)
    for q, z_ in (('l', 1), ('r', -1)): W['thigh_' + q] = _QY(-5 * z_) @ _QX(-langkah * z_ * g); W['calf_' + q] = _QX(86 - 7 * max(0, z_ * cos(fase)) * (langkah > 0)); W['foot_' + q] = _QX(164); W['ball_' + q] = _QX(160)
def berlutut(n, t, dari, ke=None, laju=.16, bungkuk=10, tegak=1.0, langkah=15):
    """Berlutut tegak; ke diisi = bergeser maju lutut demi lutut. tegak 0..1 = bangkit dari membungkuk. Dua lengan menggantung lemas."""
    A = V((*dari[:2], 0)); d = (V((*ke[:2], 0)) - A) if ke is not None else None; rz = n.r.rotation_euler.z if d is None else math.atan2(d.x, -d.y); s = 0; fs = 0
    if d is not None: d.normalize(); T = .95; k = math.floor(t / T); f = t / T - k; s = laju * (k + ease((f - .15) / .6)); fs = pi * (k + ease((f - .15) / .6)) - pi / 2; P = A + d * s
    else: P = A
    gerak(n, 'idle-subtle', t * .6); _lurus(n); W = _baca_W(n); q1 = 1 - tegak; b = bungkuk + 62 * q1; sw = 3 * sin(t * 1.1)
    for x, a, y in (('pelvis', .25, .3), ('spine_01', .5, .5), ('spine_02', .8, .8), ('spine_03', 1, 1), ('neck_01', 1.9, 1.6), ('head', 2.4, 2.6)): W[x] = _QY(sw * y + 3.5 * y) @ _QX(a * b * (1 if x not in ('neck_01', 'head') else .55) + (6 if x == 'head' else 0))
    for q in 'lr': W['clavicle_' + q] = W['spine_03'] @ _QX(0)
    _kaki_lutut(n, W, t, langkah if d is not None else 0, fs); _tulis_W(n, W); n.r.pose.bones['pelvis'].location = (0, 0, 0); n.r.rotation_euler = (0, 0, rz); zs = n.r.scale.z; L_ = _letak_W(n, W); lo = min(L_['calf_l'].z, L_['calf_r'].z); n.r.location = (P.x, P.y, (.072 if n.m['sol'] < .005 else .095) * n.S * zs - lo * zs); upd(); u_ = lambda v: V((cos(rz) * v[0] - sin(rz) * v[1], sin(rz) * v[0] + cos(rz) * v[1], v[2]))
    for q, z_ in (('l', 1), ('r', -1)): h = titik(n, 'upperarm_' + q, False); w = sin(t * 1.1 + z_); tgn(n, q, h + u_((.055 * z_ + .012 * w, -.07 - .10 * q1, -.515 * n.S * zs)), u_((-.06 * z_, -.16, -1)), u_((-z_, 0, 0)), siku=u_((.35 * z_, .8, -.3))); n.jari(q, 14, 8)
    return P
def berdiri_miring(n, t, di=None, rz=None, kuat=1.0):
    """Part 4: berdiri goyah, badan miring, satu lutut menekuk, gemetar."""
    sikap(n, 'zombie', t, di=di, rz=rz); W = _baca_W(n); g = (sin(t * 23) + .6 * sin(t * 31 + 1)) * .7 * kuat
    for x, a, m in (('pelvis', .1, 5), ('spine_01', .4, 9), ('spine_02', .8, 14), ('spine_03', 1, 18), ('neck_01', 1, 21), ('head', 1, 26), *((f'{b}_{q}', 1, 18) for b in ('clavicle', 'upperarm', 'lowerarm', 'hand') for q in 'lr')): W[x] = _QY(g * a + m * kuat + 2.5 * sin(t * 1.7) * a) @ W[x]
    for q, s in (('l', 1), ('r', -1)): a = kuat * (1.3 * sin(t * 27 + s) + .8 * sin(t * 41 + 2 * s)); W['thigh_' + q] = _QX(-5 * (s > 0) - a * .6) @ W['thigh_' + q]; W['calf_' + q] = _QX(9 * (s > 0) + a) @ W['calf_' + q]
    _tulis_W(n, W); tapak(n)
def timpang(n, t, dari, ke, sembuh=0., detik=None):
    """Part 5: berjalan timpang (sembuh 0) yang makin lancar sampai langkah biasa (sembuh 1)."""
    v = sikap(n, 'jalan', t, dari=dari, ke=ke, detik=detik, gaya='pincang' if sembuh < .5 else 'perempuan'); W = _baca_W(n); g = (1 - sembuh) * (9 + 5 * sin(t * 5))
    for x, a in (('spine_02', .6), ('spine_03', 1), ('neck_01', .4)): W[x] = _QY(g * a) @ W[x]
    _tulis_W(n, W); tapak(n); return v
class TanganP:
    """Tangan pucat kebiruan berjari panjang + lengan (kelas Lengan dari Jangan Dihitung) dengan lengan baju putih kusam."""
    def __init__(s, k='r', besar=1.12, jari=1.42, kuku_=.006, tebal=.030):
        L = s.L = JD.Lengan(k, besar, jari, tebal, 110, kuku_); s.k = k; w = (.245, .285, .302)
        for m, c in ((L.m, w), (L.o.data.materials[0], w)):
            p = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); q = p.inputs['Base Color']; nt = m.node_tree
            if q.links: x = nt.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[0].default_value = .80; nt.links.new(q.links[0].from_socket, x.inputs[6]); x.inputs[7].default_value = (*c, 1); nt.links.new(x.outputs[2], q)
            else: q.default_value = (*c, 1)
    def jari(s, a=20, jempol=12): s.L.curl(a, jempol)
    def di(s, p, F, N, jalur): JD.tl(s.L, p, F, N, jalur); return s
    def ujung_(s, j='index'): h = s.L.h; upd(); return h.r.matrix_world @ h.r.pose.bones[f'{j}_03_{s.k}'].tail
    def ujung(s, j, p, F, N, jalur, ulang=3):
        """Ujung jari j tepat di p (ditaruh berulang sampai pas). jalur = titik lengan dari pergelangan, relatif ke tangan kalau fungsi."""
        c = V(p) - V(F).normalized() * .12
        for _ in range(ulang): s.di(c, F, N, jalur(c) if callable(jalur) else jalur); c = c + (V(p) - s.ujung_(j))
        s.di(c, F, N, jalur(c) if callable(jalur) else jalur); return c
    def jengkal(s, p0, p1, N, jalur, j='pinky', miring=0., angkat=0.):
        """Bentangkan satu jengkal: ujung jempol di p0, ujung jari j di p1, telapak menghadap N. Kembalikan rasio panjang (1 = persis)."""
        h = s.L.h; k = s.k; [h.tekuk(k, q, a, b, c, d) for q, a, b, c, d in (('index', 4, 10, 8, 15), ('middle', 2, 9, 8, 3), ('ring', 2, 9, 8, -10), ('pinky', 2, 8, 6, -25))]; h.jempol(k, -14, -6, 4); p0, p1, N = V(p0), V(p1), V(N).normalized(); ax = (p1 - p0).normalized(); N = (N - ax * N.dot(ax)).normalized(); c = (p0 + p1) / 2; F = ax.cross(N); F = F if s.k == 'r' else -F; r = 1.
        for _ in range(5):
            s.di(c, F, N, jalur(c) if callable(jalur) else jalur); a, b = s.ujung_('thumb'), s.ujung_(j); w = (b - a); w = w - N * w.dot(N); r = (p1 - p0).length / w.length; w.normalize(); g = math.atan2(w.cross(ax).dot(N), w.dot(ax)); F = Matrix.Rotation(g, 3, N) @ F; c = c + ((p0 + p1) / 2 - (a + b) / 2) * (1 if _ else .5)
        s.di(c, F, N, jalur(c) if callable(jalur) else jalur); return r
# ---------- duduk
def terjulur(n, t, k, q='l', u=1.0, tinggi=.40, jauh=.60, tarik=0.):
    """Duduk tertidur/bersandar dengan satu kaki terjulur melewati tepi kursi, telapak menghadap ke depan. u 0..1 dari posisi sila ke terjulur."""
    O = naik(n, t, k, 'sila', tangan=None); W = _baca_W(n); z = n.r.scale.z; s = 1 if q == 'l' else -1; A = n.mata_kaki[q]; B_ = k.titik(.085 * s, .08 - jauh, tinggi); u = ease(u); p = A.lerp(B_, u) + UP * .05 * sin(pi * u); f = V((-.93 * s, -.34, -.10)).lerp(V((.10 * s, -.22, 1)), u); a = V((.30 * s, -.75, .55)).lerp(V((0, 1, .25)), u); kn = V((1.0 * s, -.38, .16)).lerp(V((.16 * s, -.1, 1)), u); kaki_W(n, W, q, ke_badan(n, p), kn, f, a); _tulis_W(n, W); upd(); return p
def tangan_lemas(n, sisi='lr'):
    """Dua tangan terletak di pangkuan."""
    for q in sisi: s = 1 if q == 'l' else -1; p = titik(n, 'pelvis', False) + arah(n, (.045 * s, -.165, .075)); tgn(n, q, p, arah(n, (-.75 * s, -.6, -.1)), (0, 0, -1), siku=arah(n, (.9 * s, .3, -.4)))
class Kursi(Benda): pass
def kursi_rs(x, y, putar=0, warna=(.17, .095, .048)):
    """Kursi kayu lebar tanpa palang bawah: orang bisa menaikkan kaki, suster ngesot bisa lewat di kolongnya."""
    w, d, h = .58, .62, .475; b = Benda('kursi', x, y, 0, putar, None, atas=h, kotak=(w, d), duduk=h, tepi=d / 2, gaya='kayu', sandar=d / 2 - .045, ukuran=(w, d, h)); K = Rakit(b.e); m = bahan('kayu', warna); mx = bahan('kayux', warna); k2 = bahan('kayux', tuple(q * .7 for q in warna)); [K.k(m, a * (w / 2 - .024), -d / 2 + .030, (h - .03) / 2, .044, .044, h - .03) for a in (-1, 1)]; [K.k(m, a * (w / 2 - .024), d / 2 - .022, (h + .48) / 2, .044, .044, h + .48) for a in (-1, 1)]; [K.k(k2, 0, q * (d / 2 - .045), h - .058, w - .09, .020, .05) for q in (-1, 1)]; [K.k(k2, a * (w / 2 - .03), 0, h - .058, .020, d - .10, .05) for a in (-1, 1)]; [K.k(mx, 0, d / 2 - .020, zz, w - .07, .018, .075, bv=.006) for zz in (h + .15, h + .29, h + .43)]; K.jadi('kursi'); J = Rakit(b.e); J.k(mx, 0, -.006, h - .016, w, d - .012, .032, bv=.010); [o.__setitem__('tempel', 1) for o in J.jadi('dudukan')]; return b
def duduk_t(n, t, k, geser=0, maju=0, tangan='paha'): """Duduk, dua telapak menapak lantai."""; sikap(n, 'duduk', t, kursi=k, geser=geser, maju=maju, tangan=tangan); upd()
def _badan_duduk(n, t, k, rz, geser, sp, mundur=0):
    gerak(n, 'idle-subtle', t * .6); _lurus(n); W = _baca_W(n); b = 1.2 * sin(t * 1.5)
    for x, a in zip(('pelvis', 'spine_01', 'spine_02', 'spine_03', 'neck_01', 'head'), sp): W[x] = _QX(a + (b if x == 'spine_03' else 0))
    for q in 'lr': W['clavicle_' + q] = W['spine_03'].copy()
    n.r.pose.bones['pelvis'].location = (0, 0, 0); z = n.r.scale.z; a = math.radians(k.putar) if rz is None else rz; L = _letak_W(n, W)['pelvis']; yb = k.sandar - PO._tebal_punggung(n) * z - mundur; p = k.titik(geser, yb, k.duduk); n.r.rotation_euler = (0, 0, a); M = Matrix.Rotation(a, 3, 'Z'); n.r.location = p + UP * (.104 * n.S * z) - M @ (L * z); return W
def naik(n, t, k, gaya='peluk', tangan='auto', rz=None, geser=0, angkat=1.0, sp=None, turun=0.):
    """Duduk dengan dua kaki di atas dudukan. gaya 'peluk' (lutut di depan dada, lengan memeluk) atau 'sila'. angkat 0..1 = kaki dari lantai ke dudukan. Kembalikan titik lutut dunia {'l','r'}."""
    z = n.r.scale.z; W = _badan_duduk(n, t, k, rz, geser, sp or ((-9, -2, 5, 12, 12, 4) if gaya == 'peluk' else (-4, 2, 6, 9, 5, 0)), 0); upd_ = n.r.matrix_basis; n.r.pose.bones['pelvis'].location = (0, 0, 0); K = {}; a = math.radians(k.putar); H = n.gerak_siap['kepala']['foot_l'][2] * z; q0 = ease(angkat)
    for q, s in (('l', 1), ('r', -1)):
        if gaya == 'peluk': atas_ = k.titik(geser + s * .088, -.185, k.duduk + H - .002); kn = V((.10 * s, -.80, 1)); f = V((.14 * s, -1, 0)); up_ = V((0, 0, 1))
        else: atas_ = k.titik(geser + (.105 * s if s < 0 else -.02), -.215 + (.075 if s < 0 else 0), k.duduk + .050 + (.0 if s > 0 else .010)); kn = V((1.0 * s, -.38, .16)); f = V((-.93 * s, -.34, -.10)); up_ = V((.30 * s, -.75, .55))
        bw = k.titik(geser + s * .10, -k.tepi - .06 - .10, H); q_ = q0 if s > 0 else ease(angkat * 1.15 - .15) if angkat < 1 else 1.; p = bw.lerp(atas_, q_) + UP * .10 * sin(pi * q_) + k.arah(0, -1, 0) * .13 * sin(pi * q_); kn = V((.12 * s, -1, .45)).lerp(kn, q_); f = V((.06 * s, -1, .10 * sin(pi * q_))).lerp(f, q_); up_ = V((0, 0, 1)).lerp(up_, q_); K[q] = kaki_W(n, W, q, ke_badan(n, p), kn, f, up_)
    _tulis_W(n, W); upd(); O = {q: dari_badan(n, K[q][0]) for q in 'lr'}; A = {q: dari_badan(n, K[q][1]) for q in 'lr'}; n.lutut_ = O; n.mata_kaki = A
    if tangan == 'auto':
        for q, s in (('l', 1), ('r', -1)):
            if gaya == 'peluk': r = 'r' if q == 'l' else 'l'; p = O[r].lerp(A[r], .40 if s > 0 else .54) + arah(n, (.012 * s, -.066, .020)); p = (O[q].lerp(titik(n, 'thigh_' + q, False), .45) + UP * .09 * z).lerp(p, ease((q0 - .55) / .45)) if angkat < 1 else p; tgn(n, q, p, arah(n, (-1, 0, -.16)) if s > 0 else arah(n, (1, 0, -.16)), arah(n, (0, 1, -.15)), siku=arah(n, (1.0 * s, -.25, -.15)))
            else: p = O[q].lerp(titik(n, 'thigh_' + q, False), .22) + UP * .088 * z; tgn(n, q, p, arah(n, (.10 * s, -1, -.25)), (0, 0, -1), siku=arah(n, (.9 * s, .35, -.3)))
    return O
def baring(n, t, kasur, tegak=0., geser=0, naik_=0, kaki=True):
    """Berbaring, punggung terangkat tegak derajat (bersandar di Sandaran)."""
    sikap(n, 'tidur', t, kasur=kasur, geser=geser); W = _baca_W(n); P = W['pelvis'].copy(); Pi = P.inverted()
    if tegak:
        for x, u in (('spine_01', .55), ('spine_02', .85), ('spine_03', 1), ('neck_01', .95), ('head', .92), *((f'{a}_{q}', 1) for a in ('clavicle', 'upperarm', 'lowerarm', 'hand') for q in 'lr')): W[x] = P @ _QX(tegak * u) @ Pi @ W[x]
    for q in 'lr': W['foot_' + q] = P @ _QX(10) @ Pi @ W['foot_' + q]
    _tulis_W(n, W); n.r.location.z += naik_; upd(); return P
def sandaran(k, derajat=42, panjang=.78):
    """Kepala ranjang yang dinaikkan: papan kasur miring + bantal."""
    w, d, h = k.ukuran; a = math.radians(derajat); y0 = d / 2 - .80; e = empty('sandaran', (0, y0, h - .03), k.e); e.rotation_euler.x = a; K = Rakit(e); K.i(bahan('kain', (.40, .42, .40)), (0, panjang / 2, -.055), (w - .05, panjang, .11), .22, .14, 48); [o.__setitem__('tempel', 1) for o in K.jadi('sandaran')]; [setattr(b, 'location', V((b.location.x, y0 + cos(a) * (panjang - .17), h - .03 + sin(a) * (panjang - .17)))) or setattr(b, 'rotation_euler', (a, 0, 0)) for b in k.bantal]; return e
# ---------- bangsal
KY_ = (3.0, 5.7, 8.4)
def triplek(x, y, z, lebar, tinggi, putar, seed=1):
    g = random.Random(seed); e = empty('triplek', (x, y, z)); e.rotation_euler.z = math.radians(putar); K = Rakit(e); n = 3
    for i in range(n): K.k(bahan('kayux', (.20 + .03 * i, .135, .070)), g.uniform(-.02, .02), -.018 - .004 * i, (i + .5) * tinggi / n, lebar + .10, .012, tinggi / n - .012, (0, g.uniform(-2.5, 2.5), 0), .002)
    K.jadi('triplek'); return e
class Bangsal:
    def __init__(s, terang=1.0, tanpa=(), ramai=0, pasien=0, bulan=1.0, kursi=True, meja=True, kabut=None, hari='malam', lepas=''):
        J = [(-3.6, 1.65, 'kiri'), (-3.6, 4.35, 'kiri'), (-3.6, 7.05, 'kiri'), (3.6, 4.35, 'kanan'), (3.6, 7.05, 'kanan')]
        s.R = R = P_R.Ruang(7.2, 10.4, 3.3, dinding='dua warna', warna=(.335, .330, .275), warna2=(.120, .190, .165), lantai='keramik', warna_lantai=(.36, .31, .215), plafon='polos', warna_kayu=(.27, .27, .24), pintu=[dict(di='depan', pos=0, gaya='kaca', daun=2, ukuran=(1.50, 2.12), warna=(.33, .34, .30))], jendela=[dict(di=d, pos=y, gaya='kotak', ukuran=(.95, 1.70), sengkang=1.12, warna=(.26, .27, .25), cahaya='malam') for _, y, d in J] + [dict(di='belakang', pos=x, gaya='kotak', ukuran=(1.25, 1.75), sengkang=1.05, warna=(.26, .27, .25), cahaya='malam') for x in (-1.75, 1.75)], lampu='neon', posisi_lampu=[(0, 1.5), (0, 4.1), (0, 6.7), (0, 9.2)], kuat=.60 * 1.0, hari=hari, tanpa=tanpa, kabut=kabut); s.pt = R.pintu[0] if R.pintu else None
        for i, (x, y, d) in enumerate(J):
            if d not in tanpa and i in (0, 2, 3): triplek(x * .999, y, 1.12 + (.85 if i != 2 else 0), .95, .85, 90 if x < 0 else -90, i)
        if 'belakang' not in tanpa: triplek(1.75, 10.39, 1.05, 1.25, .95, 0, 7)
        s.ranjang = {}; s.kursi = {}; s.bulan = []
        for sd, x in (('k', -2.545), ('n', 2.545)):
            for i, y in enumerate(KY_): f'{sd}{i}' in lepas.split() or s.ranjang.__setitem__(f'{sd}{i}', P.kasur(x, y, 0, 90 if sd == 'k' else -90, gaya='besi', warna=(.47, .48, .46), ukuran=(.95, 2.0, .60), sprei=(.40, .42, .40), jumlah_bantal=1))
        if kursi:
            for i, y in enumerate(KY_): s.kursi[f'k{i}'] = kursi_rs(-2.30, y - (1.20 if i == 1 else 1.06), 180 if i == 1 else 90 + 14 * (i - 1)); s.kursi[f'n{i}'] = kursi_rs(1.95 if i == 1 else 2.1, y - 1.06, -90 - 10 * (i - 1))
        for i, y in enumerate(KY_): [P.meja(q * 3.34, y + .72, 0, 90 * -q, gaya='nakas', warna=(.36, .37, .34), ukuran=(.42, .38, .60)) for q in (-1, 1)]
        PR.infus(-3.32, 4.42, 0, 40); PR.infus(3.15, 7.72, 0, -60)
        if meja: s.meja = P.meja(-2.65, 1.45, 0, 180, gaya='kayu', warna=(.24, .16, .10), ukuran=(1.25, .62, .76)); s.kursi['jaga'] = kursi_rs(-1.45, 1.25, 180, (.10, .13, .12)); s.bk = PR.buku(-2.50, 1.50, .76, 12, warna=(.06, .10, .16), jumlah=2); s.lm = P.lampu(-2.95, 1.35, .76, gaya='meja', kuat=.20, warna=(.20, .30, .26))
        for p, tj, e, u in (((-3.3, 4.35, 2.1), (.2, 4.6, .3), 15, .8), ((-3.3, 7.05, 2.1), (.4, 6.4, .3), 15, .8), ((3.3, 4.35, 2.3), (.3, 4.0, .4), 9, .7), ((-1.75, 10.0, 2.1), (-.5, 6.5, .2), 26, 1.1), ((1.75, 10.0, 1.8), (.4, 6.5, .2), 15, 1.0)): s.bulan.append(light('AREA', p, e * bulan, BM, u, target=tj, gl=False))
        s.e_b = [l.data.energy for l in s.bulan]; s.terang = terang; s.nyala(terang); s.orang = {}; s.sel = {}
        if ramai: s.ramai(ramai)
        if pasien: s.pasien(pasien)
    def nyala(s, k, i=None):
        """k = 0..1 semua neon, atau daftar empat nilai (neon 0 dekat pintu .. 3 ujung)."""
        K = list(k) if hasattr(k, '__len__') else [k] * 4; [l.nyala(a) for l, a in zip(s.R.lampu, K)]; m = sum(K) / 4; s.R.cahaya.data.energy = s.R.__dict__.setdefault('_e0', s.R.cahaya.data.energy) * (.18 + .82 * m); hasattr(s, 'lm') and s.lm.nyala(.15 + .85 * m if m > .02 else 0); [setattr(l.data, 'energy', e * (1 - .45 * m)) for l, e in zip(s.bulan, s.e_b)]
    def ramai(s, siapa='k0 k2 n0 n2'):
        """Penunggu lain, kaki di atas kursi (sekali dipasang, diam bernapas lewat api(t))."""
        G = {'k0': ('w1', 'sila'), 'k2': ('w2', 'peluk'), 'n0': ('w3', 'sila'), 'n2': ('w2', 'sila')}; siapa = 'k0 k2 n0' if siapa is True or siapa == 1 else siapa
        for a in siapa.split():
            nm, g = G[a]; n = penunggu(nm); k = s.kursi[a]; naik(n, .5 + len(s.orang), k, g); n.kepala(z=random.Random(a).uniform(-16, 16), x=6); n.ekspresi(kedip=.25); n.rambut(0, 0); s.orang[a] = n; c = {'w1': (.30, .05, .08), 'w2': (.05, .05, .055), 'w3': (.06, .09, .16)}[nm]; S = getattr(s, '_sdl', None) or acuan_sandal(); s._sdl = S
            T = {}
            for q in 'lr':
                e = empty('sdl'); T[q] = e
                for o in S[q].children: w = o.copy(); w.data = o.data.copy(); bpy.context.scene.collection.objects.link(w); w.parent = e; w.data.materials.clear(); w.data.materials.append(mat(f'sdl_{nm}', c, .5)); w.hide_render = False
            p = k.titik(.04, -.47, 0); taruh_sandal(T, p.x, p.y, math.radians(k.putar), acak=.35)
        if hasattr(s, '_sdl'): [setattr(o, 'hide_render', True) for q in 'lr' for o in s._sdl[q].children]
    def pasien(s, siapa='k0 n0 k2'):
        siapa = 'k0 n0 k2' if siapa is True or siapa == 1 else siapa
        for a in siapa.split():
            k = s.ranjang[a]; n = istri(); sikap(n, 'tidur', 0, kasur=k, miring=0); n.kepala(z=40 if a[0] == 'k' else -40); n.ekspresi(kedip=1); n.rambut(0, 0); s.orang['p' + a] = n; s.selimut(a, [n])
    def selimut(s, a, N, dada=.62, warna=(.20, .27, .245), warna2=(.32, .36, .33)):
        k = s.ranjang[a]; x, y = k.e.location.x, k.e.location.y; q = -1 if x < 0 else 1; x0, x1 = sorted((x - q * .985, x + q * dada * .55)); S = Selimut_(N, x0, x1, y - .50, y + .50, .60, warna, warna2); s.sel[a] = S; return S
# ---------- lorong
class Lorong:
    YL = [1.5 + 3.0 * i for i in range(9)]
    def __init__(s, terang=1.0, tanpa=(), jejak=True, isi_=True, bulan=1.0, buka=(0, 0), y1=27.0, kabut=.010):
        D = [dict(di='depan', pos=0, gaya='kaca', daun=2, ukuran=(1.50, 2.12), warna=(.33, .34, .30)), dict(di='belakang', pos=0, gaya='kaca', daun=2, ukuran=(1.60, 2.15), warna=(.30, .32, .30)), dict(di='kanan', pos=24.2, gaya='besi', warna=(.13, .15, .15), ukuran=(.95, 2.05)), dict(di='kiri', pos=21.5, gaya='besi', warna=(.165, .120, .085), ukuran=(1.05, 2.10))] + [dict(di=d, pos=y, gaya='polos', warna=(.25, .27, .24), nomor=int(y * 3)) for d, y in (('kiri', 4.6), ('kanan', 7.2), ('kiri', 10.4), ('kanan', 13.2), ('kiri', 16.4), ('kanan', 19.0))]
        s.R = R = P_R.Ruang(2.7, 27.0, 2.95, dinding='dua warna', warna=(.335, .330, .275), warna2=(.120, .190, .165), lantai='keramik', warna_lantai=(.36, .31, .215), plafon='polos', warna_kayu=(.27, .27, .24), pintu=D, jendela=[], lampu='neon', posisi_lampu=[(0, y) for y in s.YL], kuat=.38, hari='malam', tanpa=tanpa, kabut=kabut); s.pk = [p for p in R.pintu]
        for l in R.lampu: l.e.rotation_euler.z = pi / 2
        R.cahaya.data.energy = 0; s.sg = []
        if 'belakang' not in tanpa: m = mat('tanda_keluar', (.02, .30, .12), .4, emit=(.03, .75, .28), power=.55, fog=False); s.mk = m; balok_([(0, 26.93, 2.50, .62, .05, .20)], mat('kotak_tanda', (.05, .06, .055), .5)); balok_([(0, 26.90, 2.50, .58, .01, .165)], m); teks('KELUAR', .115, mat('tks_keluar', (.9, .95, .9), .5, emit=(.9, 1, .92), power=1.5, fog=False), None, (0, 26.885, 2.46)); s.lk = light('AREA', (0, 26.6, 2.30), 9, (.35, 1, .60), .5, target=(0, 25.0, .4), gl=False)
        teks('GENSET', .10, mat('tks_gs', (.55, .52, .40), .6), None, (1.333, 24.2, 2.22), (pi / 2, 0, -pi / 2)) if 'kanan' not in tanpa else None
        'kiri' not in tanpa and s.rantai()
        if jejak: s.jejak()
        if isi_: P.kursi(1.08, 10.2, 0, -90, gaya='bangku', warna=(.15, .18, .17), ukuran=(1.4, .40, .42)); PR.tempat_sampah(-1.12, 8.4, warna=(.10, .16, .14)); P.kursi(-1.08, 18.6, 0, 90, gaya='bangku', warna=(.15, .18, .17), ukuran=(1.4, .40, .42))
        s.bl = [light('AREA', (-1.2, y, 2.3), 7.5 * bulan, BM, .9, target=(.5, y - .4, .0), gl=False) for y in (3, 9, 15, 21)]; s.nyala(terang)
    def rantai(s):
        x = -1.298; m = bahan('besi', (.46, .44, .40), metal=.25); g = [(x + .012, 21.5 - .30, 1.20), (x + .03, 21.38, 1.04), (x + .035, 21.52, .99), (x + .03, 21.66, 1.05), (x + .012, 21.82, 1.20)]; g2 = [(x + .012, 21.18, 1.0), (x + .03, 21.36, 1.10), (x + .035, 21.55, 1.13), (x + .03, 21.70, 1.10), (x + .012, 21.84, .98)]
        for G in (g, g2):
            C = JD._halus(G, 42)
            for i in range(0, len(C) - 1): a = V(C[i]); d = (V(C[min(len(C) - 1, i + 1)]) - a); o = torus(.0135, .0042, m, None, tuple(a), 'X' if i % 2 else 'Z', 14, 6); o.scale = (1, 1.35, 1)
        K = Rakit(empty('gembok', (x + .048, 21.53, .985))); K.k(bahan('kuningan', (.55, .42, .16)), 0, 0, -.045, .022, .062, .058, bv=.006); K.p(bahan('krom', 'krom'), [(0, -.018, -.018), (0, -.018, .012), (0, 0, .026), (0, .018, .012), (0, .018, -.018)], .0045); K.jadi('gembok'); teks('BANGSAL LAMA', .075, mat('tks_bl', (.42, .40, .32), .7), None, (x + .008, 21.5, 1.66), (pi / 2, 0, pi / 2))
    def jejak(s):
        """Bekas seretan panjang mengilap di lantai, dari bangsal lama sampai pintu bangsal."""
        Y = np.linspace(.6, 21.2, 160); cx = .28 + .13 * np.sin(Y * .9) + .05 * np.sin(Y * 2.3) - np.clip((Y - 19.6) / 1.6, 0, 1) ** 2 * 1.25; g = np.random.default_rng(4); A = []; F = []; m = mat('jejak', (.055, .050, .040), .035, coat=1, alpha=.40); n = 0
        for o_, w in ((-.125, .030), (.0, .105), (.130, .034)):
            hw = w * (1 + .25 * np.sin(Y * 5 + o_ * 30)); [A.extend([(cx[i] + o_ - hw[i], Y[i], .0016), (cx[i] + o_ + hw[i], Y[i], .0016)]) for i in range(len(Y))]; F += [(n + 2 * i, n + 2 * i + 1, n + 2 * i + 3, n + 2 * i + 2) for i in range(len(Y) - 1)]; n += 2 * len(Y)
        s.jj = mesh('jejak', A, F, m); s.jj['tempel'] = 1; s.jj.visible_shadow = False
    def nyala(s, k):
        """k angka atau daftar 9 nilai (0 dekat bangsal .. 8 dekat pintu keluar)."""
        K = list(k) if hasattr(k, '__len__') else [k] * 9; [l.nyala(a) for l, a in zip(s.R.lampu, K)]; s.K = K
    def tanda(s, k): terang(s.mk, .55 * k); s.lk.data.energy = 9 * k
def roda(x, y, putar=0):
    """Kursi roda + besi pijakan di belakang (tempat Vina berdiri). .di(x, y, putar, guling)."""
    k = PR.kursi_roda(x, y, 0, putar, warna=(.05, .065, .075)); K = Rakit(k.e); kr = bahan('krom', 'krom'); [K.p(kr, [(q * .245, .22, .20), (q * .245, .34, .145), (q * .245, .50, .135)], .011) for q in (-1, 1)]; K.p(kr, [(-.245, .46, .136), (.245, .46, .136)], .012, halus=False); K.p(kr, [(-.245, .38, .140), (.245, .38, .140)], .010, halus=False); [o.__setitem__('tempel', 1) for o in K.jadi('pijakan')]
    def di(x, y, putar=None, g=0): k.taruh(x, y, 0, k.putar if putar is None else putar); k.guling(g); upd()
    k.di_ = di; return k
def duduk_roda(n, t, k, maju=0):
    """Duduk di kursi roda, telapak di pijakan depan."""
    z = n.r.scale.z; W = _badan_duduk(n, t, Benda_(k), None, 0, (-4, 2, 7 + maju * .6, 11 + maju, 6 + maju * .5, 0)); H = n.gerak_siap['kepala']['foot_l'][2] * z
    for q, s in (('l', 1), ('r', -1)): kaki_W(n, W, q, ke_badan(n, k.titik(s * .135, -.335, .145 + H)), (.05 * s, -1, .5), (.05 * s, -1, .03))
    _tulis_W(n, W); upd()
    for q, s in (('l', 1), ('r', -1)): a = titik(n, 'calf_' + q, False).lerp(titik(n, 'thigh_' + q, False), .42); tgn(n, q, a + UP * .100 * z, arah(n, (-.35 * s, -1, -.15)), (0, 0, -1), siku=arah(n, (.5 * s, .8, -.3)))
class Benda_:
    def __init__(s, k): s.k = k; s.duduk = k.duduk; s.sandar = k.sandar
    def __getattr__(s, a): return getattr(s.k, a)
def pegang_dorong(n, k, t=0, turun=0):
    """Dua tangan menggenggam gagang belakang kursi roda."""
    upd()
    for q, s in (('l', 1), ('r', -1)): u = -1; p = k.titik(-s * u * .245 * -1 if 0 else s * .245, .36, .905) ; tgn(n, q, p + UP * .030 + k.arah(0, 1, 0) * .012, k.arah(0, -1, 0) * .9 - UP * .35 + k.arah(-s, 0, 0) * .15, -UP, siku=arah(n, (.7 * s, .6, -.7))); n.jari(q, 62, 34)
def dorong(n, k, t, x, y0, v, ke=1, badan=6):
    """Vina mendorong kursi roda searah +y (ke=1) atau -y (ke=-1) dengan laju v (m/detik). y0 = letak kursi di t = 0."""
    y = y0 + ke * v * t; k.di_(x, y, 180 if ke > 0 else 0, v * t); sikap(n, 'jalan', t, dari=(x, y0 - ke * .86), ke=(x, y0 - ke * .86 + ke * 30), detik=30 / v, berhenti=False); badan and n.putar('spine_02', badan); pegang_dorong(n, k, t); return y
def menumpang(n, k, t, goyang=1.0, naik_=1.0, tangan=True, balik=0.):
    """Berdiri di pijakan belakang: dua kaki di besi, tangan di gagang, badan condong. naik_ 0..1 = kaki dari lantai ke besi. balik = derajat badan atas memutar ke belakang (+ = lewat kiri)."""
    gerak(n, 'idle-subtle', t); _lurus(n); W = _baca_W(n); z = n.r.scale.z; w = 2 * sin(t * 5) * goyang
    for x, a, u in (('pelvis', 14, .15), ('spine_01', 16, .35), ('spine_02', 20, .6), ('spine_03', 24, .8), ('neck_01', 14, .9), ('head', 4, 1)): W[x] = _QZ(balik * u) @ _QY(w * .5) @ _QX(a * (1 if not balik else .45))
    for q in 'lr': W['clavicle_' + q] = W['spine_03'].copy()
    n.r.pose.bones['pelvis'].location = (0, 0, 0); a = math.radians(k.putar); n.r.rotation_euler = (0, 0, a); L = _letak_W(n, W)['pelvis']; M = Matrix.Rotation(a, 3, 'Z'); H = n.gerak_siap['kepala']['foot_l'][2] * z; hp = (.735 * n.S) * z; g = ease(naik_); n.r.location = k.titik(0, .66 + .10 * (1 - g), .15 * g + H + hp) - M @ (L * z); so = H + n.m['sol'] * z
    for q, s in (('l', 1), ('r', -1)):
        u = ease(klem(naik_ * 1.7 - (.7 if s < 0 else 0))); p = k.titik(s * .115, .93, so).lerp(k.titik(s * .115, .475, .150 + so), u) + UP * .12 * sin(pi * u); kaki_W(n, W, q, ke_badan(n, p), (.08 * s, -1, .1), (.06 * s, -1, .05))
    _tulis_W(n, W); tangan and pegang_dorong(n, k, t); upd()
def rebah(n, t, x, y, rz, miring=1):
    """Tengkurap lemas di lantai (pingsan), muka menoleh ke samping. Kaki lurus tanpa tenaga, tanpa luka."""
    gerak(n, 'idle-subtle', 0); W = _baca_W(n); nf = .8 * sin(t * 1.6)
    for b, a in (('pelvis', 88), ('spine_01', 87), ('spine_02', 85 - nf), ('spine_03', 83 - nf), ('neck_01', 80)): W[b] = _QZ((3 if b != 'pelvis' else 0) * miring) @ _QX(a)
    W['head'] = _QX(90) @ _QZ(62 * miring)
    for q, s in (('l', 1), ('r', -1)): W['clavicle_' + q] = W['spine_03'].copy(); W['thigh_' + q] = _QZ(7 * s + 2) @ _QX(88.5); W['calf_' + q] = _QZ(9 * s - 4) @ _QX(91); W['foot_' + q] = _QZ(24 * s) @ _QX(160); W['ball_' + q] = W['foot_' + q].copy()
    _tulis_W(n, W); n.r.pose.bones['pelvis'].location = (0, 0, 0); n.r.rotation_euler = (0, 0, rz); z = n.r.scale.z; L = _letak_W(n, W); n.r.location = (x, y, .168 * n.S * z - L['pelvis'].z * z); upd()
    for q, s in (('l', 1), ('r', -1)): b = titik(n, 'upperarm_' + q, False); u = (.16, -.30) if s * miring > 0 else (.20, .30); p = b + arah(n, (s * u[0], u[1], 0)); p.z = .036; tgn(n, q, p, arah(n, (-.3 * s, -1 if u[1] < 0 else 1, 0)), (0, 0, -1 if u[1] < 0 else 1), siku=arah(n, (1.0 * s, .1, .25))); n.jari(q, 16, 10)
def campur_sikap(n, A, B_, q):
    """Antara dua potret sikap (PO._potret), q 0..1."""
    for x, a in A[0].items(): w = B_[0][x]; n.r.pose.bones[x].rotation_quaternion = a.slerp(w if a.dot(w) >= 0 else -w, q)
    n.r.pose.bones['pelvis'].location = A[1].lerp(B_[1], q); n.r.location = A[2].lerp(B_[2], q); n.r.rotation_euler = A[3].slerp(B_[3], q).to_euler('XYZ'); upd()
def ambruk(n, t, x, y, rz, t0=.5):
    """Kaki kehilangan tenaga: lutut jatuh ke lantai, lalu badan rebah ke depan. t0 = saat kakinya hilang."""
    d = V((sin(rz), -cos(rz), 0)); q1 = klem((t - t0) / .34) ** 2; q2 = klem((t - t0 - .30) / .46) ** 1.7; p2 = V((x, y, 0)) + d * .48
    siap(n, .3, x, y, rz); A = PO._potret(n)
    if q1 <= 0: return
    n.r.rotation_euler.z = rz; berlutut(n, .5, (x + d.x * .06, y + d.y * .06), bungkuk=14); C = PO._potret(n)
    if q2 <= 0: campur_sikap(n, A, C, q1); return
    rebah(n, t, p2.x, p2.y, rz); D = PO._potret(n); q2 < 1 and campur_sikap(n, C, D, q2); q2 < 1 and setattr(n.r.location, 'z', n.r.location.z + .10 * sin(pi * q2) * 0)
# ---------- pembantu shot
def kepala_arah(n, z=0, x=0): n.kepala(z=z, x=x)
def air_mata(n, k=1.0):
    """Dua tetes bening yang turun di pipi: panggil .di(q) 0..1 tiap frame."""
    am = mat('air_mata_v', (.40, .46, .50), .03, coat=1, alpha=.55); H = n.m; s = H['hS']; v = V3(n.o['kulit']); v = v[(v[:, 1] < H['cy']) & (v[:, 2] > H['mz'] - .05) & (v[:, 2] < H['ez'] + .02)]; E = []
    def muka_y(x, z): d = (v[:, 0] - x) ** 2 + (v[:, 2] - z) ** 2; i = np.argsort(d)[:10]; return float(v[i, 1].min())
    for q in (-1, 1): e = empty('tetes'); ball((0, 0, 0), (.0019 * s, .0015 * s, .0034 * s), am, e, 3); e['q'] = q; e['tempel'] = 1; r = empty('ikut'); r['tempel'] = 1; e.parent = r; E.append((e, r)); J = [(q * (.030 + .006 * u) * s, H['ez'] - (.014 + .050 * u) * s) for u in np.linspace(0, 1, 7)]; Y = [muka_y(*p) for p in J]; mesh('jalur_air', [(p[0] + w * .00045 * s, y - .0005, p[1]) for p, y in zip(J, Y) for w in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(6)], am, r)['tempel'] = 1; e['J'] = [c for p, y in zip(J, Y) for c in (p[0], y, p[1])]
    def di(u):
        for e, r in E: J = np.array(list(e['J'])).reshape(-1, 3); w = np.linspace(0, 1, 7); e.location = tuple(np.interp(klem(u + .12 * (e['q'] > 0)), w, J[:, i]) - (.0016 if i == 1 else 0) for i in range(3)); tempel(n, 'head', r)
    return di
