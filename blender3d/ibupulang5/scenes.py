"""Ibu Pulang Part 5 (tamat). Rumah, makam, tokoh, pocong berwajah, pelukan, lemari dari ibupulang4; halaman dan pagar dari ibupulang1.
Baru: biru merambat ke leher Laras, pita kafan (Lilit) dan kain kosong (Kokon), pintu depan ditambal, genggaman Bapak."""
import os, sys, math, json, random, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _muat(nama, set_):
    if nama not in sys.modules: sp = importlib.util.spec_from_file_location(nama, f'{B}/{set_}/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules[nama] = m_; sp.loader.exec_module(m_)
    return sys.modules[nama]
IP4 = _muat('ibu_p4', 'ibupulang4'); from ibu_p4 import *; P1, IP2, IP3 = IP4.P1, IP4.IP2, IP4.IP3; muat(os.path.join(B, 'ibupulang5'))
import kit, bpy, bmesh, numpy as np; from kit import *; from alat import *; from mathutils import Vector, Matrix
from pose import gerak, jalan, duduk_di, duduk_tepi, lepas, laju; from tangan import JR
pi, sin, cos = math.pi, math.sin, math.cos
def DUR(nm, lain=3.0):
    p = os.path.join(B, 'ibupulang5', 'rencana.json'); return next((x['n'] / 30 for x in json.load(open(p))['shots'] if x['id'] == nm), lain) if os.path.exists(p) else lain
def upd(): bpy.context.view_layer.update()
# ---------- tokoh
def biru_naik(n, q=1.0):
    """Biru dari kerah ke rahang; kembalikan fungsi set(q) 0..1."""
    o = n.o['kulit']; me = o.data; ts, tl = me.texspace_size.copy(), me.texspace_location.copy(); m = o.data.materials[0].copy(); m.name = 'kulit_naik'; o.data.materials[0] = m; nt = m.node_tree; N, L = nt.nodes, nt.links; p = next(x for x in N if x.type == 'BSDF_PRINCIPLED'); s0 = p.inputs['Base Color'].links[0].from_socket
    def mt(op, a, b_=None, c=None):
        k = N.new('ShaderNodeMath'); k.operation = op
        for i, x in enumerate((a, b_, c)):
            if x is not None: L.new(x, k.inputs[i]) if hasattr(x, 'node') else k.inputs[i].__setattr__('default_value', x)
        return k.outputs[0]
    tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sx.inputs[0]); X, Z = (mt('MULTIPLY_ADD', sx.outputs[i], 2 * ts[i], tl[i] - ts[i]) for i in (0, 2)); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 38; nz.inputs['Detail'].default_value = 3; L.new(tc.outputs['Generated'], nz.inputs['Vector']); Z = mt('ADD', Z, mt('MULTIPLY', mt('SUBTRACT', nz.outputs[0], .5), .055)); r = N.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; L.new(Z, r.inputs[0]); r.inputs[3].default_value = 1; r.inputs[4].default_value = 0; f = mt('MULTIPLY', r.outputs[0], mt('LESS_THAN', mt('ABSOLUTE', X), .13)); f = mt('MULTIPLY', f, mt('MULTIPLY_ADD', nz.outputs[0], .30, .64)); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(f, x.inputs[0]); L.new(s0, x.inputs[6]); x.inputs[7].default_value = (.020, .028, .105, 1); L.new(x.outputs[2], p.inputs['Base Color'])
    def set_(q): z = n.m['mz'] - .150 + .130 * q; r.inputs[1].default_value = z - .012; r.inputs[2].default_value = z + .012
    set_(q); return set_
def laras5(loc, rz=0, q=1.0): n = laras3(loc, rz); n.naik = biru_naik(n, q); return n
def air(n, k=1.0):
    """Air mata di dua pipi."""
    H = n.m; am = mat('air_mata', (.75, .82, .86), .05, coat=1, alpha=.45); e_ = empty('tangis'); e_['tempel'] = 1; T_ = [ball((q * .034 * H['hS'] / .926, H['cy'] - H['b'] - .001, H['ez'] - .030), (.0024, .0022, .0048), am, e_, 3) for q in (-1, 1)]
    def u(t, mulai=.3): tempel(n, 'head', e_); [o.location.__setattr__('z', -.024 * ease((t - mulai - .5 * i) / 1.5)) for i, o in enumerate(T_)]
    return u
def gantung(n, k='r'): upd(); q = -1 if k == 'r' else 1; S = titik(n, 'upperarm_' + k, False); n.letak(k, S + arah(n, (.035 * q, .010, -.455)), arah(n, (0, -.12, -1)), arah(n, (-q, 0, 0)), siku=arah(n, (.4 * q, .9, 0))); n.rileks(k, .3)
def lutut(n, x, y, rz, maju=8, t=0): n.diam(t); berlutut(n, x, y, rz, maju); [n.rileks(k) for k in 'lr']
def duduk_l(n, t, x, y, rz, z=0): n.r.location.z = z; duduk_k(n, t, x, y, rz); n.r.location.z = z; upd()
L5, D5 = (1.52, 2.52), (1.63, 1.98); RL5, RD5 = yaw((*L5, 0), (*D5, 0)), yaw((*D5, 0), (*L5, 0))
def pegang_kanan(n, m, w=1.0):
    """Tangan kiri Dimas menutup di pergelangan kanan Laras."""
    upd(); T = titik(n, 'upperarm_r', False).lerp(titik(m, 'upperarm_l', False), .66) + Vector((-.03, 0, -.27)); n.letak('r', T, arah(n, (.10, -1, -.15)), arah(n, (.6, 0, -.8)), siku=arah(n, (-.7, .4, -.7))); n.rileks('r', .5); upd(); b0 = m.ambil('l'); P = cengkeram(m, 'l', n, 'r', (0, 0, 1), q=.80, tebal=.046); m.pasang_pose('l', b0, m.ambil('l'), w); return titik(n, 'hand_r', False)
# ---------- tempat
def km(kb=.45, y=2.02, pintu=0, **a): R = malam_k(kb, **a); D = pintu_kamar(pintu); lm = lemari_k(1.215, y); return R, D, lm
YB, AB = .72, 1.22      # letak lemari dan bukaan pintu sesudah didorong
def malam5(kt=.25, kb=.25, tanpa=(), lampu=1.0):
    """Kamar dengan pintu terbuka ke ruang tamu yang disinari bulan dari pintu depan."""
    H = Halaman(tamu=kt, kamar=kb, kabut=.8, grendel=0, tanpa=tanpa, pintu=1.5); suasana(.010, (.0105, .0195, .0290), (.0130, .0230, .0400)); light('AREA', (-1.0, 1.7, 2.35), 85 * lampu, BU, .7, target=(1.4, 2.15, .4), gl=False); return H
def kain(): return mat('kafan_l', (.47, .46, .42), .9, color2=(.27, .245, .19), nscale=5, bump=.35, bscale=110)
D6, I6 = (3.66, .42), (2.72, .46)      # Dimas terpojok, Ibu di depannya
class Selubung:
    """Jari-jari luar tubuh tokoh per tinggi dan sudut (mendatar), dilebarkan supaya kain tidak menembus badan."""
    def __init__(s, m, tepi=.020):
        upd(); dg = bpy.context.evaluated_depsgraph_get(); P = []
        for k in ('baju', 'celana', 'kulit'): o = m.o[k].evaluated_get(dg); me = o.to_mesh(); W_ = np.array(o.matrix_world); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); P.append(v.reshape(-1, 3) @ W_[:3, :3].T + W_[:3, 3]); o.to_mesh_clear()
        P = np.concatenate(P); s.c = np.array([m.r.location.x, m.r.location.y]); s.H = float(P[:, 2].max()) + .050; s.nz, s.nt = 56, 60; r = np.zeros((s.nz, s.nt)); d = P[:, :2] - s.c; iz = np.clip((P[:, 2] / s.H * (s.nz - 1)).round().astype(int), 0, s.nz - 1); th = np.arctan2(d[:, 1], d[:, 0]); it = ((th / (2 * pi)) % 1 * s.nt).astype(int) % s.nt; np.maximum.at(r, (iz, it), np.hypot(d[:, 0], d[:, 1]))
        ang = np.arange(s.nt) * 2 * pi / s.nt; D_ = np.cos(ang[:, None] - ang[None]); h = np.stack([(r[max(0, i - 2):i + 3].max(0)[None] * D_).max(1) for i in range(s.nz)]); s.R = np.stack([(h[i][None] / np.maximum(D_, 1e-3) + 9 * (D_ < .2)).min(1) for i in range(s.nz)]) + tepi
        for _ in range(3): Q = np.pad(s.R, ((1, 1), (0, 0)), 'edge'); s.R = np.maximum(s.R, .25 * Q[:-2] + .5 * Q[1:-1] + .25 * Q[2:]); s.R = .25 * np.roll(s.R, 1, 1) + .5 * s.R + .25 * np.roll(s.R, -1, 1) + .001
    def r(s, z, th):
        a = np.clip(z / s.H, 0, 1) * (s.nz - 1); b = (th / (2 * pi) % 1) * s.nt; i = np.minimum(a.astype(int), s.nz - 2); j = b.astype(int) % s.nt; k = (j + 1) % s.nt; u, v = a - i, b - np.floor(b); return (s.R[i, j] * (1 - v) + s.R[i, k] * v) * (1 - u) + (s.R[i + 1, j] * (1 - v) + s.R[i + 1, k] * v) * u
class Lilit:
    """Pita kafan: EK bagian pertama merayap di lantai dari kaki Ibu, sisanya memutar naik."""
    EK = .20
    def __init__(s, sel, asal, zt, N=6.0, lebar=.185): s.s, s.A, s.zt, s.N, s.w = sel, np.array(asal[:2]), zt, N, lebar; s.U, s.V = 620, 8; s.o = mesh('kafan_pita', np.zeros((s.U * s.V, 3)), [(i * s.V + j, (i + 1) * s.V + j, (i + 1) * s.V + j + 1, i * s.V + j + 1) for i in range(s.U - 1) for j in range(s.V - 1)], kain()); s.o['tempel'] = 1; q = s.o.modifiers.new('tebal', 'SOLIDIFY'); q.thickness = .004; d = s.A - s.s.c; s.t0 = math.atan2(d[1], d[0]); s.set(0, 0)
    def set(s, q, t):
        u = np.minimum(np.linspace(0, 1, s.U), max(q, 1e-4)); v = np.linspace(-.5, .5, s.V); w = s.w * np.clip((q - np.linspace(0, 1, s.U)) / .012, 0, 1) ** .5; w = np.where(u < .02, w * (.5 + 25 * u), w); k = np.clip(u / s.EK, 0, 1); a = np.maximum(0, u - s.EK) / (1 - s.EK); th = s.t0 + a * s.N * 2 * pi; zc = .5 * s.w * np.clip(a * 14, 0, 1) + a * (s.zt - .5 * s.w); E_ = s.s.c + (s.s.r(np.full(1, .06), np.full(1, s.t0))[0] + .02) * np.array([cos(s.t0), sin(s.t0)]); L_ = s.A + (E_ - s.A) * k[:, None]; dr = (E_ - s.A) / np.linalg.norm(E_ - s.A); nr = np.array([-dr[1], dr[0]]); gl = np.sin(k * 9 - t * 3.2) * .035 * k * (1 - k) * 4; bl = np.clip(a * 14, 0, 1); P = np.empty((s.U, s.V, 3))
        for j, x in enumerate(v):
            z = np.maximum(.006, zc + x * w * bl); rr = s.s.r(z, th) + .006 + .006 * a * s.N / 6 + .004 * np.sin(th * 5 + x * 6) + .010 * abs(x); X = s.s.c[0] + rr * np.cos(th); Y = s.s.c[1] + rr * np.sin(th); lx = L_[:, 0] + nr[0] * (x * w + gl); ly = L_[:, 1] + nr[1] * (x * w + gl); lz = .008 + .012 * np.abs(np.sin(k * 22 - t * 5)) * k * (1 - k) * 4; f = (u > s.EK).astype(float); P[:, j, 0] = lx * (1 - f) + (X * bl + (E_[0] + nr[0] * x * w) * (1 - bl)) * f; P[:, j, 1] = ly * (1 - f) + (Y * bl + (E_[1] + nr[1] * x * w) * (1 - bl)) * f; P[:, j, 2] = lz * (1 - f) + z * f
        s.o.data.vertices.foreach_set('co', P.astype(np.float32).ravel()); s.o.data.update()
class Kokon:
    """Kain yang tertutup rapat, lalu kempis: k 0 = penuh, 1 = tumpukan kosong."""
    def __init__(s, sel):
        s.s = sel; s.a, s.b = 110, 120; Z, T = np.meshgrid(np.linspace(0, 1, s.a), np.linspace(0, 2 * pi, s.b, endpoint=False), indexing='ij'); s.Z, s.T = Z, T; z = Z * sel.H; r = sel.r(z, T); top = np.clip((1 - Z) / .06, 0, 1) ** .5; g = (Z * 9 + T / (2 * pi)) % 1; s.R = (r + .010 + .012 * g) * top; g_ = np.random.default_rng(7); s.n = sum(g_.uniform(.5, 1) * np.sin(T * int(k) + Z * g_.uniform(4, 22) + g_.uniform(0, 6)) for k in g_.integers(2, 11, 9)) / 5; s.o = mesh('kokon', np.zeros((s.a * s.b, 3)), [(i * s.b + j, i * s.b + (j + 1) % s.b, (i + 1) * s.b + (j + 1) % s.b, (i + 1) * s.b + j) for i in range(s.a - 1) for j in range(s.b)], kain()); s.o['tempel'] = 1; s.set(0)
    def set(s, k):
        h = 1 - k; z0 = s.Z * s.s.H; z = z0 * (h * h * .9 + .1 * h); m = np.clip(k * 1.4, 0, 1); lip = .13 * m * h * np.sin(s.Z * 30 + s.T * 2); r1 = (.10 + .36 * np.sin(np.clip(1 - s.Z, 0, 1) * pi * .5) + .05 * s.n) * np.clip((1 - s.Z) / .04, 0, 1) ** .5; r = s.R * (1 - k) * (1 + .15 * sin(k * pi)) + r1 * k + lip * np.clip((1 - s.Z) / .06, 0, 1); hp = .012 + .085 * (1 - (1 - s.Z)) ** 1.5 * (1 + .5 * s.n) + .030 * np.abs(np.sin(s.T * 3 + s.Z * 14 + s.n * 2)) * np.clip((1 - s.Z) / .1, 0, 1); Z_ = z + hp * k; c = s.s.c; s.o.data.vertices.foreach_set('co', np.stack([c[0] + r * np.cos(s.T), c[1] + r * np.sin(s.T), np.maximum(.004, Z_)], -1).astype(np.float32).ravel()); s.o.data.update()
def kedip_lampu(t, t0=0): 
    if t < t0: return 1
    k = int((t - t0) * 13); return (1, .15, .8, .1, 1, .3, 1, .12, .6, 1, .2)[k % 11]
class Lampu:
    """Semua lampu dalam rumah ikut berkedip."""
    def __init__(s, min_=.30): s.L = [o for o in bpy.context.scene.objects if o.type == 'LIGHT']; s.E = [o.data.energy for o in s.L]; s.b = next((q for q in bpy.data.materials['bohlam_i'].node_tree.nodes if q.type == 'BSDF_PRINCIPLED'), None) if 'bohlam_i' in bpy.data.materials else None; s.m = min_
    def set(s, k): [o.data.__setattr__('energy', e * (s.m + (1 - s.m) * k)) for o, e in zip(s.L, s.E)]; s.b and s.b.inputs['Emission Strength'].__setattr__('default_value', .4 + 11.6 * k)
# ---------- s01-s03 pelukan
def s01a():
    G = Peluk(.34); isi((1.9, .8, 1.2), (2.6, 1.5, .85), 3, KN, .3); c = Cam(74)
    def u(t, d): q = ease((t - .5) / .8); G.laras(t, x=6 - 3 * q, z=-16 * q, condong=6); lirik(G.n, -.0016 * q, 0); G.n.ekspresi(takut=.75, sedih=.3, kedip=kd(t)); G.dimas(t, naik=1, erat=.6, z=-6, x=2, sisi=-.135); lirik(G.m, -.0016, 0); G.m.ekspresi(kedip=0); G.m.rambut(t, 0); G.n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(G.m, 'head', False); c.at((1.98 + .05 * e + a, .52, .96 + b), ((h.x + 2.54) / 2, 1.55, .85))
    return u
def s02a():
    G = Peluk(.38); c = Cam(40)
    def u(t, d): G.laras(t, x=6, z=-12, condong=8); G.n.ekspresi(takut=.7, sedih=.3, kedip=kd(t)); G.dimas(t, naik=.6, erat=.4 + .4 * sin(t * 1.8), z=-10, x=8, sisi=-.12); G.m.ekspresi(kedip=kd(t, 7)); G.m.rambut(t, 0); G.n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((1.45 + .10 * e + a, .24 + .08 * e, 1.05 + b), (2.46, 1.60, .56))
    return u
def s02b():
    R = malam_k(.34); K = Buka_('DIMAS'); K.e.matrix_world = bk_bungkus((1.60, 1.96, .021), pi / 2 - .12); K.bawah(.92); K.tutup(.92); n = laras3((2.38, 1.72, .16), -pi / 2); L_ = isi((1.3, 1.3, 1.1), (1.65, 1.95, 0), 5, KN, .25); isi((2.2, 2.8, 1.4), (1.7, 2.0, 0), 3, BR, .5); c = Cam(44)
    def u(t, d): duduk_k(n, t * .3, 2.38, 1.72, -pi / 2); [lutut_tangan(n, k) for k in 'lr']; n.rambut(t, 0); L_.location = (1.3 + .22 * sin(t * 1.9), 1.3 + .12 * sin(t * 1.3), 1.1); a, b = shake(t, .003); e = ease(t / d); c.at((1.66 + a, 1.22 + .05 * e, .98 - .08 * e + b), (1.68, 1.98, .04))
    return u
def s03a():
    G = Peluk(.38); isi((1.7, 1.2, 1.3), (2.4, 1.62, .45), 3, (.86, .92, 1), .3); c = Cam(60)
    def u(t, d):
        G.laras(t, x=20, z=0, condong=6); m = G.dimas(t, naik=.15, erat=.5); g = ease((t - 1.55) / .9)
        for k, t0 in (('l', .25), ('r', .85)):
            for i, j in enumerate(JR[::-1]): q = ease((t - t0 - .16 * i) / .22); a0 = 24 * (.75 + .06 * (3 - i)); m.tekuk(k, j, a0 * (1 - q) - 7 * q, 26 * (1 - q) + 3 * q, 16 * (1 - q) + 2 * q)
        if g > 0:
            for k, s_ in (('r', 1), ('l', -1)): b0 = m.ambil(k); P = titik(m, 'middle_01_' + k, False); f0 = {q: m.r.pose.bones[q].rotation_quaternion.copy() for q in b0 if q[:4] in ('inde', 'midd', 'ring', 'pink', 'thum')}; m.letak(k, P + Vector((.02, s_ * .13, .0)), (-.45, -s_, 0), (1, -.4 * s_, 0), siku=(.35, s_, -.25)); b1 = m.ambil(k); b1.update(f0); m.pasang_pose(k, b0, b1, g)
        m.rambut(t, 0); G.n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(G.n, 'pelvis', False) + Vector((-.13, 0, .16)); c.at((h.x - .34 + .03 * e + a, h.y - .06, h.z + .62 + b), tuple(h))
    return u
def s03b():
    R, D, lm = km(.55, 2.12, tanpa=('kanan', 'depan_k')); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith(('lemari', 'pintu_l')) and o.parent is not lm]; n = laras3((1.60, .8, 0), pi); m = dimas((2.62, 1.75, .16), 0); isi((2.8, .3, 1.9), (1.6, 1.6, .9), 15, BR, .6); isi((3.4, 1.5, 1.8), (2.5, 1.8, .7), 8, KN, .5); c = Cam(33); T = max(1.8, DUR('s03b', 3) - .2)
    def u(t, d): jalan(n, 'walk-cautious', (1.58, .75), (1.66, 1.94), t, detik=T); n.kepala(x=6, z=14); gantung(n); n.ekspresi(takut=.6, kedip=kd(t)); n.rambut(t, .1); y = n.r.location.y; r = yaw((2.62, 1.75, 0), (1.6, y, 0)); r = r if r < 0 else r - 2 * pi; duduk_l(m, t * .2, 2.62, 1.75, max(-2.2, min(-1.0, r)), .20); [lutut_tangan(m, k) for k in 'lr']; m.kepala(x=-6, z=math.degrees(r - max(-2.2, min(-1.0, r)))); m.ekspresi(kedip=0); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((4.55 - .10 * e + a, .55 + .06 * e, 1.50 + b), (1.95, 1.58, .66))
    return u
# ---------- s04-s08 berhadapan
def dorong4(n, t, ye, x=1.27, cond=1.0):
    """Berdiri di ujung +y lemari, condong mendorong ke -y; ye = tepi lemari."""
    n.diam(t); n.r.rotation_euler.z = 0; n.r.location.x, n.r.location.y = x, ye + .42; n.putar('spine_01', 14 * cond); n.putar('spine_02', 14 * cond); n.putar('spine_03', 6 * cond); [(n.putar('thigh_' + q, -20 * cond + 16 * s_ * cond), n.putar('calf_' + q, 24 * cond)) for q, s_ in (('l', 1), ('r', -1))]; n.r.location.z = n.z - .040 * cond; upd()
def s04a():
    R, D, lm = km(.5, 2.12); isi((2.0, 1.5, .9), (1.3, 2.1, .1), 5, KN, .3); isi((1.9, 2.8, 1.0), (1.3, 2.1, .1), 3, BR, .4); c = Cam(46); tk = max(.25, W('s04a', 'kudorong', .7) - .1)
    def u(t, d): q = ease((t - tk) / 1.0); lm.location.y = 2.12 - .11 * q + .002 * sin(t * 60) * (0 < q < 1); a, b = shake(t, .003); e = ease(t / d); c.at((1.70 - .02 * e + a, .98 + .03 * e, .20 + b), (1.33, 1.78, .085))
    return u
def s04b():
    R, D, lm = km(.5, 2.02, tanpa=('belakang_k',)); n = laras3((1.27, 2.8, 0), 0); m = dimas((1.72, 2.60, 0), -pi / 2 - .5); muka(m, 4, (.3, -.8, .4), KN); isi((2.6, 1.6, 1.8), (1.5, 2.7, 1.1), 11, BR, .5); isi((2.4, 2.9, 1.7), (1.5, 2.7, 1.1), 6, KN, .4); c = Cam(43); tb = max(.35, W('s04b', 'berdiri', .9) - .20)
    def u(t, d): q = ease((t - tb) / .28); dorong4(n, t * .2, 2.38, cond=1 - .5 * q); n.kepala(x=6 + 10 * q, z=78 * q); n.putar('spine_03', 3, 0, 16 * q); upd(); n.letak('l', (1.28, 2.415, .80), (-.5, -.2, .8), (0, -1, 0), siku=(.9, .3, -.6)); n.rileks('l', .4); gantung(n); n.ekspresi(kaget=.75 * q, takut=.6, kedip=1 if tb - .1 < t < tb else 0); n.rambut(t, .3 * q); tegak(m, 0); m.kepala(x=-16, z=-8); m.ekspresi(kedip=0); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((3.20 - .10 * e + a, 1.52 + .05 * e, 1.42 + b), (1.50, 2.62, .98))
    return u
def hadap(kb=.45, q=0, tanpa=(), berl=True):
    R, D, lm = km(kb, 2.02, tanpa=tanpa); n = laras5((*L5, 0), RL5, q); m = dimas((*D5, 0), RD5); return R, n, m, lm
def s05a():
    R, n, m, lm = hadap(.45, tanpa=('belakang_k',)); muka(m, 6, (.5, .7, .4), KN); isi((2.4, 2.6, 1.7), (1.6, 2.1, 1.0), 5, BR, .4); c = Cam(50)
    def u(t, d): tegak(n, t * .3); n.kepala(x=20, z=0); gantung(n); n.rambut(t, 0); tegak(m, t * .3); m.kepala(x=-20, z=3 * sin(t * 1.4)); ucap_tokoh(m, 'DIMAS', 's05a', t, sedih=.25); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); h = titik(m, 'head', False); c.at((1.98 + a, 3.20 - .08 * e, 1.52 + b), (h.x - .03, h.y, h.z + .05))
    return u
def s05c():
    R, n, m, lm = hadap(.45); muka(m, 7, (.55, .6, .35), KN); c = Cam(60)
    def u(t, d): tegak(n, t * .3); n.kepala(x=16); n.rambut(t, 0); tegak(m, t * .3); m.kepala(x=-14 - 4 * ease(t / .5), z=5 * sin(t * 1.6)); ucap_tokoh(m, 'DIMAS', 's05c', t, sedih=.35, takut=.2); m.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, m, RD5, -54, 1.12 - .10 * e, -.02 + b, .03, (a, 0))
    return u
def s05b():
    R, n, m, lm = hadap(.45); muka(n, 7, (.5, -.6, .2), KN); at = air(n); c = Cam(60)
    def u(t, d): tegak(n, t * .3); n.kepala(x=16, z=2); lirik(n, 0, -.0014); n.ekspresi(sedih=.8, takut=.4, kedip=1 if 1.0 < t < 1.12 else 0); at(t); n.rambut(t, .05); tegak(m, t * .3); m.kepala(x=-16); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); muka_k(c, n, RL5, 52, 1.32 - .12 * e, -.02 + b, .04, (a, 0))
    return u
def s06a():
    R, n, m, lm = hadap(.5, tanpa=('kanan',)); isi((3.0, 1.6, 1.6), (1.6, 2.4, .9), 13, KN, .5); isi((2.9, 2.9, 1.6), (1.6, 2.4, .9), 7, BR, .5); c = Cam(47)
    def u(t, d): q = ease((t + .15) / .7); lutut(n, *L5, RL5, 6 * q, t * .3); n.r.location.z += .16 * (1 - q); n.kepala(x=2, z=2); gantung(n); upd(); n.letak('l', titik(n, 'calf_l', False) + Vector((.02, -.02, .24)), (0, -.9, -.4), (0, .3, -1), siku=(.8, .3, -.5)); n.rileks('l', .6); ucap(n, 's06a', t, sedih=.45, takut=.25); n.rambut(t, 0); tegak(m, t * .2); m.kepala(x=0); m.ekspresi(kedip=0); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((3.10 - .12 * e + a, 2.02, 1.06 + b), (1.58, 2.38, .84))
    return u
def cu_dimas(sudut, jarak, f):
    R, n, m, lm = hadap(.42); muka(m, 6, (.6, .5, .3), KN); L_ = Lampu(.75); c = Cam(62)
    def u(t, d): L_.set(.55 + .45 * sin(t * 6.1) * sin(t * 2.3)); lutut(n, *L5, RL5, 6, t * .3); n.kepala(x=2); n.rambut(t, 0); m.diam(0); f(m, t); m.rambut(t, 0); a, b = shake(t, .002); e = ease(t / d); muka_k(c, m, RD5, sudut, jarak - .22 * e, .02 + b, .035, (a, 0))
    return u
def s06b(): return cu_dimas(-68, 1.34, lambda m, t: (m.kepala(x=-1), m.ekspresi(kedip=0)))
def s07a(): return cu_dimas(-46, 1.14, lambda m, t: (m.kepala(x=-1 + 3 * ease((t - .2) / .4)), ucap_tokoh(m, 'DIMAS', 's07a', t), m.ekspresi(senyum=.55 * ease((t - W('s07a', 'senyum', 1.6)) / .8)) if t > W('s07a', 'terus', 1.3) else None))
def s07b(): return cu_dimas(-40, 1.02, lambda m, t: (m.kepala(x=3, y=4 * ease(t / 1.6)), m.ekspresi(senyum=.55 + .35 * ease(t / 1.4), kedip=0)))
def s08a():
    R, n, m, lm = hadap(.5, tanpa=('plafon',)); isi((2.1, 2.3, 1.9), (1.5, 2.3, .6), 7, KN, .4); isi((2.0, 2.0, 1.1), (1.42, 2.25, .55), 4, (.86, .92, 1), .3); c = Cam(56); tk = max(.45, W('s08a', 'dipegangnya', .7) - .05)
    def u(t, d): lutut(n, *L5, RL5, 6, 0); n.kepala(x=14); tegak(m, 0); m.kepala(x=8); q = ease((t - tk + .22) / .22); w = pegang_kanan(n, m, .35 + .65 * q); m.jari('l', 12 + 34 * q, 6 + 28 * q); n.rambut(t, 0); m.rambut(t, 0); s_ = .006 * math.exp(-max(0, t - tk) * 7) * sin(max(0, t - tk) * 45); a, b = shake(t, .003); e = ease(t / d); c.at((w.x + .58 + a, w.y + .06, w.z + .62 - .06 * e + b + s_), (w.x + .01, w.y - .01, w.z))
    return u
def s08b():
    R, n, m, lm = hadap(.5, 0); muka(n, 8, (.6, -.6, .05), (1, .84, .66)); isi((2.2, 2.0, .7), (1.52, 2.55, .85), 3, BR, .3); c = Cam(66); tk = .15
    def u(t, d): q = ease((t - tk) / max(1.3, d - 1.0)); lutut(n, *L5, RL5, 4, t); g = sin(t * 8.5); n.putar('spine_02', 2 - 2.5 * g); n.putar('spine_03', -3 - 2.5 * g); n.kepala(x=-14 - 4 * q + 1.5 * g, z=6); n.naik(q); n.ekspresi(takut=.8, kaget=.45, sedih=.3, kedip=1 if 1.2 < t < 1.3 else 0); tegak(m, 0); pegang_kanan(n, m); m.rambut(t, 0); n.rambut(t, 0); a, b = shake(t, .005); e = ease(t / d); muka_k(c, n, RL5, 50, 1.22 - .10 * e, -.10 + b, -.02, (a, 0))
    return u
# ---------- s09-s12 di depan lemari
LJ_, DJ_ = (1.62, 2.52), (1.70, 1.97)
def jatuh(n, m, t, q=1, roll=7): lutut(n, *LJ_, .05, 10 + 6 * q, 0); n.r.location.z += .30 * (1 - q); n.putar('spine_02', 6 * q, -roll * q); tegak(m, t * .2); pegang_kanan(n, m)
def s09a():
    R, D, lm = km(.55, 2.02, tanpa=('kanan',)); n = laras5((*LJ_, 0), 0); m = dimas((*DJ_, 0), pi - .1); isi((3.1, 1.4, 1.8), (1.6, 2.3, .8), 15, KN, .6); isi((3.0, 2.9, 1.7), (1.6, 2.3, .8), 8, BR, .6); c = Cam(37)
    def u(t, d): k = max(0, min(1, (t - .20) / .42)); q = k * k; g = math.exp(-max(0, t - .62) * 7) * sin(max(0, t - .62) * 24) if t > .62 else 0; r = ease((t - 1.7) / .5); jatuh(n, m, t, q); n.kepala(x=18 - 10 * g - 14 * r, z=-46 * r); n.ekspresi(takut=.75, sedih=.4, kedip=.5 * (1 - r)); n.rambut(t, .3 * (1 - q)); upd(); n.letak('l', (1.86, 2.40, .47 + .30 * (1 - q)), (.2, -.9, -.3), (0, 0, -1), siku=(.8, .4, 0)); n.rileks('l', .6); m.kepala(x=6, z=0); m.ekspresi(kedip=0); m.rambut(t, 0); a, b = shake(t, .005); e = ease(t / d); c.at((3.62 - .10 * e + a, 1.42 + .04 * e, 1.24 + b), (1.55, 2.26, .74))
    return u
def s09b():
    R, D, lm = km(.5, 2.02); isi((2.3, 1.2, 1.3), (1.1, 2.1, 1.5), 8, KN, .5); isi((2.2, 2.8, 1.6), (1.1, 2.1, 1.5), 6, BR, .5); c = Cam(38)
    def u(t, d): g = guncang(t, 0); D.rotation_euler.z = .012 * abs(g); lm.location = (1.215 + .006 * abs(g), 2.02, 0); a, b = shake(t, .003); e = ease(t / d); c.at((2.42 - .10 * e + a, 1.62 + .04 * e, .34 + .003 * g + b), (1.04, 2.11, 1.34 + .002 * g))
    return u
def nangis(s, sudut, jarak, lens=60):
    R, D, lm = km(.45, 2.02); n = laras5((*LJ_, 0), 0); m = dimas((*DJ_, 0), pi - .1); muka(m, 7, (.6, .5, .3), KN); at = air(m); c = Cam(lens)
    def u(t, d): jatuh(n, m, t); n.kepala(x=4); n.rambut(t, 0); m.putar('spine_03', 2.2 * sin(t * 13)); m.kepala(x=2 + 2 * sin(t * 13 + 1), z=4 * sin(t * 3.1)); ucap_tokoh(m, 'DIMAS', s, t, sedih=1, takut=.6); at(t, .1); m.rambut(t, 0); a, b = shake(t, .005); e = ease(t / d); muka_k(c, m, pi - .1, sudut, jarak - .12 * e, .02 + b, .03, (a, 0))
    return u
def s10a(): return nangis('s10a', -48, 1.34)
def s10b(): return nangis('s10b', -64, 1.72, 56)
def s11a():
    R, D, lm = km(.5, 2.02, tanpa=('kanan',)); n = laras5((*LJ_, 0), 0); m = dimas((*DJ_, 0), pi - .1); at = air(m); isi((3.0, 1.7, 1.6), (1.6, 2.4, .8), 13, KN, .5); isi((2.8, 2.9, 1.5), (1.6, 2.4, .8), 7, BR, .5); c = Cam(47)
    def u(t, d): q = ease((t - .6) / 1.4); jatuh(n, m, t); n.putar('spine_03', 6 * q); [n.putar('clavicle_' + k, 0, 7 * s_ * q) for k, s_ in (('l', 1), ('r', -1))]; n.kepala(x=2 + 5 * q, z=4); pegang_kanan(n, m); n.ekspresi(sedih=.5 + .5 * q, takut=.3 * (1 - q), kedip=kd(t)); n.rambut(t, 0); m.putar('spine_03', 2.5 * sin(t * 12)); m.kepala(x=6 + 2 * sin(t * 12 + 1)); m.ekspresi(sedih=1, takut=.4, bicara=.18 + .12 * sin(t * 9)); at(t, 0); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((3.02 - .14 * e + a, 1.86, 1.12 + b), (1.62, 2.30, .84))
    return u
def s11b():
    R, D, lm = km(.5, 2.02); n = laras5((*LJ_, 0), 0); isi((2.1, 2.9, 1.3), (1.35, 2.4, .7), 5, KN, .4); isi((2.2, 1.8, 1.2), (1.35, 2.4, .7), 6, BR, .4); isi((1.75, 2.9, 1.7), (1.02, 2.4, .8), 7, KN, .4); c = Cam(52); tk = max(.7, W('s11b', 'berhenti', 1.0) - .1)
    def u(t, d): lutut(n, 1.58, 2.62, -.25, 10); n.kepala(x=6, z=20); gantung(n); q = ease((t - tk) / .7); g = .003 * sin(t * 37) * (1 - q); upd(); P = Vector((1.33 + g, 2.402, .72 + g)).lerp(Vector((1.46, 2.46, .40)), q); n.letak('l', P, Vector((-.55, -.25, .80)).lerp(Vector((-.1, -.5, -.85)), q), (0, -1, .1 * q), siku=(.8, .2, -.6)); n.jari('l', 8 + 22 * q, 6 + 10 * q); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((2.12 - .04 * e + a, 2.42, 1.12 + b), (1.36, 2.40, .64 - .05 * e))
    return u
def s12a(): return P1.s11b()
def s12b():
    R, D, lm = km(.5, 2.02); n = laras5((*LJ_, 0), 0); muka(n, 17, (.55, -.75, .12), KN); isi((2.3, 1.5, 1.0), (1.62, 2.45, .95), 5, (.80, .88, 1), .4); c = Cam(82)
    def u(t, d): jatuh(n, None, t) if False else lutut(n, *LJ_, .05, 12); q = ease((t - .75) / .55); n.kepala(x=-6 + 10 * q, z=-30 + 40 * q); lirik(n, -.0030 + .0040 * q, .0006 - .0012 * q); n.ekspresi(takut=.55, sedih=.35, marah=.35 * q, kedip=1 if .80 < t < .92 else 0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, n, .05, 46, 1.30 - .10 * e, .01 + b, .045, (a, 0))
    return u
# ---------- s13-s15 pintu dibuka
def s13a():
    R, D, lm = km(.5, 2.02, tanpa=('kanan', 'depan_k')); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith(('lemari', 'pintu_l')) and o.parent is not lm]; n = laras5((1.27, 2.8, 0), 0); isi((2.8, .6, 1.9), (1.4, 1.9, .9), 15, BR, .6); isi((3.0, 2.4, 1.8), (1.4, 2.0, .9), 8, KN, .5); c = Cam(37); T = max(1.4, DUR('s13a', 2.6) - .25)
    def u(t, d): k = min(1, max(0, (t - .15) / T)); q = k * k * (3 - 2 * k); y = 2.02 - (2.02 - 1.02) * q; lm.location.y = y + .003 * sin(t * 44) * (0 < k < 1); s_ = sin(q * 11); dorong4(n, 0, y + .36, 1.29); [n.putar('thigh_' + w, -22 + 20 * z * s_) or n.putar('calf_' + w, 26 + 12 * max(0, -z * s_)) for w, z in (('l', 1), ('r', -1))]; n.kepala(x=-16, z=10); gantung(n); upd(); n.letak('l', (1.32, y + .388, .80), (-.35, -.2, .9), (0, -1, 0), siku=(.9, .3, -.5)); n.rileks('l', .3); n.ekspresi(marah=.7, takut=.4, kedip=kd(t)); n.rambut(t, .35); a, b = shake(t, .007); e = ease(t / d); c.at((4.35 - .15 * e + a, .92 + .03 * e, 1.42 + b), (1.45, 1.98 - .22 * q, .74))
    return u
LS_, RS_ = (1.62, 1.08), -2.95      # Laras terduduk di lantai, menghadap pintu
def terduduk(n, t, x=0, z=0): duduk_l(n, t * .3, *LS_, RS_); n.putar('spine_02', 6); n.kepala(x=x, z=z); [lutut_tangan(n, k) for k in 'lr']; n.rileks('r', .3)
def s13b():
    H = malam5(.22, .22, tanpa=('kanan',), lampu=1.5); D = pintu_kamar(0); lm = lemari_k(1.215, YB); n = laras5((*LS_, 0), RS_); p = Ibu_((.52, 2.12, 0), pi / 2); isi((3.0, .8, 1.9), (1.6, 1.5, .7), 15, BR, .7); light('AREA', (-.4, 2.12, 1.5), 34, BU, .9, target=(2.0, 2.0, .6), gl=False); c = Cam(31); tk = max(.30, W('s13b', 'kebuka', .9) - .12)
    def u(t, d): k = max(0, t - tk); q = 1 - math.exp(-k * 7) * cos(k * 9) if k else 0; D.rotation_euler.z = AB * q; H.update(t); p.update(t * .4); terduduk(n, t, -8, -4); n.ekspresi(kaget=.6, takut=.6); n.rambut(t, .5 * math.exp(-k * 2) if k else 0); a, b = shake(t, .004 + .010 * math.exp(-k * 6) * (k > 0)); e = ease(t / d); c.at((3.75 - .15 * e + a, 1.42 + .03 * e, 1.22 + b), (1.10, 1.72, .92))
    return u
def s14a():
    H = malam5(.25, .30, lampu=1.2); D = pintu_kamar(AB); lm = lemari_k(1.215, YB); p = Ibu_((.52, 2.12, 0), pi / 2); isi((2.3, 1.2, 1.5), (1.3, 2.0, .6), 9, (.76, .86, 1), .5); isi((2.4, 2.9, 1.2), (1.3, 2.0, .6), 4, KN, .4); c = Cam(35); tm = max(.70, W('s14a', 'masuk', .5) + .20); G = Debu((1.38, 2.00, 0))
    def u(t, d): p.update(t, [tm], (.52, 2.12, 0), (1.38, 1.98, 0)); p.r.rotation_euler.z = pi / 2 + .12; H.update(t); G.update(t - tm); e = ease(t / d); b = .010 * math.exp(-max(0, t - tm) * 9) * sin(max(0, t - tm) * 40); c.at((2.72 - .05 * e, 1.18 + .04 * e, .34 + b), (1.10, 2.06, .80 + b))
    return u
def ibu_cu(kb=.35): R, D, lm = km(kb, YB, AB); p = IbuW((1.38, 1.98, 0), 0); return R, p
def s14b():
    R, p = ibu_cu(); rz = yaw((1.38, 1.98, 0), (*LS_, 0)); isi((2.0, 1.4, 1.75), (1.38, 1.95, 1.37), 2.6, (.80, .88, 1), .25); isi((1.2, 1.2, 1.2), (1.38, 1.9, 1.37), 1.0, KN, .3); c = Cam(76); p.r.rotation_euler.z = rz
    def u(t, d): p.update(t * .3); q = ease((t - .35) / 1.1); p.r.rotation_euler.x = .05 * q; p.r.rotation_euler.z = rz; p.lirik(0, -.0030 * q); e = ease(t / d); r = rz + .27; c.at((1.38 + sin(r) * (1.10 - .10 * e), 1.98 - cos(r) * (1.10 - .10 * e), 1.30), (1.385, 1.95, 1.365))
    return u
def s15a():
    R, D, lm = km(.42, YB, AB); n = laras5((*LS_, 0), RS_); at = air(n); muka(n, 13, (-.5, .6, .3), (.80, .88, 1)); isi((2.6, 1.6, 1.4), (1.62, 1.0, .6), 5, KN, .4); c = Cam(58)
    def u(t, d): terduduk(n, t, -24, 2); lirik(n, 0, .0012); n.ekspresi(sedih=.9, takut=.15, kedip=1 if 1.1 < t < 1.22 else 0); at(t, 0); n.rambut(t, .05); a, b = shake(t, .003); e = ease(t / d); muka_k(c, n, RS_, -52, 1.45 - .10 * e, .06 + b, -.02, (a, 0))
    return u
JB = [Vector(v) for v in ((1.42, 1.95, 0), (2.12, 1.38, .16), (*I6, 0))]
def s15b():
    R, D, lm = km(.42, YB, AB, tanpa=('sekat', 'plafon')); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.parent is D]; n = laras5((*LS_, 0), RS_); m = dimas((*D6, 0), -pi / 2); p = Ibu_(JB[0], 0); isi((1.6, 2.5, 2.1), (2.8, .8, .7), 17, (.76, .86, 1), .7); isi((2.6, 2.7, 2.0), (3.2, .5, .7), 9, KN, .6); c = Cam(30); d0 = DUR('s15b', 2.8); mt = [max(.55, .30 * d0), max(1.35, .66 * d0)]
    def u(t, d): i = min(1, sum(t > q for q in mt)); u_ = max(0, min(1, (t - mt[i] + .42) / .42)); q = JB[i].lerp(JB[i + 1], ease(u_)); p.update(t, mt); z = p.r.location.z; p.r.location = (q.x, q.y, q.z + z); dv = JB[i + 1] - JB[i]; p.r.rotation_euler.z = math.atan2(dv.x, -dv.y) if i == 0 or u_ <= 0 else math.atan2(dv.x, -dv.y) + ease(u_) * (pi / 2 - math.atan2(dv.x, -dv.y)); terduduk(n, t, -6, 40 + 50 * ease((t - .4) / .8)); n.rambut(t, .2); w = min(1, t / 1.5); jalan(m, 'walk-backwards', (D6[0] - .75, D6[1] + .12), D6, min(t, 1.5), detik=1.5, mundur=1); m.r.rotation_euler.z = -pi / 2; m.kepala(x=-8, z=14); m.ekspresi(takut=.8, kaget=.4); m.rambut(t, .1); e = ease(t / d); c.at((.42 + .05 * e, 2.92 - .05 * e, 1.92), (2.75, .82, .58))
    return u
# ---------- s16-s18 kafan
D_S = [None]
def pojok(kb=.45, sisi=.0, **a): R, D, lm = km(kb, YB, AB, **a); m = dimas((*D6, 0), -pi / 2); tegak(m, 0); [m.putar('upperarm_' + q, 0, 0, 0) for q in 'lr'] if False else None; [m.letak(q, titik(m, 'upperarm_' + q, False) + arah(m, (.015 * s_, -.02, -.36)), arah(m, (0, -.05, -1)), arah(m, (-s_, 0, 0)), siku=arah(m, (.3 * s_, 1, 0))) or m.rileks(q, .6) for q, s_ in (('l', 1), ('r', -1))]; D_S[0] = D; return R, m, Selubung(m)
def s16a():
    R, m, S = pojok(.5); p = IbuW((*I6, 0), pi / 2); L = Lilit(S, (I6[0] + .15, I6[1] - .02), .9); isi((3.2, .9, 1.2), (3.2, .4, 0), 5, (.80, .88, 1), .4); isi((3.0, 1.4, .9), (3.3, .4, .1), 3, KN, .3); c = Cam(47)
    def u(t, d): q = ease((t - .15) / max(1.2, d - .5)); L.set(.012 + .235 * q, t); p.update(t * .3); p.r.rotation_euler.z = pi / 2; m.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((3.02 + .14 * e + a, 1.42 - .04 * e, .62 + b), (3.14 + .16 * e, .44, .10))
    return u
def s16b():
    R, m, S = pojok(.5); p = Ibu_((*I6, 0), pi / 2); ztd = titik(m, 'upperarm_l', False).z - .03; L = Lilit(S, (I6[0] + .15, I6[1] - .02), ztd, 5.6); muka(m, 6, (-.7, .5, .3), KN); isi((3.0, 1.5, 1.5), (3.6, .4, .7), 8, (.80, .88, 1), .5); c = Cam(39)
    def u(t, d): q = min(1, max(0, (t - .05) / max(1.4, d - .45))); q = q * (1.35 - .35 * q); L.set(.235 + .765 * min(1, q), t); p.update(t * .3); p.r.rotation_euler.z = pi / 2; m.kepala(x=6 - 14 * ease((t - .8) / .8), z=6 * sin(t * 5)); m.ekspresi(takut=1, kaget=.4, sedih=.3); m.rambut(t, .15); a, b = shake(t, .005); e = ease(t / d); c.at((2.62 + .08 * e + a, 1.98 - .06 * e, 1.12 + b), (3.50, .44, .66))
    return u
def s17a():
    R, m, S = pojok(.5); ztd = titik(m, 'upperarm_l', False).z - .03; L = Lilit(S, (I6[0] + .15, I6[1] - .02), ztd, 5.6); L.set(1, 0); muka(m, 8, (-.6, .55, .3), (.80, .88, 1)); F = Lampu(.42); c = Cam(62); tk = max(.15, W('s17a', 'menjerit', .4) - .08); tl = W('s17a', 'lampunya', 1.1)
    def u(t, d): q = ease((t - tk) / .16); s_ = .004 * sin(t * 39) * q; m.kepala(x=-8 * q + .8 * sin(t * 41) * q, z=4); m.ekspresi(teriak=q, takut=.4, kedip=0); m.rambut(t, .3 * q); F.set(kedip_lampu(t, min(tl, tk + .5))); a, b = shake(t, .004 + .004 * q); e = ease(t / d); muka_k(c, m, -pi / 2, -50, 1.30 - .16 * e, .03 + b + s_, .02, (a, 0))
    return u
def s17b():
    R, m, S = pojok(.45); p = IbuW((*I6, 0), pi / 2); L = Lilit(S, (I6[0] + .15, I6[1] - .02), .72, 5); L.set(1, 0); isi((3.3, 1.2, 1.7), (2.72, .46, 1.2), 5, (.78, .87, 1), .4); isi((3.5, .5, .4), (2.72, .46, 1.3), 1.6, (.84, .9, 1), .3); F = Lampu(.45); c = Cam(39)
    def u(t, d): F.set(kedip_lampu(t + .35)); p.update(t * .5, angin=3.2); p.r.rotation_euler.z = pi / 2 + .28; p.lirik(0, -.0016); m.ekspresi(teriak=1); m.rambut(t, .3); a, b = shake(t, .006); e = ease(t / d); c.at((3.62 - .05 * e + a, .98 - .03 * e, .84 + b), (2.72, .47, 1.14))
    return u
def s18a():
    R, m, S = pojok(.5); K = Kokon(S); [o.__setattr__('hide_render', True) for o in list(m.o.values()) + [h['ob'] for h in m.hr]]; m.r.location.z = -9; isi((2.7, 1.5, 1.7), (3.6, .4, .6), 10, (.80, .88, 1), .5); isi((2.9, .9, 1.2), (3.6, .4, .5), 4, KN, .4); c = Cam(40); tk = max(.7, W('s18a', 'jatuh', 1.9) - .25)
    def u(t, d): k = max(0, t - tk); w = .010 * sin(t * 21) * math.exp(-t * 3); q = min(1, k / .62); K.set(min(1, q * q * (1.0 if q < 1 else 1)) if q < 1 else 1); K.o.location.x = w; a, b = shake(t, .003); e = ease(t / d); z = .66 - .40 * ease((k - .1) / .6); c.at((2.48 + .06 * e + a, 1.72 - .05 * e, 1.18 + b), (3.55, .44, z))
    return u
def s18b():
    R, m, S = pojok(.55, tanpa=('sekat', 'plafon')); K = Kokon(S); K.set(1); [o.__setattr__('hide_render', True) for o in list(m.o.values()) + [h['ob'] for h in m.hr]]; m.r.location.z = -9; n = laras5((*LS_, 0), RS_); isi((1.6, 2.5, 2.1), (2.8, .8, .4), 15, (.76, .86, 1), .7); isi((2.7, 2.6, 2.0), (3.2, .5, .4), 8, KN, .6); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.parent is D_S[0]]; c = Cam(32)
    def u(t, d): q = ease((t - .3) / .8); duduk_l(n, t * .5, 2.02, 1.18, 1.10, .20); n.putar('spine_02', 6 - 5 * max(0, sin(t * 4))); n.kepala(x=8, z=4 * q); [lutut_tangan(n, k) for k in 'lr']; n.rileks('r', .3); n.rambut(t, .05); a, b = shake(t, .003); e = ease(t / d); c.at((.62 + .10 * e + a, 2.78 - .08 * e, 1.70 + b), (2.66, .86, .40))
    return u
# ---------- s19 Sabtu pagi
def tambal(R):
    """Pintu depan berdiri lagi, dipaku dengan papan melintang."""
    m = mat('papan_tambal', (.34, .25, .15), .8, color2=(.22, .155, .09), nscale=5, stretch=(.7, 4, 4), bump=.4, bscale=24); g = random.Random(8)
    for z, r in ((.55, .05), (1.02, -.07), (1.50, .04)):
        o = balok([(0, 0, 0, 1.16, .022, .115)], m, None, 'tambal', .004); o.location = (-1.0, .058, z); o.rotation_euler.y = r; o['tempel'] = 1
        for x in (-.52, -.47, .47, .52): b_ = ball((-1.0 + x, .071, z - x * r + g.uniform(-.02, .02)), .006, bh()['ht'], None, 2); b_['tempel'] = 1
def s19a():
    R = kasur_pagi(); n = laras((*LK, .16), LR); isi((1.7, .6, 1.4), (2.0, 1.2, .7), 5, PG, .5); c = Cam(60)
    def u(t, d): duduk_k(n, t * .5, *LK, LR); n.kepala(x=20, z=-6); w = pamer(n, t, -20 + 26 * ease((t - .2) / 1.6)); g = .5 - .5 * cos(max(0, t - .35) * 2.9); n.jari('r', 6 + 62 * g, 4 + 40 * g); lutut_tangan(n, 'l'); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); f = arah(n, (0, -1, 0)); l = arah(n, (1, 0, 0)); h = titik(n, 'middle_01_r', False); c.at(tuple(h + f * (.50 - .05 * e) + l * (.04 + a) + Vector((0, 0, .17 + b))), tuple(h - Vector((0, 0, .02))))
    return u
def s19b():
    R = pagi(tamu=.6, isi_=False, kasur=False, grendel=1, tanpa=('belakang_t',)); tambal(R); p = bapak((-.78, 1.50, 0), pi); n = laras((-.36, 1.42, 0), -pi / 2); isi((-1.7, 3.4, 2.0), (-.7, 1.4, .7), 24, PG, .9); isi((.6, 2.9, 1.8), (-.7, 1.4, .7), 11, KN, .6); c = Cam(43)
    def u(t, d):
        gerak(p, 'sit-ground-idle', t * .3); p.r.rotation_euler = (0, 0, pi - .15); p.r.location.x, p.r.location.y = -.80, 1.52; p.putar('spine_01', 12); p.putar('spine_02', 4); p.kepala(x=0, z=-4); upd(); [(p.letak(k, titik(p, 'pelvis', False) + arah(p, (.25 * s_, -.06, -.055)), arah(p, (.25 * s_, -.9, -.12)), (0, 0, -1), siku=arah(p, (.6 * s_, .9, .1))), p.rileks(k, .4)) for k, s_ in (('l', 1), ('r', -1))]; p.ekspresi(kedip=kd(t, 9)); p.rambut(t, 0); q = ease((t - .1) / .8); lutut(n, -.34 - .02 * q, 1.46, -pi / 2 - .05, 14 + 8 * q); n.kepala(x=8, z=-6, y=-10 * q); upd(); Sr = titik(p, 'upperarm_l', False); Sk = titik(p, 'upperarm_r', False); C = titik(p, 'spine_03', False)
        n.letak('l', Vector((Sk.x - .16, C.y - .135, Sk.z - .05)), (-1, .10, .05), (0, 1, 0), siku=(.2, -.8, -.6)); n.jari('l', 14, 8); n.letak('r', Vector((Sk.x - .14, Sk.y + .195, Sk.z - .07)), (-1, .05, .05), (0, -1, 0), siku=(.2, .8, -.6)); n.jari('r', 14, 8); n.ekspresi(sedih=.55, senyum=.35, kedip=ease((t - .5) / .4)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-1.42 + .06 * e + a, 3.52 - .08 * e, 1.16 + b), (-.66, 1.42, .62))
    return u
# ---------- s20 makam
def dua_papan(rumput=4200, y2=-.90):
    M_ = Makam(rumput=rumput); [bpy.data.objects.remove(o) for o in list(M_.p2.children_recursive)]; M_.p2.rotation_euler = (0, 0, 0); M_.p2.location = (K2, y2, -.06); papan(M_.p2); t = teks('DIMAS', .066, mat('cat_h', (.012, .011, .010), .6), M_.p2, (0, -.0145, .40)); t['tempel'] = 1; return M_
def s20a():
    M_ = dua_papan(); n = laras((1.60, -1.12, 0), -pi / 2); p = bapak((-.35, 4.35, 0), .05); isi((-.8, -3.6, 2.4), (.9, -.9, .5), 24, (.90, .95, 1), 1.0); isi((-1.6, 2.4, 2.4), (-.35, 4.3, 1.1), 26, (.88, .94, 1), 1.0); c = Cam(39)
    def u(t, d): k = min(2, t / .75); g = (k % 1); z = .075 * max(0, 1 - (int(k) + ease(g * 1.6)) / 2.0); M_.p2.location.z = -.06 + z; lutut(n, 1.60, -1.02, -pi / 2 + .12, 16 + 10 * ease(g * 1.6) * (k < 2)); n.kepala(x=18, z=0); upd(); T = Vector((K2, -.90, .50 + z)); n.letak('l', T + Vector((.055, -.035, .036)), (-.9, .2, -.1), (0, 0, -1), siku=(.6, -.7, 0)); n.jari('l', 34, 24); n.letak('r', T + Vector((.050, .055, .030)), (-.9, -.2, -.1), (0, 0, -1), siku=(.6, .7, 0)); n.jari('r', 34, 24); n.ekspresi(sedih=.6, kedip=kd(t)); n.rambut(t, .35); tegak(p, t * .2); p.kepala(x=4); p.rambut(t, 0); M_.update(t); a, b = shake(t, .004); e = ease(t / d); c.at((.10 + .06 * e + a, -4.55 + .20 * e, 1.52 + b), (.62, -.60, .74))
    return u
def s20b():
    M_ = dua_papan(3000); isi((-.5, -3.0, 2.4), (.6, -.8, .3), 16, (.92, .96, 1), .9); c = Cam(29); g = np.random.default_rng(3); PT = [(ball((0, 0, -9), (.017, .012, .003), bpy.data.materials[f'bunga_{i % 3}'], None, 2), g.uniform(-.35, 1.5), g.uniform(-.8, .3), g.uniform(0, 1.6), g.uniform(0, 6)) for i in range(16)]; [o.__setitem__('tempel', 1) for o, *_ in PT]
    def u(t, d):
        M_.update(t)
        for o, x, y, t0, f in PT: k = max(0, t + .6 - t0); z = max(.33, 1.45 - .75 * k); o.location = (x + .05 * sin(k * 5 + f) * (z > .33), y + .04 * cos(k * 4 + f) * (z > .33), z if k else -9); o.rotation_euler = (k * 4 * (z > .33) + f, k * 3 * (z > .33), f)
        a, b = shake(t, .003); e = ease(t / d); c.at((.575 + a, -2.95 + .16 * e, 1.98 - .10 * e + b), (.575, -.92, .18))
    return u
# ---------- s21-s23 Sabtu malam
def jendela(kb=.16, celah=(.02, .02), **a): R = malam_k(kb, celah=celah, **a); kaca(); suasana(.012, (.0105, .0195, .0290), (.0130, .0230, .0400)); return R
def s21a():
    R = jendela(.30); n = laras((2.44, .56, 0), .05); g_ = isi((2.35, -.95, 1.9), (2.5, .3, 1.3), 6, (.68, .82, 1), .3); isi((1.5, 1.4, 1.7), (2.4, .2, 1.25), 7, KN, .4); isi((3.2, 1.2, 1.7), (2.5, .2, 1.3), 4, BR, .4); c = Cam(50); tk = max(.7, DUR('s21a', 2.6) * .32)
    def u(t, d): q = ease((t - tk) / .9); R.sibak(.02 + .20 * q, .02 + .04 * q); g_.data.energy = 5 + 20 * q; tegak(n, t * .3); n.kepala(x=2, z=-8); upd(); b0 = n.ambil('r'); x = 2.535 - .20 * q; n.letak('r', (x, .175, 1.24), (.10, -.55, .82), (.45, -.80, -.2), siku=(-.8, .4, -.9)); n.jari('r', 36, 32); w = ease(t / min(.6, tk)); n.pasang_pose('r', b0, n.ambil('r'), .45 + .55 * w); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((1.66 + .05 * e + a, .86, 1.50 + b), (2.46, .16, 1.24))
    return u
def s21b(): return P1.s01b()
def di_jendela(kuat=1.0, tanpa=(), kb=.16):
    R = jendela(kb, (.13, .19), tanpa=tanpa); n = laras((2.53, .47, 0), -.05); isi((2.30, -.95, 1.95), (2.53, .42, 1.36), 17 * kuat, (.68, .82, 1), .30); isi((3.0, -1.3, 1.2), (2.53, .42, 1.36), 5 * kuat, (.74, .85, 1), .3); isi((3.1, 1.2, 1.7), (2.5, .5, 1.35), 3, KN, .4); return R, n
def s22a():
    R, n = di_jendela(); at = air(n); c = Cam(60)
    def u(t, d): tegak(n, t * .3); n.kepala(x=-1, z=-20); lirik(n, -.0010, 0); q = ease((t - .5) / 1.0); n.ekspresi(sedih=.30, senyum=.45 + .50 * q, kedip=1 if .30 < t < .42 else 0); at(t, .4); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(n, 'head', False); c.at((2.86 - .03 * e + a, -1.02 + .08 * e, 1.18 + b), (h.x + .01, h.y, h.z + .035))
    return u
def ibu_bulan(jarak, lens, gerak_):
    H = Halaman(kabut=1.2, tamu=.3, kamar=.3); p = IbuW(PC, RP); r = RP + .26; f = Vector((sin(RP), -cos(RP), 0)); s_ = Vector((cos(RP), sin(RP), 0)); K0 = PC + Vector((0, 0, 1.37)); isi(tuple(K0 + f * .9 - s_ * .5 + Vector((0, 0, .5))), tuple(K0), 5.5, (.76, .86, 1), .3); isi(tuple(K0 + f * .7 + s_ * .8), tuple(K0), 1.4, (.84, .90, 1), .3); c = Cam(lens)
    def u(t, d): p.update(t * .4); p.lirik(*gerak_(t)); H.update(t); e = ease(t / d); j = jarak - .10 * e; c.at((K0.x + sin(r) * j, K0.y - cos(r) * j, 1.33), (K0.x, K0.y, 1.37))
    return u
def s22b(): return ibu_bulan(1.34, 70, lambda t: (-.0006, -.0002))
def s22c(): return ibu_bulan(1.00, 84, lambda t: (-.0006 + .0038 * ease((t - .35) / .8), .0002))
def s23a():
    R, n = di_jendela(); c = Cam(60)
    def u(t, d): tegak(n, t * .15); q = ease((t - .55) / 1.1); n.kepala(x=-1 + 3 * q, z=-20 + 3 * q); lirik(n, -.0010 - .0016 * ease((t - 1.2) / .5), -.0010 * ease((t - 1.2) / .5)); n.ekspresi(sedih=.45 * (1 - q), senyum=.90 * (1 - q), takut=.75 * q, kaget=.2 * q, kedip=1 if .62 < t < .72 else 0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(n, 'head', False); c.at((2.80 - .02 * e + a, -1.00 + .10 * e, .94 + b), (h.x + .01, h.y, h.z + .04))
    return u
def s23b():
    R = jendela(.20, tanpa=('depan_k',)); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith(('kaca', 'sayap', 'plat_j')) or (o.parent and o.parent.name.startswith(('gorden', 'tuas', 'gerendel')))]; n = laras((2.62, .42, 0), -.10); p = bapak((1.98, 1.20, .16), 0); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith(('kasur', 'bantal'))]; rz = yaw((1.98, 1.2, 0), (2.62, .42, 0)); muka(p, 5.5, (.4, -.9, .10), (.66, .80, 1), .3); isi((2.9, -.9, 1.5), (2.62, .42, 1.3), 7, (.68, .82, 1), .3); isi((1.2, 1.6, 1.9), (1.98, 1.2, 1.4), 3, KN, .4); c = Cam(56)
    def u(t, d): tegak(n, t * .15); n.kepala(x=4, z=-30); lirik(n, -.0014, -.0010); n.ekspresi(takut=.8, kedip=kd(t)); n.rambut(t, 0); tegak(p, 0); p.r.rotation_euler.z = rz; p.r.location = (1.98, 1.20 - .10 * ease(t / 1.4), .02 + p.z); p.kepala(x=4, z=0); p.ekspresi(kedip=0); p.rambut(t, 0); a, b = shake(t, .002); e = ease(t / d); c.at((3.02 - .06 * e + a, -1.42 + .16 * e, 1.44 + b), (2.32, .82, 1.33))
    return u
def s23c():
    R = malam_k(.16, kasur=False); p = bapak((1.98, 1.10, 0), 0); rz = yaw((1.98, 1.1, 0), (2.62, .42, 0)); muka(p, 6, (.75, -.55, .10), (.66, .80, 1), .3); isi((1.1, 1.8, 1.8), (1.98, 1.1, 1.5), 3, KN, .4); c = Cam(64)
    def u(t, d): tegak(p, 0); p.r.rotation_euler.z = rz; p.kepala(x=4, z=0); ucap_tokoh(p, 'BAPAK', 's23c', t); [q.__setattr__('value', 0) for o in (p.o['kulit'], p.o['bulumata']) if o.data.shape_keys for q in o.data.shape_keys.key_blocks if q.name == 'kedip']; p.rambut(t, 0); a, b = shake(t, .002); e = ease(t / d); muka_k(c, p, rz, 42, 1.42 - .22 * e, -.06 + b, .03, (a, 0))
    return u
def s23d():
    R = jendela(.22, (.13, .19), tanpa=('plafon',)); n = laras((2.53, .47, 0), -.05); biru(n, 1); mx = next(q for q in n.o['kulit'].data.materials[0].node_tree.nodes if q.type == 'MIX' and q.inputs[0].links and tuple(round(x, 3) for x in q.inputs[7].default_value[:3]) == (.016, .020, .088)); fk = mx.inputs[0].links[0].from_node.inputs[1]; p = bapak((2.04, .54, 0), 1.3); R.sibak(.55, .30); isi((2.75, .05, 1.75), (2.3, .4, .9), 8.5, (.76, .86, 1), .3); isi((1.9, .15, 1.75), (2.3, .4, .9), 6, KN, .3); c = Cam(60)
    def u(t, d):
        tegak(n, 0); n.kepala(x=3); upd(); T = Vector((2.31, .33, .93)); n.letak('r', T, (-.25, -.95, -.15), (.1, 0, -1), siku=(-.6, .7, -.6)); n.rileks('r', .5 + .9 * ease((t - .7) / .3)); tegak(p, 0); p.r.location.x, p.r.location.y = 1.97, .60; p.r.rotation_euler.z = 1.30; p.putar('spine_02', 8); p.kepala(x=16); upd(); b0 = p.ambil('r'); w = ease((t - .12) / .55); g = ease((t - .62) / .30); cengkeram(p, 'r', n, 'r', (-.25, .05, 1), q=.60, tebal=.046 + .030 * (1 - w)); p.pasang_pose('r', b0, p.ambil('r'), .55 + .45 * w); p.jari('r', 12 + 34 * g, 8 + 26 * g); fk.default_value = .96 * ease((t - 1.05) / 1.3); n.rambut(t, 0); p.rambut(t, 0); a, b = shake(t, .002); e = ease(t / d); W0 = titik(n, 'hand_r', False).lerp(titik(n, 'lowerarm_r', False), .12); c.at((W0.x + .10 + a, max(-.03, W0.y - .40), W0.z + .50 - .06 * e + b), (W0.x - .01, W0.y + .02, W0.z))
    return u
# ---------- sampul
def s90c():
    H = malam5(.30, .42, tanpa=('kanan', 'depan_k'), lampu=1.2); D = pintu_kamar(AB); lm = lemari_k(1.215, YB); p = IbuW((1.12, 2.08, 0), 0); n = laras5((2.35, 1.35, .16), 0); m = dimas((2.72, 1.72, .16), 0); isi((1.9, 1.3, 1.9), (1.12, 2.05, 1.35), 9, (.78, .87, 1), .4); isi((3.0, .6, 1.8), (2.4, 1.5, 1.0), 9, KN, .5); c = Cam(37); rz = yaw((2.35, 1.35, 0), (1.12, 2.08, 0))
    def u(t, d): p.update(1.1); p.r.rotation_euler.z = yaw((1.12, 2.08, 0), (2.35, 1.35, 0)); p.lirik(0, -.0006); tegak(n, 0); n.r.location.z += .16; n.r.rotation_euler.z = rz; n.kepala(x=0); tegak(m, 0); m.r.location.z = .16 + m.z * .85; m.r.rotation_euler.z = rz + .35; m.kepala(x=-14, z=-20); upd(); T = titik(n, 'upperarm_r', False) + arah(n, (-.10, -.06, -.36)); n.letak('r', T, arah(n, (-.2, -.7, -.6)), arah(n, (.8, 0, -.3)), siku=arah(n, (-.6, .8, -.3))); n.rileks('r', .4); cengkeram(m, 'l', n, 'r', arah(n, (-.8, 0, .5)), q=.62); cengkeram(m, 'r', n, 'r', arah(n, (-.9, -.1, .3)), q=.25); m.ekspresi(takut=.8, sedih=.6); n.rambut(0, 0); m.rambut(0, 0); H.update(1); c.at((3.60, -.50, 1.68), (1.95, 2.0, 1.22))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
