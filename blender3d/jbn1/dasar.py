"""Jangan Berhenti Nari: set dasar semua part.
Tokoh (jbn1/tokoh.blend, jangan dibuat ulang): ayu, dinda, bagas, lastri, ratih, ratih_m, lastri_m (versi muda untuk Part 4).
nari(n, t, x, y, rz, ...) = SATU fungsi tari untuk semua tokoh: 3 pose + cerminnya, telapak menapak (IK kaki), tidak bergantung gambar sebelumnya.
Sanggar (A: x -4..4, y 0..8; panggung gamelan y 6.3..7.9; rangka gong kosong x 2.45; pintu kamar di dinding kiri y 3.6), KamarT (B), Depan (C: muka sanggar), Jalan_ (C: mobil + longsor).
Gamelan.main(t, periode, kuat) = pemukul bergerak sendiri; .jatuh(t, t0)."""
import os, sys, math, random, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DJ = os.path.join(B, 'jbn1')
def _muat(nama, set_, berkas='scenes'):
    if nama not in sys.modules: sp = importlib.util.spec_from_file_location(nama, f'{B}/{set_}/{berkas}.py'); m_ = importlib.util.module_from_spec(sp); sys.modules[nama] = m_; sp.loader.exec_module(m_)
    return sys.modules[nama]
JD = _muat('jd1_dasar', 'jd1', 'dasar')
from jd1_dasar import W, ucap, ucap_tokoh, lirik, muka, arah, cengkeram, isi, kd, yaw, titik, muat, KN, BR, BU, PG, UP, upd, rencana, kepala_, tgn, siap, balok_, _kaku
import kit, bpy, numpy as np; from kit import *; from alat import *; from mathutils import Vector, Matrix, Quaternion
import perabot as P, properti as PR, tempat as TP, ruang as P_R, pose as PO; from orang import orang as _orang; from pose import sikap, tatap, wajah, gerak, jalan, lepas, laju, _QX, _QY, _QZ
from hantu import pasang, cekung, mata, noda, _bobot, sembunyi; from perabot import bahan, Rakit; from ruang import suasana; from tangan import _bingkai
pi, sin, cos = math.pi, math.sin, math.cos; KG = (1, .70, .36); BH = (.36, .66, .74)      # kuning lampu, biru kehijauan
def rz_(a): return Matrix.Rotation(a, 3, 'Z')
# ---------- bahan khusus
def _sela(o, warna, bikin):
    """Sisipkan warna di atas bahan benda o: bikin(nt, xyz_meter) -> socket faktor 0..1. Koordinat = badan diam, jadi motif ikut badan."""
    me = o.data; ts, tl = me.texspace_size.copy(), me.texspace_location.copy(); m = o.data.materials[0]; nt = m.node_tree; N, L = nt.nodes, nt.links; p = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); q = p.inputs['Base Color']; tc = N.new('ShaderNodeTexCoord'); v = N.new('ShaderNodeVectorMath'); v.operation = 'MULTIPLY_ADD'; v.inputs[1].default_value = tuple(2 * a for a in ts); v.inputs[2].default_value = tuple(b - a for a, b in zip(ts, tl)); L.new(tc.outputs['Generated'], v.inputs[0]); f = bikin(_Nd(nt), v.outputs[0]); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(f, x.inputs[0])
    if q.links: L.new(q.links[0].from_socket, x.inputs[6])
    else: x.inputs[6].default_value = q.default_value
    x.inputs[7].default_value = (*warna, 1); L.new(x.outputs[2], q); return p, f
class _Nd:
    def __init__(s, nt): s.nt = nt
    def m(s, op, *a):
        k = s.nt.nodes.new('ShaderNodeMath'); k.operation = op
        for i, x in enumerate(a): s.nt.links.new(x, k.inputs[i]) if hasattr(x, 'node') else k.inputs[i].__setattr__('default_value', x)
        return k.outputs[0]
    def xyz(s, v): k = s.nt.nodes.new('ShaderNodeSeparateXYZ'); s.nt.links.new(v, k.inputs[0]); return k.outputs
    def pita(s, x, uk, duty): return s.m('LESS_THAN', s.m('FRACT', s.m('MULTIPLY', x, 1 / uk)), duty)
    def antara(s, x, a, b): return s.m('MULTIPLY', s.m('GREATER_THAN', x, a), s.m('LESS_THAN', x, b))
def batik(o, warna, uk=.052):
    """Motif parang: pita miring berisi gerigi, mengelilingi kain."""
    def f(n, v): X = n.xyz(v); a = n.m('MULTIPLY', n.m('ARCTAN2', X[0], n.m('MULTIPLY', X[1], -1)), .17); d = n.m('ADD', a, X[2]); e = n.m('SUBTRACT', a, X[2]); g = n.m('MULTIPLY', n.m('SINE', n.m('MULTIPLY', e, 2 * pi / uk * 1.5)), .16); return n.m('MULTIPLY', n.m('LESS_THAN', n.m('FRACT', n.m('ADD', n.m('MULTIPLY', d, 1 / uk), g)), .36), .85)
    return _sela(o, warna, f)
def hias_emas(n, warna=(.34, .215, .060), kuat=1.0):
    """Kebaya: pita emas di tengah depan, leher, ujung lengan, tepi bawah."""
    H = n.m; bb = np.array([v.co[:] for v in n.o['baju'].data.vertices]); zt, zb = bb[:, 2].max(), np.percentile(bb[abs(bb[:, 0]) < .1][:, 2], .5); hx = abs(n.r.data.bones['hand_l'].head_local.x)
    def f(q, v): X = q.xyz(v); ax = q.m('ABSOLUTE', X[0]); c = q.m('MULTIPLY', q.antara(ax, .006, .030), q.m('LESS_THAN', X[1], -.01)); b = q.m('MULTIPLY', q.antara(X[2], zb - .01, zb + .034), q.m('LESS_THAN', ax, .20)); nk = q.m('MULTIPLY', q.m('GREATER_THAN', X[2], zt - .040), q.m('LESS_THAN', ax, .11)); g = q.m('MAXIMUM', q.m('MAXIMUM', c, b), nk); r = q.m('GREATER_THAN', q.m('SINE', q.m('MULTIPLY', q.m('ADD', X[2], ax), 520)), -.45); return q.m('MULTIPLY', q.m('MULTIPLY', g, r), kuat)
    p, s = _sela(n.o['baju'], warna, f); return p
def retak(n, kuat=.85):
    """Bedak retak di wajah dan leher: garis tak beraturan gelap."""
    H = n.m; o = n.o['kulit']; me = o.data; z0 = H['mz'] - .10
    def f(q, v):
        N, L = q.nt.nodes, q.nt.links; nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 14; L.new(v, nz.inputs['Vector']); mx = N.new('ShaderNodeMix'); mx.data_type = 'VECTOR'; mx.inputs[0].default_value = .045; L.new(v, mx.inputs[4]); L.new(nz.outputs[1], mx.inputs[5]); vr = N.new('ShaderNodeTexVoronoi'); vr.feature = 'DISTANCE_TO_EDGE'; vr.inputs['Scale'].default_value = 40; L.new(mx.outputs[1], vr.inputs['Vector']); g = q.m('LESS_THAN', vr.outputs[0], .028); w = N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 26; L.new(v, w.inputs['Vector']); return q.m('MULTIPLY', q.m('MULTIPLY', g, q.m('GREATER_THAN', w.outputs[0], .40)), q.m('MULTIPLY', q.m('GREATER_THAN', q.xyz(v)[2], z0), kuat))
    _sela(o, (.055, .045, .038), f); p = next(q for q in o.data.materials[0].node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); p.inputs['Coat Weight'].default_value = 0; p.inputs['Roughness'].default_value = .85
def telapak_hitam(n):
    """Telapak kaki hitam dan kapalan (warna menurut tinggi)."""
    zs = -n.m['sol']; _sela(n.o['kulit'], (.018, .013, .010), lambda q, v: q.m('MULTIPLY', q.m('LESS_THAN', q.xyz(v)[2], .026 + 0 * zs), .88)); _sela(n.o['kulit'], (.10, .075, .052), lambda q, v: q.m('MULTIPLY', q.antara(q.xyz(v)[2], .026, .050), .55))
# ---------- kain
def _helai(nm, m, nk, nu):
    o = mesh(nm, np.zeros((nk * nu, 3)), [(i * nu + j, i * nu + j + 1, (i + 1) * nu + j + 1, (i + 1) * nu + j) for i in range(nk - 1) for j in range(nu - 1)], m); o['tempel'] = 1; q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .0025; o.data.set_sharp_from_angle(angle=2.5); return o
def _alur(T, n):
    X = np.array([tuple(p) for p in T], float); X = np.vstack([2 * X[0] - X[1], X, 2 * X[-1] - X[-2]]); O = []
    for i in range(1, len(X) - 2):
        a, b, c, d = X[i - 1:i + 3]
        for u in np.linspace(0, 1, 14, endpoint=i == len(X) - 3): O.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    O = np.array(O); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(O, axis=0), axis=1))]; k = np.linspace(0, L[-1], n); return np.stack([np.interp(k, L, O[:, i]) for i in range(3)], 1)
class Kain:
    """Pita kain panjang mengikuti titik-titik jalur. set(T, S, lebar): S = arah lebar kain (satu vektor atau per titik)."""
    def __init__(s, warna, nm='kain', nk=44, nu=11, lipat=.012): s.nk, s.nu, s.lp = nk, nu, lipat; s.o = _helai(nm, mat('kain_' + nm + '_%d' % round(warna[0] * 999), warna, .55, color2=tuple(q * .55 for q in warna), nscale=9, bump=.15, bscale=140), nk, nu)
    def set(s, T, S, lebar, t=0, rapat=None):
        C = _alur(T, s.nk); d = np.gradient(C, axis=0); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; S = np.array([tuple(q) for q in S], float) if hasattr(S[0], '__len__') else np.array([tuple(S)] * 2, float); q = np.linspace(0, len(S) - 1, s.nk); S = np.stack([np.interp(q, range(len(S)), S[:, i]) for i in range(3)], 1); S = S - d * (S * d).sum(1)[:, None]; S /= np.linalg.norm(S, axis=1)[:, None] + 1e-9; Nn = np.cross(d, S); u = np.linspace(-.5, .5, s.nu); k = np.linspace(0, 1, s.nk); w = lebar * (np.interp(k, *rapat) if rapat else np.minimum(1, .45 + k * 1.6)); V = C[:, None] + S[:, None] * (u[None, :, None] * w[:, None, None]) + Nn[:, None] * (s.lp * np.sin(u * 15 + 2.2 * np.sin(k * 5 + t * .9)[:, None]) * (.6 + .4 * np.cos(k * 7 + t * 1.3))[:, None])[..., None]; V[..., 2] = np.maximum(V[..., 2], .006); s.o.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); s.o.data.update()
class Selendang:
    """Selendang di pinggang: lilitan ikut badan + dua juntai. ikut(t, pegang={'r': w}) tiap frame setelah pose; w 0..1 = seberapa dipegang tangan itu."""
    def __init__(s, n, warna, panjang=.62, lebar=.15, lilit=.075, tepi=None):
        s.n, s.pj, s.lb = n, panjang, lebar; Bn = n.r.data.bones; z0 = Bn['spine_01'].head_local.z + .035 * n.S; V = []
        for k in ('baju', 'celana', 'bawahan'):
            if k in n.o: v = np.empty(len(n.o[k].data.vertices) * 3, np.float32); n.o[k].data.vertices.foreach_get('co', v); V.append(v.reshape(-1, 3))
        V = np.concatenate(V); V = V[abs(V[:, 0]) < .24 * n.S]; NU, NZ = 56, 9; a = np.linspace(-pi, pi, NU, endpoint=False); zs = np.linspace(-lilit / 2, lilit / 2, NZ) + z0; c = V[abs(V[:, 2] - z0) < .05]; c = np.array([0, (c[:, 1].min() + c[:, 1].max()) / 2]); X = []; s.zp = z0
        for z in zs:
            q = V[abs(V[:, 2] - z) < .022]; d = q[:, :2] - c; an = np.arctan2(d[:, 1], d[:, 0]); r = np.linalg.norm(d, axis=1); R = np.array([r[np.abs((an - b + pi) % (2 * pi) - pi) < .16].max(initial=0) for b in a]); R = np.maximum(R, np.roll(R, 1)); R = np.maximum(R, np.roll(R, -1)); R = (np.roll(R, 1) + R * 2 + np.roll(R, -1)) / 4; X.append(R)
        R = np.max(X, 0) * .35 + np.array(X) * .65; s.depan = float(-(c[1] - R[NZ // 2][np.argmin(abs(a + pi / 2))])); s.sisi = float(R[NZ // 2][np.argmin(abs(a))]); s.cy = c[1]; X = np.array([[(c[0] + (R[i, j] + .008 + .003 * sin(i * 2.6 + a[j] * 2)) * cos(a[j]), c[1] + (R[i, j] + .008 + .003 * sin(i * 2.6 + a[j] * 2)) * sin(a[j]), z + .012 * sin(a[j] * 2 + .6)) for j in range(NU)] for i, z in enumerate(zs)]).reshape(-1, 3)
        m = mat('lilit_' + n.n, warna, .55, color2=tuple(q * .55 for q in warna), nscale=9, bump=.15, bscale=140); o = mesh('lilit', X, [(i * NU + j, i * NU + (j + 1) % NU, (i + 1) * NU + (j + 1) % NU, (i + 1) * NU + j) for i in range(NZ - 1) for j in range(NU)], m); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .004
        w = np.clip((X[:, 2] - Bn['pelvis'].head_local.z) / max(.03, Bn['spine_01'].head_local.z + .05 - Bn['pelvis'].head_local.z), 0, 1); _bobot(o, n, {'pelvis': (1 - w).astype(float), 'spine_01': w.astype(float)}); s.lilit = o; e = empty('simpul'); s.sx = .085 * n.S; ball((0, 0, 0), (.030, .020, .026), m, e, 3); e.location = (s.sx, -(s.depan_y()) - .012, z0 - .01); s.simpul = e; pasang(n, 'pelvis', e); s.k = {q: Kain(warna, f'juntai_{n.n}_{q}') for q in 'lr'}
    def depan_y(s): return s.depan
    def ikut(s, t=0, pegang={}, angin=1.0, lantai=0):
        n = s.n; upd(); M = n.r.matrix_world @ n.r.pose.bones['pelvis'].matrix @ n.r.data.bones['pelvis'].matrix_local.inverted(); R = M.to_3x3().normalized(); f, l = R @ Vector((0, -1, 0)), R @ Vector((1, 0, 0)); f.z = 0; f.normalize(); l.z = 0; l.normalize(); sk = n.r.scale.z
        for q, g, dx in (('l', 1, s.sx + .03), ('r', -1, s.sx - .035)):
            p0 = M @ Vector((dx, -s.depan - .016, s.zp - .012)); L_ = s.pj * sk * (1 if q == 'l' else .86); ay = .018 * angin * sin(t * 1.9 + g); w = max(0, min(1, pegang.get(q, 0))); kh = .5
            G = [p0, p0 + f * .030 - UP * L_ * .22 + l * ay * .4, p0 + f * .060 - UP * L_ * .52 + l * (ay + .02 * g), p0 + f * .055 - UP * L_ * .80 + l * (1.5 * ay + .02 * g), p0 + f * (.045 + ay) - UP * L_ + l * (2 * ay + .025 * g)]
            if w > 0:
                T = n.telapak(q); h = T.translation + (T.to_3x3() @ Vector((.080, .012, -.006))) * sk; o = l * g; d = (h - p0); H_ = [p0, p0.lerp(h, .45) - UP * min(.16, L_ * .16) * max(.2, 1 - d.length / L_), h, h + o * .02 - UP * .10 * sk + l * ay, h + o * .05 - UP * max(.16, (L_ - d.length)) + l * 2 * ay]; G = [a.lerp(b, w) for a, b in zip(G, H_)]; dl = [(b - a).length for a, b in zip(G, G[1:])]; kh = .5 + (sum(dl[:2]) / sum(dl) - .5) * w
            S = [l * .9 + f * .1, l, (l * (1 - w) + f * w)]; Z = [Vector((a.x, a.y, max(a.z, lantai + .012 + .004 * i))) for i, a in enumerate(G)]
            s.k[q].set(Z, S, s.lb * sk, t + g, rapat=([0, .12, kh - .12, kh - .02, kh + .03, min(.99, kh + .16), 1], [.34, .7, 1 - .5 * w, 1 - .86 * w, 1 - .84 * w, 1 - .25 * w, 1]))
# ---------- tokoh
def _ikut_kepala(n, E): [e.__setitem__('tempel', 1) for e in E]; pasang(n, 'head', *E); return n
def _nm(n):
    if not hasattr(n, 'nempel'): n.nempel = []
    if not getattr(n, '_nm', 0):
        n._nm = 1; asli = n.rambut
        def f(t=0, angin=.3): asli(t, angin); upd(); [tempel(n, b, o) for b, o in n.nempel]
        n.rambut = f
    return n
def orang(nama, loc=(0, 0, 0), rz=0, **k): return _nm(_orang(nama, loc, rz, berkas=DJ, **k))
def _konde(n, besar=(.050, .034, .044), warna=(.012, .011, .010), w2=(.030, .025, .021)):
    H = n.m; e = empty('konde'); m = mat('konde_' + n.n, warna, .42, color2=w2, nscale=70, stretch=(1, 7, 1), bump=.6, bscale=120); y = H['cy'] + H['b'] * .96; z = H['ez'] + .012; ball((0, y + besar[1] * .45, z), besar, m, e, 4); [torus(besar[0] * (.62 + .13 * i), besar[1] * .26, m, e, (0, y + besar[1] * (.95 - .30 * i), z), 'Y', 32, 10, .9) for i in range(3)]; return e, y + besar[1], z
def ayu(loc=(0, 0, 0), rz=0, selendang=True, **k):
    n = orang('ayu', loc, rz, **k); H = n.m; e = empty('ikat'); torus(.014, .006, mat('karet_a', (.30, .20, .04), .7), e, (0, H['cy'] + H['b'] * 1.12, H['ez'] + .045), 'Y', 20, 8); _ikut_kepala(n, [e]); n.sl = Selendang(n, (.52, .33, .030), .60) if selendang else None; return n
def dinda(loc=(0, 0, 0), rz=0, selendang=True, **k):
    n = orang('dinda', loc, rz, **k); H = n.m; e = empty('bando'); m = mat('bando_m', (.17, .035, .045), .5); T_ = [(H['a'] * 1.13 * cos(a), H['cy'] - H['b'] * .12, H['ez'] + (H['top'] - H['ez']) * 1.10 * sin(a) + .004) for a in np.linspace(-.05, pi + .05, 26)]; [tube([(x, y + dy, z) for x, y, z in T_], .0042, m, e, 8) for dy in (-.004, .002, .008)]; _ikut_kepala(n, [e]); n.sl = Selendang(n, (.045, .22, .070), .54, .14) if selendang else None; return n
def bagas(loc=(0, 0, 0), rz=0, **k): n = orang('bagas', loc, rz, **k); n.sl = None; return n
def lastri(loc=(0, 0, 0), rz=0, **k):
    n = orang('lastri', loc, rz, **k); e, *_ = _konde(n, (.036, .026, .032), (.44, .43, .41), (.30, .29, .28)); _ikut_kepala(n, [e]); batik(n.o['bawahan'], (.34, .235, .13)); hias_emas(n, (.085, .070, .050), .8); telapak_hitam(n); n.sl = None; return n
def _penari(nm, loc, rz, pudar, **k):
    n = orang(nm, loc, rz, **k); H = n.m; e, y, z = _konde(n, (.072, .044, .058)); g = random.Random(3); mb = mat('kembang_' + nm, (.40, .27, .055) if pudar else (.60, .42, .04), .8, color2=(.17, .10, .030) if pudar else (.45, .28, .02), nscale=60); me_ = mat('emas_' + nm, (.36, .235, .070) if pudar else (.62, .42, .10), .38, metal=.7, color2=(.12, .085, .040) if pudar else (.50, .34, .08), nscale=30)
    for q in (-1, 1):
        for i in range(7): a = 2 * pi * i / 7; ball((q * .062 + .011 * cos(a), y - .030 + .004 * sin(a * 2), z + .034 + .011 * sin(a)), (.0085, .0055, .0085), mb, e, 2)
        ball((q * .062, y - .036, z + .034), (.006, .006, .006), me_, e, 2)
    for i in range(9): a = pi * (.14 + .72 * i / 8); p = (cos(a) * H['a'] * .98, H['cy'] + H['b'] * .40, H['ez'] + (H['top'] - H['ez']) * 1.06 * sin(a) ** .8); ball(p, (.0095, .006, .012), me_, e, 2)
    for i in range(3): a = pi * (.36 + .14 * i); p0 = Vector((cos(a) * H['a'] * .8, H['cy'] + H['b'] * .55, H['ez'] + (H['top'] - H['ez']) * .98)); p1 = p0 + Vector((cos(a) * .035, .010, .062)); tube([tuple(p0), tuple(p1)], .0013, me_, e, 6); [ball(tuple(p1 + Vector((.010 * cos(b), 0, .010 * sin(b)))), (.0055, .003, .0055), me_, e, 2) for b in np.arange(5) * 2 * pi / 5]
    [ball((q * H['a'] * 1.045, H['cy'] - .006, H['ez'] - .042), (.0055, .0055, .011), me_, e, 3) for q in (-1, 1)]; _ikut_kepala(n, [e]); hias_emas(n, (.27, .175, .055) if pudar else (.50, .34, .09)); batik(n.o['bawahan'], (.20, .125, .055) if pudar else (.36, .23, .10)); n.baju_beludru = 1; p = next(q for q in n.o['baju'].data.materials[0].node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); p.inputs['Sheen Weight'].default_value = .12
    for k_ in 'lr':   # gelang kaki berlonceng
        Bk = n.r.data.bones['foot_' + k_].head_local; g_ = empty('gelang'); R_ = .045 * n.S; c = Vector((Bk.x, Bk.y + .004, Bk.z - .008)); torus(R_, .0050, me_, g_, tuple(c), 'Z', 30, 8); [ball((c.x + (R_ + .006) * cos(a), c.y + (R_ + .006) * sin(a), c.z - .010), (.0082, .0082, .0092), me_, g_, 3) for a in np.arange(11) * 2 * pi / 11]; pasang(n, 'calf_' + k_, g_)
    n.sl = Selendang(n, (.42, .012, .016), .98, .24); return n
def ratih(loc=(0, 0, 0), rz=0, **k):
    """Arwah penari: bedak putih retak, mata terbuka lebar, senyum kaku. Panggil wajah_ratih(n) tiap frame."""
    n = _penari('ratih', loc, rz, True, **k); _sela(n.o['kulit'], (.36, .345, .31), lambda q, v: q.m('ADD', .80, 0.0)); cekung(n, (.060, .040, .040), .80, 1.0); retak(n); H = n.m; p = next(q for q in n.o['mata'].data.materials[0].node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); p.inputs['Base Color'].default_value = (.66, .65, .60, 1); p.inputs['Emission Color'].default_value = (.8, .82, .78, 1); p.inputs['Emission Strength'].default_value = .05
    o = n.o['kulit']; v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); my = v[(abs(v[:, 0]) < .02) & (abs(v[:, 2] - H['mz']) < .012)][:, 1].min() if len(v) else 0
    def f(q, vv): X = q.xyz(vv); a = q.m('ADD', q.m('POWER', q.m('DIVIDE', X[0], .027), 2), q.m('POWER', q.m('DIVIDE', q.m('SUBTRACT', X[2], H['mz']), .0092), 2)); return q.m('MULTIPLY', q.m('MULTIPLY', q.m('LESS_THAN', a, 1), q.m('LESS_THAN', X[1], float(my) + .022)), .85)
    _sela(o, (.16, .012, .014), f); return n
def wajah_ratih(n, k=1.0): n.ekspresi(senyum=.95 * k, kaget=.34 * k, kedip=0)
# ---------- TARI: satu fungsi untuk semua tokoh dan semua part
# arah badan: depan -y, kiri +x. Tiap tangan: (titik dari bahu, arah jari F, arah telapak N, pinch 0 lurus lentik .. 1 menjumput); ditulis untuk sisi KANAN (x negatif = keluar), dicermin untuk kiri.
_PS = [dict(dx=0, z=.075, put=0, dada=(6, 0, 0), kep=(12, 0, 0), r=((.10, -.27, -.33), (.50, -.45, .74), (.12, -.93, -.34), .15), l=((.06, -.30, -.27), (.45, -.45, .78), (.10, -.93, -.34), .15), pg=0),
       dict(dx=-.055, z=.090, put=-6, dada=(3, -5, -12), kep=(4, -13, -22), r=((-.40, -.17, -.05), (-.52, -.12, .85), (-.80, -.10, -.50), .0), l=((.10, -.25, -.36), (.62, -.45, .62), (.05, -.88, -.46), 1.0), pg=0),
       dict(dx=.045, z=.060, put=52, dada=(3, 4, 10), kep=(3, 9, 16), r=((-.24, -.30, .00), (-.05, -.45, .88), (.75, -.35, -.55), 1.0), l=((-.13, -.20, -.40), (-.45, -.62, .62), (-.35, -.62, -.70), .3), pg=1)]
def _cermin(p):
    q = dict(p); q['dx'] = -p['dx']; q['put'] = -p['put']; q['dada'] = (p['dada'][0], -p['dada'][1], -p['dada'][2]); q['kep'] = (p['kep'][0], -p['kep'][1], -p['kep'][2]); q['r'], q['l'] = p['l'], p['r']; q['pgl'] = p['pg']; q['pg'] = 0; return q
for _p in _PS: _p['pgl'] = 0
_URUT = _PS + [_cermin(p) for p in _PS]
def _campurp(a, b, q):
    c = lambda x, y: tuple(c(i, j) if hasattr(i, '__len__') else i + (j - i) * q for i, j in zip(x, y)); return {k: c(a[k], b[k]) if hasattr(a[k], '__len__') else a[k] + (b[k] - a[k]) * q for k in a}
def pose_tari(t, fase=0, tempo=1.0, kaku=0):
    u = t * tempo / 1.75 + fase; i = math.floor(u); f = u - i; q = ease((f - .5 * kaku * .6) / (1 - .5 * kaku * .6)) if kaku else ease(f); return _campurp(_URUT[i % 6], _URUT[(i + 1) % 6], q), u
def lentik(n, k, g):
    """Jari penari: g 0 = ngrayung (jari rapat melentik), 1 = ngithing (jempol bertemu jari tengah)."""
    a = lambda x, y: x + (y - x) * g; n.tekuk(k, 'index', a(-10, 4), a(-6, 14), a(-6, 8)); n.tekuk(k, 'middle', a(-9, 46), a(-6, 52), a(-6, 30)); n.tekuk(k, 'ring', a(-7, 14), a(-4, 20), a(-4, 12)); n.tekuk(k, 'pinky', a(-6, -4), a(-4, 8), a(-4, 6)); n.jempol(k, a(38, 46), a(10, 26))
_JK = dict(ayu=.105, dinda=.100, bagas=.125)
def _kaki(n, jalur, t, langkah, mulai=0):
    """Tempat kedua telapak: menapak di titik jalur(k * langkah), berpindah bergantian. Tanpa gerak jalur = diam menapak."""
    O = {}; w = _JK.get(n.n, .068) * n.r.scale.z
    for q, g, o in (('l', 1, 0), ('r', -1, 1)):
        u = t / langkah + mulai; k = math.floor((u - o) / 2); s = (u - o) / 2 - k; s = max(0, min(1, (s - .5) * 2)); e = s * s * (3 - 2 * s)
        def tp(j): T = (2 * j + o + 1 - mulai) * langkah; x, y, r = jalur(T); p = Vector((x, y, 0)) + rz_(r) @ Vector((g * w, .035 * n.r.scale.z, 0)); return p, r + g * .20
        (a, ra), (b, rb) = tp(k), tp(k + 1); d = (b - a).length; O[q] = (a.lerp(b, e), ra + ((rb - ra + pi) % (2 * pi) - pi) * e, 4 * s * (1 - s) * min(.045, .22 * d + .02 * abs(rb - ra)))
    return O
def nari(n, t, x=0, y=0, rz=0, fase=0, tempo=1.0, kuat=1.0, kaku=0, jalur=None, langkah=.62, putar=1.0, lantai=0, tangan='lr', geser=.045, condong=0, lemas=0):
    """Tari Jawa pelan. x, y, rz = tempat dan arah pusat; jalur(t) -> (x, y, rz) kalau berpindah. fase = beda pose antar tokoh; tokoh yang dirasuki memakai fase dan tempo yang SAMA dengan Ratih, kaku=1.
    tangan='l'/'r'/'' = tangan yang ikut menari (sisanya bebas ditimpa sesudahnya). lemas 0..1 = capek: tangan rendah, badan lunglai. kuat = besar gerak."""
    P_, u = pose_tari(t, fase, tempo, kaku); s = n.r.scale.z; J = jalur or (lambda q: (x, y, rz))
    def jj(q): p, uu = pose_tari(q, fase, tempo, kaku); a, b, c = J(q); v = rz_(c) @ Vector((geser * sin(uu * pi * .5 + .6), 0, 0)); return a + v.x, b + v.y, c + math.radians(p['put'] * putar * kuat)
    F = _kaki(n, jj, t, langkah / tempo ** .5); X = [sum(jj(t + o)[i] for o in (-.3, 0, .3)) / 3 for i in range(3)]; n.r.rotation_euler = (0, 0, X[2]); m_ = (F['l'][0] + F['r'][0]) / 2; ay = sin(u * pi)
    bx = P_['dx'] * kuat + .022 * ay; c = rz_(X[2]) @ Vector((bx, -.030, 0)); n.r.location = (m_.x + c.x * s, m_.y + c.y * s, n.z - n.gerak_lantai + lantai if hasattr(n, 'gerak_lantai') else n.z)
    lepas(n); n.r.location.z = lantai + n.m['sol'] * s; dd, kp = P_['dada'], P_['kep']; dn = (P_['z'] * (.75 + .25 * kuat) + .010 * (1 - cos(u * 2 * pi)) + .02 * lemas) * n.S; n.putar('pelvis', 5 + condong * .4, -bx * 60, 0); tw = n.bungkuk_tua * 8; n.putar('spine_01', dd[0] * .3 + tw * .5 + condong * .2 + 5 * lemas, dd[1] * .3 + bx * 45, dd[2] * .3 * kuat); n.putar('spine_02', dd[0] * .3 + tw * .5 + condong * .2 + 6 * lemas, dd[1] * .4, dd[2] * .35 * kuat); n.putar('spine_03', dd[0] * .2 - 3 + tw * .3 + condong * .2 + 5 * lemas, dd[1] * .3, dd[2] * .35 * kuat); n.kepala(z=kp[2] * kuat, x=kp[0] - 6 - tw * .8 + 10 * lemas - condong * .5, y=kp[1] * kuat + 3 * ay)
    W_ = PO._baca_W(n); PO._geser_panggul(n, (0, 0, -dn)); L = PO._letak_W(n, W_); H = {k: Vector(v) for k, v in n.gerak_siap['kepala'].items()}; Mi = n.r.matrix_basis.inverted()
    for q, g in (('l', 1), ('r', -1)):
        p, r, li = F[q]; a = Mi @ Vector((p.x, p.y, 0)); a.z = H['foot_' + q].z + li / s; yk = r - X[2]; fk = _QZ(math.degrees(yk)); o = L['thigh_' + q]; d1, d2 = H['calf_' + q] - H['thigh_' + q], H['foot_' + q] - H['calf_' + q]; l1, l2 = d1.length, d2.length; v = a - o; e = min(v.length, (l1 + l2) * .9985); v = v.normalized(); A = (l1 * l1 - l2 * l2 + e * e) / (2 * e); h = math.sqrt(max(1e-8, l1 * l1 - A * A)); pl = fk @ Vector((.12 * g, -1, 0)); pl = (pl - v * v.dot(pl)).normalized(); el = v * A + pl * h; hn = v.cross(pl); hr = Vector((-1, 0, 0)); W_['thigh_' + q] = (_bingkai(el, hn) @ _bingkai(d1, hr).inverted()).to_quaternion(); W_['calf_' + q] = (_bingkai(v * e - el, hn) @ _bingkai(d2, hr).inverted()).to_quaternion(); W_['foot_' + q] = fk @ _QX(-li * 260); W_['ball_' + q] = fk @ _QX(li * 60)
    PO._tulis_W(n, W_); upd(); n.pegang_ = {}; ya = X[2] + math.radians((dd[2] * kuat)); R = rz_(ya)
    for q, g in (('r', 1), ('l', -1)):
        if q not in tangan: continue
        p, f_, N_, pc = P_[q]; mr = lambda v: Vector((v[0] * g, v[1], v[2])); b = titik(n, 'upperarm_' + q, False); k = s * n.S / .9; p = Vector(p); p.z -= .16 * min(1, lemas); p.x *= (.55 + .45 * kuat); osc = Vector((.012 * sin(u * 5 + g), 0, .014 * sin(u * 4.2 + g))); n.letak(q, b + R @ mr(p + osc) * k, R @ mr(f_), R @ mr(N_), siku=R @ mr((-.85, .25, -.55 + .4 * (p.z > -.15)))); lentik(n, q, pc); n.pegang_[q] = P_['pg' if q == 'r' else 'pgl']
    return P_
def selesai(n, t, angin=.15, pegang=None):
    """Panggil terakhir tiap frame: selendang + rambut."""
    n.sl and n.sl.ikut(t, getattr(n, 'pegang_', {}) if pegang is None else pegang); n.rambut(t, angin)
# ---------- gamelan
class Gamelan:
    """Satu set di panggung rendah. main(t, periode, kuat): semua pemukul mengetuk sendiri; diam(t); jatuh(t, t0)."""
    POLA = (0, 2, 4, 1, 3, 5, 2, 4, 1, 0, 3, 5, 4, 2, 1, 3)
    def __init__(s, z=.18):
        s.z = z; K = Rakit(empty('gamelan')); ky = bahan('kayu', (.105, .040, .022)); k2 = bahan('kayu', (.150, .085, .030)); s.pr = pr = mat('perunggu', (.66, .40, .115), .24, metal=.55, color2=(.50, .29, .075), nscale=9, coat=.3); s.P = []; s.alat = []
        def saron(x, y, n, lb=.075, pj=.24, h=.24):
            w = n * lb + .10; [K.k(ky, x, y + q * (pj * .42), z + h * .5, w, .035, h) for q in (-1, 1)]; [K.k(ky, x + q * (w / 2 - .018), y, z + h * .46, .036, pj * .86, h * .92) for q in (-1, 1)]; K.k(k2, x, y - pj * .44, z + h * .60, w * .72, .012, h * .26); K.k(ky, x, y, z + .03, w + .06, pj + .06, .06); b = []
            for i in range(n): xx = x + (i - (n - 1) / 2) * lb; l_ = pj * (1.18 - .035 * i); K.i(pr, (xx, y, z + h + .020), (lb * .84, l_, .022), .45, .16, 24); b.append((xx, y, z + h + .036))
            return b
        def bonang(x, y, n=5):
            K.k(ky, x, y, z + .20, n * .17 + .10, .44, .05); [K.k(ky, x + a * (n * .085 + .01), y + b * .18, z + .10, .05, .05, .20) for a in (-1, 1) for b in (-1, 1)]; o = []
            for j in (-1, 1):
                for i in range(n): xx = x + (i - (n - 1) / 2) * .17; K.b(pr, [(.052, 0), (.072, .015), (.076, .075), (.060, .100), (.022, .108), (.021, .122), (.012, .130), (.001, .131)], (xx, y + j * .10, z + .225), 22); o.append((xx, y + j * .10, z + .356))
            return o
        a = saron(-2.55, 6.72, 7); s._pemukul(a, 0); a = saron(-1.45, 6.70, 7, .085, .27, .26); s._pemukul(a, 3); a = bonang(-.10, 6.86); s._pemukul(a[:5], 1); s._pemukul(a[5:], 6, sisi=1); a = saron(1.20, 6.70, 6, .10, .30, .30); s._pemukul(a, 5)
        kd_ = bahan('kayu', (.13, .055, .028)); [K.b(kd_, [(.115, -.33), (.150, -.10), (.158, .06), (.140, .33)], (-2.3, 7.45, z + .36), 26, 'X'), K.b(bahan('kain', (.42, .34, .22)), [(.001, .331), (.139, .331)], (-2.3, 7.45, z + .36), 26, 'X'), K.b(bahan('kain', (.42, .34, .22)), [(.115, -.331), (.001, -.331)], (-2.3, 7.45, z + .36), 26, 'X')]; [K.p(bahan('kayu', (.32, .22, .12)), [(-2.3 - .33, 7.45 + .118 * cos(b), z + .36 + .118 * sin(b)), (-2.3, 7.45 + .160 * cos(b + .15), z + .36 + .160 * sin(b + .15)), (-2.3 + .33, 7.45 + .142 * cos(b + .3), z + .36 + .142 * sin(b + .3))], .0035, n=5) for b in np.arange(14) * 2 * pi / 14]; [K.k(ky, -2.3 + q * .20, 7.45, z + .11, .05, .30, .22) for q in (-1, 1)]; saron(-.95, 7.42, 6, .10, .30, .34); saron(.55, 7.45, 7)
        [o.__setitem__('tempel', 1) for o in K.jadi('gamelan')]
        # rangka gong KOSONG
        gx, gy = 2.45, 7.15; K = Rakit(empty('rangka_gong')); H = 1.72; [K.k(ky, gx + q * .78, gy, z + H / 2, .11, .11, H) for q in (-1, 1)]; [K.k(ky, gx + q * .78, gy, z + .05, .20, .62, .10) for q in (-1, 1)]; K.k(ky, gx, gy, z + H + .05, 1.96, .13, .13); K.i(k2, (gx, gy, z + H + .17), (1.10, .07, .20), 1, .8, 30); [K.o(k2, (gx + q * .98, gy, z + H + .10), (.07, .06, .10)) for q in (-1, 1)]; [K.o(k2, (gx + q * .78, gy, z + .95), (.075, .075, .05)) for q in (-1, 1)]; K.k(ky, gx, gy, z + .16, 1.50, .06, .08); [o.__setitem__('tempel', 1) for o in K.jadi('rangka_gong')]; s.tali = []; tl_ = bahan('kain', (.34, .26, .15)); s.gong = (gx, gy, z + 1.02)
        for q in (-1, 1): e = empty('tali', (gx + q * .30, gy, z + H)); tube([(0, 0, 0), (0, 0, -.34)], .010, tl_, e, 8); torus(.036, .0085, tl_, e, (0, 0, -.375), 'Y', 20, 8); tube([(0, 0, -.40), (.006, 0, -.47)], .006, tl_, e, 6, [1, .4]); e['tempel'] = 1; [c.__setitem__('tempel', 1) for c in e.children]; s.tali.append(e)
    def _pemukul(s, b, off, sisi=0):
        e = empty('pemukul'); ky = mat('gagang_t', (.30, .19, .09), .5, color2=(.20, .12, .06), nscale=30); tube([(0, -.02, 0), (0, -.27, .035)], .0085, ky, e, 10); m = mat('kepala_t', (.20, .095, .040), .5); o = tube([(-.048, 0, 0), (.048, 0, 0)], .023, m, e, 18); [ball((q * .048, 0, 0), (.006, .0228, .0228), m, e, 3) for q in (-1, 1)]; [c.__setitem__('tempel', 1) for c in e.children]; s.P.append((e, b, off))
    def main(s, t, periode=.62, kuat=1.0, goyang=1.0):
        for e, b, off in s.P:
            u = t / periode + off * .37; i = math.floor(u); f = u - i; n = len(b); p = Vector(b[s.POLA[(i + off) % 16] % n]).lerp(Vector(b[s.POLA[(i + 1 + off) % 16] % n]), ease((f - .25) / .6)); h = (abs(sin(pi * f)) ** .8) * .115 * kuat; e.location = p + Vector((0, 0, .026 + h)); e.rotation_euler = (-.10 - h * 3.6, 0, 0)
        s.goyang(t, goyang)
    def diam(s, t=0, goyang=.5):
        for e, b, off in s.P: p = Vector(b[len(b) // 2]); e.location = p + Vector((.02, 0, .023)); e.rotation_euler = (0, 0, .5)
        s.goyang(t, goyang)
    def jatuh(s, t, t0=.6, periode=.62, guling=None):
        """Pemukul berhenti di udara lalu jatuh bersamaan ke lantai depan panggung."""
        s.main(min(t, t0), periode); q = max(0, t - t0)
        if q > 0:
            for i, (e, b, off) in enumerate(s.P): p = Vector(e.location); T = .42; k = min(1, q / T); to = Vector((p.x + .10 * (i - 2.5), 5.86 - .10 * (i % 3), .024)); l = p.lerp(to, k); l.z = p.z + (.45 * 4 * k * (1 - k)) * .5 + (.024 - p.z) * k * k; bn = max(0, q - T); l.z += .05 * max(0, sin(min(pi, bn * 11))); e.location = l; e.rotation_euler = (k * 2 * pi * (1 if i % 2 else -1), 0, k * (1.2 + i))
        s.goyang(t)
    def goyang(s, t, k=1.0): [setattr(e, 'rotation_euler', (0, k * .11 * sin(t * 1.55 + i * .5), 0)) for i, e in enumerate(s.tali)]
# ---------- tempat A
TIANG = [(-1.95, 2.55), (1.95, 2.55), (-1.95, 5.35), (1.95, 5.35)]
class Sanggar:
    """tanpa: sisi yang dibuka untuk kamera ('depan' bawaan, 'plafon', 'kiri', 'kanan'). hari 'malam' | 'pagi'. lampu 0..1. pintu = derajat bukaan pintu kamar."""
    def __init__(s, hari='malam', lampu=1.0, tanpa=('depan',), pintu=0, isian=1.0, gamelan=True, tiang=(0, 1, 2, 3), dalam=True):
        pg = hari == 'pagi'; s.R = R = P_R.Ruang(8, 8, 3.5, dinding='papan', warna=(.155, .098, .058), lantai='papan', warna_lantai=(.150, .082, .042), plafon='papan', warna_kayu=(.080, .045, .026), pintu=[dict(di='kiri', pos=3.6, gaya='panel', warna=(.095, .052, .030), ukuran=(.88, 2.05), ayun='luar', gelap=False), dict(di='depan', pos=0, gaya='panel', warna=(.095, .052, .030), ukuran=(1.10, 2.10), ayun='luar')], jendela=[dict(di=d_, pos=x_, gaya='krepyak', warna=(.080, .045, .026), ukuran=(1.0, 1.25), cahaya=None) for d_, x_ in (('depan', -2.5), ('depan', 2.5))] + [dict(di='kanan', pos=y, gaya='krepyak', warna=(.080, .045, .026), ukuran=(1.0, 1.25), cahaya=None) for y in (2.2, 5.0)], lampu=None, isian=.75 * isian, hari='sore' if False else 'malam', tanpa=tanpa); s.p = R.pintu[0] if R.pintu else None; s.p and s.p.buka(pintu)
        for o in bpy.context.scene.objects:   # lantai mengilap karena sering dipakai
            if o.type == 'MESH' and 'lantai' in o.name and o.data.materials:
                for nd in o.data.materials[0].node_tree.nodes:
                    if nd.type == 'BSDF_PRINCIPLED': nd.inputs['Roughness'].default_value = .30; nd.inputs['Coat Weight'].default_value = .25; nd.inputs['Coat Roughness'].default_value = .18
        K = Rakit(empty('sanggar')); kt = bahan('kayu', (.098, .050, .027)); bt = bahan('tembok', (.12, .115, .105)); s.tiang = []
        for i in tiang: x, y = TIANG[i]; K.k(kt, x, y, 1.75, .17, .17, 3.5, bv=.012); K.k(bt, x, y, .07, .30, .30, .14, bv=.02); K.k(kt, x, y, 3.18, .60, .12, .12); K.k(kt, x, y, 3.18, .12, .60, .12)
        if 'plafon' not in tanpa: [K.k(kt, 0, y, 3.36, 4.3, .14, .20) for y in (2.55, 5.35)]; [K.k(kt, x, 3.95, 3.36, .14, 3.0, .20) for x in (-1.95, 1.95)]
        K.k(kt, -.10, 7.12, .09, 6.9, 1.56, .18, bv=.01); K.k(bahan('kayu', (.17, .085, .030)), -.10, 6.335, .09, 6.94, .02, .10); K.jadi('sanggar'); s.G = Gamelan() if gamelan else None; s.l = None
        if 'plafon' not in tanpa: s.lp = P.lampu(0, 3.95, 3.5, gaya='gantung', kuat=1.45 * lampu, cahaya=KG, panjang=.95)
        else: light('POINT', (0, 3.95, 2.4), 95 * lampu, KG, .10, gl=False)
        if pg: s.fj = light('AREA', (3.4, .4, 2.8), 330, (.55, .74, .95), 2.2, target=(-.6, 4.8, .4), gl=False); light('AREA', (-1.5, -.5, 2.6), 90, (.62, .78, .95), 2.4, target=(0, 4.5, .8), gl=False)
        else: light('AREA', (3.7, 1.0, 3.0), 62 * isian, BH, 1.8, target=(-.8, 5.2, .4), gl=False); light('AREA', (-3.4, 7.7, 2.9), 34 * isian, BH, 1.2, target=(.4, 4.0, .8), gl=False); light('AREA', (.2, 5.0, 2.9), 42 * isian, KG, 1.8, target=(.2, 7.2, .4), gl=False)
        dalam and s.p and pintu and s._kamar()
    def _kamar(s): balok_([(-6.3, 3.6, 1.35, .05, 3.4, 2.7), (-5.2, 1.9, 1.35, 2.2, .05, 2.7), (-5.2, 5.3, 1.35, 2.2, .05, 2.7), (-5.2, 3.6, -.03, 2.2, 3.4, .05)], bahan('kayu', (.10, .062, .038)), 'kamar_l')
# ---------- tempat B
class KamarT:
    """Kamar tamu x -1.8..1.8, y 0..3.6. Dua kasur lantai (kepala +y), jendela di belakang, teplok di meja kecil, pintu ke sanggar di dinding kanan y .8. lastri=True: kamar Mbah Lastri (dipan, lemari)."""
    def __init__(s, lastri_=False, tanpa=('depan',), hari='malam', isian=1.0, pintu=0):
        s.R = P_R.Ruang(3.6, 3.6, 2.6, dinding='papan', warna=(.165, .108, .066), lantai='papan', warna_lantai=(.125, .070, .038), plafon='papan', warna_kayu=(.080, .045, .026), pintu=[dict(di='kanan', pos=.85, gaya='panel', warna=(.095, .052, .030), ukuran=(.82, 2.0), ayun='luar')], jendela=[dict(di='belakang', pos=.0 if not lastri_ else -.9, gaya='kotak', ukuran=(.80, .95), sengkang=1.15, warna=(.080, .045, .026), cahaya='siang' if hari == 'siang' else 'malam')], lampu=None, isian=.9 * isian, hari='malam', tanpa=tanpa); s.p = s.R.pintu[0] if s.R.pintu else None; s.p and pintu and s.p.buka(pintu); sg = hari == 'siang'; sg and (light('AREA', (0 if not lastri_ else -.9, 3.3, 2.0), 46 * isian, PG, .8, target=(.2, 1.6, .3), gl=False), light('AREA', (0, .4, 2.4), 20 * isian, PG, 1.4, target=(0, 2.4, .4), gl=False))
        if lastri_: s.ks = P.kasur(.78, 2.42, 0, 0, gaya='dipan', ukuran=(1.10, 2.0, .44), sprei=(.24, .20, .14), jumlah_bantal=1); s.mj = P.meja(-.12, 3.22, 0, 0, gaya='nakas', warna=(.12, .065, .035)); P.lemari(-1.50, 1.5, 0, 90, gaya='kayu', warna=(.105, .056, .030), ukuran=(.9, .45, 1.7)); s.tp = Vector((-.12, 3.18, s.mj.atas)); s.z = s.ks.ukuran[2] if hasattr(s.ks, 'ukuran') else .44
        else: s.k1 = P.kasur(-1.02, 2.45, 0, 0, gaya='lantai', ukuran=(.95, 1.95, .16), sprei=(.20, .24, .26), jumlah_bantal=1); s.k2 = P.kasur(.98, 2.45, 0, 0, gaya='lantai', ukuran=(.95, 1.95, .16), sprei=(.26, .20, .16), jumlah_bantal=1); s.mj = P.meja(0, 3.28, 0, 0, gaya='nakas', warna=(.12, .065, .035), ukuran=(.42, .36, .46)); s.tp = Vector((0, 3.24, s.mj.atas))
        s.T = P.lampu(s.tp.x, s.tp.y, s.tp.z, gaya='lentera', kuat=.55); light('AREA', (.0, 3.3, 2.2), 15 * isian, BH, .8, target=(.1, 1.9, .3), gl=False); light('AREA', (-.6, .3, 2.4), 13 * isian, KG, 1.0, target=(0, 2.3, .4), gl=False); light('AREA', (1.2, .3, 2.2), 8 * isian, BH, 1.0, target=(-.2, 2.3, .5), gl=False)
    def api(s, t): s.T.api(t) if hasattr(s.T, 'api') else None
# ---------- tempat C
def _pepohonan(T, seed=4, tinggi=(6.5, 7.5, 6)):
    a = [P.pohon(*T[0], gaya='rindang', seed=seed, tinggi=tinggi[0]), P.pohon(*T[1], gaya='beringin', seed=seed + 1, tinggi=tinggi[1]), P.pohon(*T[2], gaya='rindang', seed=seed + 2, tinggi=tinggi[2])]; g = random.Random(seed); [P_salin(a[i % 3], x, y, g.uniform(0, 360), g.uniform(.8, 1.3)) for i, (x, y) in enumerate(T[3:])]; return a
def P_salin(b, x, y, r=0, k=1): return PR.salin(b, x, y, 0, r, k)
class Depan:
    """Muka sanggar menghadap -Y di y = 9 (x -4.6..4.6), lantai naik .32, teras y 7.4..9, pintu utama x 0. Halaman tanah, hutan di belakang. hari 'malam' | 'siang'."""
    def __init__(s, hari='malam', buka=0, lampu=1.0, kuat=1.0, seed=5):
        ml = hari == 'malam'; suasana(hari); s.bl = TP._bulan(hari, (0, 6, 0)); s.bl.data.energy *= 1.0 * kuat if ml else .45; TP._tanah(-18, 18, -9, 30, rumput=2200, bersih=lambda x, y: (abs(x) < 1.0 + .3 * sin(y) and y < 8) or (abs(x) < 5 and y > 7.2), benih=seed, dekat=12); K = Rakit(empty('muka')); kt, k2, pn = bahan('kayu', (.098, .050, .027)), bahan('kayu', (.075, .040, .022)), bahan('kayu', (.150, .095, .056)); z = .32; y0 = 9.0; H = 2.7
        K.k(bahan('kayu', (.120, .066, .036)), 0, y0 - .8, z / 2, 9.4, 1.7, z); [K.k(k2, x, y0 + .05, z + H / 2, .02, .012, H) for x in ()]; X = [(-4.6, -.55), (.55, 4.6)]
        for a, b in X: n_ = int((b - a) / .19); [K.k(pn, a + (i + .5) * (b - a) / n_, y0 + .05, z + H / 2, (b - a) / n_ - .008, .05, H, bv=.004) for i in range(n_)]
        K.k(pn, 0, y0 + .05, z + H - .30, 1.1, .05, .62); K.k(k2, 0, y0 + 3.5, z + H / 2, 9.2, .06, H); [K.k(kt, x, y0 - 1.5, z + 1.32, .14, .14, 2.64) for x in (-4.4, -1.5, 1.5, 4.4)]; K.k(kt, 0, y0 - 1.5, z + 2.66, 9.2, .13, .16); [K.k(kt, 0, y0 - 1.75 - .30 * i, .22 - .11 * i, 1.7, .32, .11) for i in range(2)]; K.k(kt, 0, y0 - .02, z + .5, 9.2, .03, .05); [K.k(kt, x, y0 - 1.5, z + .55, 2.86, .05, .06) for x in (-2.95, 2.95)]; [K.k(kt, x * 1.0, y0 - 1.5, z + .28, .04, .04, .56) for x in np.r_[np.arange(-4.2, -1.6, .26), np.arange(1.7, 4.3, .26)]]
        g = bahan('tembikar', (.085, .050, .040), ('garis', (.045, .028, .024), .20)); T_ = [(-5.4, y0 - 2.3, 2.72), (5.4, y0 - 2.3, 2.72), (3.6, y0 + 1.2, 4.0), (-3.6, y0 + 1.2, 4.0), (2.0, y0 + 2.6, 6.0), (-2.0, y0 + 2.6, 6.0), (5.4, y0 + 8.4, 2.72), (-5.4, y0 + 8.4, 2.72), (3.6, y0 + 5.0, 4.0), (-3.6, y0 + 5.0, 4.0), (2.0, y0 + 3.6, 6.0), (-2.0, y0 + 3.6, 6.0)]; K.m(g, T_, [[0, 1, 2, 3], [3, 2, 4, 5], [1, 6, 8, 2], [7, 0, 3, 9], [2, 8, 10, 4], [9, 3, 5, 11], [5, 4, 10, 11]]); K.p(kt, [(-2.05, y0 + 3.1, 6.05), (2.05, y0 + 3.1, 6.05)], .08); K.jadi('muka'); s.p = P.pintu(0, y0 + .05, z, 0, gaya='panel', warna=(.095, .052, .030), ukuran=(1.06, 2.08), ayun='dalam', buka=buka); s.z = z; s.y0 = y0
        s.j = [P.jendela(x, y0 + .05, z, 0, gaya='krepyak', warna=(.075, .040, .022), ukuran=(1.0, 1.15)) for x in (-2.7, 2.7)]; s.lt = P.lampu(1.05, y0 - .75, z + 2.5, gaya='bohlam', kuat=(.85 if ml else .1) * lampu, cahaya=KG, panjang=.30); balok_([(0, y0 + 1.5, 1.4, 9, .04, 2.6)], mat('gelap_d', (.030, .020, .013), .9)); ml and light('AREA', (0, y0 + .9, 2.0), 16 * lampu, KG, .8, target=(0, y0 - 1, .8), gl=False)
        s.a = _pepohonan([(-7.2, 11, 0), (7.6, 12.5, 0), (-6.8, 6.0, 0), (7.4, 7.0), (-9.5, 8.5), (10.5, 9.5), (-4.2, 19), (0, 20), (4.6, 19), (-9, 15), (9.4, 16), (-12, 12), (13, 13), (-8.6, 2.2), (8.8, 2.8), (12, 4), (-12, 5)], seed)
        if ml: light('AREA', (-5.5, 1.5, 6.0), 330 * kuat, BH, 2.4, target=(0, 7.5, 1.2), gl=False); light('AREA', (6, 15.5, 6.5), 260 * kuat, BU, 2.0, target=(1, 10, 3.6), gl=False)
    def angin(s, t, k=1.0): [a.angin(t, k) for a in s.a]
class Jalan_:
    """Jalan sempit pinggir hutan: mobil x 0, y 2.2 menghadap +y, longsor menutup jalan di y 7..11. hari 'malam' | 'siang'."""
    def __init__(s, hari='malam', mobil=True, lampu=1.0, seed=9):
        ml = hari == 'malam'; suasana(hari); s.bl = TP._bulan(hari, (0, 5, 0)); s.bl.data.energy *= .9 if ml else .42; TP._tanah(-18, 18, -9, 30, z=-.02, rumput=3600, bersih=lambda x, y: abs(x) < 1.75, benih=seed, dekat=14); Y = np.linspace(-9, 14, 40); m = bahan('tembok', (.060, .060, .060), rough=.85, bump=.7, bscale=24); mesh('jalan', [(u, y, .002 - .012 * (abs(u) / 1.6) ** 2) for y in Y for u in np.linspace(-1.6, 1.6, 8)], [(i * 8 + j, i * 8 + j + 1, (i + 1) * 8 + j + 1, (i + 1) * 8 + j) for i in range(39) for j in range(7)], m)
        g = np.random.default_rng(seed); U, V = np.meshgrid(np.linspace(-6, 7, 70), np.linspace(5.4, 13, 60), indexing='ij'); Z = 2.35 * np.exp(-((V - 9.6) / 2.1) ** 2) * (1 / (1 + np.exp(-(U + 3.4) * 1.4))) * (.72 + .11 * np.clip(U, -3, 6)) ; 
        for f, a in ((1.1, .22), (2.3, .12), (4.7, .06)): p = g.uniform(0, 6, 4); Z += a * np.sin(U * f + p[0]) * np.sin(V * f * 1.2 + p[1]) * np.clip(Z, 0, 1)
        s.tl = lambda x, y: float(Z[np.argmin(abs(U[:, 0] - x)), np.argmin(abs(V[0] - y))]) - .06; mt = mat('longsor', (.115, .062, .034), .95, color2=(.070, .038, .022), nscale=2.2, bump=1.0, bscale=7); o = mesh('longsor', np.stack([U, V, Z - .06], -1).reshape(-1, 3), [(i * 60 + j, (i + 1) * 60 + j, (i + 1) * 60 + j + 1, i * 60 + j + 1) for i in range(69) for j in range(59)], mt); r = random.Random(3); b0 = None
        for i in range(16): x, y = r.uniform(-2.6, 4.5), r.uniform(6.7, 10.2); PR.batu(x, y, max(0, s.tl(x, y)) - .05, r.uniform(0, 360), ukuran=r.uniform(.18, .62), warna=(.12, .10, .08), seed=i)
        K = Rakit(empty('tumbang')); kl = bahan('kulit', (.095, .065, .042)); K.p(kl, [(-2.8, 7.4, .35), (-.4, 8.1, 1.15), (2.6, 8.9, 2.0)], .16, .09, 12); [K.p(kl, [(a, b, c), (a + d, b - .3, c + .55), (a + d * 1.7, b - .5, c + 1.0)], .045, .012, 7) for a, b, c, d in ((.6, 8.35, 1.42, .4), (1.6, 8.6, 1.70, -.35), (2.4, 8.8, 1.95, .5))]; K.jadi('tumbang'); s.m = PR.mobil(0, 2.2, 0, 180, warna=(.20, .035, .030), gaya='keluarga', lampu=(1.0 if ml else 0) * lampu) if mobil else None
        s.a = _pepohonan([(-4.6, 7, 0), (5.6, 5.0, 0), (-5.2, 2.0, 0), (4.8, 1.0), (-6.4, 11), (7.0, 13), (-3.6, 14), (1.5, 15.5), (5, 16), (-8, 5), (9, 8), (-8.5, 9), (9.5, 3), (-6, 16), (-10, 13), (5.2, -3), (-5.4, -3)], seed)
        if ml: light('AREA', (-4.5, .0, 6.0), 330, BH, 2.2, target=(0, 6.5, .8), gl=False); light('AREA', (3.0, 12.5, 6.0), 260, BU, 2.0, target=(0, 7.5, 1.0), gl=False)
    def angin(s, t, k=1.0): [a.angin(t, k) for a in s.a]
class Lembah:
    """Tepi halaman sanggar di malam hari, desa kecil berlampu jauh di lembah (y 40..75, z -13). lampu(i, k) mengatur satu rumah."""
    def __init__(s, seed=4):
        suasana('malam', .0045); s.bl = TP._bulan('malam', (0, 6, 0)); s.bl.data.energy *= .6; TP._tanah(-14, 14, -6, 7.5, rumput=2600, benih=seed, dekat=7.5); g = random.Random(seed); f = lambda A, C: -13 + 9.5 * np.clip((A.__abs__() - 16) / 40, 0, 1) ** 1.3 * 1.1 + 5 * np.clip((C - 70) / 60, 0, 1.4) ** 1.2 + 1.1 * np.sin(A * .13 + 1) * np.sin(C * .11) - 0 * C; Z = lambda A, C: np.where(C < 26, -13 + 12.6 * np.clip((26 - C) / 19, 0, 1) ** 1.4, f(A, C)); TP._bidang('lembah', -70, 70, 7.2, 150, 110, 110, Z, bahan('tembok', (.030, .046, .026), rough=1, bump=.5, bscale=1.2)); K = Rakit(empty('desa')); dg = bahan('tembok', (.060, .050, .040)); at = bahan('tembok', (.040, .026, .022)); s.L = []
        for i in range(17):
            x, y = g.uniform(-15, 13), g.uniform(38, 66); z = float(Z(np.array(x), np.array(y))); w = g.uniform(2.6, 3.8); K.k(dg, x, y, z + 1.1, w, 2.8, 2.4); K.m(at, [(x - w * .62, y - 1.9, z + 2.2), (x + w * .62, y - 1.9, z + 2.2), (x + w * .4, y, z + 3.6), (x - w * .4, y, z + 3.6), (x + w * .62, y + 1.9, z + 2.2), (x - w * .62, y + 1.9, z + 2.2)], [[0, 1, 2, 3], [3, 2, 4, 5], [1, 4, 2], [5, 0, 3]]); m = mat(f'jdl_{i}', (1, .66, .30), .5, emit=(1, .60, .24), power=9, fog=False); [box((x + q * w * .24, y - 1.42, z + 1.25), (.62, .03, .70), m) for q in (-1, 1)]; o = ball((x, y - 2.6, z + 2.1), (.16, .16, .16), m, None, 2); light('POINT', (x, y - 2.6, z + 1.9), 130, KG, .3, gl=False); s.L.append(m)
        K.jadi('desa'); light('AREA', (-14, 34, 34), 60000, (.46, .62, 1), 22, target=(0, 52, -12), gl=False); s.a = _pepohonan([(-3.9, 6.0, 0), (4.6, 7.2, 0), (-6.2, 4.6, 0), (7.4, 5.0)], seed, (5.6, 6.6, 6)); t = P.pohon(-9, 34, gaya='rindang', seed=8, tinggi=5); t.e.location.z = -13; [PR.salin(t, x, y, float(Z(np.array(x), np.array(y))) - .1, g.uniform(0, 360), g.uniform(.8, 1.5)) for x, y in ((g.uniform(-26, 24), g.uniform(30, 78)) for _ in range(60))]
    def lampu(s, i, k): terang(s.L[i], 9 * k)
    def angin(s, t, k=1.0): [a.angin(t, k) for a in s.a]
