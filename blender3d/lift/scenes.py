"""Lantai Empat: pegawai lembur, lift kantor tua, lantai yang disegel semen. Kabin lift y 0..1.45 (pintu di y=0), luar lift y<-.16."""
import os, sys, math, random, json
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B)
import kit, bpy, numpy as np
from kit import *; from alat import *; from manusia import Manusia
from mathutils import Vector, Matrix
TB = os.path.join(B, 'lift', 'tokoh.blend'); sin, cos, pi = math.sin, math.cos, math.pi
NE = (.78, .92, 1); WR = (1, .84, .64); RD = (1, .035, .015); BL = (.35, .48, .85); W2, DP, HK = .78, 1.45, 2.30
def suasana(k=.05, c=(.006, .008, .011)):
    kit.FOG.update(color=c, k=k); bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (*c, 1)
def bahan():
    return dict(st=mat('baja', (.30, .315, .33), .36, metal=.65, color2=(.20, .20, .20), nscale=2.2, stretch=(6, 6, .6), bump=.06, bscale=60), pn=mat('panel_lift', (.115, .125, .135), .42, metal=.5, color2=(.07, .07, .07), nscale=7), kr=mat('krom', (.48, .49, .50), .2, metal=1), ht=mat('hitam', (.012, .012, .013), .35), kt=mat('karet', (.030, .032, .035), .7, bump=.3, bscale=60), bt=mat('beton', (.215, .21, .195), .88, color2=(.105, .105, .10), nscale=1.5, bump=.45, bscale=17), sm=mat('semen', (.235, .235, .225), .80, color2=(.125, .128, .122), nscale=2.6, bump=.7, bscale=11), pt=mat('putih_k', (.56, .56, .53), .45), ky=mat('kayu_meja', (.17, .085, .040), .35, color2=(.095, .048, .025), nscale=5, stretch=(1, 7, 7), coat=.35), mr=mat('marmer', (.44, .41, .36), .14, color2=(.30, .275, .24), nscale=1.6, coat=.5), dl=mat('dinding_lobi', (.47, .41, .31), .7, color2=(.40, .34, .255), nscale=1.2, bump=.08))
def ubin(x0, x1, y0, y1, u, a, b, z=0):
    V, F, M = [], [], []; nx, ny = math.ceil((x1 - x0) / u), math.ceil((y1 - y0) / u); g = .003
    for i in range(nx):
        for j in range(ny): x, y = x0 + i * u, y1 - j * u; k = len(V); V += [(x + g, y - u + g, z), (x + u - g, y - u + g, z), (x + u - g, y - g, z), (x + g, y - g, z)]; F.append((k, k + 1, k + 2, k + 3)); M.append((i + j) % 2)
    o = mesh('lantai', V, F, a, None, False); o.data.materials.append(b); o.data.polygons.foreach_set('material_index', M); mesh('nat', [(x0, y0, z - .004), (x1, y0, z - .004), (x1, y1, z - .004), (x0, y1, z - .004)], [(0, 1, 2, 3)], mat('nat', (.04, .04, .038), .8), None, False)
class Angka:
    """Layar penunjuk lantai: angka merah. rz=0 menghadap -Y, pi menghadap +Y."""
    def __init__(s, loc, rz, daftar='6541', uk=.105):
        m = bahan(); e = empty('angka', loc); e.rotation_euler.z = rz; box((0, .012, 0), (.26, .024, .165), m['ht'], e, .008); box((0, -.001, 0), (.225, .004, .13), mat('kaca_a', (.020, .004, .004), .08, coat=1), e, .002); s.m = mat('digit', (.2, .01, .01), .4, emit=RD, power=9); s.d = {k: teks(k, uk, s.m, e, (0, -.006, 0)) for k in daftar}; s.l = light('AREA', (loc[0], loc[1] - .10 * cos(rz), loc[2]), .8, RD, .12, target=(loc[0], loc[1] - 1.5 * cos(rz), loc[2] - .4), gl=False)
    def tampil(s, a, k=1): [setattr(o, 'hide_render', q != a) for q, o in s.d.items()]; terang(s.m, 9 * k); s.l.data.energy = .30 * k
class Lift:
    def __init__(s, buka=0, angka='6541', neon=1):
        m = bahan(); y0, y1 = .05, DP; box((0, DP / 2, -.03), (2 * W2, DP + .10, .06), m['kt'], bevel=0); box((0, -.055, -.012), (.96, .10, .03), m['kr'], bevel=.003)
        for q in (-1, 1): box((q * (W2 + .02), DP / 2 + .02, 1.15), (.04, DP, 2.3), m['st'], bevel=0); [box((q * (W2 - .004), .42 + i * .46, 1.15), (.008, .43, 2.16), m['st'], bevel=.004) for i in range(3)]; box((q * .615, .025, 1.15), (.33, .05, 2.3), m['st'], bevel=.004); tube([(q * (W2 - .055), .30, .92), (q * (W2 - .055), 1.32, .92)], .016, m['kr']); [tube([(q * W2, y, .92), (q * (W2 - .055), y, .92)], .008, m['kr']) for y in (.36, 1.26)]
        box((0, .025, 2.16), (.90, .05, .28), m['st'], bevel=.004); box((0, DP + .02, 1.15), (1.6, .04, 2.3), m['st'], bevel=0); box((0, DP - .004, 1.52), (1.36, .010, 1.12), mat('cermin', (.56, .60, .62), .07, metal=1), bevel=.004); [box((0, DP - .012, z), (1.42, .014, .03), m['kr'], bevel=.003) for z in (.95, 2.09)]
        box((0, DP / 2, 2.33), (1.62, DP + .1, .06), m['pn'], bevel=0); s.nm = mat('neon', (.8, .9, 1), .3, emit=NE, power=8 * neon); [tube([(-.50, y, 2.265), (.50, y, 2.265)], .017, s.nm) for y in (.62, .86)]; box((0, .74, 2.29), (1.16, .42, .02), m['pt'], bevel=.004); s.k0 = 21 * neon; s.l = light('AREA', (0, .74, 2.24), s.k0, NE, .9, target=(0, .74, 0), sy=.3); s.l2 = light('POINT', (0, .55, 1.9), 3.2 * neon, NE, .3, gl=False); s.q0 = 3.2 * neon
        s.da = [box((q * .24, -.035, 1.02), (.48, .028, 2.04), m['st'], bevel=.004) for q in (-1, 1)]; s.lu = [box((q * .24, -.082, 1.02), (.48, .028, 2.04), m['pn'], bevel=.004) for q in (-1, 1)]; [o.__setitem__('tempel', 1) for o in s.da + s.lu]
        # panel tombol di dinding depan, kiri orang yang melihat dari luar (x negatif)
        p = s.p = empty('panel', (-.60, .05, 0)); p.rotation_euler.z = pi; box((0, -.006, 1.24), (.20, .012, .62), m['pn'], p, .004); s.t = {}
        for i, t in enumerate('65321'): z = 1.46 - i * .083; k = mat('tb' + t, (.50, .50, .46), .35, emit=(1, .75, .35), power=0); o = tube([(-.03, -.012, z), (-.03, -.022, z)], .024, k, p, 24); teks(t, .034, m['ht'], p, (-.03, -.0235, z)); s.t[t] = (Vector((-.57, .074, z)), k, o)
        for t, x, z in (('tutup', -.045, 1.02), ('buka', .045, 1.02)): k = mat('tb' + t, (.50, .50, .46), .35, emit=(1, .75, .35), power=0); o = tube([(x, -.012, z), (x, -.022, z)], .026, k, p, 24); teks('><' if t == 'tutup' else '<>', .030, m['ht'], p, (x, -.0235, z)); s.t[t] = (Vector((-.60 - x, .074, z)), k, o)
        s.a = Angka((0, .052, 2.16), pi, angka); s.a.tampil(angka[0]); s.pintu(buka)
    def pintu(s, q):
        for i, g in enumerate((-1, 1)): x = g * (.24 + .455 * q); s.da[i].location.x = x; s.lu[i].location.x = x
    def nyala(s, k): terang(s.nm, 8 * k); s.l.data.energy = s.k0 * k; s.l2.data.energy = s.q0 * k
    def tekan(s, t, k): terang(s.t[t][1], 3 * k)
class Lorong:
    """Lantai 4 yang belum selesai: lorong beton ke arah -Y."""
    def __init__(s, L=15, muka=True):
        m = bahan(); s.db = mat('ubin_debu', (.22, .205, .175), .8, color2=(.12, .11, .095), nscale=3.5, bump=.2, bscale=30); ubin(-1.25, 1.25, -L, -.10, .42, s.db, mat('ubin_debu2', (.175, .165, .145), .8, color2=(.095, .09, .078), nscale=3.5, bump=.2, bscale=30)); [box((q * 1.31, -L / 2, 1.4), (.12, L, 2.8), m['bt'], bevel=0) for q in (-1, 1)]; box((0, -L / 2, 2.83), (2.8, L, .1), m['bt'], bevel=0); box((0, -L - .05, 1.4), (2.8, .1, 2.8), m['bt'], bevel=0)
        if muka: [box((q * .885, -.13, 1.4), (.79, .06, 2.8), m['bt'], bevel=0) for q in (-1, 1)]; box((0, -.13, 2.45), (.98, .06, .70), m['bt'], bevel=0)
        [box((0, -y, 2.72), (2.5, .22, .14), m['bt'], bevel=.01) for y in (3, 6, 9, 12)]; tube([(-.8, -.2, 2.62), (-.8, -L, 2.62)], .035, m['kr']); [tube([(.55 + .03 * i, -4.0, 2.7), (.56, -4.0 - .05 * i, 2.45), (.60 - .06 * i, -4.05, 2.1 - .13 * i)], .006, m['ht']) for i in range(3)]
        for x, y, r in ((1.02, -2.3, .115), (.86, -2.62, .10)): lathe('kaleng', lambda S, T, x=x, y=y, r=r: np.stack([x + r * np.cos(T), y + r * np.sin(T), .25 * S], -1).reshape(-1, 3), 32, 4, m['kr'], None, .003); ball((x, y, .205), (r * .96, r * .96, .006), mat('cat_abu', (.30, .31, .30), .12, coat=1), None, 3)
        [box((-.98 + .02 * i, -4.2 + .03 * i, .09 + i * .155), (.42, .62, .15), mat('zak', (.36, .32, .25), .85, color2=(.24, .21, .17), nscale=5, bump=.4), None, .05, (0, 0, .08 * (-1) ** i), 4) for i in range(3)]
        s.pl = []; pm = mat('plastik', (.40, .44, .46), .25, alpha=.30, bump=.5, bscale=9)
        for y, x0, x1 in ((-5.4, -1.22, -.25), (-8.2, .1, 1.22)):
            U, K = 26, 14; o = mesh('plastik', [(x0 + (x1 - x0) * i / (U - 1), y, 2.66 - 2.55 * k / (K - 1)) for k in range(K) for i in range(U)], [(k * U + i, k * U + i + 1, (k + 1) * U + i + 1, (k + 1) * U + i) for k in range(K - 1) for i in range(U - 1)], pm); o['tempel'] = 1; s.pl.append((o, y, np.array([v.co[:] for v in o.data.vertices])))
        for y, q in ((-3.6, 1), (-7, -1), (-10.5, 1)): box((q * 1.247, y, 1.05), (.012, .95, 2.1), m['ht'], bevel=0); [box((q * 1.24, y + g * .51, 1.06), (.05, .07, 2.16), m['pn'], bevel=.004) for g in (-1, 1)]; box((q * 1.24, y, 2.17), (.05, 1.09, .07), m['pn'], bevel=.004)
        pp = empty('papan', (1.235, -1.35, 1.75)); pp.rotation_euler.z = -pi / 2; box((0, 0, 0), (.42, .02, .20), m['pt'], pp, .006); teks('LANTAI 4', .070, m['ht'], pp, (0, -.012, .01))
    def angin(s, t, k=1):
        for o, y, P in s.pl: Q = P.copy(); h = (2.66 - P[:, 2]) / 2.55; Q[:, 1] = y + k * h * (.10 * np.sin(t * 1.5 + P[:, 0] * 3 + y) + .05 * np.sin(t * 2.6 + P[:, 0] * 7)) + .03 * np.sin(P[:, 0] * 16); o.data.vertices.foreach_set('co', Q.astype(np.float32).ravel()); o.data.update()
class Lobi:
    def __init__(s, k=1, meja=True):
        m = bahan(); ubin(-4, 5, -9, -.10, .60, m['mr'], mat('marmer2', (.33, .30, .255), .14, color2=(.24, .215, .18), nscale=1.6, coat=.5)); [box((x, -.13, 1.6), (w, .06, 3.2), m['dl'], bevel=0) for x, w in ((-2.24, 3.5), (2.74, 4.5))]; box((0, -.13, 2.66), (.98, .06, 1.08), m['dl'], bevel=0); [box((q * .53, -.165, 1.05), (.10, .05, 2.14), m['kr'], bevel=.004) for q in (-1, 1)]; box((0, -.165, 2.10), (1.16, .05, .08), m['kr'], bevel=.004)
        [box((x, -4.5, 1.6), (.1, 9, 3.2), m['dl'], bevel=0) for x in (-4, 5)]; box((.5, -4.5, 3.22), (9, 9, .06), mat('plafon_l', (.48, .46, .41), .8), bevel=0); box((.5, -.105 - .06, .06), (8.9, .012, .12), m['ky'], bevel=0) if False else None
        s.lm = mat('lampu_l', (1, .95, .85), .3, emit=WR, power=5 * k); [box((x, y, 3.175), (.9, .22, .03), s.lm, bevel=.004) for x in (-1.5, 1.8) for y in (-1.6, -4.2)]; s.L = [light('AREA', (x, y, 3.10), 62 * k, WR, 1.0, target=(x, y, 0)) for x, y in ((-1.4, -1.7), (1.9, -1.9), (.3, -4.6))]
        pot = empty('pot', (-1.35, -.62, 0)); lathe('pot', lambda S, T: np.stack([(.13 + .05 * S) * np.cos(T), (.13 + .05 * S) * np.sin(T), .34 * S], -1).reshape(-1, 3), 32, 4, m['pt'], pot, .01); dn = mat('daun_l', (.045, .13, .045), .4, color2=(.03, .08, .03), coat=.2); g = random.Random(4)
        for i in range(16): a = i * 2.4; L = g.uniform(.45, .8); z = g.uniform(.5, .95); N = 7; V = [(r * cos(a) - q * w * sin(a), r * sin(a) + q * w * cos(a), .30 + z * (1.6 * u - .75 * u * u)) for u in np.linspace(0, 1, N) for r, w in ((L * u * .62, .045 * sin(pi * min(1, u * .95 + .04))),) for q in (-1, 1)]; mesh('daun', V, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(N - 1)], dn, pot)
        if meja: e = empty('meja_satpam', (2.35, -1.55, 0)); box((0, 0, .52), (1.7, .60, 1.04), m['ky'], e, .012); box((0, .0, 1.06), (1.82, .70, .045), m['mr'], e, .010); box((0, -.31, .60), (.62, .012, .26), m['pt'], e, .006); teks('KEAMANAN', .092, m['ht'], e, (0, -.320, .60)); box((-.55, .02, 1.095), (.30, .22, .025), m['pt'], e, .004); lathe('gelas', lambda S, T: np.stack([.38 + .036 * np.cos(T), .036 * np.sin(T), 1.085 + .09 * S], -1).reshape(-1, 3), 24, 4, m['pt'], e, .003); jam = empty('jam', (2.35, -.165, 2.35)); tube([(0, 0, 0), (0, -.03, 0)], .19, m['ht'], jam, 40); tube([(0, -.028, 0), (0, -.034, 0)], .172, m['pt'], jam, 40); [box((.07 * sin(a) * k_, -.037, .07 * cos(a) * k_), (.010, .004, .14 * k_), m['ht'], jam, 0, (0, a, 0)) for a, k_ in ((-pi / 6 + .10, .75), (pi * .4, 1.1))]
# ---------- tokoh
WD = {'baju': (.27, .33, .42), 'celana': (.030, .032, .042), 'sepatu': (.028, .018, .012), 'kerah': (.27, .33, .42), 'kacamata': (.012, .012, .014)}; WS = {'baju': (.045, .060, .115), 'celana': (.018, .020, .030), 'sepatu': (.012, .012, .014), 'topi': (.025, .032, .060), 'lidah': (.012, .012, .014)}
def dimas(loc=(0, 0, 0), rz=0): return Manusia(TB, 'dimas', loc, rz, warna=WD)
class Penghuni:
    """Penghuni lantai empat: jangkung, kulit berlapis semen kering yang retak, mata putih."""
    def __init__(s, loc, rz=0, terang_=1):
        m = s.m = Manusia(TB, 'penghuni', loc, rz, warna={'baju': (.13, .13, .125), 'celana': (.11, .11, .105)}); k = m.o['kulit'].data.materials[0]; nt = k.node_tree; bp = next(n for n in nt.nodes if n.type == 'BUMP'); bp.inputs['Strength'].default_value = .55; [n.inputs['Scale'].__setattr__('default_value', 34) for n in nt.nodes if n.type == 'TEX_NOISE' and n.inputs['Scale'].default_value > 100]; [m.o[q].__setattr__('hide_render', True) for q in ('iris', 'pupil', 'bulumata') if q in m.o]; e = m.o['mata'].data.materials[0]; p = next(n for n in e.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Emission Color'].default_value = (.85, .92, 1, 1); p.inputs['Emission Strength'].default_value = .55 * terang_; m.diam()
    def lihat(s, v): [setattr(o, 'hide_render', not v) for k, o in s.m.o.items() if k not in ('iris', 'pupil', 'bulumata')]
def telunjuk(m, k): m.jari(k, 0); [m.putar(f'{j}_{n}_{k}', a) for j in ('middle', 'ring', 'pinky') for n, a in (('01', 52), ('02', 66), ('03', 40))]; [m.putar(f'thumb_{n}_{k}', 14, 0, 16 if k == 'l' else -16) for n in ('02', '03')]
def penekan(m, L, tb, awal=(-55, 0, -40, 0)):
    """Pose menekan & siap menekan (6 cm di depan tombol)."""
    telunjuk(m, 'r'); T = L.t[tb][0]; a = raih(m, 'r', T + Vector((0, .044 if tb in '35' else .040 if tb in '12' else .018, 0)), awal=awal); return a, raih(m, 'r', T + Vector((.004, .065, .012)), awal=a)
def kedip2(t, t0): return .04 if 0 < t - t0 < .13 or .30 < t - t0 < .62 else 1
# ---------- shot
def s01a():
    suasana(); L = Lift(); n = dimas((-.06, .92, 0)); n.diam(); c = Cam(31); L.nyala(1)
    def u(t, d): n.diam(t); n.kepala(z=8 * sin(t * .55), x=6 - 16 * ease((t - J('berhenti') + .1) / .5)); n.ekspresi(kedip=1 if t % 2.7 < .11 else 0, takut=.15 * ease((t - J('berhenti')) / .4)); n.rambut(t, 0); g = .010 * math.exp(-max(0, t - J('berhenti')) * 5) * sin(t * 40) * (t > J('berhenti')); L.nyala(1 if t < J('berhenti') or t > J('berhenti') + .18 else .45); a, b = shake(t, .004); q = ease(t / d); c.at((.52 + a, .10 + .02 * q, 1.62 + b + g), (-.14, .95, 1.30 + .04 * q + g))
    return u
def s01b():
    suasana(); L = Lift(); c = Cam(52)
    def u(t, d): te = J('menunjukkan') + .15; L.a.tampil('5' if t < te else '4', 1 if t < te else (1 if (t * 2.3) % 1 < .72 else .22)); L.nyala(.75 + .25 * kedip(t, 7, .12)); a, b = shake(t, .003); q = ease(t / d); c.at((.10 + a, 1.12 - .30 * q, 1.72 + .06 * q + b), (0, .05, 2.12))
    return u
def s02a():
    suasana(); L = Lift(); n = dimas((-.24, .60, 0)); n.diam(); bpy.context.view_layer.update(); A, Z = penekan(n, L, 'tutup'); L.a.tampil('4'); light('AREA', (.25, .75, 1.7), 3.2, NE, .3, target=(-.6, .05, 1.05), gl=False); c = Cam(42)
    def u(t, d):
        t0 = J('tekan') or 2; f = (t - t0) * 2.6; k = (.5 - .5 * cos(2 * pi * f)) if t > t0 else 0; n.diam(t); pasang(n, 'r', campur([4, -n.ln, 14, -6], campur(Z, A, k), ease((t - t0 + 1.2) / .8))); telunjuk(n, 'r'); L.tekan('tutup', k > .7); n.kepala(x=16, z=-14); n.ekspresi(marah=.25); n.rambut(t, 0); a, b = shake(t, .004); q = ease(t / d); c.at((.12 - .04 * q + a, .33, 1.38 - .05 * q + b), (-.54, .15, 1.12))
    return u
def s02b():
    suasana(); L = Lift(); G = Lorong(); n = dimas((.20, .66, 0)); n.diam(); L.a.tampil('4'); c = Cam(27); light('SPOT', (0, .5, 2.0), 80, NE, .15, target=(0, -2.8, .4), angle=64, blend=.8, gl=False); light('AREA', (0, -11, 2.4), 40, BL, 1.2, target=(0, -8, 0), gl=False)
    def u(t, d): L.pintu(ease((t - .3) / 3.4)); n.diam(t); n.kepala(z=5 * sin(t * .8), x=1); n.rambut(t, .1); G.angin(t); a, b = shake(t, .005); q = ease(t / d); c.at((-.30 + a, 1.34 - .10 * q, 1.62 + b), (.03, -1.6, 1.28))
    return u
def s03a():
    suasana(); L = Lift(buka=1); G = Lorong(); L.a.tampil('4'); light('SPOT', (0, .5, 2.0), 130, NE, .15, target=(0, -3.4, .4), angle=66, blend=.8, gl=False); light('AREA', (.2, -12, 2.4), 60, BL, 1.2, target=(0, -8.5, .3), gl=False); c = Cam(30)
    def u(t, d): G.angin(t, 1.3); a, b = shake(t, .009); q = ease(t / d); c.at((.05 + a, .62 - .55 * q, 1.60 + b), (0 + .10 * sin(t * .7), -5, 1.18))
    return u
def s03b():
    suasana(); L = Lift(buka=1); G = Lorong(); n = dimas((0, .27, 0)); n.diam(); light('SPOT', (0, .5, 2.1), 46, NE, .12, target=(0, -1.0, 0), angle=66, blend=.7, gl=False); light('AREA', (-1.0, -1.6, .7), 3.5, BL, .4, target=(0, -.5, 0), gl=False); jm = mat('jejak', (.055, .052, .047), .7); c = Cam(36); g = random.Random(3)
    for i in range(6):   # jejak kaki telanjang menuju lift
        x, y = .10 * (-1) ** i, -.34 - i * .33; r = .10 * (-1) ** i; [ball((x + a * cos(r) - b * sin(r), y + a * sin(r) + b * cos(r), .0012), (p, q, .0008), jm, None, 3) for a, b, p, q in ((0, -.075, .032, .040), (.008 * (-1) ** i, .0, .024, .055), (0, .075, .042, .040), (-.030, .128, .0095, .011), (-.012, .136, .0095, .011), (.006, .134, .0095, .011), (.022, .128, .009, .010), (.036, .118, .008, .009))]
    db = mat('debu', (.4, .4, .38), .9, emit=(.5, .55, .6), power=.25); D = [(ball((0, 0, 0), g.uniform(.0014, .0035), db, None, 1), g.uniform(-.45, .45), g.random(), g.uniform(.03, .5), g.uniform(.6, 1.3)) for _ in range(46)]; [o.__setitem__('tempel', 1) for o, *_ in D]
    def u(t, d):
        for o, x, f, z, v in D: q = (f + t * .28 * v) % 1; o.location = (x + .05 * sin(t * 1.3 + f * 9), -2.0 + 2.6 * q, z + .04 * sin(t * 2 + f * 20))
        n.diam(t); a, b = shake(t, .003); q = ease(t / d); c.at((.42 + a, -1.95 + .25 * q, .72 - .10 * q + b), (.02, -.32, .10))
    return u
def intip(t, n, q):
    """q: 0 tegak di dalam, 1 kepala menjulur keluar."""
    n.diam(t); n.putar('spine_01', 16 * q); n.putar('spine_02', 14 * q); n.putar('spine_03', 10 * q)
def s04a():
    suasana(); L = Lift(buka=1); G = Lorong(); n = dimas((.04, .36, 0)); n.diam(); light('AREA', (-.9, -1.5, 1.9), 4.5, BL, .5, target=(0, -.1, 1.5), gl=False); light('AREA', (.8, -.9, 1.2), 1.6, WR, .3, target=(0, -.1, 1.5), gl=False); c = Cam(40)
    def u(t, d): q = ease((t - .7) / 1.5); intip(t, n, q); n.kepala(z=-26 * ease((t - 2.0) / .7) + 44 * ease((t - 3.6) / .6), x=-20 * q); n.ekspresi(takut=.35 * q, kedip=1 if 1.5 < t < 1.62 else 0); n.rambut(t, .2); G.angin(t); a, b = shake(t, .007); c.at((.62 + a, -2.15 + .20 * t / d, 1.56 + b), (.02, -.02, 1.36))
    return u
def s04b():
    suasana(.06); G = Lorong(muka=False); p = Penghuni((.10, -13.2, 0), pi); m = p.m; c = Cam(44); gr = light('AREA', (.1, -14.55, .10), 26, (.75, .85, 1), .9, target=(0, -8, .02), sy=.05); light('AREA', (0, -1.5, 2.2), 2.2, BL, 1, target=(0, -5, 0), gl=False); box((.1, -14.96, .035), (1.1, .02, .05), mat('celah', (1, 1, 1), .3, emit=(.7, .85, 1), power=7), bevel=0)
    def u(t, d): v = .52; j = v * max(0, t - .3); m.r.location.y = -13.2 + j; m.langkah(j, 0, .15); m.kepala(x=14); G.angin(t); a, b = shake(t, .006); c.at((-.10 + a, -5.9 - .35 * ease(t / d), 1.18 + b), (.05, -13, .98))
    return u
def s05a():
    suasana(); L = Lift(buka=1); G = Lorong(); n = dimas((.12, .42, 0)); n.diam(); L.a.tampil('4'); light('SPOT', (0, .5, 2.0), 80, NE, .15, target=(0, -2.8, .4), angle=64, blend=.8, gl=False); light('AREA', (0, -11, 2.4), 40, BL, 1.2, target=(0, -8, 0), gl=False); c = Cam(28)
    def u(t, d): q = 1 - ease((t - .15) / .55); intip(t, n, q); n.r.location.y = .42 + .30 * (1 - q); n.kepala(z=8 * (1 - q) * sin(t * 2), x=-16 * q); n.rambut(t, .3); tm = J('sebelum') or 2.5; L.pintu(1 - .62 * ease((t - tm + .2) / 1.7) + .012 * sin(t * 34) * (t > tm + 1.3)); L.nyala(kedip(t, 2, .08)); G.angin(t); a, b = shake(t, .008); c.at((-.40 + a, 1.36, 1.72 + b), (.04, -.4, 1.25))
    return u
def s05b():
    suasana(); L = Lift(buka=.72); G = Lorong(); p = Penghuni((-.60, -.55, 0), pi * .80, 1.2); m = p.m; light('AREA', (.35, -.75, 1.9), 2.4, NE, .25, target=(-.55, -.5, 1.65), gl=False); light('AREA', (-1.0, -1.6, 2.2), 6, BL, .5, target=(-.6, -.5, 1.6), gl=False); c = Cam(38)
    def u(t, d): m.diam(t * .6); m.putar('spine_03', 6 + 2.5 * sin(t * 1.5)); q = ease((t - d + 1.9) / .9); m.kepala(z=-24 + 34 * q, x=10 - 8 * q, y=9 * q); L.pintu(.72 - .02 * abs(sin(t * 5)) * (sin(t * 1.7) > 0)); L.nyala(.8 + .2 * kedip(t, 5, .15)); G.angin(t); a, b = shake(t, .006); e = ease(t / d); bpy.context.view_layer.update(); h = titik(m, 'head', False); c.at((.34 - .05 * e + a, .60 - .16 * e, 1.66 + b), (h.x + .06, h.y, h.z - .04))
    return u
def s06a():
    suasana(); L = Lift(); n = dimas((0, .62, 0)); n.diam(); L.a.tampil('4'); c = Cam(26)
    def u(t, d): t0 = J('berkedip') or 2; k = kedip2(t, t0); k = kedip2(t, t0 + 1.25) if t > t0 + 1 else k; L.nyala(k); n.diam(t); n.kepala(x=-24 * ease((t - t0 + .2) / .4), z=5 * sin(t)); n.ekspresi(takut=.5 + .3 * ease((t - t0) / .3), kaget=.35 * ease((t - t0) / .2)); n.rambut(t, 0); a, b = shake(t, .005); q = ease(t / d); c.at((.60 + a, .10, 2.12 - .06 * q + b), (-.10, .72, 1.42))
    return u
def s06b():
    suasana(); L = Lift(); n = dimas((.13, .56, 0)); n.diam(); p = Penghuni((-.27, 1.13, 0), 0, 1.3); m = p.m; L.a.tampil('4'); light('AREA', (-.30, .12, 1.9), 0.35, NE, .2, target=(-.3, 1.0, 1.9), gl=False); c = Cam(33); H = [(ball((0, 0, 0), .02, uap(), None, 3), i / 9) for i in range(9)]; [o.__setitem__('tempel', 1) for o, _ in H]; bpy.context.view_layer.update(); lo = dict(m.B)
    def u(t, d):
        L.nyala(.42 + .16 * kedip(t, 3, .25)); n.diam(t); q = ease((t - 1.2) / 1.4); n.kepala(z=-9 * q + 1.2 * sin(t * 15), x=-2); n.ekspresi(takut=.95, kaget=.2 + .1 * sin(t * 4), kedip=1 if 1.0 < t < 1.1 else 0); n.rambut(t, 0); m.diam(t * .7); m.putar('spine_01', 6 + 3 * q); m.putar('spine_03', 10 + 4 * q + 2.5 * sin(t * 1.9)); m.kepala(x=8 + 4 * q, z=6 + 10 * q, y=-8 * q); m.ekspresi(teriak=.18 + .22 * q); bpy.context.view_layer.update(); h = titik(m, 'head', False)
        for o, f in H: v = (t * .42 + f) % 1; o.location = h + Vector((.05 + .10 * v, -.13 - .16 * v, .05 - .03 * v)); w = (.012 + .06 * v) * max(.02, sin(t * 1.9 + .6)) + 1e-4; o.scale = (w, w, w * .7)
        a, b = shake(t, .006); e = ease(t / d); z1, z2 = titik(n, 'head', False).z + .09, h.z + .10; c.at((.27 + a, .085, (z1 + z2) / 2 - .05 + b), (-.09, .85, (z1 + z2) / 2 + .0))
    return u
def uap():
    if 'uap_l' in bpy.data.materials: return bpy.data.materials['uap_l']
    um = bpy.data.materials.new('uap_l'); nt = um.node_tree; N = nt.nodes; K = nt.links; out = next(q for q in N if q.type == 'OUTPUT_MATERIAL'); tr = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (.6, .72, .85, 1); em.inputs[1].default_value = .3; lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; pw = N.new('ShaderNodeMath'); pw.operation = 'MULTIPLY_ADD'; pw.inputs[1].default_value = -.13; pw.inputs[2].default_value = .08; pw.use_clamp = True; mx = N.new('ShaderNodeMixShader')
    for a, b in ((lw.outputs['Facing'], pw.inputs[0]), (pw.outputs[0], mx.inputs[0]), (tr.outputs[0], mx.inputs[1]), (em.outputs[0], mx.inputs[2]), (mx.outputs[0], out.inputs[0])): K.new(a, b)
    return um
def s07a():
    suasana(); L = Lift(); n = dimas((-.24, .60, 0)); n.diam(); bpy.context.view_layer.update(); P = {k: penekan(n, L, k) for k in '1352'}; L.a.tampil('4'); light('AREA', (.25, .75, 1.7), 2.2, NE, .3, target=(-.6, .05, 1.2), gl=False); c = Cam(46); U = '1325113521'
    def u(t, d):
        t0 = max(.2, (J('gemetar') or 2) - .2); f = max(0, (t - t0) * 2.7); i = int(f); x = f - i; T, T1 = U[i % 10], U[(i + 1) % 10]; k = max(0, sin(pi * min(1, x / .6))); A, Z = P[T]; v = campur(Z, A, k); v = campur(v, P[T1][1], ease((x - .6) / .4)); v = [v[0] + 1.3 * noise1(t * 13, 1), v[1] + 1.1 * noise1(t * 12, 2), v[2], v[3]]; v = v if k < .5 else campur(Z, A, k); n.diam(t); pasang(n, 'r', campur([4, -n.ln, 14, -6], v, ease((t + .6 - t0) / .5) if t0 > .3 else 1)); telunjuk(n, 'r'); [L.tekan(q, 1 if q in U[:i + 1] and t > t0 else 0) for q in '1352']; L.nyala(kedip(t, 8, .22)); n.kepala(x=10, z=-10); n.ekspresi(takut=.9); n.rambut(t, 0); a, b = shake(t, .010); c.at((.14 + a, .33, 1.52 + b), (-.53, .17, 1.26))
    return u
def s07b():
    suasana(); L = Lift(); n = dimas((-.12, .62, 0)); n.diam(); p = Penghuni((-.36, 1.16, 0), 0, 1); p.m.putar('spine_03', 14); L.a.tampil('4'); c = Cam(27); light('AREA', (.45, .10, 1.2), .25, RD, .2, target=(0, .7, 1.6), gl=False)
    def u(t, d):
        t0 = J('bergetar') or 1; k = kedip(t * 1.3, 4, .62) if t > t0 - .3 else .8; L.nyala(k); p.lihat(k < .4 and t > t0); g = .022 * ease((t - t0) / .3) * (1 - .6 * ease((t - d + 1) / .8)); n.diam(t); n.putar('spine_01', 5 + 40 * g * sin(t * 21)); n.putar('spine_03', 0, 60 * g * sin(t * 17)); n.kepala(x=14 + 60 * g * sin(t * 25), z=6); n.ekspresi(takut=1, teriak=.25 * (t > t0)); n.rambut(t, .2); p.m.kepala(x=16, z=-8); a, b = g * noise1(t * 14, 1), g * noise1(t * 15, 2); c.at((.50 + a, .11, 1.68 + b), (-.14 + a * 2, .70, 1.50 - b * 2))
    return u
def s08a():
    suasana(.012, (.05, .042, .032)); L = Lift(angka='1'); R = Lobi(); n = dimas((0, .55, 0)); n.diam(); o = Angka((0, -.195, 2.42), 0, '1', .12); o.tampil('1'); c = Cam(33)
    def u(t, d):
        tb = max(.3, J('terbuka') - .1); L.pintu(ease((t - tb) / .8) * (1 - ease((t - tb - 3.2) / 1.6))); t1 = tb + .55; s = max(0, t - t1); j = 1.75 * s; y = .55 - j; x = -.50 * ease((j - 1.0) / 2.4); n.r.location = (x, y, n.z)
        if s > 0: n.langkah(j, .9); [(n.putar('upperarm_' + k, 4 + 34 * sin(j / (2.14 * n.S) * 2 * pi + i * pi), (n.ln + 8) * g), n.putar('lowerarm_' + k, -62, 2 * g)) for i, (k, g) in enumerate((('l', 1), ('r', -1)))]
        else: n.diam(t)
        n.r.location.x, n.r.location.y = x, y; n.kepala(x=2); n.ekspresi(takut=.9, teriak=.35); n.rambut(t, .5); a, b = shake(t, .008); c.at((1.15 + a, -5.3 - .5 * ease(t / d), 1.40 + b), (x * .75, max(-1.9, min(-.8, y * .6)), 1.16))
    return u
def s08b():
    suasana(.012, (.05, .042, .032)); L = Lift(angka='1', buka=0); R = Lobi(); m = Manusia(TB, 'satpam', (2.30, -.86, 0), 0, warna=WS); m.diam(); n = dimas((1.0, -3.0, 0), pi / 2); bpy.context.view_layer.update(); V = {k: raih(m, k, (2.30 + g * .20, -1.30, 1.145), 'middle_02', awal=(-40, 0, -50, 0)) for k, g in (('l', 1), ('r', -1))}; light('AREA', (1.4, -3.0, 2.1), 11, WR, .6, target=(2.3, -.9, 1.5), gl=False); c = Cam(42)
    def u(t, d):
        j = 2.0 * t; x = min(4.2, .35 + j); [setattr(q, 'hide_render', bool(x >= 4.2)) for q in list(n.o.values()) + [h['ob'] for h in n.hr]]; x = x if x < 4.2 else -30; n.r.location = (x, -2.45, n.z); n.langkah(j, .85); n.r.location.x, n.r.location.y = x, -2.45; n.ekspresi(takut=.9); n.kepala(x=4); n.rambut(t, .5); m.diam(t); [pasang(m, k, V[k]) for k in 'lr']; [m.jari(k, 6) for k in 'lr']; m.kepala(z=max(-50, min(55, 26 * (x - 2.3))) * .9, x=2); m.ekspresi(kaget=.45 + .15 * ease(t - .8), kedip=1 if 2.2 < t % 3 < 2.32 else 0); m.rambut(t, 0); a, b = shake(t, .005); q = ease(t / d); c.at((1.75 + a, -4.05 + .55 * q, 1.52 + b), (2.24, -1.1, 1.36))
    return u
def segel():
    m = bahan(); G = Lorong(muka=False); [box((q * .885, -.13, 1.4), (.79, .06, 2.8), m['bt'], bevel=0) for q in (-1, 1)]; box((0, -.13, 2.45), (.98, .06, .70), m['bt'], bevel=0); [box((q * .53, -.165, 1.05), (.10, .05, 2.14), m['pn'], bevel=.004) for q in (-1, 1)]; box((0, -.165, 2.13), (1.16, .05, .08), m['pn'], bevel=.004); g = random.Random(2)
    for r in range(11):
        for i in range(-2, 3):
            x = i * .245 + (r % 2) * .12; w = min(x + .118, .478) - max(x - .118, -.478)
            if w > .03: xc = (min(x + .118, .478) + max(x - .118, -.478)) / 2; box((xc, -.125 - .012 * g.random(), .095 + r * .188), (w, .07, .176), m['sm'], None, .008, (0, 0, g.uniform(-.02, .02)), 3)
    box((0, -.105, 1.05), (.96, .05, 2.1), m['sm'], bevel=0); return G
def s09a():
    suasana(); G = segel(); pp = teks('DISEGEL', .165, mat('cat_merah', (.46, .025, .015), .6), None, (.0, -.205, 1.52)); pp.rotation_euler.y = .06; light('SPOT', (-.6, -2.4, 2.4), 130, NE, .10, target=(.05, -.15, 1.1), angle=44, blend=.7); light('AREA', (1.0, -1.6, .6), 2.2, BL, .5, target=(0, -.2, 1), gl=False); c = Cam(33)
    def u(t, d): G.angin(t); a, b = shake(t, .006); q = t / d; c.at((.50 - .25 * q + a, -3.5 + .95 * q, 1.50 + b), (0, -.15, 1.16))
    return u
def s09b():
    suasana(); m = bahan(); box((0, 0, 1.2), (2.4, .1, 2.0), mat('semen_b', (.22, .22, .21), .42, color2=(.12, .122, .118), nscale=4, bump=.8, bscale=16, coat=.35), bevel=0); g = random.Random(9); rk = mat('retak', (.004, .004, .004), .9); C = []
    def cabang(x, z, a, L, r, t0):
        P = [(x, -.0505, z)]
        for _ in range(int(L / .022)): a += g.uniform(-.42, .42); x += .022 * cos(a); z += .022 * sin(a); P.append((x, -.0505, z)); (g.random() < .13 and r > .0009) and cabang(x, z, a + g.choice((-1, 1)) * g.uniform(.5, 1.0), L * .45, r * .6, t0 + .9 * len(P) * .022 / L)
        o = tube(P, r, rk, None, 8, [1 - .75 * i / len(P) for i in range(len(P))]); o.data.splines[0].type = 'POLY'; o.data.bevel_factor_mapping_end = 'SPLINE'; C.append((o, t0))
    for a in (.55, 2.4, 3.9, 5.4): cabang(.02, 1.20, a, .50, .0021, 0)
    light('AREA', (-.9, -.35, 1.75), 5, NE, .15, target=(0, 0, 1.2)); light('AREA', (.8, -.9, .8), 1.6, BL, .4, target=(0, 0, 1.2), gl=False); c = Cam(60); T = [ball((0, 0, 0), (.0045, .003, .006), mat('air_s', (.2, .2, .2), .05, coat=1), None, 2) for _ in range(3)]
    def u(t, d):
        for o, t0 in C: q = max(0, min(1, (t / (d - 1.2) * 1.9 - t0) / 1)); o.data.bevel_factor_end = .10 + .90 * ease(q); o.hide_render = bool(t0 > 0 and q <= 0)
        for i, o in enumerate(T): q = (t * .12 + i * .37) % 1; o.location = ((-.14, .10, .03)[i], -.0525, 1.40 - .42 * q)
        g_ = .003 * math.exp(-((t - 1.6) * 2) ** 2) * sin(t * 60); a, b = shake(t, .003); e = ease(t / d); c.at((-.16 + .06 * e + a, -.78 + .12 * e, 1.24 + b + g_), (.0, -.05, 1.20))
    return u
def s10a():
    suasana(.02, (.022, .020, .020)); L = Lift(neon=.0); R = Lobi(.22, meja=False); n = dimas((-.6, -1.9, 0), pi / 2); n.diam(); o = Angka((0, -.195, 2.42), 0, '4', .12); light('AREA', (-1.6, -3.8, 1.8), 7, BL, .8, target=(.3, -1.8, 1.2), gl=False); c = Cam(29)
    def u(t, d): v = .50 * min(t, 2.0); n.r.location = (-.75 + v, -1.9, n.z); n.r.rotation_euler.z = pi / 2 + (pi / 2 - .15) * ease((t - 1.6) / .9); n.langkah(v, 0, .8) if t < 2.0 else n.diam(t); n.r.location.x = -.75 + v; n.r.location.y = -1.9; n.kepala(x=-20 * ease((t - 2.6) / .8), z=14 * ease((t - 2.4) / .8)); n.rambut(t, .1); o.tampil('4', 1 if (t * 1.3) % 1 < .85 else .4); a, b = shake(t, .006); q = ease(t / d); c.at((-.45 + a, -3.75 + .35 * q, .55 + b), (.18, -.6, 1.62))
    return u
def s10b():
    suasana(.03, (.010, .008, .009)); L = Lift(neon=0); m = bahan(); box((0, -.13, 2.66), (3, .06, 1.08), m['dl'], bevel=0); [box((q * .99, -.13, 1.06), (1.0, .06, 2.12), m['dl'], bevel=0) for q in (-1, 1)]; o = Angka((0, -.195, 2.42), 0, '4', .12); A = [(light('AREA', (-1.0, -1.6, 3.0), 9, WR, .6, target=(0, -.2, 2.3), gl=False), 9), (light('AREA', (.9, -1.2, 1.9), 3, BL, .5, target=(0, -.2, 2.3), gl=False), 3)]; c = Cam(50)
    def u(t, d): f = 1 - ease((t - d * .45) / 1.8); [setattr(l.data, 'energy', e * f) for l, e in A]; k = 1 if t < d - 2.2 else (1 if (t * 3.1) % 1 < .6 else .15); k = 0 if t > d - .75 else k; o.tampil('4', k); a, b = shake(t, .003); q = ease(t / d); c.at((-.10 + .06 * q + a, -1.75 + .70 * q, 2.06 + .10 * q + b), (0, -.19, 2.39))
    return u
try: KATA = json.load(open(os.path.join(B, 'lift', 'kata.json')))
except Exception: KATA = {}
def J(k):
    f = sys._getframe(1).f_code; s = [n for n, g in SHOTS.items() if any(c is f for c in g.__code__.co_consts)]; return KATA.get(s[0] if s else '', {}).get(k, 0)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f)}
