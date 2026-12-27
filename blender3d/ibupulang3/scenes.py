"""Ibu Pulang Part 3. Rumah, halaman, tokoh, pocong dari ibupulang2. Baru: makam (kuburan 1 x=0, kuburan 2 x=1.15, kepala di -Y), tangan biru penuh, bekas jari di leher Bapak, linggis, pintu jebol.
Papan kuburan kedua POLOS di kedua sisinya: namanya tidak ada di model. Mulut Laras bergerak hanya di s11a."""
import os, sys, math, json, random, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _muat(nama, set_):
    if nama not in sys.modules: sp = importlib.util.spec_from_file_location(nama, f'{B}/{set_}/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules[nama] = m_; sp.loader.exec_module(m_)
    return sys.modules[nama]
IP2 = _muat('ibu_p2', 'ibupulang2'); from ibu_p2 import *; P1 = IP2.P1; muat(os.path.join(B, 'ibupulang3'))
import kit, bpy, bmesh, numpy as np; from kit import *; from alat import *; from mathutils import Vector, Matrix
from pose import gerak, jalan, duduk_di, duduk_tepi, lepas, laju
pi, sin, cos = math.pi, math.sin, math.cos
def DUR(nm, lain=3.0):
    p = os.path.join(B, 'ibupulang3', 'rencana.json'); return next((x['n'] / 30 for x in json.load(open(p))['shots'] if x['id'] == nm), lain) if os.path.exists(p) else lain
def laras3(loc, rz=0): n = laras(loc, rz); biru(n, penuh=1); return n
def leher(n, kuat=1.0):
    """Bekas empat jari kecil di sisi kiri leher (+x), di bawah rahang; kerah turun sedikit supaya terlihat."""
    o = n.o['kulit']; me = o.data; ts, tl = me.texspace_size.copy(), me.texspace_location.copy(); m = o.data.materials[0].copy(); m.name = 'kulit_leher'; o.data.materials[0] = m; nt = m.node_tree; N, L = nt.nodes, nt.links; p = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); s0 = p.inputs['Base Color'].links[0].from_socket; ny = n.m['leher'][2]; z0 = n.m['mz'] - .012
    def mt(op, a, b_=None, c=None):
        q = N.new('ShaderNodeMath'); q.operation = op
        for i, x in enumerate((a, b_, c)):
            if x is not None: L.new(x, q.inputs[i]) if hasattr(x, 'node') else q.inputs[i].__setattr__('default_value', x)
        return q.outputs[0]
    tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sx.inputs[0]); X, Y, Z = (mt('MULTIPLY_ADD', sx.outputs[i], 2 * ts[i], tl[i] - ts[i]) for i in range(3)); u = mt('ARCTAN2', X, mt('MULTIPLY', mt('SUBTRACT', Y, ny), -1)); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 70; L.new(tc.outputs['Generated'], nz.inputs['Vector']); Z = mt('ADD', Z, mt('MULTIPLY', mt('SUBTRACT', nz.outputs[0], .5), .003)); Z = mt('ADD', Z, mt('MULTIPLY', u, .010)); T = None
    for c, a0, a1 in ((0, .55, 2.2), (.0145, .35, 2.4), (.029, .30, 2.3), (.043, .50, 2.0)):
        a = mt('DIVIDE', mt('SUBTRACT', Z, z0 - c), .0050); a = mt('POWER', 2.718, mt('MULTIPLY', mt('MULTIPLY', a, a), -1)); a = mt('MULTIPLY', a, mt('MULTIPLY', mt('SMOOTH_MIN', 1, mt('MAXIMUM', mt('MULTIPLY', mt('SUBTRACT', u, a0), 5), 0), .1) if False else mt('MINIMUM', 1, mt('MAXIMUM', mt('MULTIPLY', mt('SUBTRACT', u, a0), 5), 0)), mt('MINIMUM', 1, mt('MAXIMUM', mt('MULTIPLY', mt('SUBTRACT', a1, u), 5), 0)))); T = a if T is None else mt('ADD', T, a)
    x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(mt('MULTIPLY', mt('MINIMUM', T, 1), .94 * kuat), x.inputs[0]); L.new(s0, x.inputs[6]); x.inputs[7].default_value = (.016, .020, .088, 1); L.new(x.outputs[2], p.inputs['Base Color'])
def kerah(n, q): 
    o = n.o.get('kerah')
    if o: o.location = (.016 * q, .010 * q, -.040 * q)
def bapak3(loc, rz=0, buka=1): n = bapak(loc, rz); leher(n); kerah(n, buka); return n
def linggis():
    e = empty('linggis'); e['tempel'] = 1; m = mat('besi_l', (.150, .155, .165), .40, metal=.45, color2=(.130, .070, .042), nscale=8, bump=.25, bscale=40); tube([(-.52, 0, 0), (.44, 0, 0), (.50, 0, .015), (.535, 0, .050), (.535, 0, .085)], .0115, m, e, 12); balok([(-.545, 0, 0, .06, .030, .008)], m, e, 'ujung_l', .002); return e
def pegang_linggis(n, L_, P, miring=0, jarak=.24):
    """Linggis melintang di depan badan, dua tangan menggenggam."""
    l = arah(n, (1, 0, 0)); f = arah(n, (0, -1, 0)); d = (l * cos(miring) + Vector((0, 0, 1)) * sin(miring)).normalized(); z = Vector((0, 0, 1)); z = (z - d * z.dot(d)).normalized(); L_.matrix_world = Matrix((d, z.cross(d), z)).transposed().to_4x4(); L_.location = Vector(P)
    for k, q in (('l', 1), ('r', -1)): n.letak(k, Vector(P) + d * q * jarak + Vector((0, 0, .030)) - f * .012, f * .85 - z * .25, -z, siku=l * q * .9 + Vector((0, 0, -.8))); n.genggam_gagang(k)
def pintu_kamar(a):
    """Daun pintu kamar, membuka ke dalam kamar sebesar a."""
    e = empty('pintu_k', (1.0, 2.505, 0)); balok([(0, -.05 - .0975 * i, 1.03, .034, .095, 2.02) for i in range(8)], bh()['kj'], e, 'daun_k', .004); balok([(-.026, -.39, z, .02, .72, .10) for z in (.35, 1.65)], bh()['kg'], e, 'palang_k', .004); ball((-.045, -.70, 1.0), .022, bh()['kn'], e, 3); e.rotation_euler.z = a; return e
def grendel3(R, z):
    """Grendel yang bisa lepas: e = pelat+batang, sk = empat sekrup."""
    m = R.m; e = empty('grendel3', (.735, .026, z), R.p); e['tempel'] = 1; balok([(0, 0, 0, .17, .012, .062)], m['gr'], e, 'plat_3', .003); [torus(.0145, .0045, m['gr'], e, (x, .017, 0), 'X', 24, 8) for x in (-.055, -.015, .055)]; tube([(-.063, .017, 0), (.150, .017, 0)], .0092, m['gr'], e, 12); tube([(-.035, .017, 0), (-.035, .050, 0)], .0058, m['gr'], e, 10); sk = []
    for a in (-1, 1):
        for c in (-1, 1): s_ = empty('sekrup', (.735 + a * .07, .034, z + c * .022), R.p); s_['tempel'] = 1; ball((0, 0, 0), .0058, m['gr'], s_, 2); tube([(0, 0, 0), (0, -.030, 0)], .0024, m['gr'], s_, 8); sk.append(s_)
    balok([(-.553, .042, z, .03, .022, .050)], m['gr'], None, 'kait_g', .003); lub = [ball((.735 + a * .07, .0215, z + c * .022), .0045, m['ht'], R.p, 2) for a in (-1, 1) for c in (-1, 1)]; return e, sk
# ---------- makam
K1, K2 = 0.0, 1.15
def gundukan(x, L, W_, H, sd):
    g = np.random.default_rng(sd); X, Y = np.linspace(-W_ * .75, W_ * .75, 60), np.linspace(-L * .62, L * .62, 100); A, C = np.meshgrid(X, Y, indexing='ij'); r = np.sqrt((A / (W_ / 2)) ** 2 + (np.abs(C) / (L / 2)) ** 4 + 1e-9); Z = H * np.clip(1.12 - r, 0, 1) ** .62; w = sum(np.sin(A * g.uniform(8, 34) + C * g.uniform(8, 34) + g.uniform(0, 6)) for _ in range(9)) / 9; Z = Z * (1 + .16 * w) - .020 + .012 * w * (Z > .01); o = mesh('gundukan', np.stack([A + x, C, Z], -1).reshape(-1, 3), [(i * 100 + j, (i + 1) * 100 + j, (i + 1) * 100 + j + 1, i * 100 + j + 1) for i in range(59) for j in range(99)], mat('tanah_merah', (.150, .054, .024), .9, color2=(.080, .031, .015), nscale=9, bump=.9, bscale=34)); o['tempel'] = 1
    V, F, S = [], [], []; n = 0; WR = [(.62, .58, .52), (.60, .22, .25), (.55, .07, .08)]
    for c, w in enumerate(WR):
        V, F = [], []
        for _ in range(90):
            a, b = g.normal(0, W_ * .17), g.uniform(-L * .40, L * .40); i, j = int(np.abs(X - a).argmin()), int(np.abs(Y - b).argmin()); z = Z[i, j] + .012; t = g.uniform(0, 6.3); s_ = g.uniform(.011, .022); q = len(V); V += [(x + a + s_ * cos(t + k * pi / 3) * (1 if k % 3 else 1.5), b + s_ * sin(t + k * pi / 3), z + g.uniform(-.004, .010)) for k in range(6)]; F.append(tuple(range(q, q + 6)))
        o = mesh('bunga', V, F, mat(f'bunga_{c}', w, .7), None, False); o['tempel'] = 1
    return lambda a, b: float(Z[int(np.abs(X - (a - x)).argmin()), int(np.abs(Y - b).argmin())])
def papan(e, tegak_=True):
    m = mat('papan_n', (.300, .215, .130), .75, color2=(.190, .130, .078), nscale=5, stretch=(4, 4, .7), bump=.4, bscale=26); V = [(-.135, 0), (.135, 0), (.135, .50), (.085, .575), (0, .60), (-.085, .575), (-.135, .50)]; n = len(V); P = [(x, y, z) for y in (-.013, .013) for x, z in V]; o = mesh('papan_kubur', P, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, e, False); b = o.modifiers.new('b', 'BEVEL'); b.width = .004; o['tempel'] = 1; return o
class Makam:
    def __init__(s, malam=False, rumput=5200):
        suasana(.020, (.0105, .0195, .0290), (.0130, .0230, .0400)) if malam else suasana(.021, (.150, .168, .166), (.215, .245, .250)); MU.tanah(-9, 9, -11, 13, lambda x, y: (abs(x - .57) < 1.35 and -3.2 < y < 1.3) or (abs(x + .3) < .55 and y < -2.5), 9, rumput); tn = bpy.data.materials['pasir'].node_tree
        for n in tn.nodes:
            if n.type == 'VALTORGB' and .001 < n.color_ramp.elements[1].color[0] < .9: n.color_ramp.elements[0].color = (.100, .066, .042, 1); n.color_ramp.elements[1].color = (.055, .040, .028, 1)
        s.z1 = gundukan(K1, 1.95, .80, .30, 3); s.z2 = gundukan(K2, 1.60, .74, .27, 8); s.p1 = empty('papan1', (K1, -1.10, -.06)); papan(s.p1); t = teks('SULASTRI', .058, mat('cat_h', (.012, .011, .010), .6), s.p1, (0, -.0145, .40)); t['tempel'] = 1
        s.p2 = empty('papan2', (K2 - .02, -1.62, .030)); papan(s.p2); s.p2.rotation_euler = (pi / 2 + .03, .02, .16); s.p2.location = (K2 + .02, -1.34, .034); lm = mat('batu_lumut', (.105, .112, .095), .9, color2=(.045, .075, .035), nscale=4, bump=.6, bscale=18); g = random.Random(6)
        for x, y in ((-2.3, 2.3), (-.9, 2.9), (.6, 3.2), (2.2, 2.6), (3.3, 1.0), (-2.8, .2), (3.4, 4.6), (-1.8, 5.2), (1.2, 5.6)):
            e = empty('makam_lama', (x, y, 0)); e.rotation_euler.z = g.uniform(-.12, .12); balok([(0, 0, .09, .72, 1.6, .20)], lm, e, 'jirat', .02); o = balok([(0, -.78, .34, .34, .08, .62)], lm, e, 'nisan', .025); o.rotation_euler.y = g.uniform(-.09, .09)
        [MU.bambu(x, y, i + 70, 11, 7) for i, (x, y) in enumerate(((-3.6, -3.6), (2.9, -4.2), (-4.6, 4.5), (4.9, 7.0), (.2, 9.5)))]
        s.kb = MU.Kabut(9, (-5, 5, 2.5, 8, .2, .7), (.9, 1.7), .045, 6); q = next(q for q in bpy.data.materials['uap_s'].node_tree.nodes if q.type == 'EMISSION'); q.inputs[0].default_value = (.38, .52, .66, 1) if malam else (.55, .60, .60, 1); q.inputs[1].default_value = .34 if malam else .6
        if malam: light('AREA', (6, 7, 10), 900, BU, 3.5, target=(.5, 0, .2), gl=False); light('AREA', (-4, -6, 9), 620, BU, 4, target=(.5, -.5, .3), gl=False)
        else: light('AREA', (-5, -8, 10), 1500, (.90, .95, 1), 5, target=(.5, -1, .6), gl=False); light('AREA', (6, 2, 9), 700, (.76, .86, .96), 5, target=(.5, -1, .8), gl=False)
    def update(s, t): s.kb.update(t * 1.6)
def jongkok(n, t, x, y, rz): gerak(n, 'crouch-idle', t); n.r.rotation_euler.z = rz; n.r.location.x, n.r.location.y = x, y; bpy.context.view_layer.update()
def jalan_t(n, nm, a0, a1, t, T, putar=None):
    """Jalan lalu berhenti halus."""
    J = (Vector(a1) - Vector(a0)).length; a_ = J / (T * laju(n, nm)); jalan(n, nm, a0, a1, t, detik=T); q = ease((t - T + .22) / .40); q and gerak(n, nm, min(t, T) * a_, ke=('idle-subtle', t, q)); return q
# ---------- s01-s04 malam
def lantai_b(p, t, x=-1.0, y=.36): gerak(p, 'sit-ground-idle', t); p.r.rotation_euler = (0, 0, pi); p.r.location.x, p.r.location.y = x, y; p.putar('spine_02', -4); bpy.context.view_layer.update(); [lutut_tangan(p, k) for k in 'lr']
def s01a():
    malam_r(); R = Rumah(tamu=.55, kamar=.30, isi_=False, tanpa=('kiri',)); n = laras2((1.5, 2.12, 0), -pi / 2); isi((-1.8, 3.5, 2.1), (-.1, 2.0, 1.0), 19, BR, .8); isi((-1.6, .7, 1.8), (-.1, 2.0, 1.0), 13, KN, .6); c = Cam(33); a0, a1 = (1.45, 2.12), (-.55, 1.62)
    def u(t, d): q = jalan_t(n, 'walk', a0, a1, t, 1.45); n.r.rotation_euler.z = yaw((*a0, 0), (*a1, 0)); n.kepala(x=6, z=-6); n.ekspresi(takut=.8, kaget=.2, kedip=kd(t)); n.rambut(t, .5 * (1 - q)); a, b = shake(t, .008); e = ease(t / d); c.at((-2.55 + .10 * e + a, 2.95 - .10 * e, 1.52 + b), (.10 - .35 * e, 1.92, 1.0))
    return u
def s01b():
    R, p, q = di_kaca(.16, (.28, .24)); m = dimas((2.92, 1.55, .16), 0); isi((3.6, 2.3, 1.9), (2.8, 1.5, 1.0), 6, BR, .6); isi((1.4, 2.0, 1.7), (2.9, 1.5, .9), 4, KN, .5); c = Cam(44)
    def u(t, d): p.update(t * .4); p.r.rotation_euler.x = -.045; p.lirik(-.0024, -.0008); tegak(m, t * .15); m.r.rotation_euler.z = -.22; m.kepala(x=-4 - 3 * ease((t - .5) / .8), z=-2); m.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((3.06 + a, 2.93 - .16 * e, 1.52 + b), (2.62, 0, 1.30))
    return u
def s02a():
    R = tamu_malam(.5); p = bapak((-1.0, .36, 0), pi); n = laras2((-.62, 1.12, 0), 0); isi((-2.1, 1.3, 1.5), (-.8, .5, .6), 15, KN, .5); isi((.2, .9, 1.4), (-.8, .5, .6), 13, BR, .5); c = Cam(48)
    def u(t, d): lantai_b(p, t); g = ease((t - .25) / .35) * (.65 + .35 * sin(t * 5.2)); p.putar('spine_03', 0, 0, 4 * g); p.kepala(x=16, z=6); jongkok(n, t, -.56, .90, .30); n.kepala(x=8); w = cengkeram(n, 'r', p, 'r', (.25, .5, .8), q=.45, tl=('lowerarm_', 'hand_')); n.rileks('l'); p.rambut(t, 0); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((-1.35 + .05 * e + a, 1.42, 1.02 + b), (w.x - .02, w.y, w.z + .01))
    return u
def s02b():
    H = Halaman(tamu=.3, kamar=.9, kasur=False, kabut=.8); p = Ibu_((XK, -.38, 0), pi); isi((3.3, -2.4, 3.0), (XK, -.4, 1.1), 26, (.70, .82, 1), .8); c = Cam(36)
    def u(t, d): p.update(t); H.update(t); e = ease(t / d); c.at((3.02 - .08 * e, -2.95 + .25 * e, .42), (2.40, -.30, 1.24))
    return u
def ambang_b(kuat=1, kerah_=0): malam_r(); R = Rumah(tamu=.55, kamar=.35, isi_=False, tanpa=('kanan', 'depan_k')); p = bapak((.50, 2.12, 0), pi / 2); isi((2.4, .9, 1.7), (.7, 2.1, 1.4), 12 * kuat, KN, .5); isi((2.5, 3.0, 1.6), (.7, 2.1, 1.4), 8 * kuat, BR, .6); return R, p
def s03a():
    R, p = ambang_b(); c = Cam(45)
    def u(t, d): q = jalan_t(p, 'walk', (-.35, 2.12), (.56, 2.12), t, 1.0); p.putar('spine_03', -3 * q); p.kepala(x=6, z=-8 * q); p.ekspresi(takut=.75 * q + .2, sedih=.3, kedip=kd(t)); p.rambut(t, 0); a, b = shake(t, .005); e = ease(t / d); c.at((2.42 - .06 * e + a, .92, 1.46 + b), (.62, 2.08, 1.30))
    return u
def s03b():
    R, p = ambang_b(1.6); isi((.2, 1.2, 1.6), (.9, 1.75, 1.25), 14, KN, .4); isi((1.8, 1.9, 1.7), (.95, 1.8, 1.25), 7, BR, .4); c = Cam(56)
    def u(t, d): tegak(p, t * .3); p.r.location.x, p.r.location.y = .62, 2.02; p.kepala(x=6, z=-6); q = ease((t - .15) / .5); g = .0022 * sin(t * 47) * q; bpy.context.view_layer.update(); p.letak('r', (.955 + g, 1.765, 1.24 + g), (.75, -.35, .55), (.15, -1, .1), siku=(-.7, -.2, -1)); p.jari('r', 22 + 34 * q + 2 * sin(t * 43) * q, 14 + 14 * q); p.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((1.70 - .05 * e + a, 2.32, 1.42 + b), (.96, 1.78, 1.25))
    return u
def s04a():
    R = malam_k(.26, celah=(.16, .12)); kaca(); suasana(.010, (.0105, .0195, .0290), (.0130, .0230, .0400)); isi((1.7, 1.9, 1.9), (2.55, .1, 1.4), 7, BR, .6); light('AREA', (2.3, -2.2, 2.4), 40, BU, .6, target=(2.6, .6, .5), gl=False); c = Cam(36)
    def u(t, d): g = sin(t * 1.7); R.sibak(.17 + .035 * g, .13 + .030 * sin(t * 1.5 + 1)); [e.rotation_euler.__setattr__('x', .035 * sin(t * 1.6 + i)) for i, e in enumerate(R.gd)]; e = ease(t / d); c.at((2.40 + .08 * e, 2.85 - .22 * e, 1.42), (2.55, 0, 1.32))
    return u
def s04b():
    R = malam_k(.42); n = laras2((1.62, 1.35, 0), 1.9); D0 = (2.75, 1.95); r = yaw((*D0, 0), (1.62, 1.35, 0)); m = dimas((*D0, .16), r); muka(m, 5, (-.6, -.6, .3), KN); isi((2.0, .5, 1.6), (2.7, 1.9, .7), 6, BR, .5); c = Cam(52)
    def u(t, d): tegak(n, t * .2); n.rambut(t, 0); duduk_k(m, t * .5, *D0, r); [lutut_tangan(m, k) for k in 'lr']; m.kepala(x=-14 + 4 * ease((t - .3) / .6), z=6); ucap_tokoh(m, 'DIMAS', 's04b', t, senyum=.22); m.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(m, 'head', False); c.at((h.x - .70 + a, h.y - 1.32 + .08 * e, h.z + .10 + b), (h.x, h.y, h.z - .02))
    return u
# ---------- s05-s06
def s05a():
    R = kasur_pagi(); n = laras3((*LK, .16), LR); c = Cam(66)
    def u(t, d): duduk_k(n, t * .5, *LK, LR); n.kepala(x=26, z=-10); lirik(n, 0, -.0012); q = ease((t - .1) / .9); w = pamer(n, t, -30 + 40 * ease((t - .5) / 1.6), tinggi=.40 + .10 * q); n.rileks('r', .5); lutut_tangan(n, 'l'); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); f = arah(n, (0, -1, 0)); l = arah(n, (1, 0, 0)); h = titik(n, 'middle_01_r', False); c.at(tuple(h + f * (.56 - .05 * e) + l * (.04 + a) + Vector((0, 0, .16 + b))), tuple(h - l * .035 - Vector((0, 0, .015))))
    return u
def s05b():
    R = kasur_pagi(); n = laras3((*LK, .16), LR); c = Cam(46)
    def u(t, d): duduk_k(n, t * .5, *LK, LR); n.kepala(x=24, z=-6); pamer(n, t, -8, tinggi=.36); g = max(0, sin((t - .3) * 3.0)) if t > .3 else 0; n.jari('r', 12 + 20 * g + 2 * sin(t * 37) * g, 10 + 8 * g); lutut_tangan(n, 'l'); n.ekspresi(sedih=.45, takut=.45, marah=.2 * g, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((1.36 + .05 * e + a, .22 + .05 * e, 1.02 + b), (2.17, 1.32, .68))
    return u
def s06a():
    R = pagi(tamu=.6, kasur=False, isi_=False, pintu=.5); suasana(.006, (.150, .170, .168), (.200, .235, .245)); kursi(*KBp, 0); p = bapak((0, 0, 0)); n = laras3((-.82, .50, 0), 0); isi((-1.4, -1.6, 2.1), (-.8, .6, 1.2), 14, PG, .8); isi((-1.3, 1.9, 2.0), (-.1, 3.2, .9), 12, PG, .7); c = Cam(38)
    def u(t, d): duduk_tepi(p, 'sitting-idle', t * .5, *KBp, .43, 0); p.putar('spine_02', 8); p.kepala(x=30, y=8); bpy.context.view_layer.update(); [paha(p, k) for k in 'lr']; p.ekspresi(kedip=1); p.rambut(t, 0); q = ease((t - .2) / 1.4); R.p.rotation_euler.z = .95 + .45 * q; tegak(n, t * .3); n.r.location.x, n.r.location.y = -1.14, .40 - .08 * q; w = ease((t - .5) / .6); n.r.rotation_euler.z = .35 * w; n.putar('spine_03', 0, 0, 18 * w); n.kepala(x=4, z=66 * w); n.ekspresi(takut=.45, kedip=kd(t)); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((-.93 + .02 * e + a, -1.00 + .10 * e, 1.52 + b), (-.50, 1.9, 1.08))
    return u
def s06b():
    M_ = Makam(); n = laras3((-.35, -6.6, 0), pi); isi((-1.8, -2.6, 2.4), (-.3, -5.4, 1.2), 34, (.90, .95, 1), 1.0); c = Cam(36); MU.bambu(-1.75, -5.6, 91, 9, 6.5); MU.bambu(1.45, -6.3, 92, 9, 6.5)
    def u(t, d): jalan(n, 'walk-cautious', (-.35, -7.2), (-.28, -4.9), t, detik=max(2.8, d + .1)); n.kepala(x=2, z=10 * sin(t * 1.6)); n.ekspresi(takut=.45, sedih=.3, kedip=kd(t)); n.rambut(t, .3); M_.update(t); a, b = shake(t, .006); y = n.r.location.y; e = ease(t / d); c.at((.62 + a, y + 2.75, 1.36 + b), (-.25, y, 1.02))
    return u
# ---------- s07-s12 makam
def s07a():
    M_ = Makam(); n = laras3((-.38, -2.05, 0), pi); isi((-1.3, -2.6, 1.9), (0, -1.3, .5), 14, (.90, .95, 1), .7); c = Cam(43)
    def u(t, d): tegak(n, t * .3); n.kepala(x=16 + 6 * ease((t - .3) / .9), z=-10); n.rambut(t, .35); M_.update(t); a, b = shake(t, .004); e = ease(t / d); c.at((.46 - .04 * e + a, -3.62 + .24 * e, 1.34 + b), (-.08, -1.2, .55))
    return u
def s07b():
    M_ = Makam(); n = laras3((-.80, -.42, 0), pi / 2); isi((-.2, -1.5, 1.5), (0, -.3, .3), 9, (.92, .95, 1), .6); c = Cam(48)
    def u(t, d): jongkok(n, t, -.56, -.40, pi / 2 - .1); n.putar('spine_02', 24); n.kepala(x=26); q = ease((t - .15) / .8); g = .02 * sin(t * 1.9) * q; bpy.context.view_layer.update(); P = Vector((-.08 + g, -.22 + g, M_.z1(-.08, -.22) + .040 + .10 * (1 - q))); n.letak('r', P, (.92, .35, -.22), (0, 0, -1), siku=(-.4, -.8, .3)); n.jari('r', 14 + 10 * q, 12); n.rileks('l'); n.rambut(t, .3); a, b = shake(t, .003); e = ease(t / d); c.at((.62 + a, -.98 + .05 * e, 1.12 - .06 * e + b), (-.10, -.18, .30))
    return u
def s08a():
    M_ = Makam(); n = laras3((-.10, -2.05, 0), pi); muka(n, 9, (.75, .55, .35), (.92, .96, 1)); c = Cam(62)
    def u(t, d): tegak(n, t * .3); q = ease((t - .55) / 1.1); n.kepala(x=16 - 4 * q, z=8 - 56 * q); lirik(n, -.0016 * q, -.0010); n.ekspresi(takut=.35 + .35 * q, kaget=.20 * q, kedip=1 if .5 < t < .62 else 0); n.rambut(t, .35); M_.update(t); a, b = shake(t, .004); e = ease(t / d); h = titik(n, 'head', False); c.at((h.x + .10 + a, h.y + 1.40 - .08 * e, h.z + .02 + b), (h.x, h.y, h.z + .035))
    return u
def s08b():
    M_ = Makam(); n = laras3((.57, -1.75, 0), pi); c = Cam(32)
    def u(t, d): tegak(n, t * .3); n.kepala(x=18, z=-14 + 6 * sin(t * .9)); n.rambut(t, .4); M_.update(t); e = ease(t / d); c.at((.62, -5.35 + .35 * e, 2.55 + .18 * e), (.57, -.55, .38))
    return u
def s09a():
    M_ = Makam(rumput=2500); d_ = empty('daun_j'); d_['tempel'] = 1; V, F = [], []; MU.daun_pita(V, F, (-.085, 0, 0), (1, .05), .17, .012, .1, 7); V = [(x, y, z * .10) for x, y, z in V]; mesh('daun_b', V, F, mat('daun_jatuh', (.120, .150, .045), .7, color2=(.17, .13, .05), nscale=9), d_); isi((.5, -2.2, 1.0), (1.17, -1.6, .05), 3, (.92, .96, 1), .5); c = Cam(52); P = Vector((1.16, -1.60, .064))
    def u(t, d): q = min(1, max(0, t / 1.25)); h = (1 - q); d_.location = P + Vector((.16 * sin(q * 7) * h, .10 * cos(q * 6) * h, .62 * h)); d_.rotation_euler = (1.1 * sin(q * 9) * h, .9 * sin(q * 7 + 1) * h, .7 + 1.3 * h); e = ease(t / d); a, b = shake(t, .003); c.at((.78 + .04 * e + a, -2.52 + .06 * e, .72 - .04 * e + b), (1.13, -1.56, .05))
    return u
def raih_papan(kuat=1.0): M_ = Makam(rumput=3800); n = laras3((1.12, -2.22, 0), pi); isi((-.1, -2.2, 1.5), (1.1, -1.9, .6), 12 * kuat, (.92, .96, 1), .7); return M_, n
def s09b():
    M_, n = raih_papan(); c = Cam(40)
    def u(t, d): jongkok(n, t, 1.10, -2.16, pi); q = ease((t - .35) / 1.4); n.putar('spine_02', 10 + 8 * q); n.kepala(x=26, z=-2); n.ekspresi(takut=.5, sedih=.2, kedip=kd(t)); bpy.context.view_layer.update(); n.letak('r', Vector((1.26, -1.98, .46)).lerp(Vector((1.20, -1.84, .19)), q), (-.05, .85, -.50), (0, -.4, -1), siku=(.8, -.4, -.3)); n.rileks('r', .7); lutut_tangan(n, 'l'); n.rambut(t, .3); M_.update(t); a, b = shake(t, .004); e = ease(t / d); c.at((-.72 + .08 * e + a, -2.72 + .05 * e, .92 + b), (1.06, -1.92, .42))
    return u
PB = (1.70, -2.12, -1.57, 41)
def s10a():
    M_, n = raih_papan(); p = bapak((.95, -2.95, 0), pi); isi((.4, -1.5, 1.1), (1.2, -2.0, .3), 5, (.92, .96, 1), .5); c = Cam(50); tk = max(.30, W('s10a', 'ditarik', .5))
    def u(t, d):
        g = ease((t - tk + .22) / .22); h = ease((t - tk - .04) / .28); jongkok(n, 0, 1.10, -2.18 - .05 * h, pi); n.putar('spine_02', 17 - 9 * h); n.kepala(x=24 - 14 * h); bpy.context.view_layer.update(); n.letak('r', Vector((1.20, -1.80, .175)).lerp(Vector((1.24, -2.00, .40)), h), (-.05, .85, -.50 + .5 * h), (0, -.4, -1), siku=(.8, -.4, -.3)); n.rileks('r', .7 + .5 * h); n.rambut(t, .3); jongkok(p, 0, *PB[:2], PB[2]); p.putar('spine_02', PB[3]); p.kepala(x=6); bpy.context.view_layer.update(); b0 = p.ambil('l'); cengkeram(p, 'l', n, 'r', (.6, -.1, .8), q=.62); p.pasang_pose('l', b0, p.ambil('l'), g); p.rambut(t, 0); M_.update(t); s_ = math.exp(-max(0, t - tk) * 7) * sin(max(0, t - tk) * 45) * .010; w = titik(n, 'hand_r', False); c.at((.50, -1.30, .82 + s_), (1.26, -1.98, .36 + s_))
    return u
def bpk_makam(x=.55, y=-2.9, rz=2.5): M_ = Makam(rumput=3800); p = bapak((x, y, 0), rz); return M_, p
def s10b():
    M_, p = bpk_makam(); muka(p, 9, (.70, .55, -.10), (.92, .96, 1)); c = Cam(50)
    def u(t, d): tegak(p, t * .3); p.putar('spine_02', 10); p.putar('spine_03', -4 * max(0, sin(t * 7))); p.kepala(x=12, z=0); ucap_tokoh(p, 'BAPAK', 's10b', t, takut=.65, marah=.30); p.rambut(t, 0); M_.update(t); a, b = shake(t, .006); e = ease(t / d); h = titik(p, 'head', False); r = 2.5 + .62; c.at((h.x + sin(r) * 1.35 + a, h.y - cos(r) * 1.35, h.z - .52 + b), (h.x, h.y, h.z + .02))
    return u
LM, BM = (1.02, -2.10, 0), (.30, -2.95, 0)
def s11a():
    M_, p = bpk_makam(*BM[:2], yaw(BM, LM)); rz = yaw(LM, BM); n = laras3(LM, rz); muka(n, 9, (-.8, -.4, .3), (.92, .96, 1)); c = Cam(43)
    def u(t, d): tegak(n, t * .3); q = ease((t - .15) / .5); n.kepala(x=-8, z=4); bpy.context.view_layer.update(); b0 = n.ambil('l'); n.letak('l', Vector(LM) + Vector((.42, .26, 1.16)), (.35, .85, -.32), (-.3, 0, -1), siku=(.5, -.6, -1)); n.tunjuk('l'); n.pasang_pose('l', b0, n.ambil('l'), q); ucap(n, 's11a', t, takut=.40, marah=.25); n.rambut(t, .35); tegak(p, t * .2); p.kepala(x=6); p.rambut(t, 0); M_.update(t); a, b = shake(t, .004); e = ease(t / d); c.at((-.62 + .05 * e + a, -3.22 + .06 * e, 1.60 + b), (1.05, -2.05, 1.16))
    return u
def s11b():
    M_, p = bpk_makam(*BM[:2], yaw(BM, LM)); muka(p, 8, (.6, .1, .3), (.92, .96, 1)); c = Cam(54); r0 = yaw(BM, LM)
    def u(t, d): tegak(p, t * .3); q = ease((t - .3) / .6); p.kepala(x=12, z=40 * q); lirik(p, .0018 * q, -.0010); ucap_tokoh(p, 'BAPAK', 's11b', t, takut=.55, sedih=.35); p.rambut(t, 0); M_.update(t); a, b = shake(t, .005); e = ease(t / d); h = titik(p, 'head', False); r = r0 + 1.15; c.at((h.x + sin(r) * (1.42 - .08 * e) + a, h.y - cos(r) * (1.42 - .08 * e), h.z + .04 + b), (h.x, h.y, h.z))
    return u
def s11c():
    M_ = Makam(rumput=3800); rz = yaw(LM, BM); n = laras3(LM, rz); muka(n, 9, (-.8, -.4, .3), (.92, .96, 1)); c = Cam(62)
    def u(t, d): tegak(n, t * .3); q = ease((t - .5) / .7); n.kepala(x=-4 + 12 * q, z=4 + 46 * q); lirik(n, .0014 * q, -.0008 * q); n.ekspresi(takut=.45, sedih=.25, kedip=1 if .42 < t < .54 else 0); n.rambut(t, .35); M_.update(t); a, b = shake(t, .004); e = ease(t / d); h = titik(n, 'head', False); r = rz + 1.40; c.at((h.x + sin(r) * (1.40 - .08 * e) + a, h.y - cos(r) * (1.40 - .08 * e), h.z + .06 + b), (h.x, h.y, h.z + .04))
    return u
def s12a():
    M_ = Makam(); p = bapak((-.2, -3.4, 0), 0); n = laras3((.1, -2.6, 0), 0); isi((-1.8, -7.0, 2.4), (-.2, -4.6, 1.1), 30, (.90, .95, 1), 1.0); c = Cam(34)
    def u(t, d):
        T = max(2.4, d + .1); jalan(p, 'walk', (-.38, -3.35), (-.38, -5.55), t, detik=T); jalan(n, 'walk', (-.08, -2.80), (-.12, -5.00), t, detik=T, mulai=.3); n.putar('spine_01', 5); n.kepala(x=6, z=26 * sin(t * 1.4)); bpy.context.view_layer.update(); W0 = Vector((-.26, (p.r.location.y + n.r.location.y) / 2 + .02, .92)); n.letak('l', W0 + Vector((.02, .05, 0)), (-.25, -.95, .05), (-1, .2, 0), siku=(.7, .5, -.8)); n.rileks('l'); w = cengkeram(p, 'l', n, 'l', (-.3, -.2, .9), q=.75); p.kepala(x=8, z=8); p.ekspresi(takut=.6, marah=.3, kedip=kd(t)); n.ekspresi(takut=.6, sedih=.3, kedip=kd(t, 3)); p.rambut(t, 0); n.rambut(t, .4); M_.update(t); a, b = shake(t, .008); y = p.r.location.y; e = ease(t / d); c.at((.85 + a, y - 2.7, 1.38 + b), (-.18, y + .35, 1.0))
    return u
def s12b():
    M_ = Makam(rumput=2500); p = bapak3((-.38, -4.5, 0), 0, 0); muka(p, 8, (.75, -.35, .15), (.92, .96, 1)); c = Cam(74); tk = max(.25, W('s12b', 'kebuka', .5) - .15)
    def u(t, d): lepas(p) if False else None; tegak(p, t * .3); p.r.location.z += .012 * abs(sin(t * 4.5)); p.kepala(x=2, z=-20 * ease(t / .6)); q = ease((t - tk) / .35); kerah(p, 1.15 * q); p.ekspresi(takut=.55, kedip=kd(t)); p.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); h = titik(p, 'neck_01', True); c.at((h.x + 1.02 - .16 * e + a, h.y - .50 + .06 * e, h.z + .02 + b), (h.x + .01, h.y - .01, h.z + .005))
    return u
def s12c():
    M_ = Makam(rumput=1500); p = bapak3((-.38, -4.5, 0), 0, 1.15); muka(p, 8, (.75, -.35, .15), (.92, .96, 1)); c = Cam(100)
    def u(t, d): tegak(p, t * .3); p.r.location.z += .010 * abs(sin(t * 4.5)); p.kepala(x=2, z=-20 - 5 * ease(t / d)); p.ekspresi(takut=.55, kedip=kd(t)); p.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(p, 'neck_01', True); c.at((h.x + .95 - .20 * e + a, h.y - .44 + .06 * e, h.z - .01 + b), (h.x + .01, h.y - .01, h.z - .025))
    return u
# ---------- s13-s14
LJ = lambda: linggis()
def s13a():
    malam_r(); R = Rumah(tamu=.75, kamar=.25, isi_=False, tanpa=('kanan',)); pintu_kamar(1.45); n = laras3((1.42, 1.93, 0), -pi / 2); m = dimas((1.70, 1.55, 0), -pi / 2 - .25); p = bapak3((-.98, .85, 0), 0); g = linggis(); isi((2.7, 1.3, 1.8), (1.5, 1.8, 1.0), 15, BR, .6); isi((-.4, 2.8, 2.0), (-1, 1.0, 1.1), 15, KN, .7); c = Cam(38)
    def u(t, d): tegak(n, t * .3); q = ease((t - .2) / .8); n.r.location.x, n.r.location.y = 1.44, 1.84 + .04 * q; n.putar('spine_02', 4 * q); n.kepala(x=2, z=16); n.rambut(t, 0); tegak(m, t * .3); m.kepala(x=-14, z=-6); bpy.context.view_layer.update(); m.letak('r', (1.56, 1.70, .78), (-.6, .7, .1), (-.2, .2, -1), siku=(.5, -.5, -1)); m.jari('r', 52, 40); m.ekspresi(kedip=0); m.rambut(t, 0); tegak(p, t * .3); bpy.context.view_layer.update(); pegang_linggis(p, g, p.r.location + Vector((0, -.30, 1.02)), .25); p.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((2.55 - .10 * e + a, 2.66, 1.66 + b), (.55, 1.62, 1.04))
    return u
def jaga_l(kuat=1, y=.95, **a): R = tamu_malam(.5 * kuat, **a); p = bapak3((-.98, y, 0), 0); g = linggis(); return R, p, g
def s13b():
    R, p, g = jaga_l(); isi((-2.2, .4, 1.7), (-1, .9, 1.2), 13, KN, .5); isi((.2, .4, 1.6), (-1, .9, 1.2), 11, BR, .5); c = Cam(40)
    def u(t, d): tegak(p, t * .4); s_ = sin(t * 2.2); p.putar('spine_02', 4); p.kepala(x=6, z=-2); bpy.context.view_layer.update(); pegang_linggis(p, g, p.r.location + Vector((0, -.31, 1.04 + .008 * s_)), .22 + .02 * s_); [p.jari(k, 58 + 6 * s_, 40) for k in 'lr']; p.ekspresi(takut=.6, sedih=.3, kedip=kd(t)); p.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((.42 - .06 * e + a, -.02 + .06, 1.36 + b), (-.98, .82, 1.12))
    return u
def s14a():
    f = IP2.s11a(); return lambda t, d: f(min(t, 2.35), d)
def s14b():
    H = Halaman(tamu=.6, kamar=.25, kabut=1.0); p = Ibu_((-1.0, -.72, 0), pi); light('AREA', (-2.2, -4.6, 3.4), 60, (.70, .82, 1), 1.0, target=(-1, -.7, 1.0), gl=False); c = Cam(42)
    def u(t, d): p.update(t); H.update(t); e = ease(t / d); c.at((-1.42 + .12 * e, -5.0 + .75 * e, 1.22), (-.98, -.6, 1.08))
    return u
# ---------- s15-s16 pintu
DR_ = (0, .62, 1.28, 1.95, 2.6, 3.2)
def dorong(t, t0): return sum(math.exp(-(t - t0 - k) * 5.5) * (1 - math.exp(-(t - t0 - k) * 40)) for k in DR_ if t > t0 + k)
def s15a():
    R = tamu_malam(.5, grendel=0); G = [grendel3(R, z) for z in (1.36, 1.18)]; p = bapak3((-.98, .42, 0), 0); isi((-2.3, 1.3, 1.7), (-1, .3, 1.2), 10, KN, .5); isi((.3, 1.4, 1.6), (-1, .3, 1.2), 8, BR, .5); light('AREA', (-.7, -1.0, 1.6), 18, BU, .5, target=(-.6, .6, 1.2), gl=False); c = Cam(37); t0 = max(.15, W('s15a', 'didorong', .5) - .05)
    def u(t, d):
        g = dorong(t, t0); R.p.rotation_euler.z = .050 * g; tegak(p, t * .2); y = .47 + .050 * g; p.r.location.x, p.r.location.y = -1.02, y; p.r.rotation_euler.z = -.85; p.putar('spine_01', 10, 0, 6); p.putar('spine_02', 10); p.putar('thigh_r', -26, -4); p.putar('calf_r', 30); p.putar('thigh_l', 16, 4); p.kepala(x=10, z=16); bpy.context.view_layer.update(); p.letak('l', (-.88, .040 + .03 * g, 1.10), (-.35, 0, .9), (0, -1, 0), siku=(.6, .6, -.8)); p.rileks('l', .4); p.letak('r', (-1.18, .040 + .018 * g, 1.02), (.2, 0, 1), (0, -1, 0), siku=(-.6, .7, -.6)); p.rileks('r', .4); p.ekspresi(takut=.7, marah=.55, kedip=.35 * min(1, g)); p.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-2.45 + .08 * e + a, 1.75 - .05 * e, 1.42 + .012 * g + b), (-.92, .22, 1.14 + .006 * g))
    return u
def cu_grendel(ke, lens=50):
    R = tamu_malam(.45, grendel=0, tanpa=('kiri', 'sekat')); G = [grendel3(R, z) for z in (1.36, 1.18)]; isi((-1.35, .8, 1.8), (-.7, 0, 1.25), 6, KN, .35); isi((-.1, .9, 1.4), (-.7, 0, 1.25), 5, BR, .35); light('AREA', (-.5, -.9, 1.4), 14, BU, .4, target=(-.55, .4, 1.25), gl=False); return R, G, Cam(lens)
def s15b():
    R, G, c = cu_grendel(0); tl = max(.55, W('s15b', 'lepas', .9)); e_, sk = G[0]; r0 = [s.location.copy() for s in sk]; V_ = [Vector((x, y, z)) for x, y, z in ((-.3, 1.3, .4), (-.1, 1.7, -.1), (.2, 1.2, .5), (.3, 1.6, .1))]
    def u(t, d):
        g = dorong(t, .05) + dorong(t, tl - .02); R.p.rotation_euler.z = .030 * g + .030 * (t > tl); k = max(0, t - tl); q = min(1, max(0, (t - .15) / max(.2, tl - .15)))
        for s, r, v in zip(sk, r0, V_): s.location = r + Vector((0, .020 * q, 0)) if k == 0 else r + Vector((0, .020, 0)) + v * k * .7 + Vector((0, 0, -4.9 * k * k)); s.rotation_euler = (k * 14, q * 9, k * 9)
        e_.location = Vector((.735, .026 + .010 * q + .55 * k, 1.36 - 4.2 * k * k)); e_.rotation_euler = (-2.4 * k, .10 * q + 3.2 * k, 0); a, b = shake(t, .003); c.at((-1.12 + a, .84, 1.44 + .006 * g + b), (-.69, .02, 1.27 + .004 * g))
    return u
def s15c():
    R, G, c = cu_grendel(1, 46); G[0][0].scale = (0, 0, 0); [s.__setattr__('scale', (0, 0, 0)) for s in G[0][1]]; tl = max(.75, W('s15c', 'kedua', 1.0) + .10); e_, sk = G[1]; r0 = [s.location.copy() for s in sk]
    def u(t, d):
        g = dorong(t, .05) + dorong(t, tl - .30) + 1.3 * dorong(t, tl); R.p.rotation_euler.z = .035 + .035 * g + .06 * (t > tl); k = max(0, t - tl); q = min(1, t / tl); e_.location = Vector((.735, .026 + .016 * q + .6 * k, 1.18 - 4.2 * k * k)); e_.rotation_euler = (-2.6 * k, -.30 * q * q - 3 * k, .22 * q); [s.__setattr__('location', r + Vector((0, .018 * q + .8 * k, -4.9 * k * k + (i - 1.5) * .3 * k))) for i, (s, r) in enumerate(zip(sk, r0))]; a, b = shake(t, .003); c.at((-.98 + a, .74, 1.92 + .006 * g + b), (-.69, .05, 1.17 + .004 * g))
    return u
def jebol(kabut=1.0, k=.45, tanpa=(), sudut=1.52, muka_=True, **a):
    """Ruang tamu dengan pintu depan terbuka paksa; kabut dan cahaya bulan masuk."""
    H = Halaman(tamu=k, kamar=.2, kabut=1.2, kasur=False, grendel=0, tanpa=tanpa, pintu=sudut, **a); suasana(.013, (.0105, .0195, .0290), (.0130, .0230, .0400)); light('AREA', (-1.2, -3.0, 3.0), 150, BU, .7, target=(-1.0, 1.4, .1), gl=False); K_ = [(ball((0, 0, -90), 1, bpy.data.materials['uap_s'], None, 3), x, y, r) for x, y, r in ((-1.3, -.4, .55), (-.7, .2, .5), (-1.1, .8, .6), (-.4, .9, .5))]
    for o, *_ in K_: o['tempel'] = 1; o.visible_shadow = False
    def f(t, m=1): H.update(t); [(o.__setattr__('location', (x + .10 * sin(t * .8 + i), y + .22 * t * m, .16)), o.__setattr__('scale', (r * 1.4, r * 1.3, r * .50))) for i, (o, x, y, r) in enumerate(K_)]
    return H, f
def s16a():
    H, f = jebol(tanpa=('belakang_t',), k=.40); p = IbuW((-1.0, -.42, 0), pi); isi((-1.5, 1.5, 2.1), (-1, -.3, 1.2), 34, (.74, .86, 1), .6); b_ = bapak3((-1.95, 1.05, 0), 0); c = Cam(35); tj = max(.22, W('s16a', 'jebol', .6) - .06)
    def u(t, d): q = ease((t - tj) / .16); g = math.exp(-max(0, t - tj) * 5) * sin(max(0, t - tj) * 38) if t > tj else 0; H.R.p.rotation_euler.z = .05 + 1.50 * q + .06 * g; f(max(0, t - tj)); p.update(t * .4); tegak(b_, t * .2); b_.r.location.x, b_.r.location.y = -1.62 - .38 * q, .62 + .55 * q; b_.r.rotation_euler.z = .7; b_.putar('spine_02', -10 * q); b_.kepala(x=2, z=10); b_.rambut(t, 0); e = ease(t / d); c.at((-.62 - .10 * e, 4.45 - .55 * e, 1.42 + .02 * g), (-1.02, .2, 1.08 + .012 * g))
    return u
def s16b():
    H, f = jebol(k=.35); p = IbuW((-1.0, .12, 0), pi); isi((-1.45, 1.1, 1.9), (-1, .25, 1.36), 4.2, (.74, .86, 1), .22); isi((-.45, .9, 1.1), (-1, .25, 1.36), .8, (.8, .88, 1), .3); c = Cam(74)
    def u(t, d): p.update(t * .3); f(t); p.r.rotation_euler.z = pi - .22 * ease((t - .3) / .8); q = ease((t - .35) / .6); p.lirik(-.0036 * q, -.0004); e = ease(t / d); c.at((-1.28 + .02 * e, 1.52 - .14 * e, 1.43), (-.995, .28, 1.385))
    return u
# ---------- s17-s18
def s17a():
    H, f = jebol(tanpa=('sekat',), k=.5); p = IbuW((-1.0, .12, 0), pi); b_ = bapak3((-1.0, 1.12, 0), 0); g = linggis(); isi((.7, 1.8, 1.8), (-1, .7, 1.2), 14, KN, .6); isi((.6, .1, 1.8), (-1, .7, 1.2), 10, BR, .6); c = Cam(35)
    def u(t, d): f(t); p.update(t * .4); tegak(b_, t * .3); q = ease((t - .05) / .45); s_ = .010 * sin(t * 37); b_.putar('spine_02', -3); b_.putar('thigh_l', -8, 8); b_.putar('thigh_r', 6, -8); b_.kepala(x=-2 + s_ * 60); bpy.context.view_layer.update(); pegang_linggis(b_, g, b_.r.location + Vector((0, -.38 * q - .05, 1.02 + .20 * q + s_)), .02 + s_, .30); b_.ekspresi(takut=.7, sedih=.6, kedip=kd(t)); b_.rambut(t, 0); a, b = shake(t, .005); e = ease(t / d); c.at((1.32 - .10 * e + a, 1.05, 1.36 + b), (-1.0, .66, 1.06))
    return u
def s17b():
    H, f = jebol(k=.5); b_ = bapak3((-1.0, 1.12, 0), 0); g = linggis(); muka(b_, 15, (.55, -.75, .30), (1, .82, .62)); isi((-2.0, .5, 1.6), (-1, 1.1, 1.5), 10, BR, .5); H_ = b_.m; e_ = empty('tangis'); e_['tempel'] = 1; am = mat('air_mata', (.75, .82, .86), .05, coat=1, alpha=.45); T_ = [ball((q * .034, H_['cy'] - H_['b'] - .001, H_['ez'] - .030), (.0024, .0022, .0045), am, e_, 3) for q in (-1, 1)]; c = Cam(60)
    def u(t, d): f(t); tegak(b_, t * .3); b_.putar('spine_02', 7); b_.kepala(x=-3 + 1.4 * sin(t * 9), z=2); bpy.context.view_layer.update(); pegang_linggis(b_, g, b_.r.location + Vector((0, -.42, 1.20 + .008 * sin(t * 37))), .02, .30); ucap_tokoh(b_, 'BAPAK', 's17b', t, sedih=.85, marah=.45); tempel(b_, 'head', e_); [o.location.__setattr__('z', -.022 * ((t * .7 + .4 * i) % 1)) for i, o in enumerate(T_)]; b_.rambut(t, 0); a, b = shake(t, .006); e = ease(t / d); muka_k(c, b_, 0, 40, 1.27 - .10 * e, -.02 + b, .02, (a, 0))
    return u
def s17c():
    H, f = jebol(k=.35); p = IbuW((-1.0, .12, 0), pi); isi((-1.45, 1.1, 1.9), (-1, .25, 1.36), 4.2, (.74, .86, 1), .22); isi((-.45, .9, 1.1), (-1, .25, 1.36), .8, (.8, .88, 1), .3); c = Cam(66)
    def u(t, d): p.update(t * .3); f(t); p.r.rotation_euler.x = -.03 * ease(t / 1.2); p.lirik(-.0036, -.0004); e = ease(t / d); c.at((-1.34 + .03 * e, 1.60 - .22 * e, 1.40), (-.995, .28, 1.375))
    return u
JL = [Vector(v) for v in ((-1.0, .12, 0), (-.55, .95, 0), (-.05, 1.60, 0), (.42, 2.05, 0))]
def s18a():
    H, f = jebol(tanpa=('belakang_t', 'plafon'), k=.6); p = Ibu_(JL[0], pi); b_ = bapak3((-1.45, 1.30, 0), 0); g = linggis(); isi((-1.9, 3.5, 2.2), (-.6, 1.2, .9), 20, BR, .8); isi((.3, 3.2, 1.9), (-.8, 1.2, 1.0), 9, KN, .6); c = Cam(29); D_ = DUR('s18a', 4); mt = [.24 * D_, .52 * D_, .80 * D_]
    def u(t, d):
        f(t); i = min(2, sum(t > m for m in mt)); u_ = max(0, min(1, (t - mt[i] + .42) / .42)); q = JL[i].lerp(JL[i + 1], ease(u_)); p.update(t, mt); z = p.r.location.z; p.r.location = (q.x, q.y, z); dv = JL[i + 1] - JL[i]; p.r.rotation_euler.z = math.atan2(dv.x, -dv.y); tegak(b_, t * .3); w = ease((t - .5) / 1.2); b_.r.rotation_euler.z = .35 + .85 * w; b_.kepala(x=4, z=30 * w); bpy.context.view_layer.update(); k = max(0, t - .30 * D_); P0 = Vector((-1.36, 1.00, 1.05))
        if k == 0: pegang_linggis(b_, g, P0, .02, .26)
        else: h = max(.02, P0.z - 4.9 * k * k); g.location = (P0.x, P0.y, h); g.rotation_euler = (0, .9 * k if h > .02 else .0, .1 + .6 * min(k, .45)); pegang_dua(b_, P0, .26, .7); [b_.rileks(x, 1) for x in 'lr']
        b_.ekspresi(takut=.7, sedih=.6); b_.rambut(t, 0); e = ease(t / d); c.at((-1.55 + .10 * e, 4.75 - .15 * e, 1.75), (-.72 + .62 * e, 1.35, .88))
    return u
def s18b():
    H, f = jebol(tanpa=('kanan',), k=.6, isi_=False) if False else jebol(tanpa=('kanan',), k=.6); pintu_kamar(1.45); n = laras3((1.50, 1.78, 0), -pi / 2); p = IbuW(JL[2], pi / 2); isi((1.0, 1.0, 2.0), (.1, 1.8, 1.3), 0, BR, .5); isi((.75, 2.2, 1.95), (.1, 1.75, 1.35), 9, (.74, .86, 1), .3); isi((2.8, 1.4, 1.8), (1.6, 2.0, 1.2), 9, BR, .5); c = Cam(44); tl = max(.55, W('s18b', 'lompat', .4) + .25)
    def u(t, d): f(t); p.update(t, [tl], (-.62, 1.92, 0), (.12, 2.08, 0)); p.r.rotation_euler.z = pi / 2; p.lirik(-.0010, 0); tegak(n, t * .3); n.putar('spine_02', -5 * ease((t - tl) / .2)); n.kepala(x=2, z=2); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((2.62 - .06 * e + a, 2.30, 1.52 + b), (.15, 1.96, 1.18))
    return u
# ---------- s19
def s19a():
    R = malam_k(.35, kasur=False); m = dimas((2.2, 1.9, 0), -pi / 2); muka(m, 6.5, (-.75, -.45, .25), (.74, .86, 1)); isi((1.6, 2.9, 1.3), (2.2, 1.9, .9), 3, KN, .4); c = Cam(64)
    def u(t, d): tegak(m, t * .2); q = ease((t - .12) / .22); m.putar('spine_03', -6 * q); m.kepala(x=-10 - 6 * q + .8 * sin(t * 41) * q, z=0); m.ekspresi(teriak=q, takut=.15, kedip=0); m.rambut(t, 0); s_ = .004 * sin(t * 39) * q; a, b = shake(t, .004); e = ease(t / d); h = titik(m, 'head', False); c.at((h.x - 1.10 + .16 * e + a, h.y - .78 + .10 * e, h.z + .02 + b + s_), (h.x, h.y, h.z + .005 + s_))
    return u
def noda_lantai(titik_, akhir=None):
    m = mat('tanah_basah', (.078, .042, .023), .35, color2=(.045, .025, .015), nscale=14, coat=.35, bump=.5, bscale=60); g = random.Random(5)
    for x, y in titik_:
        for _ in range(7): a, r = g.uniform(0, 6.3), g.uniform(0, .075); o = ball((x + r * cos(a), y + r * sin(a), .001), (g.uniform(.030, .062), g.uniform(.028, .055), .0045), m, None, 3); o['tempel'] = 1
        for _ in range(8): a, r = g.uniform(0, 6.3), g.uniform(.10, .22); o = ball((x + r * cos(a), y + r * sin(a), .001), (g.uniform(.005, .013),) * 2 + (.003,), m, None, 2); o['tempel'] = 1
JJ = [(-1.0, .15), (-.78, .55), (-.55, .95), (-.30, 1.28), (-.05, 1.60), (.20, 1.84), (.45, 2.05), (.72, 2.12)]
def s19b():
    H, f = jebol(tanpa=('belakang_t', 'plafon') if False else ('belakang_t',), k=.7); noda_lantai(JJ); L_ = [o for o in bpy.context.scene.objects if o.type == 'LIGHT' and o.data.type == 'POINT']; E0 = [o.data.energy for o in L_]; bm = next(q for q in bpy.data.materials['bohlam_i'].node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); isi((-2.0, 3.4, 2.0), (-.6, 1.2, .6), 10, BU, .9); s2 = isi((.2, 3.4, 1.9), (-.6, 1.2, .8), 9, KN, .7); c = Cam(31); tn = max(.85, W('s19b', 'nyala', 1.4) - .10)
    def u(t, d): k = 0 if t < tn else (1 if int((t - tn) * 15) % 3 != 1 else .1) if t < tn + .45 else 1; [o.data.__setattr__('energy', e * k) for o, e in zip(L_, E0)]; bm.inputs['Emission Strength'].default_value = .2 + 12 * k; s2.data.energy = 9 * k; f(t); e = ease(t / d); c.at((-.45 - .05 * e, 4.55 - .20 * e, 1.70), (-.62, .9, .92))
    return u
def s19c():
    H, f = jebol(tanpa=('plafon', 'sekat') if False else ('plafon',), k=.8); noda_lantai(JJ); isi((-.5, 1.2, 2.2), (.4, 2.0, 0), 9, (1, .85, .66), .7); isi((-.2, 3.2, 1.9), (.4, 2.0, 0), 6, BR, .6); c = Cam(34)
    def u(t, d): f(t); e = ease(t / d); x = -.55 + 1.10 * e; c.at((x - .28, 1.02 + .72 * e, 2.12), (x + .02, 1.36 + .70 * e, 0))
    return u
# ---------- s20 pilihan
def s20a():
    H, f = jebol(k=.6, sudut=1.45); b_ = bapak3((-.05, .40, 0), pi); isi((-1.0, 1.7, 1.7), (-.05, .4, .7), 11, KN, .6); isi((.8, 1.6, 1.5), (-.05, .4, .7), 7, BR, .6); c = Cam(47)
    def u(t, d): f(t); lantai_b(b_, t, -.10, .36); b_.kepala(x=16, z=-20, y=5); b_.ekspresi(sedih=.9, takut=.4, kedip=.4); b_.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(b_, 'head', False); c.at((h.x - .85 + a, h.y + 1.55 - .06 * e, h.z + .16 + b), (h.x, h.y, h.z - .06))
    return u
def s20b():
    M_ = Makam(malam=True); isi((1.6, -4.0, 2.8), (.9, -1.4, .1), 34, (.70, .82, 1), .8); c = Cam(35)
    def u(t, d): M_.update(t); e = ease(t / d); c.at((.92, -4.35 + .25 * e, 1.85), (.74, -.95, .28))
    return u
# ---------- sampul
def s90c():
    M_ = Makam(); n = laras3((1.0, -2.24, 0), pi); isi((.2, -3.4, 2.2), (.9, -1.8, .4), 20, (.92, .96, 1), .9); c = Cam(38)
    def u(t, d): jongkok(n, 0, .98, -2.20, pi); n.putar('spine_02', 14); n.kepala(x=16, z=-10); bpy.context.view_layer.update(); n.letak('r', (1.30, -1.86, .27), (-.12, .85, -.50), (0, -.4, -1), siku=(.9, -.3, -.2)); n.rileks('r', .7); lutut_tangan(n, 'l'); n.rambut(0, 0); M_.update(1); c.at((-.42, -4.10, 1.50), (.72, -1.45, .56))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
