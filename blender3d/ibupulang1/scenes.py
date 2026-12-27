"""Ibu Pulang Part 1. Rumah desa: ruang tamu (x -3..1, y 0..4), kamar (x 1..4, y 0..3), pintu depan x -1, jendela kamar x 2..3.1 di dinding y=0. Halaman di y<0, pagar bambu y=-6.
Mesin, tangan, dan alat dari menit5v2. Pocong menghadap jendela kamar. Narasi = suara di atas gambar: mulut Laras hanya bergerak di s11a dan s13a."""
import os, sys, math, json, random, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _muat(nama, set_):
    if nama not in sys.modules: sp = importlib.util.spec_from_file_location(nama, f'{B}/{set_}/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules[nama] = m_; sp.loader.exec_module(m_)
    return sys.modules[nama]
V5 = _muat('menit_v5', 'menit5v2'); from menit_v5 import *; M = V5.M; MU = _muat('musola', 'mushola'); DI = os.path.join(B, 'ibupulang1'); TI = DI + '/tokoh.blend'; muat(DI)
import kit, bpy, numpy as np; from kit import *; from alat import *; from manusia import Manusia; from mathutils import Vector, Matrix; from mathutils.bvhtree import BVHTree
from pose import gerak, jalan, duduk_di, duduk_tepi, lepas; from prop import kabut_bahan
pi, sin, cos = math.pi, math.sin, math.cos; KN = (1, .70, .36); BR = (.62, .80, .95); BU = (.46, .64, 1); balok, bidang, suasana = M.balok, M.bidang, M.suasana
PC = Vector((1.9, -6.65, 0)); JD = Vector((2.55, 0, 1.4)); RP = math.atan2(JD.x - PC.x, -(JD.y - PC.y))      # pocong menghadap jendela
def bh():
    m = M.bahan(); m.update(dd=mat('dinding_desa', (.225, .250, .215), .88, color2=(.140, .165, .140), nscale=1.4, bump=.3, bscale=20), pn=mat('papan_dinding', (.115, .078, .046), .7, color2=(.066, .045, .029), nscale=4, stretch=(5, 5, .6), bump=.4, bscale=24), pf=mat('papan_plafon', (.120, .092, .062), .8, color2=(.075, .058, .040), nscale=3, stretch=(.6, 5, 5), bump=.35, bscale=22), kj=mat('kayu_jati', (.200, .108, .052), .5, color2=(.115, .062, .031), nscale=4, stretch=(4, 4, .8), bump=.3, bscale=26, coat=.2), gr=mat('besi_grendel', (.42, .43, .44), .35, metal=.7, bump=.1, bscale=60), bm=mat('bambu_p', (.250, .195, .100), .7, color2=(.130, .105, .060), nscale=5, stretch=(4, 4, .6), bump=.35, bscale=30), gt=mat('genteng_d', (.120, .062, .042), .85, color2=(.050, .040, .034), nscale=3, bump=.5, bscale=14)); return m
def malam_r(): suasana(.0035, (.006, .012, .014), (.012, .020, .036))
def tekstur(nm, f, k=.10):
    m = mat(nm, (.3, .3, .3), .25, coat=.5); nt = m.node_tree; p = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    if os.path.exists(f): t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f); nt.links.new(t.outputs[0], p.inputs['Base Color']); nt.links.new(t.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = k
    return m
class Rumah:
    def __init__(s, tanpa=(), pintu=0, tamu=1.0, kamar=1.0, luar=False, celah=(0, 0), kasur=True, isi_=True, grendel=2):
        m = s.m = bh(); s.luar_ = luar; W = dict(depan_t=[(-2.225, -.05, 1.3, 1.55, .1, 2.6), (.20, -.05, 1.3, 1.50, .1, 2.6), (-1.0, -.05, 2.325, .9, .1, .55)], depan_k=[(1.475, -.05, 1.3, 1.05, .1, 2.6), (3.6, -.05, 1.3, 1.0, .1, 2.6), (2.55, -.05, .46, 1.1, .1, .92), (2.55, -.05, 2.275, 1.1, .1, .65)], kiri=[(-3.05, 2, 1.3, .1, 4.2, 2.6)], belakang_t=[(-1.0, 4.05, 1.3, 4.1, .1, 2.6)], sekat=[(1.0, .85, 1.3, .1, 1.70, 2.6), (1.0, 3.275, 1.3, .1, 1.45, 2.6), (1.0, 2.125, 2.325, .1, .85, .55)], kanan=[(4.05, 1.5, 1.3, .1, 3.2, 2.6)], belakang_k=[(2.55, 3.05, 1.3, 3.0, .1, 2.6)])
        for k, L in W.items():
            if k not in tanpa: balok(L, m['dd'], None, 'dinding_' + k)
        if not {'plafon'} & set(tanpa): balok([(-1, 2, 2.63, 4.1, 4.1, .05), (2.55, 1.5, 2.63, 3.1, 3.1, .05)], m['pf'], None, 'plafon'); balok([(x, 2, 2.585, .07, 4, .05) for x in (-2.3, -1.0, .3)] + [(x, 1.5, 2.585, .07, 3, .05) for x in (1.8, 3.2)], m['kg'], None, 'balok_plafon')
        balok([(-1, 1.95, -.03, 4.1, 4.1, .06)], m['sem'], None, 'lantai_t'); balok([(1.045 + .15 * i + .075, 1.45, -.03, .146, 3.1, .062) for i in range(20)], m['lt'], None, 'lantai_k'); balok([(1.0, 2.125, -.028, .10, .85, .060)], m['kg'], None, 'lantai_s')
        P = []      # papan setinggi pinggang di ruang tamu
        if 'depan_t' not in tanpa: P += [(x, .012, .45, .118, .022, .90) for x in np.arange(-2.94, -1.56, .124)] + [(x, .012, .45, .118, .022, .90) for x in np.arange(-.44, .94, .124)]
        if 'belakang_t' not in tanpa: P += [(x, 3.988, .45, .118, .022, .90) for x in np.arange(-2.94, .94, .124)]
        if 'kiri' not in tanpa: P += [(-2.988, y, .45, .022, .118, .90) for y in np.arange(.06, 3.97, .124)]
        if 'sekat' not in tanpa: P += [(.938, y, .45, .022, .118, .90) for y in list(np.arange(.06, 1.60, .124)) + list(np.arange(2.68, 3.97, .124))]
        if P: balok(P, m['pn'], None, 'papan_d')
        K = [(-1.45, -.05, 1.04, .08, .17, 2.08), (-.55, -.05, 1.04, .08, .17, 2.08), (-1.0, -.05, 2.09, .98, .17, .08)] if 'depan_t' not in tanpa else []
        if 'sekat' not in tanpa: K += [(1.0, 1.70, 1.04, .15, .07, 2.08), (1.0, 2.55, 1.04, .15, .07, 2.08), (1.0, 2.125, 2.09, .15, .92, .07)]
        if 'depan_k' not in tanpa: K += [(2.0, -.05, 1.435, .07, .16, 1.10), (3.1, -.05, 1.435, .07, .16, 1.10), (2.55, -.05, 1.975, 1.17, .16, .07), (2.55, -.05, .90, 1.24, .17, .05)]
        if K: balok(K, m['kj'], None, 'kusen', .006)
        s.p = empty('pintu_d', (-1.41, -.05, 0)); balok([(.020, 0, 1.03, .052, .040, 2.02)] + [(.041 + .1035 * i + .05, 0, 1.03, .100, .040, 2.02) for i in range(8)], m['kj'], s.p, 'daun_p', .004); balok([(.45, .030, z, .80, .022, .11) for z in (.32, 1.02, 1.72)], m['kg'], s.p, 'palang_p', .004); ball((.80, .066, .86), .024, m['kn'], s.p, 3); ball((.80, -.046, .86), .024, m['kn'], s.p, 3); s.p.rotation_euler.z = pintu; s.gr = []
        for z in (1.36, 1.18)[:grendel]:
            balok([(.735, .026, z, .17, .012, .062)], m['gr'], s.p, 'plat_g', .003); [torus(.0145, .0045, m['gr'], s.p, (x, .043, z), 'X', 24, 8) for x in (.68, .72, .79)]; b = empty('batang_g', (0, 0, 0), s.p); tube([(.672, .043, z), (.852, .043, z)], .0092, m['gr'], b, 12); tube([(.700, .043, z), (.700, .076, z)], .0058, m['gr'], b, 10); [ball((.735 + a * .07, .033, z + c * .022), .0045, m['ht'], s.p, 2) for a in (-1, 1) for c in (-1, 1)]; s.gr.append(b); balok([(-.553, .042, z, .03, .022, .050)], m['gr'], None, 'kait_g', .003)
        if 'depan_k' not in tanpa: s.gorden(*celah)
        s.bohlam((-1.0, 2.1), tamu); s.bohlam((2.45, 1.45), kamar)
        if kasur:
            balok([(2.55, 1.76, .085, 1.5, 1.95, .15)], m['ks'], None, 'kasur', .045); o = balok([(x, 2.50, .185, .52, .34, .075) for x in (2.18, 2.90)], m['pu'], None, 'bantal', .034); o['tempel'] = 1
            balok([(3.76, 2.35, .86, .46, .86, 1.68)], m['kj'], None, 'lemari', .01); balok([(3.525, 2.35 + q * .205, .88, .018, .39, 1.50) for q in (-1, 1)], m['kp'], None, 'pintu_l', .006); [ball((3.505, 2.35 + q * .04, .95), .014, m['kn'], None, 3) for q in (-1, 1)]
        if isi_: bangku(-1.6, 3.50, 0, 1.25, .36); meja(-1.6, 2.62)
        if luar: s.teras()
    def bohlam(s, xy, k):
        if k <= 0: return
        x, y = xy; tube([(x, y, 2.60), (x, y, 2.38)], .005, s.m['ht']); tube([(x, y, 2.385), (x, y, 2.335)], .016, s.m['ht']); ball((x, y, 2.295), .042, mat('bohlam_i', (1, .8, .5), .3, emit=KN, power=12), None, 3); light('POINT', (x, y, 2.19), 34 * k, KN, .06, gl=False)
    def gorden(s, a=0, b=0):
        """a, b = seberapa lebar (m) gorden kiri/kanan tersibak dari tengah."""
        s.gd = []; tube([(1.88, .085, 2.02), (3.22, .085, 2.02)], .010, s.m['kg']); mm = mat('gorden_l', (.42, .33, .20), .9, color2=(.33, .26, .16), nscale=6, emit=(1, .56, .24), power=.20, bump=.3, bscale=60) if s.luar_ else mat('gorden_d', (.40, .37, .30), .92, color2=(.31, .29, .235), nscale=6, emit=(.34, .46, .70), power=.045, bump=.3, bscale=60)
        for x0, q in ((1.905, 1), (3.195, -1)):
            U, V = 70, 16; X = np.linspace(0, .655, U); Z = np.linspace(2.02, .80, V); g = np.array([[(q * x, .098 + (.014 + .008 * (2.02 - z)) * sin(x * 62) + .006 * sin(x * 23 + z * 3), z) for z in Z] for x in X]).reshape(-1, 3); g[:, 0] += 0; e = empty('gorden', (x0, 0, 0)); e['tempel'] = 1; o = mesh('gorden_kain', g, [(i * V + j, (i + 1) * V + j, (i + 1) * V + j + 1, i * V + j + 1) for i in range(U - 1) for j in range(V - 1)], mm, e); o['tempel'] = 1; s.gd.append(e)
        s.sibak(a, b)
    def sibak(s, a, b): s.gd[0].scale.x = 1 - a / .655; s.gd[1].scale.x = 1 - b / .655
    def teras(s):
        m = s.m; balok([(-.5, -.95, -.03, 5.2, 1.7, .066)], m['sem'], None, 'lantai_teras'); balok([(x, -1.62, 1.2, .10, .10, 2.4) for x in (-2.9, -.05, 1.9)], m['kg'], None, 'tiang'); balok([(-.5, -1.62, 2.36, 5.2, .10, .12)], m['kg'], None, 'balok_t'); V, F = [], []
        for i in range(27): x = -3.5 + i * .305; j = len(V); V += [(x + a * .150, -2.05 if b < 0 else 2.2, (2.36 if b < 0 else 4.05) + .035 * (1 - a * a)) for b in (-1, 1) for a in (-1, -.5, 0, .5, 1)]; F += [(j + k, j + k + 1, j + k + 6, j + k + 5) for k in range(4)]
        mesh('atap', V, F, m['gt']); balok([(.45, -2.05, 2.34, 8.1, .05, .12)], m['kg'], None, 'lis_a')
def bangku(x, y, rz, L, h, lengan=True):
    m = bh()['kj']; e = empty('bangku', (x, y, 0)); e.rotation_euler.z = rz; balok([(0, 0, h - .022, L, .46, .044), (0, .235, h + .24, L, .028, .07), (0, .245, h + .50, L, .032, .09)] + [(i, .235, h + .33, .045, .020, .32) for i in np.linspace(-L / 2 + .12, L / 2 - .12, max(3, int(L / .16)))] + [(a * (L / 2 - .03), b * .20, (h if b < 0 else h + .54) / 2, .055, .055, h if b < 0 else h + .54) for a in (-1, 1) for b in (-1, 1)] + ([(a * (L / 2 - .01), 0, h + .20, .055, .46, .035) for a in (-1, 1)] + [(a * (L / 2 - .01), -.20, h + .09, .05, .05, .20) for a in (-1, 1)] if lengan else []), m, e, 'bangku', .008); return e
MJ = .385
def meja(x, y): m = bh(); balok([(x, y, MJ - .02, .95, .52, .04)], m['kj'], None, 'meja', .008); balok([(x + a * .42, y + b * .21, .17, .055, .055, .35) for a in (-1, 1) for b in (-1, 1)] + [(x, y + b * .21, .30, .82, .025, .06) for b in (-1, 1)], m['kg'], None, 'kaki_m')
class Foto:
    """Foto Ibu berbingkai. y = atas, z = muka."""
    def __init__(s):
        e = s.e = empty('foto'); e['tempel'] = 1; w, h = .085, .112; balok([(q * (w + .009), 0, 0, .020, 2 * h + .038, .020) for q in (-1, 1)] + [(0, q * (h + .009), 0, 2 * w, .020, .020) for q in (-1, 1)], bh()['kj'], e, 'bingkai', .004); balok([(0, 0, -.004, 2 * w, 2 * h, .006)], bh()['ht'], e, 'alas_f'); bidang([(-w, -h, .002), (w, -h, .002), (w, h, .002), (-w, h, .002)], tekstur('foto_ibu', DI + '/foto.jpg'), e, 'gbr_f')
def lilin(x, y, z):
    e = empty('lilin', (x, y, z)); lathe('lilin_b', lambda S, T: np.stack([(.020 + .003 * np.sin(T * 3) * (S > .8)) * np.cos(T), .020 * np.sin(T), .10 * S], -1).reshape(-1, 3), 24, 8, mat('lilin', (.55, .50, .38), .4, sss=.2), e, .0195); lathe('piring_l', lambda S, T: np.stack([.045 * S * np.cos(T), .045 * S * np.sin(T), .002 + .010 * S ** 3], -1).reshape(-1, 3), 32, 6, bh()['pu'], e, .003); f = ball((0, 0, 0), 1, mat('api_l', (1, .6, .2), .5, emit=(1, .58, .18), power=16, fog=False), e, 3); l = light('POINT', (0, 0, 0), 2.6, (1, .58, .24), .012, e, gl=False)
    def u(t): g = .012 * sin(t * 5.3) + .006 * sin(t * 11.7); f.location = (g * .5, 0, .122); f.rotation_euler.y = g * 14; f.scale = (.0062, .0062, .019 * (1 + .14 * sin(t * 13) + .08 * sin(t * 21))); l.location = (g, 0, .135); l.data.energy = 2.6 * (1 + .16 * sin(t * 13) + .10 * sin(t * 7.3 + 1))
    return u
def piring():
    e = empty('piring'); e['tempel'] = 1; lathe('piring_n', lambda S, T: np.stack([.118 * S * np.cos(T), .118 * S * np.sin(T), .004 + .022 * S ** 4], -1).reshape(-1, 3), 48, 10, mat('piring_p', (.50, .52, .50), .25, coat=.5), e, .004); g = np.random.default_rng(5); N = [(ball((.030 * cos(a) * r, .030 * sin(a) * r, .020 + .018 * (1 - r / 2.2)), (.034, .034, .019), mat('nasi', (.68, .67, .61), .7, bump=.9, bscale=240, sss=.1), e, 3)) for r, a in [(0, 0)] + [(1.35, i * .9) for i in range(7)]]; balok([(.070, .030, .026, .045, .034, .012), (.076, -.012, .026, .042, .034, .012)], mat('tempe', (.32, .19, .07), .7, color2=(.20, .11, .04), nscale=30), e, 'tempe', .004); return e
# ---------- tokoh
def longgar(n, a=.012, b=.007):
    for o in [n.o['baju'], n.o.get('celana')] + [q for q in getattr(n, 'tabrak', []) if len(q.data.vertices) == len(n.o['baju'].data.vertices)]:
        if o: q = o.modifiers.new('halus', 'SMOOTH'); q.factor = .5; q.iterations = 8; q = o.modifiers.new('longgar', 'DISPLACE'); q.strength = a if o is not n.o.get('celana') else b; q.mid_level = 0
def sisir(n):
    """Rambut pelipis yang disisir ke kuncir + beberapa helai jatuh di sisi pipi (akar bawaan terlalu sempit di pelipis)."""
    H = n.m; c = np.array([0, H['cy'], H['ez'] + .008 * H['hS']]); E = np.array([H['a'], H['b'], H['top'] - c[2] + .004]); g = np.random.default_rng(8); K = 14; u = np.linspace(0, 1, K); S = lambda th, ph: np.stack([np.sin(th) * np.sin(ph), -np.sin(th) * np.cos(ph), np.cos(th)], -1)
    N = 5200; sd = np.where(g.uniform(size=N) < .5, -1, 1); ph = np.radians(g.uniform(1, 112, N)); th = np.radians(np.interp(np.degrees(ph), [0, 25, 48, 66, 84, 112], [47, 49, 57, 70, 79, 88]) - 34 * g.uniform(0, 1, N) ** 1.6 + g.normal(0, 1.2, N)); a = S(th, ph * sd); b = S(np.radians(68 + g.normal(0, 6, N)), np.radians(180 + g.normal(0, 9, N))); om = np.arccos(np.clip((a * b).sum(1), -.995, .9999))[:, None, None]; D = (np.sin((1 - u)[None, :, None] * om) * a[:, None] + np.sin(u[None, :, None] * om) * b[:, None]) / np.sin(om); rr = 1.012 + .050 * np.sin(np.minimum(1, u * 1.6) * pi / 2)[None] + g.uniform(0, .035, N)[:, None] * np.minimum(1, u * 4)[None]; P = c + E * D * rr[..., None]
    M_ = 420; s2 = np.where(np.arange(M_) % 2, 1, -1); p0 = np.radians(g.normal(47, 4, M_)); t0 = np.radians(g.normal(52, 2, M_)); L_ = g.uniform(.75, 1.05, M_)[:, None]; f = (p0[:, None] + np.radians(27) * np.minimum(1, u * 1.8)[None] ** .8 + g.normal(0, .03, M_)[:, None] * u) * s2[:, None]; t_ = t0[:, None] + np.radians(66) * u[None] * L_; Q = c + E * S(t_, f) * (1.03 + .11 * np.sin(u * 2.2)[None] + g.uniform(0, .03, M_)[:, None])[..., None]
    P = np.concatenate([P, Q]); n_ = len(P); hc = bpy.data.hair_curves.new('sisir'); hc.add_curves([K] * n_); o = link(bpy.data.objects.new(n.n + '.helai_sisir', hc)); hc.materials.append(n.hr[0]['ob'].data.materials[0]); a_ = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); a_.data.foreach_set('value', (np.tile(np.linspace(1, .5, K), n_) * .00062).astype(np.float32)); hc.attributes['position'].data.foreach_set('vector', P.astype(np.float32).ravel()); o['tempel'] = 1; asli = n.rambut
    def f_(t=0, angin=.3): asli(t, angin); bpy.context.view_layer.update(); tempel(n, 'head', o)
    n.rambut = f_
def laras(loc, rz=0): n = Manusia(TI, 'laras', loc, rz, warna={'baju': (.030, .092, .060), 'celana': (.022, .022, .027)}); longgar(n, .006, .005); sisir(n); return n
def bapak(loc, rz=0):
    n = Manusia(TI, 'bapak', loc, rz, warna={'baju': (.170, .098, .052), 'bawahan': (.036, .038, .058), 'kancing': (.2, .15, .1)}, pola={'baju': ('kotak', (.060, .034, .020), .046), 'bawahan': ('kotak', (.020, .020, .030), .07)})
    for h in n.hr:
        if h['j'] == 'kumis': h['l'] = h['l'] * .55; a = h['ob'].data.attributes['radius']; v = np.empty(len(a.data), np.float32); a.data.foreach_get('value', v); a.data.foreach_set('value', v * .42)
    return n
def dimas(loc, rz=0): n = Manusia(TI, 'dimas', loc, rz, warna={'baju': (.47, .47, .45), 'celana': (.030, .046, .110)}); n.r.scale = (.85,) * 3; n.r.pose.bones['head'].scale = (1.07,) * 3; longgar(n, .010, .006); return n
def narti(loc, rz=0): return Manusia(TI, 'narti', loc, rz, warna={'kerudung': (.205, .118, .062), 'baju': (.088, .052, .032), 'bawahan': (.088, .052, .032)})
def yaw(a, b): d = Vector(b) - Vector(a); return math.atan2(d.x, -d.y)
def muka_k(c, n, psi, sudut, jarak, dz=0, tz=.06, geser=(0, 0)):
    """Kamera dekat wajah dari samping/tiga perempat: psi = arah hadap wajah, sudut = derajat di samping arah itu (tidak pernah 0)."""
    h = titik(n, 'head', False) + Vector((0, 0, tz)); a = psi + math.radians(sudut); c.at((h.x + sin(a) * jarak + geser[0], h.y - cos(a) * jarak + geser[1], h.z + dz), tuple(h)); return h
def pegang_dua(n, P, w, F=.45, N=None, turun=.02):
    """Dua tangan memegang sisi kiri-kanan benda di titik P, setengah lebar w."""
    f, l = arah(n, (0, -1, 0)), arah(n, (1, 0, 0))
    for k, q in (('l', 1), ('r', -1)): n.letak(k, Vector(P) + l * q * w + Vector((0, 0, -turun)), (-l * q * (1 - F) + f * F) if N is None else f, Vector((0, 0, 1)) if N is None else -l * q * N[0] + Vector((0, 0, N[1])), siku=l * q * .9 - f * .3 + Vector((0, 0, -1))); n.rileks(k, .55)
def tegak(n, t, z=0): n.diam(t); n.r.location.z = n.z; [n.rileks(k) for k in 'lr']
class Kain:
    """Selimut yang mengikuti bentuk badan di bawahnya. atas(y) memindahkan tepi atasnya."""
    def __init__(s, N, x0=1.86, x1=3.26, y0=.84, y1=2.10, dasar=.176):
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); tr = []
        for n in N:
            for k in ('kulit', 'baju', 'celana'):
                o = n.o[k].evaluated_get(dg); me = o.to_mesh(); W = o.matrix_world; tr.append(BVHTree.FromPolygons([W @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])); o.to_mesh_clear()
        s.X, s.Y = np.linspace(x0, x1, 64), np.linspace(y0, y1, 72); H = np.full((64, 72), dasar)
        for i, x in enumerate(s.X):
            for j, y in enumerate(s.Y):
                for b in tr:
                    q = b.ray_cast(Vector((x, y, 2)), Vector((0, 0, -1)))
                    if q[0] is not None: H[i, j] = max(H[i, j], q[0].z + .020)
        for _ in range(9): P = np.pad(H, 1, 'edge'); H = np.maximum(H, (P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:] + P[1:-1, 1:-1]) / 5)
        A, C = np.meshgrid(s.X, s.Y, indexing='ij'); s.H = H + .0035 * np.sin(A * 31 + C * 9) * np.sin(C * 17 + A * 5) + .003; s.V = 40; s.o = mesh('selimut', np.zeros((64 * 40, 3)), [(i * 40 + j, (i + 1) * 40 + j, (i + 1) * 40 + j + 1, i * 40 + j + 1) for i in range(63) for j in range(39)], mat('selimut_k', (.205, .092, .075), .95, pola=('kotak', (.115, .100, .090), .16), bump=.4, bscale=60)); s.o['tempel'] = 1; q = s.o.modifiers.new('tebal', 'SOLIDIFY'); q.thickness = .012; q.offset = 1; s.atas(y1)
    def atas(s, yt):
        y = np.linspace(s.Y[0], yt, s.V); P = np.empty((64, s.V, 3)); P[..., 0] = s.X[:, None]; P[..., 1] = y[None] + .012 * np.sin(s.X * 13)[:, None] * np.linspace(0, 1, s.V)[None] ** 4
        for i in range(64): P[i, :, 2] = np.interp(y, s.Y, s.H[i])
        s.o.data.vertices.foreach_set('co', P.astype(np.float32).ravel()); s.o.data.update(); s.P = P
    def tepi(s, x): i = int(np.abs(s.X - x).argmin()); return Vector(s.P[i, -1])
def rebah(n, x, y, putar=0, f=0, alas=.158):
    """Berbaring di kasur, kepala ke +Y. putar + = miring menghadap +X."""
    gerak(n, 'laytoidle', 0, _f=f); n.r.rotation_euler = (0, math.radians(putar), 0); n.r.location.x, n.r.location.y = x, y; C = n.__dict__.setdefault('rb', {}); k = (putar, f)
    if k not in C:
        n.r.location.z = 0; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); lo = 9
        for q in ('kulit', 'baju', 'celana'): o = n.o[q].evaluated_get(dg); me = o.to_mesh(); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); W = np.array(o.matrix_world); lo = min(lo, float(np.percentile(v.reshape(-1, 3) @ W[2, :3] + W[2, 3], .2))); o.to_mesh_clear()
        C[k] = alas - lo
    n.r.location.z = C[k]
# ---------- pocong
class Ibu_:
    def __init__(s, loc=PC, rz=RP, buka=(.062, .093)):
        p = s.p = kit.Pocong(tuple(loc), rz, buka=buka); s.r = p.root; s.r['tokoh'] = 1; s.r.scale = (.91,) * 3; s.x0 = Vector(loc); [o.__setattr__('hide_render', True) for o in p.hd.children_recursive]; s.gm = ball((0, .030, .000), (.066, .050, .096), mat('gelap_muka', (.0012, .0012, .0014), .95), p.hd, 4)
        m = bpy.data.materials['kafan']; nt = m.node_tree; N, L = nt.nodes, nt.links; b = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
        if 'noda' not in N:
            asal = b.inputs['Base Color'].links[0].from_socket; tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sx.inputs[0]); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 7; nz.inputs['Detail'].default_value = 4; L.new(tc.outputs['Object'], nz.inputs['Vector']); a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = 1.15; L.new(nz.outputs[0], a.inputs[0]); L.new(sx.outputs[2], a.inputs[2]); r = N.new('ShaderNodeMapRange'); r.inputs[1].default_value = .62; r.inputs[2].default_value = 1.12; r.inputs[3].default_value = 1; r.inputs[4].default_value = 0; L.new(a.outputs[0], r.inputs[0]); x = N.new('ShaderNodeMix'); x.name = 'noda'; x.data_type = 'RGBA'; L.new(r.outputs[0], x.inputs[0]); L.new(asal, x.inputs[6]); x.inputs[7].default_value = (.200, .062, .028, 1); L.new(x.outputs[2], b.inputs['Base Color'])
            for n in N:
                if n.type == 'VALTORGB' and n.outputs[0] == asal: n.color_ramp.elements[0].color = (.50, .49, .45, 1); n.color_ramp.elements[1].color = (.26, .235, .18, 1)
        tl = bpy.data.materials['tali']; next(n for n in tl.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.115, .085, .048, 1); s.ek = []
        for q, pj in ((-1, .17), (1, .13)): e = empty('ekor', (.022 * q, -.020, 1.742), s.r); tube([(0, 0, 0), (.018 * q, -.030, .012), (.034 * q, -.046, -.05), (.036 * q, -.048, -pj)], .0062, tl, e); s.ek.append((e, q))
    def update(s, t, lompat=None, dari=None, ke=None, angin=1):
        """lompat = waktu tiap pendaratan; tiap lompatan 0,42 detik, pendek dan berat."""
        s.p.update(t * .35, 0); z = q = tk = 0; J = lompat or []
        for i, m in enumerate(J):
            u = (t - m + .42) / .42
            if 0 < u < 1: z = .115 * 4 * u * (1 - u); q = i + ease(u); tk = .07 * sin(pi * u)
            elif u >= 1: q = i + 1; tk = -.055 * math.exp(-(t - m) * 7) * cos((t - m) * 13)
        if J and dari is not None: p = Vector(dari).lerp(Vector(ke), q / len(J)); s.r.location = (p.x, p.y, z)
        else: s.r.location = (s.x0.x, s.x0.y, z)
        s.r.rotation_euler.x = -tk if True else 0; [e.__setattr__('rotation_euler', (.30 * sin(t * 2.3 + b) * angin + tk * 4, .42 * sin(t * 1.7 + b * .6) * angin, 0)) for e, b in s.ek]
# ---------- halaman
class Halaman:
    def __init__(s, siang=False, rumah=True, pisang2=False, kabut=1, gerbang=0, kunci=1.0, **a):
        m = bh(); suasana(.007, (.150, .170, .168), (.200, .235, .245)) if siang else suasana(.022, (.0105, .0195, .0290), (.0130, .0230, .0400)); s.R = Rumah(luar=True, isi_=False, **a) if rumah else None
        MU.tanah(-9, 9, -17, .1, lambda x, y: (-1.75 < x < -.25 and y > -12) or y > -1.95 or (abs(y + 6.9) < .75), 7, 5200); tn = bpy.data.materials['pasir'].node_tree; [n.color_ramp.elements[0].__setattr__('color', (.120, .076, .046, 1)) or n.color_ramp.elements[1].__setattr__('color', (.066, .044, .030, 1)) for n in tn.nodes if n.type == 'VALTORGB' and n.color_ramp.elements[1].color[0] < .9 and n.color_ramp.elements[1].color[0] > .001]
        g = random.Random(4); L = lambda X, e=None, y=-6.0: balok([(x, y + g.uniform(-.008, .008), .49 + g.uniform(-.02, .025), .052, .020, .98) for x in X] + [((X[0] + X[-1]) / 2, y + q * .022, z, X[-1] - X[0] + .06, .022, .042) for z, q in ((.28, 1), (.76, 1))], m['bm'], e, 'pagar', .006); L(np.arange(-7.4, -1.62, .093)); L(np.arange(-.42, 7.4, .093)); [tube([(x, -5.965, -.05), (x, -5.965, 1.10)], .040, m['bm']) for x in (-7.4, -4.6, -1.66, -.46, 1.2, 3.4, 5.4, 7.4)]
        s.g = empty('gerbang', (-1.60, -6.0, 0)); L(np.arange(.03, 1.08, .093), s.g, 0); balok([(.54, .030, .52, 1.18, .02, .045)], m['bm'], s.g, 'palang'); bpy.context.scene.objects[-1]; s.g.rotation_euler.z = gerbang
        MU.pisang(-4.0, -4.5, 3, 2.1); MU.pisang(-5.2, -7.9, 5, 2.4); [MU.bambu(x, y, i + 40, 13, 7.5) for i, (x, y) in enumerate(((-5.5, -14.5), (1.6, -16), (6.5, -13)))]
        if pisang2: MU.pisang(3.25, -4.9, 8, 1.75)
        s.kb = MU.Kabut(9 if not siang else 0, (-4.5, 6.5, -10.5, -7.2, .25, .7), (.9, 1.7), .055 * kabut, 6) if kabut and not siang else None
        if s.kb: next(q for q in bpy.data.materials['uap_s'].node_tree.nodes if q.type == 'EMISSION').inputs[0].default_value = (.38, .52, .66, 1)
        if siang: light('AREA', (-6, -9, 10), 1500, (1, .95, .86), 3, target=(0, -2, .6), gl=False); light('AREA', (6, -8, 7), 420, (.72, .84, .96), 5, target=(0, -2, 1), gl=False)
        else: light('AREA', (7, -15, 11), 1250 * kunci, BU, 3.5, target=(1, -5, .5), gl=False); light('AREA', (-5, -8, 10), 620 * kunci, BU, 4, target=(0, -3, .5), gl=False)
    def update(s, t): s.kb and s.kb.update(t * 1.8)
def sorot_ibu(k=1.0): light('AREA', (-.4, -2.6, 4.6), 105 * k, (.70, .82, 1), 1.0, target=(PC.x, PC.y, 1.1), gl=False)
class Debu:
    def __init__(s, p, n=9):
        g = random.Random(3); m = kabut_bahan(.2).copy(); m.name = 'debu_t'; q = next(x for x in m.node_tree.nodes if x.type == 'EMISSION'); q.inputs[0].default_value = (.36, .25, .17, 1); q.inputs[1].default_value = .22; s.b = [(ball((0, 0, -9), 1, m, None, 3), g.uniform(0, 6.28), g.uniform(.6, 1.1)) for _ in range(n)]; s.c = Vector(p); [o.__setitem__('tempel', 1) or o.__setattr__('visible_shadow', False) for o, *_ in s.b]
    def update(s, dt):
        for o, a, r in s.b:
            if not 0 < dt < 1.3: o.location = (0, 0, -9); continue
            e = 1 - math.exp(-dt * 4.5); o.location = s.c + Vector((cos(a) * .40 * r * e, sin(a) * .34 * r * e, .035 + .10 * r * e)); k = (.03 + .15 * e) * max(0, 1 - dt / 1.3) ** .5; o.scale = (k * 1.3, k * 1.3, k * .75)
# ---------- lampu bantu
def isi(p, tgt, k, w=BR, sz=.7): return light('AREA', p, k, w, sz, target=tgt, gl=False)
def ruang_m(**a): malam_r(); return Rumah(**a)
XL, XD = -1.78, -1.32      # Laras, Dimas di bangku
def di_bangku(n, t, x, ph=0, z=None): duduk_tepi(n, 'sitting-idle', t, x, 3.5, .362 if z is None else z, 0, mulai=ph); bpy.context.view_layer.update(); [paha(n, k) for k in 'lr']
def foto_meja(x=-1.6, y=2.62, rz=pi, miring=.22): f = Foto(); z = Vector((0, -1, 0)); f.e.matrix_world = Matrix.Translation((x, y, MJ + .128)) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(pi / 2 - miring, 4, 'X'); return f
# ---------- s01
def s01a():
    R = ruang_m(tamu=.35, kamar=0, tanpa=('belakang_t',), kasur=False); foto_meja(); u_ = lilin(-1.42, 2.66, MJ); isi((-1.5, 3.7, 1.3), (-1.6, 2.6, .5), 3.2, KN, .5); isi((-2.6, 2.2, 1.2), (-1.6, 2.6, .5), 2.4, BR, .5); c = Cam(52)
    def u(t, d): u_(t); e = ease(t / d); c.at((-1.50 + .05 * e, 3.78 - .22 * e, .66), (-1.56, 2.62, .505))
    return u
def s01b():
    H = Halaman(kabut=1.5); p = Ibu_(); sorot_ibu(1.25); c = Cam(43)
    def u(t, d): p.update(t); H.update(t); e = ease(t / d); c.at((.35, -1.35 - .45 * e, 1.42), (PC.x - .10, PC.y, .98))
    return u
# ---------- s02
def tas(n, t, V=None):
    e = bpy.data.objects.get('tas')
    if not e:
        e = empty('tas'); e['tempel'] = 1; m = mat('tas_k', (.200, .070, .050), .8, color2=(.120, .045, .035), nscale=5, bump=.3, bscale=60); balok([(0, 0, -.36, .20, .44, .27)], m, e, 'tas_b', .06); [tube([(q * .06, -.13, -.24), (q * .03, -.07, -.06), (0, -.03, 0), (0, .03, 0), (q * .03, .07, -.06), (q * .06, .13, -.24)], .010, mat('tas_t', (.06, .03, .025), .7), e) for q in (-1, 1)]
    n.tekuk; bpy.context.view_layer.update(); T = n.telapak('r'); e.matrix_world = Matrix.Translation(T.translation + Vector((0, 0, -.035))) @ Matrix.Rotation(n.r.rotation_euler.z, 4, 'Z') @ Matrix.Rotation(.05 * sin(t * 6), 4, 'X'); n.genggam_gagang('r')
def s02a():
    H = Halaman(gerbang=1.35, kabut=.8); n = laras((-1.02, -6.9, 0), pi); isi((.6, -3.6, 2.6), (-1, -5.6, 1.2), 42, (.80, .84, .95), .8); isi((-1.2, -2.6, 2.2), (-1, -5.4, 1.2), 16, KN, .8); c = Cam(37)
    def u(t, d): q = jalan(n, 'walk-female', (-1.02, -6.95), (-1.02, -4.70), t, detik=max(2.9, d + .1)); n.kepala(x=1, z=5 + 4 * sin(t)); n.ekspresi(sedih=.55, kedip=kd(t)); tas(n, t); n.rambut(t, .35); H.update(t); a, b = shake(t, .006); y = n.r.location.y; e = ease(t / d); c.at((.35 + a, y + 2.45, 1.38 + b), (-.98, y, 1.02))
    return u
def s02b():
    H = Halaman(pintu=1.45, tamu=1.3, kamar=.6, kabut=.4); n = laras((-.72, -2.55, 0), pi); p = bapak((-1.02, .02, 0), 0); isi((-1.5, -1.5, 1.45), (-1.02, 0, 1.45), 9, (1, .80, .58), .4); isi((.5, -4.2, 2.4), (-.7, -2.5, 1.2), 12, BR, .8); c = Cam(43)
    def u(t, d): tegak(n, t * .3); n.kepala(x=2, z=6); tas(n, t * .2); n.rambut(t, .2); tegak(p, t * .4); q = ease((t - .2) / 1.0); p.putar('spine_02', 4 + 3 * q); p.kepala(x=4 + 13 * q); p.ekspresi(sedih=.8, kedip=1 if q > .6 and t < 1.3 else .25); p.rambut(t, 0); a, b = shake(t, .005); e = ease(t / d); c.at((-.36 + a, -3.75 + .16 * e, 1.52 + b), (-.98, -.3, 1.24))
    return u
# ---------- s03
def foto_pangku(n, f, t, q=None):
    fr, l = arah(n, (0, -1, 0)), arah(n, (1, 0, 0)); bpy.context.view_layer.update(); p = (titik(n, 'pelvis', False) + fr * .36 + Vector((0, 0, .215 + .003 * sin(t * 1.6)))); P = bk(0, (fr * .8 + Vector((0, 0, .62))), (-fr * .62 + Vector((0, 0, .8))), p); f.e.matrix_world = P
    R3 = P.to_3x3(); n.letak('r', P @ Vector((.100, -.03, -.030)), R3 @ Vector((-.55, .8, 0)), R3 @ Vector((-.25, 0, 1)), siku=l * -.9 + Vector((0, 0, -1))); n.rileks('r', .35); g_ = .5 if q is None else q; n.jempol('r', 34 + 16 * g_, 4 + 14 * g_, 8)
    R3 = P.to_3x3(); n.letak('l', P @ Vector((-.100, -.03, -.030)), R3 @ Vector((.55, .8, 0)), R3 @ Vector((.25, 0, 1)), siku=l * .9 + Vector((0, 0, -1))); n.rileks('l', .35); return P
def s03a():
    R = ruang_m(tanpa=('sekat',), kasur=False); n = laras((XL, 3.5, 0)); f = Foto(); isi((-2.6, 2.4, 1.5), (-1.8, 3.1, .7), 9, BR, .5); c = Cam(46)
    def u(t, d): di_bangku(n, t, XL); n.kepala(x=26); P = foto_pangku(n, f, t, .5 + .5 * sin(t * 2.6)); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); q = P.translation; c.at((q.x - .30 + .05 * e + a, q.y + .20, q.z + .60 - .05 * e + b), (q.x + .02, q.y + .005, q.z))
    return u
def s03b():
    R = ruang_m(kasur=False); n = laras((XL, 3.5, 0)); f = Foto(); isi((-2.7, 2.0, 1.6), (-1.8, 3.4, .9), 10, KN, .6); isi((-.2, 2.2, 1.7), (-1.8, 3.4, .9), 7, BR, .6); c = Cam(40)
    def u(t, d): di_bangku(n, t, XL); q = ease((t - .5) / 1.4); n.putar('spine_02', 3 + 5 * q); n.kepala(x=18 + 8 * q, z=2); foto_pangku(n, f, t, .3); n.ekspresi(sedih=.8, kedip=1 if 1.7 < t < 1.95 else kd(t)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-2.72 + .10 * e + a, 1.72 + .10 * e, 1.02 + b), (-1.76, 3.32, .74))
    return u
def s03c():
    R = ruang_m(kasur=False); n = laras((XL, 3.5, 0)); f = Foto(); isi((-2.6, 2.3, 1.5), (-1.8, 3.4, 1.0), 7, KN, .5); isi((-.7, 2.2, 1.6), (-1.8, 3.4, 1.0), 6, BR, .5); c = Cam(66)
    def u(t, d): di_bangku(n, t, XL); q = ease((t - .5) / .9); n.putar('spine_02', 6); n.kepala(x=24 - 8 * q, z=3 + 12 * q); foto_pangku(n, f, t, .3); n.ekspresi(sedih=.95, kedip=1 if .30 < t < .55 else kd(t)); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, n, 0, 40, 1.36 - .10 * e, -.06 + b, .04, (a, 0))
    return u
# ---------- s04
KBp = (-.10, 3.45)      # kursi Bapak
def kursi(x, y, rz, h=.425): return bangku(x, y, rz, .50, h, False)
def s04a():
    R = ruang_m(kasur=False); kursi(*KBp, 0); n = bapak((0, 0, 0)); foto_meja(rz=0); isi((-1.3, 1.6, 1.8), (-.1, 3.3, 1.0), 14, KN, .6); isi((.6, 1.6, 1.8), (-.1, 3.3, 1.0), 8, BR, .6); c = Cam(33)
    def u(t, d): duduk_tepi(n, 'sitting-idle', t, *KBp, .43, 0); q = ease((t - .3) / 1.1); n.putar('spine_01', 6 + 7 * q); n.putar('spine_02', 6 + 5 * q); n.kepala(x=12 + 14 * q, z=6); [paha(n, k) for k in 'lr']; n.ekspresi(sedih=.8, kedip=max(.2, kd(t))); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-1.35 + .12 * e + a, .62 + .16 * e, 1.40 + b), (-.42, 3.2, .74))
    return u
def s04b():
    R = ruang_m(tamu=1.0, kamar=.5); n = dimas((1.30, 2.9, 0), -pi / 2); isi((-.4, 1.5, 1.5), (1.1, 2.6, 1.0), 11, KN, .5); isi((-.5, 3.3, 1.3), (1.1, 2.6, 1.0), 6, BR, .5); c = Cam(64)
    def u(t, d): q = ease((t - .25) / .9); tegak(n, t * .4); n.r.location.x, n.r.location.y = 1.27, 2.80 - .265 * q; n.kepala(x=-3, z=-3, y=-5 * q); bpy.context.view_layer.update(); n.letak('l', (1.0, 2.500, .74 + .01 * sin(t * 2)), (-.55, .1, .8), (0, 1, 0), siku=(.4, -.5, -1)); n.rileks('l', .5); n.ekspresi(takut=.18, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-.52 + .07 * e + a, 1.62, 1.12 + b), (1.10, 2.50, .985))
    return u
# ---------- s05
def berdua(kuat=1.0):
    R = ruang_m(kasur=False); n = laras((XL, 3.5, 0)); m = dimas((XD, 3.5, 0)); isi((-2.7, 2.0, 1.6), (-1.6, 3.4, .8), 10 * kuat, KN, .6); isi((-.3, 2.0, 1.7), (-1.6, 3.4, .8), 8 * kuat, BR, .6)
    def f(t):
        di_bangku(n, t, XL); di_bangku(m, t, XD, 1.1); m.putar('spine_01', 3, -9); m.putar('spine_02', 2, -9); m.kepala(y=-14, x=6, z=-6)
    return R, n, m, f
def s05a():
    R, n, m, f = berdua(); c = Cam(40)
    def u(t, d): f(t); q = ease((t - .7) / .8); n.kepala(x=6 + 14 * q, z=38 * q); [paha(n, k) for k in 'lr']; [paha(m, k) for k in 'lr']; n.ekspresi(sedih=.4, senyum=.12 * q, kedip=kd(t)); m.ekspresi(sedih=.15, kedip=kd(t, 3)); n.rambut(t, 0); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-2.35 + .16 * e + a, 1.42 + .10 * e, 1.18 + b), (-1.58, 3.35, .78))
    return u
def s05b():
    R, n, m, f = berdua(1.25); c = Cam(60)
    def u(t, d):
        f(t); bpy.context.view_layer.update(); P = titik(n, 'calf_l', False).lerp(titik(n, 'thigh_l', False), .45) + Vector((.035, 0, .125)); n.letak('l', P, (.35, -1, 0), (0, 0, 1), siku=(.6, .5, -.6)); n.rileks('l', .8); m.letak('r', P + Vector((.030, .0, .036)), (-.85, -.45, 0), (0, 0, -1), siku=(.2, .8, -.4)); m.jari('r', 24, 10); g = sin(t * 5.2); n.letak('r', P + Vector((-.005 + .012 * g, -.012 + .022 * g, .078)), (.75, -.62, -.05), (0, 0, -1), siku=(-.9, .1, -.4)); n.jari('r', 15, 8); n.rambut(t, 0); m.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((P.x - .42 + .05 * e + a, P.y - .62, P.z + .50 + b), (P.x + .01, P.y, P.z + .03))
    return u
# ---------- s06
def s06a():
    R = ruang_m(kasur=False, tanpa=('plafon',)); m = dimas((-1.6, 3.5, 0)); p = piring(); p.location = (-1.6, 2.72, MJ); isi((-2.6, 2.0, 1.9), (-1.6, 3.0, .5), 10, KN, .6); isi((-.6, 1.9, 1.9), (-1.6, 3.0, .5), 9, BR, .6); c = Cam(40)
    def u(t, d): di_bangku(m, t, -1.6, 0, .362); m.putar('spine_02', 5); m.kepala(x=15 + 3 * sin(t * 1.3), z=10 * sin(t * .8)); m.ekspresi(sedih=.2, kedip=kd(t)); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-1.60 + .05 * e + a, 1.55 + .10 * e, 1.78 - .08 * e + b), (-1.60, 3.02, .56))
    return u
def s06b():
    R = ruang_m(kasur=False); m = dimas((-1.75, 3.5, 0)); n = bapak((-.78, 2.62, 0), -pi / 2 - .25); p = piring(); isi((-1.7, 1.2, 1.9), (-.8, 2.6, 1.3), 7.5, KN, .6); isi((.3, 1.2, 1.8), (-.8, 2.6, 1.3), 5, BR, .6); c = Cam(37); ta = .55
    def u(t, d):
        di_bangku(m, t, -1.75); m.kepala(x=4, z=34); m.ekspresi(sedih=.25, kedip=kd(t, 2)); m.rambut(t, 0); q = ease((t - ta) / .9); w = ease((t - ta - .1) / .8); tegak(n, t * .3); n.r.rotation_euler.z = -pi / 2 - .25 + .55 * w; n.putar('spine_01', 16 * (1 - q) + 2); n.putar('spine_02', 18 * (1 - q) + 2); n.kepala(x=12 - 2 * q, z=6 + 44 * w); bpy.context.view_layer.update()
        f = arah(n, (0, -1, 0)); P = Vector((-1.20, 2.68, .74)).lerp(n.r.location + f * .36 + Vector((0, 0, 1.0)), q); p.location = P; pegang_dua(n, P, .125, .5); n.ekspresi(sedih=.75, kedip=.3 if w > .5 else kd(t)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-1.10 + .08 * e + a, .42 + .10 * e, 1.40 + b), (-1.02, 2.75, .98))
    return u
# ---------- s07
def kresek(terbuka=0):
    e = empty('kresek'); e['tempel'] = 1; m = mat('kresek_p', (.030, .030, .034), .30, coat=.4, bump=.5, bscale=30)
    if terbuka: f = lambda S, T: np.stack([(.105 + .035 * S ** 2 + .008 * np.sin(T * 7 + S * 5)) * np.cos(T), (.085 + .035 * S ** 2 + .007 * np.sin(T * 5 + S * 7)) * np.sin(T), .19 * S + .010 * S * np.sin(T * 4)], -1).reshape(-1, 3)
    else: f = lambda S, T: np.stack([(np.interp(S, [0, .5, .85, 1], [.085, .115, .040, .020]) + .006 * np.sin(T * 7 + S * 9)) * np.cos(T), (np.interp(S, [0, .5, .85, 1], [.065, .085, .030, .015]) + .006 * np.sin(T * 5 + S * 7)) * np.sin(T), .27 * S], -1).reshape(-1, 3)
    lathe('kresek_b', f, 64, 24, m, e, .002)
    if terbuka: lathe('alas_k', lambda S, T: np.stack([.105 * S * np.cos(T), .085 * S * np.sin(T), .004 + 0 * S], -1).reshape(-1, 3), 48, 4, m, e, .002)
    return e
def bungkus(e, x, y, z, rz):
    b = empty('bungkus', (x, y, z), e); b.rotation_euler.z = rz; V = [(-.055, -.045, 0), (.055, -.045, 0), (.055, .045, 0), (-.055, .045, 0), (-.030, -.022, .066), (.030, -.022, .066), (.030, .022, .066), (-.030, .022, .066)]; o = mesh('nasi_b', V, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat('kertas_n', (.40, .255, .125), .75, color2=(.33, .20, .095), nscale=9, bump=.4, bscale=50), b, False); q = o.modifiers.new('b', 'BEVEL'); q.width = .006; q.segments = 2; o['tempel'] = 1; tube([(-.045, 0, .032), (-.030, 0, .067), (.030, 0, .067), (.045, 0, .032)], .0022, mat('karet', (.45, .06, .04), .5), b); tube([(0, -.036, .032), (0, -.022, .067), (0, .022, .067), (0, .036, .032)], .0022, mat('karet', (.45, .06, .04), .5), b)
def teras_siang(**a): H = Halaman(siang=True, pintu=1.45, tamu=.9, kamar=0, **a); return H, isi((-1.6, -2.3, 1.9), (-.9, -.7, 1.3), 9, (.95, .95, .92), .9)
def s07a():
    H, l_ = teras_siang(); n = laras((-.98, -.52, 0), 0); m = narti((-.98, -1.36, 0), pi); k = kresek(); c = Cam(31)
    def u(t, d):
        q = ease((t - .35) / .7); w = ease((t - 1.05) / .45); tegak(n, t * .3); tegak(m, t * .3 + 1); n.kepala(x=2 + 3 * sin(t)); m.kepala(x=2, y=3); P = Vector((-.98, -1.02 + .13 * q, .92 + .13 * q)); k.location = P + Vector((0, 0, -.255)); k.rotation_euler.y = .06 * sin(t * 5); bpy.context.view_layer.update()
        m.letak('r', P + Vector((-.002, -.035, .020)), (0, .8, -.6), (.9, 0, -.2), siku=(.5, -.5, -1)); m.genggam_gagang('r'); b0 = n.ambil('l'), n.ambil('r'); n.letak('l', P + Vector((.05, .035, -.02)), (-.5, -.85, .0), (-.7, .3, .2), siku=(.7, .3, -1)); n.jari('l', 34, 20); n.pasang_pose('l', b0[0], n.ambil('l'), q); n.letak('r', P + Vector((-.085, .03, -.150)), (.35, -1, .0), (.9, .1, .35), siku=(-.7, .3, -1)); n.rileks('r', .5); n.pasang_pose('r', b0[1], n.ambil('r'), w); n.ekspresi(sedih=.4, senyum=.18, kedip=kd(t)); m.ekspresi(sedih=.55, senyum=.1, kedip=kd(t, 5)); n.rambut(t, .1); a, b = shake(t, .005); e = ease(t / d); c.at((-2.62 + .10 * e + a, -1.72 + .05 * e, 1.36 + b), (-1.0, -.93, 1.10))
    return u
def s07b():
    H, l_ = teras_siang(); n = laras((-.98, -.52, 0), 0); k = kresek(1); [bungkus(k, x, 0, .075, r) for x, r in ((-.058, .12), (.058, -.10))]; [b.__setattr__('scale', (.86,) * 3) for b in k.children if b.name.startswith('bungkus')]; isi((-1.5, -1.3, 1.7), (-.98, -.85, 1.0), 4.5, (.95, .95, .92), .4); c = Cam(52)
    def u(t, d): tegak(n, t * .3); n.kepala(x=26); bpy.context.view_layer.update(); P = Vector((-.98, -.88, .90)); k.location = P; q = ease((t - .1) / .6); f = .115 + .022 * q; [(n.letak(h, P + Vector((s_ * f, .01, .165)), (-s_ * .35, -.75, -.45), (-s_, -.2, .1), siku=(s_ * .8, .4, -1)), n.jari(h, 40, 34)) for h, s_ in (('l', 1), ('r', -1))]; n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((P.x - .16 + .04 * e + a, P.y - .28, P.z + .82 - .08 * e + b), (P.x, P.y, P.z + .08))
    return u
# ---------- s08
def s08a():
    H, l_ = teras_siang(); n = laras((-.80, -.48, 0), 0); m = narti((-1.00, -1.00, 0), pi + .10); isi((-1.25, .2, 1.7), (-1.0, -1.0, 1.35), 6, (1, .93, .82), .5); c = Cam(56)
    def u(t, d):
        tegak(n, t * .3); n.kepala(x=2); tegak(m, t * .3 + 1); q = ease((t - .05) / .5); w = ease((t - 1.25) / .35); bpy.context.view_layer.update(); S = titik(n, 'upperarm_r', False) + Vector((-.020, -.030, .072)); b0 = m.ambil('l'); m.letak('l', S, (.15, 1, -.10), (.15, .1, -1), siku=(-.5, -.3, -1)); m.jari('l', 20 + 5 * max(0, sin(t * 3)), 12); m.pasang_pose('l', b0, m.ambil('l'), .35 + .65 * q); m.kepala(x=2, z=-6 - 15 * w); lirik(m, -.0022 * w, 0); m.ekspresi(sedih=.5 * (1 - .4 * w), takut=.55 * w, kedip=kd(t, 5)); n.rambut(t, .1); h = titik(m, 'head', False); a, b = shake(t, .004); e = ease(t / d); c.at((-1.17 + .03 * e + a, .44 - .06 * e, 1.52 + b), (h.x + .03, h.y, h.z + .02))
    return u
def s08b():
    H = Halaman(siang=True, gerbang=1.35, pintu=0, tamu=0, kamar=0, kasur=False); m = narti((-.95, -2.6, 0), 0); isi((1.2, -6.4, 2.4), (-.9, -4.2, 1.3), 15, (.95, .95, .92), .9); c = Cam(43)
    def u(t, d): jalan(m, 'walk', (-.95, -2.55), (-.98, -5.35), t, detik=max(2.4, d + .1)); q = ease((t - .9) / .4) * (1 - ease((t - 2.1) / .5)); m.putar('spine_03', 0, 0, 22 * q); m.kepala(z=56 * q, x=2); m.ekspresi(takut=.65, kedip=0 if q > .5 else kd(t)); a, b = shake(t, .006); y = m.r.location.y; e = ease(t / d); c.at((1.05 + a, y - 1.95, 1.42 + b), (-.90, y, 1.12))
    return u
# ---------- s09
def sore(**a): malam_r(); R = Rumah(kasur=False, **a); return R
def obeng():
    e = empty('obeng'); e['tempel'] = 1; tube([(0, -.018, 0), (0, .075, 0)], .0125, mat('obeng_g', (.50, .10, .035), .35, coat=.4), e, 12, [.7, 1, 1, .85]); tube([(0, -.020, 0), (0, -.112, 0)], .0036, bh()['gr'], e, 10); return e
def s09a():
    R = sore(tanpa=('kiri', 'sekat', 'belakang_t')); n = bapak((-.96, .47, 0), 0); o = obeng(); G = Vector((-.605, -.012, 1.382)); isi((-1.35, .35, 1.9), (-.7, 0, 1.3), 5, KN, .35); isi((-.1, .9, 1.4), (-.7, 0, 1.3), 5, BR, .35); c = Cam(44)
    def u(t, d): tegak(n, t * .2); n.r.rotation_euler.z = .18; n.putar('spine_02', 6); n.kepala(x=6, z=8); bpy.context.view_layer.update(); w = .5 * sin(t * 5.5); n.pegang('r', o, bk(0, (-.10, 1, .16), (sin(w) * .8, -.12, 1), G + Vector((-.012, .114, .018))), 'kunci', siku=(-.9, .4, -.8)); n.letak('l', (-.525, .068, 1.30), (-.35, -.75, .5), (0, -1, -.3), siku=(.9, .4, -.7)); n.rileks('l', .6); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-1.44 + .05 * e + a, .20, 1.56 + b), (-.68, .055, 1.36))
    return u
def s09b():
    R = sore(grendel=1); n = laras((-.42, 1.30, 0), -.25); m = bapak((-.92, .43, 0), .15); g = empty('grendel2'); g['tempel'] = 1; mm = R.m; balok([(0, 0, 0, .15, .058, .010)], mm['gr'], g, 'plat_2', .003); [torus(.0145, .0045, mm['gr'], g, (x, 0, .016), 'X', 24, 8) for x in (-.05, 0, .05)]; tube([(-.075, 0, .016), (.095, 0, .016)], .009, mm['gr'], g, 12); isi((-2.0, .6, 1.8), (-.5, 1.3, 1.2), 11, KN, .5); isi((-1.9, 1.9, 1.7), (-.6, 1.0, 1.2), 6, BR, .6); c = Cam(28)
    def u(t, d): tegak(m, t * .3); m.putar('spine_02', 5); m.kepala(x=8, z=16); bpy.context.view_layer.update(); [(m.letak(k, (-.62 + x, .072 + .004 * sin(t * 7), z), (.1, -.7, .6), (0, -1, -.4), siku=(s_ * .9, .4, -.8)), m.rileks(k, .7)) for k, s_, x, z in (('l', 1, .05, 1.40), ('r', -1, -.12, 1.30))]; m.rambut(t, 0); tegak(n, t * .3); q = ease((t - .5) / .8); n.kepala(x=22 + 4 * q, z=-4); bpy.context.view_layer.update(); f = arah(n, (0, -1, 0)); P = n.r.location + f * .29 + Vector((0, 0, .99 + .02 * q)); g.location = P + Vector((0, 0, .012)); g.rotation_euler = (.12 * sin(t * 1.6), .10 * sin(t * 2.1), n.r.rotation_euler.z); pegang_dua(n, P, .055, .55, turun=.022); n.ekspresi(takut=.3, sedih=.2, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-2.35 + .08 * e + a, .62, 1.38 + b), (-.62, .83, 1.14))
    return u
# ---------- s10
def bpk_pintu(rz=0, **a): R = sore(**a); n = bapak((-.98, .48, 0), rz); return R, n
def s10a():
    R, n = bpk_pintu(-.12); isi((-1.9, .9, 1.2), (-.98, .55, 1.5), 8, KN, .5); isi((-.2, 1.5, 2.0), (-.98, .55, 1.5), 7, BR, .5); c = Cam(47)
    def u(t, d): tegak(n, t * .3); n.kepala(x=5 - 4 * ease((t - .6) / .8), z=-3); bpy.context.view_layer.update(); n.letak('l', (-.80, .022, 1.20), (-.1, 0, 1), (0, -1, 0), siku=(.9, .5, -.7)); n.rileks('l', .35); ucap_tokoh(n, 'BAPAK', 's10a', t, sedih=.45, marah=.20); n.rambut(t, 0); h = titik(n, 'head', False); a, b = shake(t, .004); e = ease(t / d); c.at((-2.02 + .08 * e + a, .16, .98 + b), (h.x + .02, h.y, h.z - .02))
    return u
def s10b():
    R, n = bpk_pintu(.5); isi((-.6, 1.9, 1.8), (-.98, .6, 1.5), 5, KN, .5); isi((.2, .6, 1.5), (-.98, .6, 1.5), 4.5, BR, .5); c = Cam(66)
    def u(t, d): q = ease(t / .7); n.r.rotation_euler.z = .7 + 1.35 * q; tegak(n, t * .3); n.kepala(x=5, z=2 + 24 * q); ucap_tokoh(n, 'BAPAK', 's10b', t, sedih=.35, takut=.35); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); muka_k(c, n, 2.45, -36, 1.62 - .10 * e, .02 + b, .05, (a, 0))
    return u
def s10c():
    R, n = bpk_pintu(.10, tanpa=('kiri', 'sekat')); G = R.gr[1]; isi((-1.35, .35, 1.8), (-.7, 0, 1.2), 4.5, KN, .35); isi((-.1, .9, 1.3), (-.7, 0, 1.2), 4.5, BR, .35); c = Cam(44)
    def u(t, d): tegak(n, t * .2); n.kepala(x=8); q = ease((t - .35) / .55); G.location.x = -.075 * (1 - q); R.gr[0].location.x = 0; bpy.context.view_layer.update(); K = Vector((-1.41 + .700 + G.location.x, -.05 + .076, 1.18)); n.letak('r', K + Vector((-.030, .040, .030)), (.80, -.55, .10), (.25, -.6, -.75), siku=(-.9, .4, -.8)); n.jari('r', 30, 34); n.letak('l', (-.72, .022, 1.50), (-.35, 0, 1), (0, -1, 0), siku=(.9, .5, -.7)); n.rileks('l', .35); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-1.44 + .05 * e + a, .22, 1.42 + b), (-.70, .05, 1.24))
    return u
# ---------- s11
LS = Vector((-.30, 1.52, 0))
def s11a():
    R, p = bpk_pintu(2.3); n = laras(LS, yaw(LS, (-.98, .48, 0))); muka(n, 13, (-.95, -.35, .35), KN); isi((.6, .5, 1.8), (-.3, 1.5, 1.3), 6, BR, .5); c = Cam(58)
    def u(t, d): tegak(n, t * .3); q = ease((t - .15) / .5); n.kepala(x=-7, z=3 * q, y=5 * q); ucap(n, 's11a', t, takut=.40, sedih=.15); n.rambut(t, 0); tegak(p, t * .2); p.kepala(x=6, z=8); p.rambut(t, 0); h = titik(n, 'head', False); a, b = shake(t, .004); e = ease(t / d); c.at((-1.52 + .05 * e + a, .50 + .04 * e, 1.55 + b), (h.x - .05, h.y - .05, h.z + .035))
    return u
def s11b():
    R, n = bpk_pintu(2.35); muka(n, 6.5, (.25, .95, .30), KN); isi((-1.9, 1.3, 1.6), (-.98, .6, 1.5), 3.8, BR, .5); c = Cam(80)
    def u(t, d): tegak(n, t * .2); q = ease((t - .6) / 1.0); n.kepala(x=6, z=4 - 20 * q); lirik(n, -.0030 * ease((t - .35) / .7), 0); n.ekspresi(sedih=.4, takut=.55 * q, kedip=1 if .15 < t < .27 else 0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, n, 2.25, 33, 1.50 - .12 * e, .01 + b, .065, (a, 0))
    return u
# ---------- s12 kamar
XA, XB = 2.18, 2.90
def kamar_m(k=.55, tanpa=(), **a): malam_r(); return Rumah(tamu=.25, kamar=k, isi_=False, tanpa=tanpa, **a)
def s12a():
    R = kamar_m(.9, tanpa=('depan_k', 'plafon')); m = dimas((XB, 1.95, 0)); rebah(m, XB, 1.95, 0); S = Kain([m], 2.36, 3.30, .84, 2.16); n = laras((2.02, 1.72, 0), pi / 2); isi((1.3, .6, 1.8), (2.5, 1.8, .5), 13, KN, .7); isi((3.4, .4, 1.6), (2.5, 1.9, .5), 7, BR, .6); c = Cam(35)
    def u(t, d):
        rebah(m, XB, 1.95, 0); m.kepala(x=10, z=-38); m.ekspresi(kedip=kd(t, 2)); m.rambut(t, 0); q = ease((t - .25) / 1.2); S.atas(1.62 + .50 * q); berlutut(n, 2.20, 1.62 + .28 * q, pi / 2 + .22, 80); n.r.location.z += .205; n.kepala(x=-14, z=6); bpy.context.view_layer.update()
        for k, x in (('l', 2.52), ('r', 2.70)): p = S.tepi(x) + Vector((0, -.03, .030)); n.letak(k, p, (.72, .55, -.18), (-.1, .1, -1), siku=(-.3, .8 if k == 'l' else -.8, .1)); n.jari(k, 38, 26)
        n.ekspresi(senyum=.25, sedih=.2, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((3.10 - .10 * e + a, -.62 + .10 * e, 1.72 + b), (2.50, 1.75, .46))
    return u
def tidur(kb=1.0, rl=58, rd=-52, kain=True, XA=XA, XB=XB, yd=1.95):
    R = kamar_m(.38 * kb); n = laras((XA, 1.72, 0)); m = dimas((XB, 1.95, 0)); rebah(n, XA, 1.72, rl); rebah(m, XB, yd, rd); S = Kain([n, m], 1.84, 3.30, .84, 2.10) if kain else None
    def f(t): rebah(n, XA, 1.72, rl); rebah(m, XB, yd, rd); n.putar('spine_03', -1.2 * sin(t * 1.5)); n.kepala(z=22, x=2); m.kepala(z=-24, x=2)
    return R, n, m, S, f
def s12b():
    R, n, m, S, f = tidur(); isi((2.2, 1.9, 1.3), (2.86, 2.44, .36), 3.2, KN, .4); isi((2.5, 3.0, 1.2), (2.86, 2.44, .36), 2.4, BR, .4); c = Cam(62)
    def u(t, d): f(t); q = ease((t - .2) / .5); m.kepala(z=-20 - 8 * q, x=2 - 5 * q); ucap_tokoh(m, 'DIMAS', 's12b', t, takut=.28); m.rambut(t, 0); n.rambut(t, 0); h = titik(m, 'head', False); a, b = shake(t, .003); e = ease(t / d); c.at((h.x - .62 + a, h.y - .86 + .06 * e, h.z + .60 + b), (h.x - .02, h.y + .015, h.z + .02))
    return u
def s13a():
    R, n, m, S, f = tidur(); isi((2.9, 1.7, 1.3), (2.28, 2.40, .40), 4.6, KN, .4); isi((2.5, 3.0, 1.2), (2.28, 2.40, .40), 3.2, BR, .4); c = Cam(54)
    def u(t, d): f(t); n.kepala(z=20, x=3 - 3 * ease(t / .6)); ucap(n, 's13a', t, senyum=.38); m.rambut(t, 0); n.rambut(t, 0); h = titik(n, 'head', False); a, b = shake(t, .003); e = ease(t / d); c.at((h.x + .70 + a, h.y - .98 + .06 * e, h.z + .66 + b), (h.x + .05, h.y + .01, h.z + .02))
    return u
def s13b():
    R, n, m, S, f = tidur(kain=False, XA=2.30, XB=2.74, yd=2.00); isi((2.2, 1.4, 1.2), (2.55, 2.0, .25), 3.0, KN, .35); isi((3.0, 1.3, 1.1), (2.55, 2.0, .25), 2.6, BR, .35); c = Cam(62); tg = .35; P = Vector((2.58, 2.16, .200))
    def u(t, d):
        f(t); n.letak('r', P, (.92, .30, -.02), (0, 0, -1), siku=(-.6, -.5, .5)); n.rileks('r', .7); b0 = None; bpy.context.view_layer.update(); w0 = titik(n, 'hand_r', False).lerp(titik(n, 'lowerarm_r', False), .10); q = ease((t - tg) / .7); T = w0 + Vector((.012 + .10 * (1 - q), .012 + .05 * (1 - q), .040 + .035 * (1 - q))); m.letak('l', T, (-.62, -.75, -.12 - .1 * q), (.05, -.12, -1), siku=(.7, .5, .2)); m.jari('l', 14 + 42 * ease((t - tg - .45) / .6), 10 + 30 * q); m.rambut(t, 0); n.rambut(t, 0); a, b = shake(t, .002); e = ease(t / d); c.at((w0.x + .10 + a, w0.y - .60 + .04 * e, w0.z + .62 - .05 * e + b), (w0.x + .03, w0.y + .01, w0.z))
    return u
# ---------- s14
def s14a():
    R = kamar_m(.22, tanpa=('plafon',)); n = laras((XA, 1.72, 0)); m = dimas((XB, 1.95, 0)); rebah(n, XA, 1.72, 0); rebah(m, XB, 1.95, -20); S = Kain([n, m], 1.84, 3.30, .84, 2.08); isi((2.0, 1.5, 1.7), (2.2, 2.4, .3), 4.2, BR, .5); isi((2.9, 2.0, 1.8), (2.3, 2.4, .3), 2.2, KN, .5); c = Cam(45); tb = max(.35, W('s14a', 'kebangun', .8) - .1)
    def u(t, d): rebah(n, XA, 1.72, 0); rebah(m, XB, 1.95, -20); q = ease((t - tb) / .22); w = ease((t - tb - .7) / .3); n.kepala(x=4 + 5 * w, z=4 - 4 * w); lirik(n, .0012 * w, 0); n.ekspresi(kedip=1 - q, takut=.55 * w, kaget=.25 * w); m.kepala(z=-30); m.ekspresi(kedip=1); m.rambut(t, 0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((2.36 + a, 2.12, 1.86 - .12 * e + b), (2.36, 2.27, .3))
    return u
def duduk_kasur(n, t, x, y, z=.16, bangun=1.0):
    """bangun 0 = berbaring, 1 = duduk di kasur."""
    if bangun >= 1: gerak(n, 'sit-ground-idle', t)
    else: gerak(n, 'laytoidle', 0, _f=13 * bangun, ke=('sit-ground-idle', t, ease((bangun - .35) / .65)))
    n.r.rotation_euler = (0, 0, 0); n.r.location.x, n.r.location.y = x, y; bpy.context.view_layer.update()
def s14b():
    R = kamar_m(.20); n = laras((XA, 1.72, .16)); m = dimas((XB, 1.95, 0)); rebah(m, XB, 1.95, -20); S = Kain([m], 2.44, 3.30, .84, 2.08); isi((2.55, .25, 1.6), (2.3, 1.9, .8), 7, BU, .7); isi((3.6, 1.2, 1.9), (2.3, 2.0, .7), 3.5, KN, .5); isi((1.35, 2.75, 1.9), (2.2, 1.9, .8), 11, BR, .5); light('AREA', (2.55, 1.9, 2.0), 3.2, BR, .6, target=(2.55, .1, 1.4), gl=False); c = Cam(31)
    def u(t, d): rebah(m, XB, 1.95, -20); m.kepala(z=-30); m.ekspresi(kedip=1); m.rambut(t, 0); q = min(1, max(0, (t - .10) / .85)); duduk_kasur(n, t, XA, 1.72, bangun=q); n.kepala(x=2, z=10 * ease((t - .8) / .5)); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((1.72 + .05 * e + a, 2.95, 1.42 + b), (2.40, .9, .82))
    return u
def s14c():
    R = kamar_m(.16); n = laras((XA, 1.72, .16)); m = dimas((XB, 1.95, 0)); rebah(m, XB, 1.95, -20); S = Kain([m], 2.44, 3.30, .84, 2.08); isi((2.7, .5, 1.5), (2.2, 1.8, .85), 9.5, (.62, .78, 1), .5); isi((1.3, 1.9, 1.5), (2.2, 1.8, .85), 2.6, KN, .4); c = Cam(58)
    def u(t, d): rebah(m, XB, 1.95, -20); m.kepala(z=-30); m.ekspresi(kedip=1); m.rambut(t, 0); duduk_kasur(n, t, XA, 1.72); q = ease((t - .35) / .22); n.putar('spine_03', -4 * q); n.kepala(x=3 - 5 * q, z=8 + 3 * q); lirik(n, .0012, 0); n.ekspresi(takut=.45 + .45 * q, kaget=.35 * q, kedip=1 if .18 < t < .30 else 0); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); muka_k(c, n, .15, 38, 1.52 - .14 * e, .04 + b, .03, (a, 0))
    return u
# ---------- s15
def s15a():
    H = Halaman(rumah=False, kabut=.7); p = Ibu_(PC, RP); f = Vector((sin(RP), -cos(RP), 0)); A = PC - f * .55; isi((1.2, -5.6, 1.4), (1.9, -6.7, .2), 9, (.76, .86, 1), .5); isi((3.1, -7.6, .9), (1.9, -6.7, .2), 7, BU, .5); mt = [.62, 1.95, 3.3]; ps = [A.lerp(PC, (i + 1) / 3) for i in range(3)]; D_ = [Debu(q) for q in ps]; c = Cam(50); k = Vector((cos(RP), sin(RP), 0))
    [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith(('pagar', 'gerbang', 'palang'))]
    def u(t, d): p.update(t, mt, A, PC); [g.update(t - m) for g, m in zip(D_, mt)]; H.update(t); e = ease(t / d); b = .010 * sum(math.exp(-(t - m) * 9) * sin((t - m) * 40) for m in mt if t > m); q = A.lerp(PC, .5); c.at(tuple(q + k * (1.45 - .08 * e) + f * .35 + Vector((0, 0, .26 + b))), tuple(q + Vector((0, 0, .215 + b))))
    return u
def s15b():
    H = Halaman(kabut=1.4, pisang2=True); f = Vector((sin(RP), -cos(RP), 0)); p = Ibu_(); sorot_ibu(1.15); isi((2.6, -3.0, 3.0), (3.2, -4.9, 1.8), 12, BU, .8); c = Cam(45); mt = [.10, .75]
    def u(t, d): p.update(t, mt, PC - f * .5, PC); H.update(t); e = ease(t / d); c.at((.55 + .06 * e, -1.75 - .30 * e, 1.35), (PC.x + .22, PC.y, 1.05))
    return u
# ---------- s16
def di_jendela(kb=.16, sisi=1, **a):
    R = kamar_m(kb, celah=(.05, .02), **a); n = laras((2.42, .50, 0), 0); return R, n
def s16a():
    R, n = di_jendela(.10, tanpa=('kanan', 'plafon')); R.sibak(.02, .06); isi((2.63, -.55, 1.55), (2.5, .35, 1.36), 13, (.66, .80, 1), .25); isi((3.1, 1.3, 1.7), (2.45, .5, 1.35), 3.4, KN, .4); c = Cam(64)
    def u(t, d): q = ease((t - .15) / .8); R.sibak(.02 + .03 * q, .05 + .05 * q); tegak(n, t * .3); n.r.location.y = .46 - .05 * q; n.r.rotation_euler.z = .10; n.putar('spine_02', 4 * q); n.kepala(x=4, z=2); bpy.context.view_layer.update(); n.letak('l', (2.675, .155, 1.20), (-.25, -.5, .8), (.2, -1, 0), siku=(.8, .5, -.8)); n.jari('l', 30, 26); n.ekspresi(takut=.55, kaget=.3 * q, kedip=1 if .35 < t < .46 else 0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(n, 'head', False); c.at((h.x + .98 + a, h.y - .27 + .03 * e, h.z + .08 + b), (h.x + .02, h.y - .055, h.z + .055))
    return u
def s16b():
    H = Halaman(rumah=False, kabut=1.2); p = Ibu_(); sorot_ibu(1.35); c = Cam(62)
    def u(t, d): p.update(t, angin=1.5); H.update(t); e = ease(t / d); c.at((2.30 - .03 * e, -3.05 - .35 * e, 1.44), (PC.x + .01, PC.y, 1.22))
    return u
def s16c():
    H = Halaman(rumah=False, kabut=1.0); p = Ibu_(); sorot_ibu(1.35); c = Cam(74)
    def u(t, d): p.update(t, angin=1.5); H.update(t); e = ease(t / d); c.at((2.42, -4.30, 1.50), (PC.x + .01, PC.y, 1.56 - .34 * e))
    return u
# ---------- s17, s18
KM = (-1.0, 1.50)      # kursi Bapak menghadap pintu
def jaga(k=.62, **a):
    malam_r(); R = Rumah(tamu=k, kamar=.25, isi_=False, **a); kursi(*KM, 0); p = bapak((0, 0, 0))
    def f(t): duduk_tepi(p, 'sitting-idle', t, *KM, .43, 0); p.putar('spine_02', 5); bpy.context.view_layer.update(); [paha(p, h) for h in 'lr']
    return R, p, f
def kunci_genggam(n, t, kuat):
    e = bpy.data.objects.get('kunci_g')
    if not e:
        e = empty('kunci_g'); e['tempel'] = 1; m = bh()['gr']; torus(.017, .0022, m, e, (0, 0, 0), 'Y', 28, 8)
        for a in (-.35, .30): q = empty('anak', (0, 0, -.017), e); q.rotation_euler.y = a; torus(.0095, .0030, m, q, (0, 0, -.009), 'Y', 24, 8); tube([(0, 0, -.018), (0, 0, -.060)], .0030, m, q, 8); balok([(.006, 0, -.053, .010, .003, .012)], m, q, 'gigi_k', .001)
    bpy.context.view_layer.update(); f = arah(n, (0, -1, 0)); P = titik(n, 'pelvis', False) + f * .40 + Vector((-.02, 0, .235 + .0016 * sin(t * 37) * kuat)); n.letak('r', P, f + Vector((.45, 0, -.10)), (.85, 0, -.25), siku=(-.9, .3, -.6)); n.jari('r', 50 + 16 * kuat, 34 + 8 * kuat); n.letak('l', P + Vector((.052, -.022, -.018)), f + Vector((-.75, 0, .05)), (-.8, .15, .25), siku=(.9, .3, -.6)); n.jari('l', 34 + 12 * kuat, 24); T = n.telapak('r').translation; e.matrix_world = Matrix.Translation(T + Vector((.012, -.022, -.050))) @ Matrix.Rotation(.10 * sin(t * 6), 4, 'X'); return P
def s17a():
    R, p, f = jaga(.75, tanpa=('belakang_t',)); n = laras((1.62, 2.12, 0), -pi / 2); isi((-.6, 3.6, 2.1), (-.3, 2.2, 1.0), 13, BR, .8); isi((-2.4, 2.4, 1.9), (-.4, 2.0, 1.1), 7, KN, .6); c = Cam(29); a0, a1 = (1.60, 2.12), (-.28, 2.42); T = 1.5; from pose import laju; a_ = 1.90 / (T * laju(n, 'walk'))
    def u(t, d):
        f(t); p.kepala(x=6); kunci_genggam(p, t, .4); p.ekspresi(kedip=kd(t)); p.rambut(t, 0); q = jalan(n, 'walk', a0, a1, t, detik=T); qq = ease((t - T + .22) / .40); qq and gerak(n, 'walk', min(t, T) * a_, ke=('idle-subtle', t, qq)); w = ease((t - T + .2) / .6); n.r.rotation_euler.z += .75 * w; n.kepala(x=4, z=-4 * w); n.ekspresi(takut=.8, kaget=.2, kedip=kd(t)); n.rambut(t, .5 * (1 - w)); a, b = shake(t, .008); e = ease(t / d); c.at((-.75 + .05 * e + a, 4.75 - .20 * e, 1.62 + b), (-.30, 2.0, .92))
    return u
def s17b():
    R, p, f = jaga(.7); isi((-1.7, .5, 1.5), (-1.0, 1.1, .7), 5, KN, .35); isi((-.4, .5, 1.3), (-1.0, 1.1, .7), 5, BR, .35); c = Cam(58)
    def u(t, d): f(t); p.kepala(x=6); q = ease((t - .3) / .7); P = kunci_genggam(p, t, q); p.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((P.x - .42 + a, P.y - .68 + .06 * e, P.z + .40 + b), (P.x + .02, P.y, P.z - .015))
    return u
def s18a():
    R, p, f = jaga(.6); isi((-2.0, .7, 1.5), (-1.0, 1.4, 1.25), 8, KN, .5); isi((-.1, .5, 1.4), (-1.0, 1.4, 1.2), 6, BR, .5); c = Cam(52)
    def u(t, d): f(t); q = ease((t - .15) / .5); p.kepala(x=5 - 3 * q); kunci_genggam(p, t, .8); ucap_tokoh(p, 'BAPAK', 's18a', t, sedih=.55, takut=.25); p.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, p, 0, -38, 1.42 - .10 * e, .04 + b, .02, (a, 0))
    return u
def s18b():
    R, p, f = jaga(.75, tanpa=('belakang_t',)); n = laras((-.52, 2.35, 0), 0); isi((.3, 3.7, 1.9), (-.6, 2.2, 1.1), 9, BR, .7); isi((-2.3, 1.2, 1.7), (-.8, 1.7, 1.1), 9, KN, .6); c = Cam(39)
    def u(t, d): f(t); p.kepala(x=5); kunci_genggam(p, t, .5); ucap_tokoh(p, 'BAPAK', 's18b', t, sedih=.5); p.rambut(t, 0); jalan(n, 'walk-backwards', (-.52, 2.30), (-.42, 2.80), max(0, t - .35), detik=1.15, mundur=1); n.r.rotation_euler.z = -.25; n.kepala(x=10, z=-6); n.ekspresi(takut=.6, sedih=.2, kedip=kd(t)); n.rambut(t, .1); a, b = shake(t, .005); e = ease(t / d); c.at((.06 + .05 * e + a, 4.35, 1.55 + b), (-.72, 1.9, 1.02))
    return u
# ---------- s19
def s19a():
    R, n = di_jendela(.16, tanpa=('plafon',)); R.sibak(0, .02); n.r.location.y = .56; isi((2.60, -.6, 1.5), (2.62, .2, 1.32), 6, (.66, .80, 1), .3); isi((2.0, .9, 1.7), (2.62, .15, 1.3), 3.6, BR, .35); isi((3.1, .9, 1.6), (2.62, .15, 1.3), 1.8, KN, .3); c = Cam(56)
    def u(t, d): q = ease((t - .25) / .9); g = .015 + .085 * q; R.sibak(0, g); tegak(n, t * .3); n.kepala(x=3); bpy.context.view_layer.update(); n.letak('l', (2.545 + g, .150, 1.30), (-.45, -.35, .8), (.35, -1, -.1), siku=(.8, .5, -.8)); n.jari('l', 34, 30); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((2.98 - .04 * e + a, .92, 1.46 + b), (2.575, .10, 1.325))
    return u
def s19b():
    H = Halaman(kabut=1.0, tamu=.3, kamar=1.0, kasur=False); f = Vector((sin(RP), -cos(RP), 0)); p = Ibu_(); isi((-1.2, -9.6, 3.6), (1.9, -6.6, 1.1), 34, (.70, .82, 1), 1.0); isi((2.5, -3.2, 3.4), (2.55, 0, 1.3), 10, BU, .8); c = Cam(37); tl = max(1.0, W('s19b', 'jendela', 1.6) + .15)
    def u(t, d): p.update(t, [tl], PC - f * .62, PC - f * .16); H.update(t); e = ease(t / d); c.at((.62 - .06 * e, -10.35 + .30 * e, 1.62), (2.16, -4.6, 1.12))
    return u
def s19c():
    R = kamar_m(.30, tanpa=('depan_k',)); n = laras((2.34, .74, 0), 0); m = dimas((XB, 2.02, .16)); isi((2.5, -.5, 1.7), (2.4, 1.2, 1.1), 8.5, (.62, .78, 1), .7); isi((3.5, .3, 1.7), (2.9, 2.0, .7), 11, (.66, .80, 1), .5); isi((1.5, 2.6, 2.0), (2.4, 1.4, 1.0), 5, KN, .5); gd = Rumah.gorden; S = None; duduk_kasur(m, 0, XB, 2.02); S = Kain([m], 2.44, 3.30, .84, 1.97); c = Cam(31)
    def u(t, d): tegak(n, t * .3); n.kepala(x=2, z=8); bpy.context.view_layer.update(); n.ekspresi(takut=.8, kaget=.25, kedip=1 if .5 < t < .6 else 0); n.rambut(t, 0); duduk_kasur(m, t, XB, 2.02); m.kepala(x=-3 - 4 * ease((t - .9) / .8), z=-7); m.ekspresi(kedip=0, takut=.12); m.rambut(t, 0); a, b = shake(t, .003); e = ease(t / max(d, 2.6)); c.at((2.98 - .10 * e + a, -1.02 + .34 * e, 1.40 + b), (2.52, 1.45, .98))
    return u
# ---------- bahan foto (dirender sekali jadi foto.jpg)
def foto_():
    suasana(.0001, (.1, .1, .1), (.22, .24, .24)); n = Manusia(TI, 'ibu', (0, 0, 0), .22, warna={'kerudung': (.50, .42, .30), 'baju': (.16, .24, .22), 'bawahan': (.16, .24, .22)}); balok([(0, .75, 1.3, 3, .05, 3)], mat('latar_f', (.20, .27, .30), .95, color2=(.13, .19, .22), nscale=1.2), None, 'latar'); isi((-1.1, -1.5, 2.1), (0, 0, 1.4), 40, (1, .93, .82), .8); isi((1.2, -1.3, 1.5), (0, 0, 1.4), 16, (.85, .92, 1), .8); c = Cam(70)
    def u(t, d): n.diam(0); n.kepala(z=-5, x=1); n.ekspresi(senyum=.55); h = titik(n, 'head', False); c.at((h.x + .06, h.y - 1.42, h.z + .06), (h.x, h.y, h.z + .015))
    return u
# ---------- sampul
def s90c():
    H = Halaman(rumah=False, kabut=.7); [o.__setattr__('location', (o.location.x, o.location.y + 3.5, o.location.z)) for o in bpy.context.scene.objects if o.parent is None and o.name.startswith(('pagar', 'gerbang'))]; R = Rumah(tamu=0, kamar=.32, isi_=False, tanpa=('plafon', 'belakang_k')); R.sibak(.30, .16); p = Ibu_((2.60, -3.12, 0), pi); isi((1.7, -.9, 3.0), (2.6, -3.1, 1.2), 34, (.74, .85, 1), .8); n = laras((2.30, .53, 0), .12); isi((1.6, 1.6, 1.9), (2.3, .5, 1.3), 5, BR, .5); isi((3.2, 1.3, 1.6), (2.6, .2, 1.3), 4, KN, .5); c = Cam(43)
    def u(t, d): p.update(1.1); H.update(1); tegak(n, 0); n.kepala(z=8); bpy.context.view_layer.update(); n.letak('l', (2.74, .165, 1.20), (-.35, -.4, .85), (.3, -1, 0), siku=(.8, .5, -.8)); n.jari('l', 32, 28); n.rambut(0, 0); c.at((2.50, 2.35, 1.50), (2.54, 0, 1.26))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
