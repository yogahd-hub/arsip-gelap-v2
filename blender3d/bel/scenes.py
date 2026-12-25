"""Bel Kamar Tujuh: perawat jaga, bel dari kamar kosong. 18 shot."""
import os, sys, math, random
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B)
import kit, bpy, numpy as np
from kit import *; from alat import *; from manusia import Manusia
from mathutils import Vector, Matrix
TB = os.path.join(B, 'bel', 'tokoh.blend'); sin, cos, pi = math.sin, math.cos, math.pi
TL = (.78, .95, .90); BL = (.42, .62, 1); WR = (1, .62, .30); RD = (1, .05, .025)
def suasana(pagi=False):
    kit.FOG.update(color=(.20, .21, .19) if pagi else (.010, .020, .019), k=.05 if pagi else .045); bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.20, .21, .20, 1) if pagi else (.010, .017, .018, 1)
def bahan():
    return dict(tb=mat('tembok', (.36, .37, .31), .85, color2=(.20, .20, .15), nscale=1.6, bump=.25, bscale=20), hj=mat('panel_hijau', (.045, .125, .105), .45, color2=(.025, .070, .058), nscale=2.2, bump=.15, bscale=14), ls=mat('lis', (.02, .05, .045), .5), ky=mat('pintu_rs', (.26, .28, .23), .5, color2=(.14, .15, .115), nscale=3, bump=.12, bscale=30), bs=mat('besi_putih', (.44, .45, .41), .38, color2=(.17, .11, .06), nscale=9, bump=.15), kr=mat('krom', (.45, .46, .46), .22, metal=1), sp=mat('seprai', (.50, .53, .50), .85, color2=(.36, .39, .37), nscale=4, bump=.45, bscale=14), pl=mat('plafon', (.25, .26, .23), .9, color2=(.13, .13, .10), nscale=1.1), ht=mat('hitam_r', (.012, .012, .013), .4), pt=mat('putih_r', (.55, .56, .52), .4))
def lantai(x0, x1, y0, y1, u=.40):
    """Ubin lama selang-seling, satu mesh dua bahan."""
    a = mat('ubin_a', (.19, .185, .15), .20, color2=(.10, .095, .075), nscale=3, bump=.05, coat=.3); b = mat('ubin_b', (.050, .062, .055), .20, color2=(.028, .034, .030), nscale=3, bump=.05, coat=.3); V, F, M = [], [], []; nx, ny = math.ceil((x1 - x0) / u), math.ceil((y1 - y0) / u)
    for i in range(nx):
        for j in range(ny): x, y = x0 + i * u, y0 + j * u; g = .003; k = len(V); V += [(x + g, y + g, 0), (x + u - g, y + g, 0), (x + u - g, y + u - g, 0), (x + g, y + u - g, 0)]; F.append((k, k + 1, k + 2, k + 3)); M.append((i + j) % 2)
    o = mesh('lantai', V, F, a, None, False); o.data.materials.append(b); o.data.polygons.foreach_set('material_index', M); mesh('nat', [(x0, y0, -.004), (x1, y0, -.004), (x1, y1, -.004), (x0, y1, -.004)], [(0, 1, 2, 3)], mat('nat', (.03, .03, .025), .8), None, False)
def dinding(a, b, H=3.1, t=.12):
    """Dinding tegak dari a ke b (xy) dengan panel hijau setinggi 1,25 m; sisi dalam = kiri arah a->b."""
    m = bahan(); a, b = Vector((*a, 0)), Vector((*b, 0)); L = (b - a).length; e = empty('dinding', (a + b) / 2); e.rotation_euler.z = math.atan2(b.y - a.y, b.x - a.x); box((0, -t / 2, H / 2), (L, t, H), m['tb'], e, 0); box((0, .004, .62), (L, .008, 1.24), m['hj'], e, 0); box((0, .010, 1.255), (L, .02, .04), m['ls'], e, .004); box((0, .010, .06), (L, .02, .12), m['ls'], e, .004); return e
def pintu(loc, rz, no, tulis=None):
    """Pintu kamar, muka menghadap -Y sebelum diputar, muka daun di y=0."""
    m = bahan(); e = empty('pintu', loc); e.rotation_euler.z = rz; k = m['ls']
    for q in (-1, 1): box((q * .53, .0, 1.08), (.09, .10, 2.16), k, e, .006)
    box((0, 0, 2.20), (1.15, .10, .09), k, e, .006); box((0, .02, 1.07), (.97, .045, 2.13), m['ky'], e, .004); box((0, -.004, 1.60), (.30, .012, .50), k, e, .01); box((0, -.011, 1.60), (.25, .01, .45), mat('kaca_rs', (.02, .03, .03), .08, coat=1), e, .004); box((0, -.004, .30), (.86, .006, .38), m['kr'], e, .002)
    tube([(.39, -.004, 1.02), (.39, -.055, 1.02), (.30, -.055, 1.02)], .010, m['kr'], e); box((0, -.008, 1.98), (.20, .012, .17), m['pt'], e, .006); teks(str(no), .13, m['ht'], e, (0, -.016, 1.98))
    s = mat('lampu_bel' + str(no), (.10, .02, .018), .3, emit=RD, power=0); box((0, -.02, 2.42), (.20, .06, .11), m['ht'], e, .01); ball((0, -.055, 2.42), (.055, .035, .042), s, e, 3); e['no'] = no; return e, s
class Lorong:
    """Lorong bangsal sepanjang Y; pintu 7 di kiri (x=-1.25) y=8."""
    def __init__(s, y0=-5, y1=25, mati=()):
        m = bahan(); lantai(-1.25, 1.25, y0, y1, .5); dinding((-1.25, y1), (-1.25, y0)); dinding((1.25, y0), (1.25, y1)); dinding((1.25, y1), (-1.25, y1)); dinding((-1.25, y0), (1.25, y0)); box((0, (y0 + y1) / 2, 3.14), (2.7, y1 - y0, .08), m['pl'], bevel=0); s.l = []; s.p = {}
        for n, y in ((5, 0), (7, 8), (9, 16)): s.p[n] = pintu((-1.20, y, 0), pi / 2, n)
        for n, y in ((4, -1), (6, 4), (8, 12), (10, 20)): s.p[n] = pintu((1.20, y, 0), -pi / 2, n)
        for i, y in enumerate(range(int(y0) + 2, int(y1), 4)):
            g = mat(f'tabung{i}', (.8, .9, .85), .3, emit=TL, power=0 if i in mati else 9); box((0, y, 3.07), (.20, 1.25, .05), m['bs'], bevel=.005); tube([(0, y - .55, 3.02), (0, y + .55, 3.02)], .018, g); s.l.append((light('AREA', (0, y, 2.99), 0 if i in mati else 46, TL, .2, target=(0, y, 0), sy=1.1), g, y, i in mati))
        for y in (2.2, 10.4): box((1.02, y, .44), (.36, 1.3, .05), m['ky'], bevel=.01); [box((1.02 + a * .13, y + b * .55, .21), (.03, .03, .42), m['kr'], bevel=.003) for a in (-1, 1) for b in (-1, 1)]
        for y in (6.1, 13.8): box((-1.235, y, 1.75), (.03, .42, .56), m['ls'], bevel=.006); box((-1.215, y, 1.75), (.01, .36, .50), m['pt'], bevel=0)
    def kedip(s, i, k): a, g, *_ = s.l[i]; a.data.energy = 46 * k; terang(g, 9 * k)
def bel_merah(e, s, k): terang(s, 16 * k)
class Kamar:
    """Kamar 7. Ranjang memanjang X, sisi depan y=2.75 menghadap -Y; tembok belakang y=3.80."""
    T = .56
    def __init__(s, pagi=False, depan=False):
        m = bahan(); lantai(-2, 2, -1.6, 3.8, .4); dinding((2, 3.8), (-2, 3.8)); dinding((-2, 3.8), (-2, -1.6)); dinding((2, -1.6), (2, 3.8)); box((0, 1.1, 3.14), (4.2, 5.6, .08), m['pl'], bevel=0)
        # jendela berteralis
        jd = mat('kaca_malam', (.1, .15, .2), .3, emit=(.95, .93, .82) if pagi else (.25, .42, .75), power=3 if pagi else .9); box((-.55, 3.785, 1.85), (1.16, .04, 1.16), m['ls'], bevel=.006); box((-.55, 3.76, 1.85), (1.02, .02, 1.02), jd, bevel=0); [tube([(-.55 + q * .2, 3.735, 1.33), (-.55 + q * .2, 3.735, 2.37)], .009, m['ls']) for q in range(-2, 3)]; box((-.55, 3.74, 1.85), (1.02, .02, .03), m['ls'], bevel=0)
        gd = mat('gorden', (.13, .17, .14), .9, color2=(.075, .10, .085), nscale=4, bump=.3, bscale=50); tube([(-1.35, 3.66, 2.52), (.25, 3.66, 2.52)], .012, m['kr'])
        for q in (-1, 1): U = 60; x = np.linspace(0, .30, U); V = [(-.55 + q * (.47 + a), 3.66 + .028 * sin(a * 110), z) for z in (2.51, 1.05) for a in x]; o = mesh('gorden', V, [(i, i + 1, U + i + 1, U + i) for i in range(U - 1)], gd)
        # ranjang besi
        r = s.r = empty('ranjang', (0, 0, 0)); x0, x1, y0, y1 = -.95, 1.0, 2.75, 3.62; T = s.T
        for x, h in ((x0, .88), (x1, 1.08)):
            for y in (y0 + .03, y1 - .03): tube([(x, y, .02), (x, y, h)], .019, m['bs'], r); ball((x, y, .03), .03, m['ht'], r, 2)
            tube([(x, y0 + .03, h), (x, y1 - .03, h)], .019, m['bs'], r); tube([(x, y0 + .03, .40), (x, y1 - .03, .40)], .015, m['bs'], r); [tube([(x, y0 + .03 + q * (y1 - y0 - .06) / 5, .40), (x, y0 + .03 + q * (y1 - y0 - .06) / 5, h)], .008, m['bs'], r) for q in range(1, 5)]
        for y in (y0 + .03, y1 - .03): tube([(x0, y, .385), (x1, y, .385)], .018, m['bs'], r)
        s.kasur = box(((x0 + x1) / 2, (y0 + y1) / 2, T - .075), (x1 - x0 - .06, y1 - y0 - .03, .15), m['sp'], r, .045, seg=4); s.kasur['tempel'] = 1
        s.bantal = organic([('s', (.74, 3.20, T + .055), (.17, .27, .062))], .012, mat('bantal', (.58, .60, .56), .85, bump=.35, bscale=18), r, 6); s.selimut = box((-.60, 3.185, T + .035), (.42, .80, .07), mat('selimut', (.10, .19, .22), .95, color2=(.06, .12, .14), nscale=8, bump=.5, bscale=60), r, .03, seg=4)
        # meja kecil, tiang infus
        n = empty('nakas', (-1.45, 3.45, 0)); box((0, 0, .40), (.44, .42, .76), m['bs'], n, .012); box((0, -.215, .55), (.37, .012, .20), m['ky'], n, .006); box((0, -.215, .28), (.37, .012, .28), m['ky'], n, .006); ball((0, -.235, .55), .012, m['kr'], n, 2); lathe('gelas', lambda S, T_: np.stack([(.028 + .006 * S) * np.cos(T_), (.028 + .006 * S) * np.sin(T_), .785 + .11 * S], -1).reshape(-1, 3), 24, 4, mat('gelas_k', (.35, .42, .42), .08, coat=1), n, .002)
        # kotak bel + kabel
        b = s.b = empty('kotak_bel', (1.38, 3.79, 1.42)); box((0, -.02, 0), (.15, .04, .21), m['pt'], b, .008); s.lm = mat('lampu_kotak', (.10, .02, .018), .3, emit=RD, power=0); ball((0, -.045, .055), (.018, .012, .018), s.lm, b, 3); s.tb = ball((0, -.047, -.03), (.021, .010, .021), mat('tombol_batal', (.03, .22, .10), .35), b, 3)
        s.ay = empty('kabel', (1.38, 3.70, 1.30)); kb = mat('kabel', (.46, .45, .40), .5); tube([(0, .05, .02), (0, .012, 0), (0, 0, -.06)], .0045, kb, s.ay); tube([(0, 0, -.05), (0, 0, -.50)], .0045, kb, s.ay); organic([('c', (0, 0, -.51), (0, 0, -.60), .013, .020)], .004, m['pt'], s.ay, 4); s.tk = ball((0, 0, -.622), (.011, .011, .009), mat('tombol_merah', (.42, .02, .015), .35, emit=RD, power=.0), s.ay, 3); s.ay['tempel'] = 1
        s.sorot = light('AREA', (-.55, 3.55, 1.95), 40 if pagi else 15, (1, .93, .78) if pagi else BL, .9, target=(.1, 1.6, .2)); s.merah = light('POINT', (1.38, 3.55, 1.50), 0, RD, .05); s.lampu = light('AREA', (0, 1.6, 3.0), 60 if pagi else 0, TL, 1.0, target=(0, 1.6, 0))
        if depan:   # tembok berpintu + cahaya lorong (untuk bidikan ke arah -Y)
            dinding((-2, -1.6), (-1.0, -1.6)); dinding((.05, -1.6), (2, -1.6)); box((-.475, -1.66, 2.65), (1.05, .12, .9), m['tb'], bevel=0); box((-.475, -3.2, 1.4), (2.6, .05, 2.8), mat('lorong_terang', (.2, .3, .27), .8, emit=(.50, .72, .64), power=1.1), bevel=0); light('AREA', (-.475, -2.2, 2.3), 60, TL, .8, target=(-.3, 1, .6))
    def bel(s, k): terang(s.lm, 20 * k); s.merah.data.energy = 9 * k
    def goyang(s, t, A=.20): s.ay.rotation_euler = (.02 * sin(t * 2.1), A * sin(t * 4.3), 0)
SR = {'baju': (.10, .30, .30), 'celana': (.075, .23, .235), 'sepatu': (.55, .55, .52), 'kancing': (.5, .55, .52), 'kerah': (.44, .48, .46)}
def perawat(loc=(0, 0, 0), rz=0):
    m = Manusia(TB, 'perawat', loc, rz, warna=SR); H = m.m; t = H['top']; hS = H['hS']; k = mat('topi_p', (.58, .60, .58), .7, bump=.15, bscale=80); g = mat('garis_p', (.05, .26, .25), .6)
    e = m.topi = empty('topi_perawat'); a, b = H['a'], H['b']; U = 40; f = np.linspace(-1.15, 1.15, U); V = []
    for h_, s_, z in ((0, 1.08, -.022), (1, 1.12, .038)): V += [(a * s_ * sin(q), H['cy'] - b * s_ * cos(q) * .92 + .035 * h_ * hS, t + (z + .016 - .040 * (1 - cos(q))) * hS - .006) for q in f]
    o = mesh('topi_p', V, [(i, i + 1, U + i + 1, U + i) for i in range(U - 1)], k, e); w = o.modifiers.new('t', 'SOLIDIFY'); w.thickness = .004
    V2 = [tuple(np.array(V[i]) * (1 - q) + np.array(V[U + i]) * q + np.array([sin(f[i]), -cos(f[i]), 0]) * .0035) for q in (.62, .80) for i in range(U)]; mesh('garis_p', V2, [(i, i + 1, U + i + 1, U + i) for i in range(U - 1)], g, e); e['tempel'] = 1
    n = m.papan = empty('papan_nama'); n['tempel'] = 1; bx = m.r.data.bones['spine_03'].head_local; p = o = None
    return m
def rias(m, t=0, angin=.15): bpy.context.view_layer.update(); tempel(m, 'head', m.topi); m.rambut(t, angin)
def isi(p, k=1, sy=-1):   # cahaya pengisi yang ikut tokoh
    e = empty('isi', p); light('AREA', (-1.0, .9 * sy, 2.2), 13 * k, BL, .5, e, target=(0, 0, 1.2), gl=False); light('AREA', (.9, 1.0 * sy, 1.9), 9 * k, TL, .5, e, target=(0, 0, 1.3), gl=False); light('AREA', (.5, -1.0 * sy, 2.3), 12 * k, TL, .4, e, target=(0, 0, 1.3), gl=False); return e
def tangan(par, telunjuk=True, sx=1):
    """Tangan pucat mengarah ke +Z; ujung telunjuk di titik asal."""
    kl = mat('kulit_kolong', (.30, .33, .30), .5, color2=(.12, .11, .105), nscale=13, sss=.1, bump=.3, bscale=110); kk = mat('kuku_k', (.014, .011, .010), .25); e = empty('tangan', (0, 0, 0), par); P = [('c', (.004, .02, -.50), (.002, .012, -.215), .024, .019), ('c', (.002, .012, -.215), (.004, .006, -.135), .026, .030)]; N = []
    for k in range(4):
        x = (k - 0) * .0175 - .0; L = (.100, .108, .100, .080)[k]; a = np.array([x - .004, .006, -.108 - .004 * k])
        if k == 0 and telunjuk: b, c, d = a + [0, -.002, .046], a + [0, 0, .080], np.array([0, 0, -.008])
        else: b, c, d = a + [.002, -.030, .022], a + [.001, -.036, -.012], a + [0, -.016, -.026]
        P += [('c', a, b, .0098, .0082), ('c', b, c, .0084, .0070), ('c', c, d, .0070, .0055)]
        if k == 0 and telunjuk: N.append((d + [0, -.0035, -.012], d + [0, -.005, .001], d + [0, -.004, .012]))
    P += [('c', (-.022, .0, -.165), (-.036, -.016, -.130), .012, .0095), ('c', (-.036, -.016, -.130), (-.026, -.030, -.104), .0092, .0066)]
    organic(P, .0028, kl, e, 3); [tube(n, .0042, kk, e, 8, [1, .8, .1]) for n in N]; return e
class Kolong:
    """Penghuni kolong ranjang: telungkup, wajah di depan, rambut basah menjalar di lantai, dua tangan mencengkeram ubin. Menghadap -Y."""
    def __init__(s, loc, seed=23):
        s.root = empty('kolong', loc); s.root['tokoh'] = 1; sk = mat('kulit', (1, 1, 1), .42, sss=.12, attr=True, bump=.2, bscale=150, coat=.25); s.hd = empty('hd', (0, 0, .150), s.root); s.head = head('muka_k', sk, s.hd, (.42, .47, .43), (.014, .008, .010), .30, seed); s.head.scale = (1.06, 1, 1.02); s.em = mat('mata_k', (.70, .70, .62), .1, emit=(.8, .85, .7), power=.25, coat=1); ir = mat('iris_k', (.02, .02, .02), .1, coat=1); s.eye = []
        for q in (-1, 1): e = empty('mata', (.0325 * q, -.066, .012), s.hd); ball((0, 0, 0), .0145, s.em, e, 3); ball((0, -.0128, 0), (.0040, .0022, .0040), ir, e, 3); s.eye.append(e)
        organic([('c', (0, .10, .115), (0, .30, .125), .062, .10), ('c', (-.17, .30, .11), (.17, .30, .11), .072, .072), ('s', (0, .42, .11), (.19, .27, .09))], .014, mat('kain_k', (.10, .11, .10), .9, color2=(.04, .04, .035), nscale=6, bump=.4), s.root, 6); s.tg = []
        for q in (-1, 1):
            a = empty('lengan', (.235 * q, .10, .034), s.root); s.tg.append(a); kl = mat('kulit_kolong', (.30, .33, .30), .5, color2=(.12, .11, .105), nscale=13, sss=.1, bump=.3, bscale=110); P = [('c', (.0, .20, .035), (0, .02, .006), .026, .020), ('c', (0, .02, .006), (-.01 * q, -.055, .010), .025, .030)]; N = []
            for k in range(4):
                x = (k - 1.5) * .021; L = (.9, 1.05, 1, .8)[k]; p0 = np.array([x - .01 * q, -.078, .006]); p1 = p0 + [x * .30, -.036 * L, .026]; p2 = p1 + [x * .22, -.030 * L, -.010]; p3 = p2 + [x * .05, -.014 * L, -.028]; P += [('c', p0, p1, .0090, .0078), ('c', p1, p2, .0080, .0064), ('c', p2, p3, .0064, .0050)]; N.append((p3 + [0, .002, .006], p3 + [0, -.008, -.002], p3 + [0, -.020, -.006]))
            P += [('c', (-.030 * q, -.03, .004), (-.058 * q, -.062, .008), .011, .009), ('c', (-.058 * q, -.062, .008), (-.062 * q, -.088, -.012), .0085, .006)]; organic(P, .003, kl, a, 3); [tube(n, .0042, mat('kuku_k', (.014, .011, .010), .25), a, 8, [1, .8, .1]) for n in N]
        g = np.random.default_rng(seed); n, K = 5200, 18; s.n, s.K = n, K; hc = bpy.data.hair_curves.new('rambut_k'); hc.add_curves([K] * n); o = s.hr = link(bpy.data.objects.new('rambut_k.helai', hc), s.root, mat('rambut_k', (.006, .006, .006), .28, coat=.4)); a = g.uniform(0, 2 * pi, n); z = g.uniform(.10, 1, n) ** .8; r = np.sqrt(1 - z * z); f = (np.sin(a) < -.35) & (z < .60); a = np.where(f, -a, a); s.D = np.stack([r * np.cos(a), r * np.sin(a), z], 1); s.c = g.integers(0, 70, n); s.cr = g.normal(0, 1, (70, 4)); s.e = g.normal(0, 1, (n, 3)); s.L = g.uniform(.34, .56, n); ra = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); ra.data.foreach_set('value', (np.tile(np.linspace(1, .3, K) ** .7, n) * .0007).astype(np.float32)); s.update(0)
    def update(s, t, buka=1, maju=0, miring=0):
        s.hd.location = (0, -maju, .150 + .012 * sin(t * 1.1)); s.hd.rotation_euler = (-.05, miring + .04 * sin(t * .9), .05 * sin(t * .7)); [setattr(e, 'scale', (1, 1, max(.02, buka))) for e in s.eye]; [setattr(e, 'hide_render', bool(buka < .05)) for q in s.eye for e in q.children]
        for i, p in enumerate(s.tg): p.location.y = .10 - maju * (1.0 if i else .8)
        M = np.array(s.hd.rotation_euler.to_matrix()); D = s.D; b = D * [.082, .099, .117] + [0, .004, .004]; u = np.linspace(0, 1, s.K)[None, :, None]; cr = s.cr[s.c]; sd = np.where(D[:, 0] + .05 * s.e[:, 0] > 0, 1, -1); h0 = s.hd.location.z
        # turun menyusuri sisi kepala lalu menyebar di lantai
        sisi = np.stack([np.where(np.abs(D[:, 0]) < .8, sd * .098, D[:, 0] * .108), np.where(D[:, 1] < 0, D[:, 1] * .050, D[:, 1] * .115 + .015), np.full(s.n, -h0 + .030)], 1); arah = np.stack([sd * (.55 + .35 * np.abs(cr[:, 0])), -.55 + .55 * cr[:, 1], 0 * sd], 1); arah /= np.linalg.norm(arah, axis=1)[:, None]; lt = sisi + arah * (s.L * .8)[:, None]; lt[:, 2] = -h0 + .006 + .006 * np.abs(s.e[:, 2]); v = np.clip(u / .38, 0, 1); w = np.clip((u - .38) / .62, 0, 1); c1 = b + D * [.030, .030, .012]; c1[:, 0] += sd * .020; c2 = sisi + [0, 0, .075]; P = (1 - v) ** 3 * b[:, None] + 3 * (1 - v) ** 2 * v * c1[:, None] + 3 * (1 - v) * v * v * c2[:, None] + v ** 3 * sisi[:, None]; P = P + (lt - sisi)[:, None] * w; P[..., 2] -= 0; k = np.minimum(1, u * 2.5); P[..., 0] += k[..., 0] * (cr[:, 2:3] * .010 + s.e[:, :1] * .006 + .012 * np.sin(w[..., 0] * 7 + cr[:, 3:4] * 4) * w[..., 0]); P[..., 1] += k[..., 0] * (cr[:, 1:2] * .008 + s.e[:, 1:2] * .006)
        Q = np.where(v < 1, P @ M.T, P); q = Q / [.079, .097, .115]; rr = np.linalg.norm(q, axis=-1, keepdims=True); Q = np.where(rr < 1.03, Q * (1.03 / np.maximum(rr, 1e-6)), Q) + np.array(s.hd.location); Q[..., 2] = np.maximum(Q[..., 2], .004); at = s.hr.data.attributes['position']; at.data.foreach_set('vector', Q.astype(np.float32).ravel()); s.hr.data.update_tag()
def panel(loc, rz=0):
    """Papan lampu bel ruang jaga, 10 kamar."""
    m = bahan(); e = empty('panel', loc); e.rotation_euler.z = rz; box((0, .02, 0), (.62, .05, .40), m['bs'], e, .012); box((0, -.008, .155), (.56, .006, .055), m['ls'], e, .003); teks('BEL KAMAR', .036, m['pt'], e, (0, -.013, .155)); L = {}
    for i in range(10): x, z = -.22 + (i % 5) * .11, .055 - (i // 5) * .155; L[i + 1] = mat(f'panel{i + 1}', (.13, .03, .025), .3, emit=RD, power=0); ball((x, -.012, z), (.026, .016, .026), L[i + 1], e, 3); box((x, -.007, z - .062), (.058, .006, .038), m['pt'], e, .003); teks(str(i + 1), .031, m['ht'], e, (x, -.011, z - .062))
    return e, L
# ---------- shot
def s01a():
    suasana(); J = Lorong(mati=(2, 4)); e, s = J.p[7]; g = light('POINT', (-1.0, 8, 2.36), 0, RD, .05); c = Cam(46); light('AREA', (.6, 6.6, 1.6), 5, TL, .5, target=(-1.2, 8, 1.6), gl=False)
    def u(t, d): k = (1 if (t * 1.9) % 1 < .55 else .06) * (t > .35); bel_merah(e, s, k); g.data.energy = 7 * k; J.kedip(3, kedip(t, 4, .3)); q = ease(t / d); a, b = shake(t, .006); c.at((.72 + a, 5.35 + .55 * q, 1.52 + b), (-1.18, 8.0, 1.80))
    return u
def s01b():
    suasana(); K = Kamar(); K.ay.rotation_euler = (0, 0, 0); h = empty('hantu', (1.38, 3.70, .60)); h['tempel'] = 1; w = tangan(h); c = Cam(70, fstop=4); light('AREA', (.75, 3.0, 1.05), 2.6, TL, .25, target=(1.38, 3.7, .62), gl=False); light('AREA', (1.85, 3.2, .75), 2.2, BL, .2, target=(1.38, 3.7, .60), gl=False)
    def u(t, d): q = ease((t - .15) / 1.1); tk = max(0, min(1, (t - 1.3) / .10)); h.location = (1.38, 3.70, .30 + .366 * q + .004 * tk); w.rotation_euler = (.04 * sin(t * 2.3) * (1 - q), 0, .25 * (1 - q)); K.tk.location.z = -.622 + .004 * tk; K.bel(tk * (1 if (t * 1.9) % 1 < .6 else .2)); a, b = shake(t, .003); c.at((1.12 + a, 2.82 + .06 * t / d, .80 + b), (1.38, 3.70, .665), .92)
    return u
def meja():
    m = bahan(); lantai(-3, 3, -2, 3, .4); dinding((3, 2.2), (-3, 2.2)); box((0, .30, .50), (2.6, .55, 1.0), m['hj'], bevel=.01); mj = box((0, .28, 1.02), (2.75, .68, .045), m['ky'], bevel=.01); b = empty('buku', (.02, .30, 1.045)); box((0, 0, .008), (.42, .29, .016), m['ls'], b, .003); [box((q * .10, 0, .020), (.19, .27, .010), m['pt'], b, .004) for q in (-1, 1)]
    l = empty('lampu_meja', (.62, .40, 1.045)); ball((0, 0, .012), (.085, .085, .014), m['ht'], l, 3); tube([(0, 0, .02), (.02, .02, .26), (-.10, -.04, .40)], .009, m['kr'], l); lathe('kap', lambda S, T: np.stack([-.12 + (.030 + .060 * S) * np.cos(T), -.05 + (.030 + .060 * S) * np.sin(T), .42 - .085 * S], -1).reshape(-1, 3), 36, 8, mat('kap', (.03, .13, .10), .35, coat=.5), l, .003); ball((-.12, -.05, .355), .022, mat('bohlam_m', (1, .8, .5), .3, emit=WR, power=30), l, 3); light('SPOT', (.50, .35, 1.42), 26, WR, .04, target=(.1, .30, 1.0), angle=120, blend=.7); light('AREA', (0, .15, 1.10), 1.6, WR, .4, target=(0, .8, 1.5), gl=False); return panel((-.62, 2.16, 1.86))
def s02a():
    suasana(); p, L = meja(); n = perawat((0, 1.04, 0)); n.diam(); n.putar('spine_01', 5); n.putar('spine_03', 5); bpy.context.view_layer.update(); V = {}; V['l'] = raih(n, 'l', (.13, .42, 1.135)); V['r'] = raih(n, 'r', (-.11, .43, 1.135)); light('AREA', (-1.2, -.8, 2.4), 13, BL, .6, target=(0, .9, 1.3), gl=False); light('AREA', (1.1, 1.8, 2.5), 14, TL, .4, target=(0, .9, 1.4), gl=False); c = Cam(46); light('AREA', (0, 1.0, 2.9), 7, TL, 1, target=(0, 1.6, 1.4))
    def u(t, d): v = list(V['r']); v[2] += .9 * sin(t * 7); v[3] += 1.6 * sin(t * 3.1); pasang(n, 'l', V['l']); pasang(n, 'r', v); n.kepala(x=16 + 2 * sin(t * .9), z=-5 * sin(t * .6)); n.ekspresi(kedip=1 if .9 < t % 2.4 < 1.0 else 0); rias(n, t); a, b = shake(t, .007); q = ease(t / d); c.at((.35 + a, -2.25 + .35 * q, 1.62 + b), (-.02, .8, 1.40))
    return u
def s02b():
    suasana(); p, L = meja(); g = light('POINT', (-.73, 1.98, 1.76), 0, RD, .04); c = Cam(60, fstop=5.6); light('AREA', (-1.1, 1.0, 2.4), 3, TL, .4, target=(-.62, 2.16, 1.86), gl=False)
    def u(t, d): nyala = t > .95; k = nyala * (1 if ((t - .95) * 1.9) % 1 < .6 else .1); terang(L[7], 18 * k); g.data.energy = 1.4 * k; q = ease(t / d); a, b = shake(t, .003); c.at((-.40 + .02 * q + a, .72 + .30 * q, 1.90 + b), (-.63, 2.13, 1.845))
    return u
def s03a():
    suasana(); J = Lorong(mati=(3,)); e, s = J.p[7]; m = bahan(); g = empty('gantungan', (0, -.012, 1.27), e); tube([(-.07, 0, .10), (0, 0, .155), (.07, 0, .10)], .0025, m['ht'], g); box((0, 0, .05), (.26, .008, .10), m['pt'], g, .004); teks('KOSONG', .055, mat('merah_t', (.35, .02, .015), .5), g, (0, -.007, .05)); r = light('POINT', (-1.0, 8, 2.30), 0, RD, .05); c = Cam(58, fstop=5); light('AREA', (-.3, 7.1, 1.9), 3.5, TL, .4, target=(-1.2, 8, 1.4), gl=False)
    def u(t, d): k = 1 if (t * 1.9) % 1 < .6 else .1; bel_merah(e, s, k); r.data.energy = 5 * k; g.rotation_euler.y = .06 * sin(t * 2.6) * math.exp(-t * .35); q = ease(t / d); a, b = shake(t, .004); c.at((.75 - .30 * q + a, 7.35 + .15 * q, 1.42 + b), (-1.18, 7.98, 1.42))
    return u
def s03b():
    suasana(); J = Lorong(y1=29, mati=(4,)); n = perawat((.10, 0, 0), pi); I = isi((.1, 0, 0), .55, 1); c = Cam(40)
    def u(t, d): y = 1.2 + .95 * t; n.r.location.y = y; I.location.y = y; n.langkah(.95 * t, 0, .8); n.kepala(z=16 * sin(t * 1.1), x=2); n.ekspresi(takut=.35); J.kedip(2, kedip(t, 3, .5)); J.kedip(1, kedip(t, 9, .35)); rias(n, t, .3); a, b = shake(t, .012); c.at((.42 + a, y + 2.75, 1.36 + b), (.06, y, 1.20))
    return u
def s04a():
    suasana(); K = Kamar(); n = perawat((-.28, -.35, 0), pi); I = isi((-.28, -.35, 0), .35, 1); light('SPOT', (-.3, -1.5, 2.5), 90, TL, .2, target=(.1, 2.9, .4), angle=62, blend=.6); c = Cam(30)
    def u(t, d): j = .75 * min(t, 1.35); q = 1 - ease((t - 1.0) / .5); n.r.location.y = -.35 + j; I.location.y = -.35 + j; n.langkah(j) if q > .98 else n.diam(t); n.kepala(z=-14 * ease((t - 1.3) / .7)); K.goyang(t, .12); rias(n, t); a, b = shake(t, .008); c.at((.60 + a, -2.0 + .5 * ease(t / d), 1.62 + b), (.05, 2.9, .98))
    return u
def s04b():
    suasana(); K = Kamar(); c = Cam(58, fstop=4); light('AREA', (.7, 2.7, 1.5), 4.5, TL, .3, target=(1.38, 3.7, .95), gl=False); light('AREA', (1.85, 3.0, 1.5), 3, BL, .3, target=(1.38, 3.7, 1.0), gl=False)
    def u(t, d): K.goyang(t, .30 * math.exp(-t * .22)); K.bel(1 if (t * 1.9) % 1 < .5 else .08); a, b = shake(t, .003); q = ease(t / d); c.at((1.05 + a, 2.35 + .20 * q, 1.12 + b), (1.33, 3.72, 1.0))
    return u
def s05a():
    suasana(); K = Kamar(); n = perawat((1.56, 3.16, 0), pi); n.diam(); bpy.context.view_layer.update(); diamr = [4, -n.ln, 14, -6]; V = raih(n, 'l', (1.38, 3.728, 1.39), awal=(-70, 0, -30, 0)); c = Cam(48); light('AREA', (.3, 2.2, 2.2), 11, TL, .5, target=(1.45, 3.3, 1.35), gl=False); light('AREA', (1.8, 2.3, 2.0), 7, BL, .4, target=(1.45, 3.3, 1.35), gl=False); D0 = [4, n.ln, 14, 6]
    def u(t, d): n.diam(t); q = ease((t - 1.35) / .55); n.r.rotation_euler.z = pi; pasang(n, 'l', campur(V, D0, q)); n.jari('l', 6 + 14 * q); n.kepala(z=16 * (1 - q) + 62 * ease((t - 1.55) / .6), x=3); K.bel((1 if (t * 1.9) % 1 < .6 else .1) * (t < .75)); K.goyang(t, .05 * math.exp(-t)); n.ekspresi(kedip=1 if 1.5 < t < 1.62 else 0); rias(n, t); a, b = shake(t, .005); c.at((.42 + a, 1.55 + .1 * t / d, 1.52 + b), (1.44, 3.3, 1.38))
    return u
def s05b():
    suasana(); K = Kamar(); n = perawat((.05, 2.1, 0), 0); I = isi((.05, 2.1, 0), .6); c = Cam(42); light('AREA', (-.8, 2.0, 2.6), 5, BL, .5, target=(.3, 3.2, .5), gl=False)
    def u(t, d):
        tb = 1.45; j = .85 * min(t, tb); n.r.location.y = 2.1 - j; I.location.y = 2.1 - j; q = ease((t - tb - .05) / .30); n.langkah(j, 0, .8) if t < tb else n.diam(t); n.ekspresi(kaget=.75 * q, takut=.4 * q); n.kepala(z=4 * sin(t * 1.3) - 26 * ease((t - tb - .7) / .6), x=2); k = (t > tb) * (1 if ((t - tb) * 1.9) % 1 < .6 else .1); K.bel(k); K.merah.data.energy = 16 * k; K.goyang(max(0, t - tb), .22 * (t > tb)); rias(n, t); a, b = shake(t, .008); y = 2.1 - j; c.at((-.20 + a, y - 2.05, 1.40 + b), (.10, y + .1, 1.33))
    return u
class Nenek:
    def __init__(s, tunjuk=False):
        m = s.m = Manusia(TB, 'nenek', warna={'baju': (.42, .47, .50), 'celana': (.36, .41, .45), 'kerah': (.42, .47, .50)}, pola={'baju': ('garis', (.13, .22, .30), .045), 'celana': ('garis', (.13, .22, .30), .045)}); m.r['tokoh'] = 1; duduk(m, .12, 2.88, Kamar.T, 0, 9, 4, 84); m.putar('spine_03', 6); bpy.context.view_layer.update(); L = {k: m.r.matrix_world @ m.r.pose.bones['calf_' + k].head for k in 'lr'}; s.V = {}
        for k in 'lr': q = L[k]; s.V[k] = raih(m, k, (q.x, q.y + .055, q.z + .088), 'middle_02', awal=(-25, 0, -45, 0))
        s.W = raih(m, 'r', (L['r'].x - .13, L['r'].y - .02, L['r'].z - .10), awal=(-20, 0, -12, 0))
    def pose(s, t, tj=0, z=0, x=10, **ek):
        m = s.m; m.putar('spine_01', 9 + .8 * sin(t * 1.2)); pasang(m, 'l', s.V['l']); pasang(m, 'r', campur(s.V['r'], s.W, tj)); [m.jari(k, 14) for k in 'lr']
        if tj > 0:
            for j in ('middle', 'ring', 'pinky'): [m.putar(f'{j}_{n}_r', 14 + 50 * tj) for n in ('01', '02', '03')]
            [m.putar(f'index_{n}_r', 14 * (1 - tj)) for n in ('01', '02', '03')]
        m.kepala(z=z, x=x); m.ekspresi(**ek); m.rambut(t, .08)
def cahaya_nenek(k=1): light('AREA', (-1.1, 1.4, 2.2), 13 * k, TL, .5, target=(.12, 2.9, .95), gl=False); light('AREA', (1.0, 1.9, 1.5), 5 * k, WR, .4, target=(.12, 2.9, .95), gl=False); light('AREA', (.5, 3.6, 2.2), 12 * k, BL, .4, target=(.12, 2.9, 1.1), gl=False)
def s06a():
    suasana(); K = Kamar(); K.selimut.location.x = -.62; e = Nenek(); cahaya_nenek(); c = Cam(36)
    def u(t, d): k = 1 if (t * 1.9) % 1 < .55 else .1; K.bel(k); K.goyang(t, .10); e.pose(t, 0, 0, 16 - 14 * ease((t - 1.2) / .8)); a, b = shake(t, .007); q = ease(t / d); c.at((-.10 + a, -.70 + .85 * q, 1.42 + b), (.12, 2.9, .82))
    return u
def s06b():
    suasana(); K = Kamar(); e = Nenek(); cahaya_nenek(.9); c = Cam(50, fstop=5)
    def u(t, d): e.pose(t, ease((t - .25) / 1.3), 5, 4 + 9 * ease((t - .5) / 1.2), takut=.25); a, b = shake(t, .004); q = ease(t / d); c.at((-.78 + a, 1.12 + .1 * q, 1.18 + b), (.05, 2.72, .82 - .06 * q))
    return u
def s07a():
    suasana(); K = Kamar(); e = Nenek(); cahaya_nenek(.7); c = Cam(74, fstop=5.6); h = titik(e.m, 'head', False)
    def u(t, d): e.pose(t, 0, -6 + 3 * sin(t * 1.2), 3 + 2 * sin(t * 1.9), bicara=max(0, .5 * sin(t * 15) + .4 * sin(t * 26 + 1)) * (t < d - .5), takut=.35, kedip=1 if 1.1 < t < 1.2 else 0); a, b = shake(t, .003); c.at((-.30 + a, 1.52 + .10 * t / d, 1.27 + b), (h.x, h.y, h.z + .05))
    return u
def s07b():
    suasana(); K = Kamar(); e = Nenek(); e.pose(0, 1); cahaya_nenek(.5); p = Kolong((.42, 3.05, 0)); p.update(0, 0); c = Cam(40); light('AREA', (.75, 2.2, .22), .16, BL, .15, target=(.42, 2.95, .12), gl=False); light('AREA', (-.4, 1.2, .9), 2.2, TL, .4, target=(.1, 2.8, .2), gl=False)
    def u(t, d): q = ease(t / (d * .85)); a, b = shake(t, .004); c.at((-.45 + .25 * q + a, 1.45 + .20 * q, .72 - .50 * q + b), (.10 + .22 * q, 2.95, .52 - .34 * q))
    return u
def s08a():
    suasana(); K = Kamar(depan=True); n = perawat((.10, 2.0, 0), pi); n.r['tokoh'] = 1; Y = 1.98; c = Cam(32); light('AREA', (-1.0, 1.7, 1.5), 9, TL, .4, target=(.1, 2.2, .5), gl=False); light('AREA', (.9, 2.3, 1.5), 7, BL, .4, target=(.1, 2.2, .5), gl=False)
    berlutut(n, .10, Y, pi, 100); bpy.context.view_layer.update(); W = {k: raih(n, k, (.10 - q * .20, 2.46, .050), 'middle_01', awal=(-60, 0, -20, 0)) for k, q in (('l', 1), ('r', -1))}
    def u(t, d): q = ease(t / 1.35); berlutut(n, .10, Y, pi, 25 + 75 * q); [pasang(n, k, campur([-20, n.ln * g, -20, 0], W[k], q)) for k, g in (('l', 1), ('r', -1))]; [n.jari(k, 4) for k in 'lr']; n.kepala(x=10 - 40 * ease((t - .6) / .9), z=5 * sin(t * 1.6)); n.ekspresi(takut=.6 * q, kaget=.35 * q); rias(n, t, .05); a, b = shake(t, .003); c.at((-1.45 + a, 1.75 + .1 * t / d, .62 + b), (.10, 2.28, .50 - .08 * q))
    return u
def s08b():
    suasana(); K = Kamar(); p = Kolong((.10, 3.02, 0)); c = Cam(52, fstop=5.6); A1 = light('AREA', (-.32, 2.15, .30), .55, TL, .15, target=(.1, 2.9, .13), gl=False); A2 = light('AREA', (.62, 2.45, .24), .40, BL, .12, target=(.1, 2.9, .14), gl=False)
    def u(t, d):   # mata terbuka tepat di kata "terbuka"; 0,65 detik terakhir gelap total
        mati = t > d - .65; t0 = t; t = t - 2.05; b_ = 0 if mati else ease((t - .30) / .16); mj = .16 * ease((t - .8) / .9) + .05 * ease((t - 1.9) / .25); p.update(t, b_ * (.85 + .25 * ease((t - .8) / .3)), mj, .22 * ease((t - .9) / 1.2)); k = 0 if mati else (.18 * ease(t0 / .4) + .82 * ease((t - .1) / .5)); A1.data.energy = .55 * k; A2.data.energy = .40 * k; a, b = shake(t, .003); c.at((.06 + a, 2.02 + .03 * t0 / d, .175 + b), (.10, 2.95 - mj, .165), .88 - mj)
    return u
def s09a():
    suasana(True); K = Kamar(True); n = perawat((.02, 2.36, 0), .25); n.diam()
    for k, o in n.o.items(): o.hide_render = not k.startswith(('sepatu', 'sol', 'tali'))
    for h in n.hr: h['ob'].hide_render = True
    for o in n.topi.children: o.hide_render = True
    c = Cam(44); light('AREA', (-1.5, .8, 2.3), 26, (1, .95, .85), .7, target=(.1, 2.5, .2), gl=False)
    def u(t, d): a, b = shake(t, .004); q = ease(t / d); c.at((-.55 + a, .62 + .18 * q, .78 - .08 * q + b), (.06, 2.55, .22))
    return u
def s09b():
    suasana(); p, L = meja(); g = light('POINT', (-.62, 1.95, 1.78), 0, RD, .10); c = Cam(56, fstop=5.6); light('AREA', (-1.1, 1.0, 2.4), 2.2, TL, .4, target=(-.62, 2.16, 1.86), gl=False); U = [7, 3, 9, 1, 5, 10, 2, 8, 4, 6]
    def u(t, d):
        n = 0
        for i, k in enumerate(U): on = t > (.15 if i == 0 else 1.5 + .17 * i); n += on; terang(L[k], 9 * on * (1 if i or t > 1.5 or (t * 1.9) % 1 < .6 else .1))
        g.data.energy = .32 * n * (.6 + .4 * (n > 1)); q = ease(t / d); a, b = shake(t, .003 + .004 * (n > 5)); c.at((-.50 - .10 * q + a, .55 + .42 * q, 1.88 + b), (-.62, 2.13, 1.84))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f)}
