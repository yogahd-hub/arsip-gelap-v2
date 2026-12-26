"""Jembatan Gunung Kumbang: dua sahabat kemah di pantai selatan. Jembatan sepanjang Y 0..14 (dek z=0), laut z=-2, pasir y<0, pulau karang y>14."""
import os, sys, math, random, json
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B)
import kit, bpy, numpy as np
from kit import *; from alat import *; from prop import HP, genggam, Air, kabut_bahan; from manusia import Manusia
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
TB = os.path.join(B, 'pantai', 'tokoh.blend'); sin, cos, pi = math.sin, math.cos, math.pi
BL = (.38, .58, .95); TL = (.42, .80, .88); WR = (1, .62, .28); PT = (1, .90, .74); ZL = -2.0
def suasana(k=.022, c=(.0048, .0105, .0170), langit=(.0030, .0072, .0135)):
    kit.FOG.update(color=c, k=k); bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (*langit, 1)
def bahan():
    return dict(ky=mat('kayu_jbt', (.135, .105, .078), .55, color2=(.055, .062, .042), nscale=6, stretch=(1, 5, 5), bump=.5, bscale=30, coat=.25), tg=mat('tiang', (.085, .065, .05), .7, color2=(.03, .035, .028), nscale=5, bump=.6, bscale=24), tl=mat('tali_b', (.30, .26, .18), .9, color2=(.15, .13, .09), nscale=50, bump=.7, bscale=200), kr=mat('karang', (.105, .105, .10), .78, color2=(.040, .046, .045), nscale=.9, bump=.9, bscale=3.2, coat=.12), ps=mat('pasir', (.20, .17, .125), .92, color2=(.13, .11, .082), nscale=1.2, bump=.55, bscale=12), ht=mat('hitam_p', (.012, .012, .014), .3, coat=.3), kr2=mat('krom', (.45, .45, .46), .22, metal=1), bt=mat('batang', (.115, .085, .060), .85, color2=(.050, .045, .033), nscale=4, stretch=(1, 1, .35), bump=1, bscale=14), dn=mat('daun_waru', (.028, .070, .030), .5, color2=(.045, .075, .026), nscale=2.5, coat=.2))
# ---------- alam
def bising(P, s, sd=0):
    x, y, z = P.T * s + sd; return (np.sin(x * 1.7 + 1.3 * np.sin(y * 1.1 + z)) + np.sin(y * 2.1 + 1.1 * np.sin(z * 1.4 + x)) + np.sin(z * 1.9 + 1.2 * np.sin(x * 1.3 + y))) / 3
def bongkah(P, c, r, sd, gua=None, rata=None):
    N = P / np.linalg.norm(P, axis=1)[:, None]; h = 1 + .16 * bising(N, 2.2, sd) + .09 * (1 - 2 * np.abs(bising(N, 5, sd * 2))) + .04 * (1 - 2 * np.abs(bising(N, 12, sd * 3))) + .015 * bising(N, 34, sd); Q = N * h[:, None] * np.array(r) + np.array(c)
    if gua: g, ar, R, D = gua; d = Q - np.array(g); d = d - (d @ np.array(ar))[:, None] * np.array(ar); Q = Q + np.array(ar) * (D * np.exp(-(np.linalg.norm(d * [1, 1, .85], axis=1) / R) ** 6))[:, None]
    if rata is not None: Q[:, 2] = np.where(Q[:, 2] > rata, rata + (Q[:, 2] - rata) * .06, Q[:, 2])
    return Q
def karang(c, r, sd=1, sub=5, **k):
    o = ball((0, 0, 0), 1, bahan()['kr'], None, sub); P = np.array([v.co[:] for v in o.data.vertices]); o.data.vertices.foreach_set('co', bongkah(P, c, r, sd, **k).astype(np.float32).ravel()); o.data.update(); o.name = 'karang'; return o
class Laut:
    """Laut berombak dengan busa (warna per titik) di puncak ombak dan sekitar karang."""
    def __init__(s, x0=-16, x1=16, y0=-1.5, y1=26, n=125, karang_=()):
        a, b = np.linspace(x0, x1, n), np.linspace(y0, y1, n); s.X, s.Y = np.meshgrid(a, b, indexing='ij'); s.n = n; s.kr = karang_; s.o = mesh('laut', np.stack([s.X, s.Y, 0 * s.X + ZL], -1).reshape(-1, 3), [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)], mat('laut', (1, 1, 1), .10, attr=True, coat=.6, bump=.35, bscale=7)); s.o['tempel'] = 1; s.o.data.color_attributes.new('col', 'FLOAT_COLOR', 'POINT'); s.update(0)
    def update(s, t, k=1):
        X, Y = s.X, s.Y; f1 = Y * 1.05 + .35 * np.sin(X * .45) - t * 1.5; f2 = Y * .6 + X * .5 - t * 1.0 + 1; f3 = X * 1.7 - Y * 1.2 + t * 1.9; z = k * (.20 * np.sin(f1) + .13 * np.sin(f2) + .05 * np.sin(f3) + .025 * np.sin(X * 4.1 + t * 2.3) * np.sin(Y * 3.7 - t)); br = .5 + .5 * np.sin(X * 3.1 + 2 * np.sin(Y * 2.3)) * np.sin(Y * 4.7 + 1.5 * np.sin(X * 2.9 + t * .4)); b = np.clip((z - .19 * k) * 5, 0, 1) * br * k
        for x, y, r in s.kr: d = np.hypot(X - x, Y - y) - r; w = .30 + .28 * math.sin(t * 1.3 + x); b = np.maximum(b, np.clip(1 - np.abs(d - w) / (.30 + .25 * k), 0, 1) * (.35 + .65 * br) * (.25 + .75 * k)); z = z + .16 * k * np.exp(-((d - w) / .4) ** 2)
        C = np.stack([.006 + .50 * b, .022 + .55 * b, .032 + .58 * b, 1 + 0 * b], -1); m = s.o.data; m.vertices.foreach_set('co', np.stack([X, Y, ZL + z], -1).astype(np.float32).ravel()); m.color_attributes['col'].data.foreach_set('color', C.astype(np.float32).ravel()); m.update()
class Cipratan:
    """Air pecah di karang: butiran melompat berulang."""
    def __init__(s, tempat, n=150, sd=3):
        g = np.random.default_rng(sd); s.p = np.array([tempat[i % len(tempat)] for i in range(n)], float); s.v = np.stack([g.normal(0, .7, n), g.normal(-.4, .6, n), g.uniform(1.4, 4.2, n)], 1); s.f = np.array([(i % len(tempat)) * .37 for i in range(n)]) + g.uniform(0, .12, n); s.r = g.uniform(.004, .012, n); s.b = np.array([(1, 0, -.5), (-.5, .87, -.5), (-.5, -.87, -.5), (0, 0, 1)]); s.o = mesh('cipratan', np.zeros((n * 4, 3)), [tuple(4 * i + q for q in f) for i in range(n) for f in ((0, 1, 2), (0, 1, 3), (1, 2, 3), (2, 0, 3))], mat('busa', (.62, .68, .70), .4, emit=(.4, .55, .65), power=.10), None, True); s.o['tempel'] = 1; s.o.visible_shadow = False
    def update(s, t, k=1): u = ((t / 2.4 + s.f) % 1) * 1.15; q = s.p + s.v * u[:, None] * k; q[:, 2] -= 4.4 * u * u; V = q[:, None] + s.b[None] * (s.r * (u < 1.05) * k)[:, None, None]; s.o.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); s.o.data.update()
def kotak_banyak(L, m, nama='papan'):
    V, F = [], []
    for c, s_, rz, rx in L:
        x, y, z = [q / 2 for q in s_]; o = len(V)
        for a, b, d in ((a, b, d) for a in (-x, x) for b in (-y, y) for d in (-z, z)): b2, d2 = b * cos(rx) - d * sin(rx), b * sin(rx) + d * cos(rx); V.append((c[0] + a * cos(rz) - b2 * sin(rz), c[1] + a * sin(rz) + b2 * cos(rz), c[2] + d2))
        F += [tuple(o + q for q in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    return mesh(nama, V, F, m, None, False)
class Jembatan:
    def __init__(s, y0=0, y1=14):
        m = bahan(); g = random.Random(5); n = int((y1 - y0) / .19); kotak_banyak([((g.uniform(-.03, .03), y0 + .095 + i * .19, -.022 + g.uniform(-.004, 0)), (1.62 + g.uniform(-.07, .07), .170 + g.uniform(-.014, .006), .042), g.uniform(-.018, .018), 0) for i in range(n)], m['ky'], 'lantai_papan')
        for q in (-1, 1): box((q * .60, (y0 + y1) / 2, -.13), (.13, y1 - y0, .17), m['tg'], bevel=0)
        N = 7
        for i in range(N + 1):
            y = y0 + .08 + i * (y1 - y0 - .16) / N; box((0, y, -.29), (1.9, .15, .15), m['tg'], bevel=.01)
            for q in (-1, 1): tube([(q * .72, y, -.30), (q * .80, y, -4)], .085, m['tg']); tube([(q * .84, y, -.36), (q * .84, y, 1.05)], .045, m['tg']); torus(.052, .013, m['tl'], None, (q * .84, y, .93), 'Z', 20, 8)
            if i < N:
                y2 = y0 + .08 + (i + 1) * (y1 - y0 - .16) / N
                for q in (-1, 1): [tube([(q * .84, y + (y2 - y) * u, z - .13 * math.sin(pi * u)) for u in np.linspace(0, 1, 7)], .015, m['tl']) for z in (.95, .52)]
class Pulau:
    """Gunung Kumbang: tebing karang, gua di kiri bawah, pohon waru tua di pintu masuk."""
    GUA = (-3.6, 17.4, -.35)
    def __init__(s, pohon=True, gua=True, sub=6):
        m = bahan(); s.o = karang((0, 26.2, -1), (9.5, 8.6, 7.8), 4, sub, gua=(s.GUA, (.10, 1, .08), .95, 3.6) if gua else None); karang((.4, 16.7, -2.6), (3.6, 3.5, 3.1), 7, 5, rata=-.05); karang((-6.8, 14.5, -2.2), (1.9, 1.5, 1.5), 9, 4); karang((6.2, 13.6, -2.3), (2.2, 1.6, 1.4), 11, 4); karang((3.4, 11.2, -2.3), (.8, .7, .75), 12, 4); s.batu = [(-6.8, 14.5, 1.9), (6.2, 13.6, 2.0), (3.4, 11.2, .75), (.4, 16.2, 3.3), (-3.6, 18.2, 1.2)]
        if pohon: s.ph = Pohon((1.75, 15.35, -.12), 3)
class Pohon:
    def __init__(s, loc, sd=3, h=3.0, lebar=2.6, daun=5200):
        m = bahan(); e = s.e = empty('pohon', loc); g = random.Random(sd); P = [('c', (0, 0, -.3), (.05, .05, .9), .40, .27), ('c', (.05, .05, .9), (-.10, .10, 2.0), .27, .22), ('c', (-.10, .10, 2.0), (.10, .05, h), .22, .15)]
        for i in range(7): a = i * .9 + g.uniform(-.2, .2); P.append(('c', (.12 * cos(a), .12 * sin(a), .30), ((.62 + .2 * g.random()) * cos(a), (.62 + .2 * g.random()) * sin(a), -.10), .15, .055))
        C = []
        for i in range(8): a = i * 2.4; L = g.uniform(1.0, 1.7) * lebar / 2.6; z0 = g.uniform(1.7, h); p1 = (L * .5 * cos(a), L * .5 * sin(a), z0 + .35); p2 = (L * cos(a), L * sin(a), z0 + g.uniform(.5, 1.0)); P += [('c', (0, .05, z0), p1, .10, .065), ('c', p1, p2, .065, .03)]; C.append((p2, g.uniform(.7, 1.05)))
        C.append(((0, 0, h + .8), 1.2)); organic(P, .035, m['bt'], e, 4); r = np.random.default_rng(sd); n = daun; k = r.integers(0, len(C), n); c = np.array([C[i][0] for i in k]); R = np.array([C[i][1] for i in k]); d = r.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; p = c + d * (R * r.uniform(.45, 1, n) ** .5)[:, None] * [1.15, 1.15, .72]; s.p = p; s.fa = p[:, 0] * 1.3 + p[:, 1]; a = r.uniform(0, 6.28, n); u = np.stack([np.cos(a), np.sin(a), r.uniform(-.9, .1, n)], 1); w = np.cross(u, d + [0, 0, .3]); w /= np.linalg.norm(w, axis=1)[:, None] + 1e-6; l = r.uniform(.075, .13, n)[:, None]; s.q = np.stack([-u * l * .5, w * l * .55 + u * l * .1, u * l, -w * l * .55 + u * l * .1], 1); s.d = mesh('daun.helai', (p[:, None] + s.q).reshape(-1, 3), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], m['dn'], e, False)
    def angin(s, t, k=1): w = .035 * k * np.sin(t * 1.9 + s.fa * 2) + .02 * k * np.sin(t * 3.7 + s.fa * 5); V = s.p[:, None] + s.q; V[..., 0] += w[:, None]; V[..., 2] += .4 * w[:, None]; s.d.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); s.d.data.update()
class Kabut:
    def __init__(s, n, daerah, r=(1.2, 2.6), k=.09, sd=2):
        g = random.Random(sd); x0, x1, y0, y1, z0, z1 = daerah; M = kabut_bahan(k); s.p = [(ball((0, 0, -90), 1, M, None, 3), g.uniform(x0, x1), g.uniform(y0, y1), g.uniform(z0, z1), g.uniform(*r), g.uniform(0, 6.3)) for _ in range(n)]
        for o, *_ in s.p: o['tempel'] = 1; o.visible_shadow = False
    def update(s, t, k=1, naik=0):
        for o, x, y, z, r, f in s.p: o.hide_render = bool(k < .02); w = r * (.35 + .65 * k); o.location = (x + .35 * sin(t * .35 + f) + .12 * t, y + .25 * sin(t * .27 + f * 2), z + naik * k); o.scale = (w * 1.3, w * 1.2, w * .42)
def bulan(p=(-13, 62, 27), r=2.3): ball(p, r, mat('bulan', (.9, .93, 1), .5, emit=(.78, .88, 1), power=1.6, fog=False), None, 4)
def cahaya(k=1): light('AREA', (-9, 24, 15), 2100 * k, BL, 5, target=(0, 6, 0)); light('AREA', (8, -6, 9), 260 * k, TL, 4, target=(0, 6, 0), gl=False)
def pantai(y1=0):
    n = 84; X, Y = np.meshgrid(np.linspace(-16, 16, n), np.linspace(-28, y1 + .9, n), indexing='ij'); Z = -.02 + .05 * np.sin(X * 1.1 + Y * .7) * np.sin(Y * 1.6) * np.clip((y1 - Y - .5) / 2, 0, 1) - np.clip(Y - y1 + .05, 0, 1) * 2.2 - np.clip(np.abs(X) - 1.6, 0, 3) * .18 * np.clip((Y - y1 + 3.5) / 3.5, 0, 1); mesh('lantai_pasir', np.stack([X, Y, Z], -1).reshape(-1, 3), [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)], bahan()['ps'])
class Alam:
    def __init__(s, jembatan=True, pasir=True, pulau=True, laut=True, pohon=True, k=1, sub=6):
        bulan(); cahaya(k); s.j = Jembatan() if jembatan else None; s.p = Pulau(pohon, sub=sub) if pulau else None; pasir and pantai(); s.l = Laut(karang_=(s.p.batu if s.p else [(-3, 2, 1), (4, 3, 1.2)]) + [(q * .78, .08 + i * 13.84 / 7, .08) for i in range(8) for q in (-1, 1)]) if laut else None
    def update(s, t, ombak=1, angin=1): s.l and s.l.update(t, ombak); s.p and hasattr(s.p, 'ph') and s.p.ph.angin(t, angin)
def melati(xy, z=.002):
    m = mat('melati', (.72, .72, .66), .5, sss=.1); k = mat('melati_t', (.5, .42, .10), .6)
    for x, y, r, a in xy:
        e = empty('melati', (x, y, z)); e.rotation_euler = (.15 * sin(a * 3), .15 * cos(a * 5), a); [ball((r * .62 * cos(i * 1.2566), r * .62 * sin(i * 1.2566), r * .16), (r * .52, r * .30, r * .09), m, e, 2).__setattr__('rotation_euler', (0, -.25, i * 1.2566)) for i in range(5)]; ball((0, 0, r * .2), r * .16, k, e, 2)
# ---------- darat: parkiran, motor, tas
def motor(loc, rz=0, warna=(.24, .02, .02)):
    m = bahan(); e = empty('motor', loc); e.rotation_euler.z = rz; bd = mat('bodi' + str(warna[0]), warna, .25, coat=.8); kl = mat('jok', (.018, .018, .020), .55, bump=.2, bscale=120)
    for x in (-.62, .62): torus(.235, .052, mat('ban', (.014, .014, .015), .8), e, (x, 0, .287), 'Y', 40, 12); torus(.175, .014, m['kr2'], e, (x, 0, .287), 'Y', 36, 8); [tube([(x - .17 * cos(a), 0, .287 - .17 * sin(a)), (x + .17 * cos(a), 0, .287 + .17 * sin(a))], .007, m['kr2'], e) for a in (0, 1.05, 2.1)]; ball((x, 0, .287), (.04, .06, .04), m['kr2'], e, 2)
    organic([('c', (.40, 0, .62), (.52, 0, .92), .085, .075), ('c', (.36, 0, .42), (-.02, 0, .33), .075, .075), ('c', (-.05, 0, .42), (-.62, 0, .66), .10, .085), ('c', (-.10, 0, .56), (-.55, 0, .62), .10, .09), ('s', (.62, 0, .56), (.17, .055, .045))], .014, bd, e, 6); organic([('c', (.03, 0, .735), (-.30, 0, .755), .085, .10), ('c', (-.30, 0, .755), (-.66, 0, .800), .10, .075)], .014, kl, e, 6); [tube([(.50, q * .045, .60), (.60, q * .055, .30)], .020, m['kr2'], e) for q in (-1, 1)]
    tube([(.46, -.31, 1.00), (.50, -.12, 1.02), (.51, 0, .99), (.50, .12, 1.02), (.46, .31, 1.00)], .013, m['kr2'], e); [tube([(.462, q * .31, 1.0), (.44, q * .40, .995)], .019, m['ht'], e) for q in (-1, 1)]; ball((.60, 0, .90), (.045, .075, .065), mat('lampu_m', (.5, .5, .5), .1, coat=1), e, 3); [(tube([(.47, q * .22, 1.01), (.44, q * .27, 1.17)], .005, m['ht'], e), ball((.44, q * .29, 1.20), (.010, .055, .038), m['ht'], e, 2)) for q in (-1, 1)]; organic([('c', (.02, -.09, .27), (-.60, -.13, .34), .035, .050)], .010, m['kr2'], e, 4); tube([(-.05, .06, .30), (-.10, .24, .02)], .010, m['ht'], e); return e
def ransel(loc, rz=0, parent=None):
    """Tas ransel rebah, bukaan utama terbuka ke atas, kantong luar di muka -Y."""
    e = empty('ransel', loc, parent); e.rotation_euler.z = rz; k = mat('kain_tas', (.045, .060, .055), .85, color2=(.030, .040, .038), nscale=9, bump=.45, bscale=90); d = mat('dalam_tas', (.008, .008, .009), .9); r = mat('ritsleting', (.32, .30, .25), .35, metal=.6)
    organic([('c', (-.13, 0, .10), (.13, 0, .10), .095, .095), ('c', (-.13, 0, .36), (.13, 0, .36), .085, .085), ('c', (-.13, 0, .10), (-.13, 0, .36), .095, .085), ('c', (.13, 0, .10), (.13, 0, .36), .095, .085), ('s', (0, 0, .23), (.19, .095, .20))], .010, k, e, 8); organic([('c', (-.10, -.085, .10), (.10, -.085, .10), .050, .050), ('c', (-.10, -.085, .22), (.10, -.085, .22), .046, .046), ('s', (0, -.090, .16), (.145, .048, .095))], .008, k, e, 8)
    ball((0, .005, .437), (.135, .050, .020), d, e, 4); tube([(.145 * cos(a), .005 + .056 * sin(a), .438 + .004 * sin(3 * a)) for a in np.linspace(0, 2 * pi, 24)], .0055, r, e); tube([(-.125, -.118, .262), (-.05, -.136, .268), (.05, -.136, .268), (.125, -.118, .262)], .0045, r, e); [tube([(q * .09, .085, .40), (q * .12, .16, .28), (q * .11, .10, .08)], .018, k, e) for q in (-1, 1)]; tube([(-.045, .03, .43), (-.03, .035, .50), (.03, .035, .50), (.045, .03, .43)], .010, k, e); return e
def daun_waru(loc, r, rot, parent=None, sd=1):
    N = 26; g = random.Random(sd); V = [(0, 0, 0)]
    for i in range(N): a = 2 * pi * i / N; q = r * (1 - .42 * math.exp(-((a - pi) / .32) ** 2) + .22 * math.exp(-(min(a, 2 * pi - a) / .30) ** 2)) * (1 + .015 * sin(a * 9)); V.append((q * cos(a), q * .96 * sin(a), .13 * r * cos(2 * a) + .05 * r * sin(5 * a)))
    m = mat('daun_basah', (.030, .070, .018), .22, color2=(.10, .10, .025), nscale=14, coat=.9, bump=.4, bscale=60); e = empty('daun_waru', loc, parent); e.rotation_euler = rot; o = mesh('daun', V, [(0, i + 1, (i + 1) % N + 1) for i in range(N)], m, e); o.modifiers.new('s', 'SUBSURF').render_levels = 2; w = o.modifiers.new('t', 'SOLIDIFY'); w.thickness = .0012; u = mat('urat', (.16, .19, .07), .4); [tube([(-.45 * r, 0, .02 * r), (r * .85 * cos(a), r * .85 * sin(a), .10 * r * cos(2 * a) + .03 * r)], .0009, u, e) for a in (0, .55, -.55, 1.15, -1.15)]; tube([(-.55 * r, 0, .02 * r), (-.95 * r, .08 * r, .12 * r)], .0016, u, e); return e
def pasir_hitam(pusat, n, sebar, sd=4, r=(.0008, .0022)):
    g = np.random.default_rng(sd); c = np.array(pusat) + g.normal(0, 1, (n, 3)) * sebar; c[:, 2] = pusat[2] + np.abs(g.normal(0, sebar[2], n)); q = g.uniform(*r, n); b = np.array([(1, 0, -.5), (-.5, .87, -.5), (-.5, -.87, -.5), (0, 0, 1)]); mesh('pasir_hitam', (c[:, None] + b[None] * q[:, None, None]).reshape(-1, 3), [tuple(4 * i + k for k in f) for i in range(n) for f in ((0, 1, 2), (0, 1, 3), (1, 2, 3), (2, 0, 3))], mat('pasir_ht', (.014, .013, .014), .25, coat=.7), None, True)
class Parkiran:
    def __init__(s, malam=True):
        m = bahan(); a = mat('aspal', (.060, .060, .058), .8, color2=(.035, .035, .034), nscale=2, bump=.5, bscale=26); box((0, 0, -.05), (18, 14, .1), a, bevel=0); w = empty('warung', (.4, 3.2, 0)); ky = mat('kayu_w', (.24, .15, .075), .6, color2=(.13, .08, .04), nscale=5, stretch=(5, 5, 1), bump=.3); sg = mat('seng', (.20, .16, .13), .5, metal=.4, color2=(.14, .07, .04), nscale=3); box((0, 1.0, 1.15), (3.4, .06, 2.3), ky, w, 0); [box((q * 1.7, .5, 1.15), (.06, 1.0, 2.3), ky, w, 0) for q in (-1, 1)]; box((0, 0, .45), (3.4, .10, .9), ky, w, .005); box((0, -.05, .93), (3.5, .42, .05), ky, w, .006); [box((q * 1.7, -.02, 1.15), (.08, .08, 2.3), ky, w, .004) for q in (-1, 1)]
        N = 60; X = np.linspace(-2.1, 2.1, N); mesh('atap', [(x, y, z + .022 * sin(x * 30)) for y, z in ((-1.0, 2.12), (1.2, 2.62)) for x in X], [(i, i + 1, N + i + 1, N + i) for i in range(N - 1)], sg, w); [box((0, .86, z), (3.0, .22, .03), ky, w, .003) for z in (1.35, 1.75)]; g = random.Random(2)
        for z in (1.365, 1.765):
            for i in range(15): x = -1.4 + i * .2; c = g.choice([(.45, .06, .04), (.5, .38, .06), (.07, .25, .10), (.08, .16, .38), (.5, .5, .46)]); tube([(x, .86, z), (x, .86, z + g.uniform(.13, .26))], g.uniform(.035, .06), mat(f'dag{c[0]}', c, .35, coat=.3), w)
        for i in range(4): lathe('toples', lambda S, T, x=-.9 + i * .28: np.stack([x + .075 * np.cos(T), -.05 + .075 * np.sin(T), .955 + .19 * S], -1).reshape(-1, 3), 28, 4, mat('toples', (.42, .36, .22), .15, coat=1), w, .003)
        k = 1 if malam else 0; s.lb = mat('bohlam_w', (1, .8, .5), .3, emit=WR, power=26 * k); [(tube([(x, -.3, 2.25), (x, -.3, 1.98)], .005, m['ht'], w), ball((x, -.3, 1.94), .042, s.lb, w, 3)) for x in (-.9, .7)]; s.L = [light('POINT', (.4 + x, 2.9, 1.86), 58 * k, WR, .05) for x in (-.9, .7)]
        [box((x, -4.6, .35), (.10, .10, .7), mat('pagar', (.42, .42, .38), .6), bevel=.01) for x in range(-8, 9, 2)]; box((0, -4.6, .60), (17, .05, .10), mat('pagar', (.42, .42, .38), .6), bevel=.01); s.ph = [Pohon((x, y, 0), sd, 3.0, 2.8, 3000) for x, y, sd in ((-4.6, 4.2, 8), (4.9, 4.6, 9))]
    def update(s, t): [p.angin(t) for p in s.ph]
def tenda(loc, rz=0):
    e = empty('tenda', loc); e.rotation_euler.z = rz; k = mat('kain_tenda', (.50, .17, .035), .7, emit=(1, .42, .10), power=.35, bump=.2, bscale=20); W, H, L = 1.15, 1.35, 1.3; N = 9; V = [(q * W * (1 - u) * (1 - .10 * sin(pi * u)), y * L, H * u) for y in (-1, 1) for q in (-1, 1) for u in np.linspace(0, 1, N)]; F = [(a * N + i, a * N + i + 1, (a + 2) * N + i + 1, (a + 2) * N + i) for a in (0, 1) for i in range(N - 1)]; o = mesh('kain', V, F, k, e); mesh('muka', [(-W, L, 0), (W, L, 0), (0, L, H)], [(0, 1, 2)], k, e, False); mesh('pintu', [(-W, -L, 0), (-.25, -L, 0), (0, -L, H), (W, -L, 0), (.30, -L - .10, 0)], [(0, 1, 2), (3, 2, 4)], k, e, False); [tube([(0, q * L, H), (0, q * (L + .9), 0)], .006, bahan()['tl'], e) for q in (-1, 1)]; return e
# ---------- tokoh
WB = {'baju': (.17, .185, .085), 'celana': (.030, .034, .045), 'sepatu': (.05, .045, .04), 'sol': (.05, .05, .055)}; WN = {'baju': (.30, .055, .040), 'celana': (.055, .050, .042), 'sepatu': (.03, .03, .032), 'sol': (.03, .03, .03), 'kupluk': (.05, .055, .065), 'kerah': (.30, .055, .040)}
def bagas(loc=(0, 0, 0), rz=0): return Manusia(TB, 'bagas', loc, rz, warna=WB)
def niko(loc=(0, 0, 0), rz=0): return Manusia(TB, 'niko', loc, rz, warna=WN, pola={'baju': ('kotak', (.03, .03, .035), .075)})
def mata_nyala(m, warna, k, dasar=(.05, .01, .01)):
    [m.o[q].__setattr__('hide_render', True) for q in ('iris', 'pupil') if q in m.o]; p = next(n for n in m.o['mata'].data.materials[0].node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Base Color'].default_value = (*dasar, 1); p.inputs['Emission Color'].default_value = (*warna, 1); p.inputs['Emission Strength'].default_value = k
class Kunti:
    def __init__(s, loc, rz=0, mata=1.3):
        m = s.m = Manusia(TB, 'kunti', loc, rz, warna={'baju': (.56, .575, .57), 'bawahan': (.56, .575, .57)}); mata_nyala(m, (1, .008, .004), mata); m.diam(); [m.jari(k, 6) for k in 'lr']; s.k = []; kk = mat('kuku_h', (.010, .008, .008), .25, coat=.5); B = m.r.data.bones
        for k in 'lr':
            for j in ('thumb', 'index', 'middle', 'ring', 'pinky'): b = B[f'{j}_03_{k}']; a, c = b.head_local, b.tail_local; d = (c - a).normalized(); e = empty('kuku'); e['tempel'] = 1; tube([tuple(c - d * .008), tuple(c + d * .016), tuple(c + d * .040)], .0048, kk, e, 8, [1, .8, .1]); s.k.append((b.name, e))
    def ikut(s, t, angin=.5): bpy.context.view_layer.update(); [tempel(s.m, n, e) for n, e in s.k]; s.m.rambut(t, angin)
class Genderuwo:
    """Besar, bungkuk, berbulu lebat. Bulu ditanam setelah pose; tubuh bergerak sebagai satu kesatuan (bernapas, bergoyang)."""
    def __init__(s, loc, rz=0, skala=1.18, bungkuk=30, n=26000, lengan=None):
        m = s.m = Manusia(TB, 'genderuwo', loc, rz, warna={'celana': (.028, .022, .018)}); mata_nyala(m, (1, .06, .01), 6); m.diam(); m.putar('spine_01', bungkuk * .5); m.putar('spine_02', bungkuk * .3); m.putar('spine_03', bungkuk * .35); m.kepala(x=-bungkuk * .75)
        for k, q in (('l', 1), ('r', -1)): m.putar('upperarm_' + k, -14, (m.ln - 14) * q); m.putar('lowerarm_' + k, -20, 8 * q); m.jari(k, 32)
        m.ekspresi(marah=1, teriak=.35); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); s.z = m.r.location.copy(); M = m.r.matrix_world.inverted(); g = np.random.default_rng(6); X, Nn, L = [], [], []; nm = [q.name for q in m.o['kulit'].vertex_groups]
        for q in ('kulit', 'celana'):
            o = m.o[q]; ev = o.evaluated_get(dg); me = ev.to_mesh(); T = M @ o.matrix_world; P = np.array([(T @ v.co)[:] for v in me.vertices]); G = np.array([(T.to_3x3() @ v.normal).normalized()[:] for v in me.vertices]); F = np.array([p.vertices[:3] for p in me.polygons]); A = np.linalg.norm(np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]), axis=1); k = g.choice(len(F), int(n * (.72 if q == 'kulit' else .28)), p=A / A.sum()); u = g.dirichlet((1, 1, 1), len(k)); X.append((P[F[k]] * u[..., None]).sum(1)); nn = (G[F[k]] * u[..., None]).sum(1); Nn.append(nn); L.append(np.ones(len(k))); ev.to_mesh_clear()
        X, Nn, L = map(np.concatenate, (X, Nn, L)); h = np.array((M @ titik(m, 'head', False))[:]); S = m.S; d = (X - h) / S; muka = (d[:, 2] > -.02) & (d[:, 1] < .02) & (np.abs(d[:, 0]) < .062) & (d[:, 2] < .155); tg = np.zeros(len(X), bool)
        for k in 'lr': w = np.array((M @ titik(m, 'hand_' + k, False))[:]); f = np.array((M @ titik(m, 'middle_03_' + k))[:]); tg |= (np.linalg.norm(X - (w + f) / 2, axis=1) < .13 * S)
        kp = d[:, 2] > -.06; L = np.where(muka, .0, np.where(tg, .012, np.where(kp, .15, g.uniform(.05, .11, len(X))))) * S * g.uniform(.7, 1.15, len(X)); ok = L > 0; X, Nn, L = X[ok], Nn[ok], L[ok]; K = 5; u = np.linspace(0, 1, K)[None, :, None]; D = Nn * .55 + [0, 0, -.9] + g.normal(0, .22, (len(X), 3)); D /= np.linalg.norm(D, axis=1)[:, None]; V = X[:, None] + Nn[:, None] * (.35 * L[:, None, None] * u) + D[:, None] * (L[:, None, None] * u ** 1.5 * .9); hc = bpy.data.hair_curves.new('bulu'); hc.add_curves([K] * len(X)); hc.attributes['position'].data.foreach_set('vector', V.astype(np.float32).ravel()); ra = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); ra.data.foreach_set('value', np.tile(np.array([.0016, .0015, .0012, .0008, .0003]), len(X)).astype(np.float32)); s.bulu = link(bpy.data.objects.new('bulu.helai', hc), m.r, mat('bulu', (.075, .048, .032), .5, color2=(.035, .023, .016), nscale=3, coat=.15)); m.r.scale = (skala,) * 3; s.sk = skala
        gg = mat('taring', (.50, .44, .30), .35)
    def napas(s, t, y=0): q = sin(t * 2.0); s.m.r.scale = (s.sk * (1 + .012 * q), s.sk * (1 + .020 * q), s.sk * (1 + .006 * q)); s.m.r.location = (s.z.x, s.z.y + y, s.z.z); s.m.r.rotation_euler.x = .012 * sin(t * 1.1)
def isi(p, k=1, sy=1, parent=None):
    e = empty('isi', p, parent); light('AREA', (-1.1, 1.0 * sy, 2.2), 13 * k, BL, .5, e, target=(0, 0, 1.2), gl=False); light('AREA', (1.0, .9 * sy, 1.7), 6 * k, WR, .5, e, target=(0, 0, 1.3), gl=False); light('AREA', (.3, -1.1 * sy, 2.3), 15 * k, TL, .4, e, target=(0, 0, 1.4), gl=False); return e
def senter(n, k='r', kuat=150, sudut=40, maju=(-.20, .42, 1.12), rz=pi):
    """Pasang HP di tangan; kembalikan (hp, pose lengan). Posisi tangan relatif badan (x kanan-kiri dunia, y maju)."""
    h = HP(n, k, kuat, sudut); n.diam(); bpy.context.view_layer.update(); f = Vector((-sin(rz) * -1, cos(rz) * -1, 0)); f = Vector((sin(rz), -cos(rz), 0)); s = Vector((cos(rz), sin(rz), 0)); T = n.r.location + s * maju[0] * -1 + f * maju[1]; T.z = maju[2]; return h, raih(n, k, T, 'middle_01', awal=(-35, 0, -55, 0))
def jalan(n, j, t, V=None, k='r', lari=0, ayun=.8): x, y = n.r.location.x, n.r.location.y; n.langkah(j, lari, ayun); f_ = j / ((1.15 + 1.1 * lari) * n.S) * 2 * pi; lari > .5 and [(n.putar('upperarm_' + q, 4 + 34 * sin(f_ + i * pi), (n.ln + 7) * g), n.putar('lowerarm_' + q, -64, 2 * g)) for i, (q, g) in enumerate((('l', 1), ('r', -1)))]; n.r.location.x, n.r.location.y = x, y; V and pasang(n, k, V); V and genggam(n, k)
# ---------- shot
def s01a():
    suasana(); A = Alam(); a = bagas((.32, -1.2, 0), pi); b = niko((-.34, -1.7, 0), pi); h, V = senter(a, kuat=260, sudut=46); I = isi((0, -1.4, 0), .5); tenda((-3.1, -1.5, -.20), .7); light('POINT', (-3.1, -1.5, .35), 7, WR, .2); c = Cam(26)
    def u(t, d):
        j = .62 * t
        for n, y, f in ((a, -2.0, 0), (b, -2.6, .6)): n.r.location.y = y + j; jalan(n, j + f, t, V if n is a else None); n.rambut(t, .3)
        I.location.y = -2.3 + j; h.ikut((.2, a.r.location.y + 3.5, 0)); A.update(t); p, q = shake(t, .01); e = ease(t / d); c.at((-2.7 + .5 * e + p, -8.6 + 1.0 * e, 2.05 + q), (.2, 6, 1.25))
    return u
def s01b():
    suasana(); A = Alam(pasir=False, pohon=False, sub=5); K = karang((2.6, 5.2, -2.2), (1.25, 1.05, 1.15), 21, 5); K2 = karang((4.4, 7.0, -2.2), (1.6, 1.2, 1.5), 22, 5); karang((1.7, 3.6, -2.3), (.6, .5, .6), 23, 4); A.l.kr = [(2.6, 5.2, 1.2), (4.4, 7.0, 1.5), (1.7, 3.6, .55)] + A.l.kr; C = Cipratan([(2.2, 4.2, -1.9), (3.1, 4.3, -1.9), (3.7, 5.9, -1.9), (1.6, 3.1, -1.95)], 900); c = Cam(38)
    def u(t, d): A.update(t, 1.25); C.update(t); p, q = shake(t, .012); e = ease(t / d); c.at((1.0 + .25 * e + p, .3 + .3 * e, -.55 + q), (2.75, 5.4, -1.35))
    return u
def s02a():
    suasana(); A = Alam(); a = bagas((.30, -.6, 0), pi); b = niko((-.36, .2, 0), pi); h, V = senter(a, kuat=230, sudut=48); I = isi((0, 0, 0), .55); c = Cam(32)
    def u(t, d):
        j = .60 * t
        for n, y, f in ((a, -.9, 0), (b, -.2, .5)): n.r.location.y = y + j; jalan(n, j + f, t, V if n is a else None); n.kepala(z=8 * sin(t * .8 + f * 5), x=6); n.rambut(t, .4)
        I.location.y = -.5 + j; h.ikut((.10 + .25 * sin(t * .8), a.r.location.y + 2.8, 0)); A.update(t); p, q = shake(t, .012); c.at((-.55 + p, -3.9 + j * .9, 1.72 + q), (.10, 2.6 + j, .82))
    return u
def s02b():
    suasana(); A = Alam(pasir=False, pohon=False, sub=5); a = bagas((.12, 3.2, 0), pi); g = random.Random(4); melati([(g.uniform(-.55, .55), g.uniform(3.7, 5.0), g.uniform(.016, .024), g.uniform(0, 6)) for _ in range(15)] + [(-.20, 3.98, .024, 1), (.33, 4.06, .022, 2)]); m = mat('embun', (.35, .42, .45), .04, coat=1); [ball((g.uniform(-.7, .7), g.uniform(3.4, 4.8), .001), (r, r, r * .5), m, None, 2) for r in [g.uniform(.002, .006) for _ in range(90)]]; light('SPOT', (.35, 2.4, 1.5), 60, PT, .02, target=(.0, 4.1, 0), angle=44, blend=.6); light('AREA', (-1.0, 5.2, .8), 5, BL, .5, target=(0, 4, 0), gl=False); c = Cam(46)
    def u(t, d): j = min(1, t / 3.2) * .62; a.r.location.y = 3.10 + j; jalan(a, j, t); A.update(t); p, q = shake(t, .004); e = ease(t / d); c.at((-.62 + p, 5.35 - .10 * e, .42 - .06 * e + q), (.04, 3.95, .06))
    return u
def s03a():
    suasana(); A = Alam(pulau=False); a = bagas((.30, 6.6, 0), pi); b = niko((-.30, 6.25, 0), pi - .55); h, V = senter(a, kuat=60); b.diam(); bpy.context.view_layer.update(); W = raih(b, 'l', (.02, 6.52, 1.32), 'middle_02', awal=(-60, 0, -40, 0)) if False else None; I = isi((0, 6.5, 0), .75, 1); c = Cam(40)
    def u(t, d): q = ease((t - .5) / .9); a.diam(t); pasang(a, 'r', V); genggam(a, 'r'); a.kepala(z=-10 * q, x=3); a.ekspresi(takut=.45 * q, kedip=1 if 2.4 < t < 2.52 else 0); b.diam(t); b.putar('spine_03', 6 * q, 0, 12 * q); b.kepala(z=18 * q, x=4, y=4); b.bicara(t, takut=.5); b.muka = b.muka; h.ikut((.2, 9.5, .1)); a.rambut(t, .3); b.rambut(t, .3); A.update(t); p, r = shake(t, .007); e = ease(t / d); c.at((.50 + p, 8.75 - .25 * e, 1.52 + r), (.0, 6.5, 1.24))
    return u
def s03b():
    suasana(); A = Alam(pasir=False); G = Pulau.GUA; light('AREA', (-5.5, 11.5, 2.6), 60, BL, 1, target=(G[0], G[1], G[2]), gl=False); light('SPOT', (-.7, 12.0, 1.2), 160, PT, .03, target=(G[0] + .7, G[1], G[2] + .6), angle=20, blend=.7); K = Kabut(14, (-6, -2.5, 14, 16.6, -1.9, -1.5), (.5, 1.0), .07); C = Cipratan([(-4.8, 15.8, -1.9), (-3.0, 16.0, -1.9)], 160); ey = [ball((G[0] + q * .075 + .25, G[1] + 2.1, G[2] + .05), .020, mat('mata_gua', (.1, 0, 0), .3, emit=(1, .05, .02), power=9), None, 2) for q in (-1, 1)]; c = Cam(36)
    def u(t, d): A.update(t); K.update(t, .8); C.update(t); k = ease((t - d + 1.9) / .3) * (0 if .55 < (t - d + 1.9) < .68 else 1); [o.__setattr__('scale', (.020, .020, max(1e-4, .017 * k))) for o in ey]; p, q = shake(t, .008); e = ease(t / d); c.at((-1.30 - .4 * e + p, 10.6 + 1.7 * e, .75 - .15 * e + q), (G[0] + .1, G[1] + .3, G[2] + .15))
    return u
def s04a():
    suasana(.03); A = Alam(pasir=False); K = Kabut(46, (-10, 6, 4, 17, -1.95, -1.3), (1.3, 2.7), .10); c = Cam(28)
    def u(t, d): q = ease((t - .8) / 3.2); A.update(t, 1 - .9 * q); K.update(t, q, .35); p, r = shake(t, .008); e = ease(t / d); c.at((-.55 + p, 1.4 + .5 * e, 1.62 + r), (-3.6, 11, -.55))
    return u
def s04b():
    suasana(.035); A = Alam(pohon=False, sub=5); a = bagas((.28, 6.9, 0), pi); b = niko((-.32, 6.5, 0), pi); h, V = senter(a, kuat=150, sudut=50); I = isi((0, 6.7, 0), .6); K = Kabut(52, (-7, 7, -1, 14, -1.8, -.9), (1.2, 2.6), .11, 5); c = Cam(30)
    def u(t, d): q = ease((t + 1.0) / 3.5); A.update(t, .12); K.update(t, .6 + .4 * q, .5 * q); a.diam(t); pasang(a, 'r', V); genggam(a, 'r'); b.diam(t); a.kepala(z=30 * sin(t * .7)); b.kepala(z=-32 * sin(t * .6 + 1)); h.ikut((.6 * sin(t * .7), 9.6, 0)); a.rambut(t, .1); b.rambut(t, .1); p, r = shake(t, .008); e = ease(t / d); c.at((-2.1 + p, 1.2 + .5 * e, 5.6 + .3 * e + r), (.1, 6.9, .1))
    return u
def s05a():
    suasana(.04); A = Alam(pulau=False); a = bagas((.32, 6.9, 0), pi); b = niko((-.32, 6.6, 0), pi); h, V = senter(a, kuat=50); I = isi((0, 6.8, 0), .7, 1); K = Kabut(34, (-5, 5, 0, 5.4, -1.6, .2), (.9, 1.8), .11, 7); c = Cam(42)
    def u(t, d): A.update(t, .1); K.update(t, 1, .3); t0 = J('gemerincing') or 2; q = ease((t - t0 - .2) / .5); a.diam(t); pasang(a, 'r', V); genggam(a, 'r'); b.diam(t); a.ekspresi(takut=.4 + .5 * q, kaget=.4 * q, kedip=1 if 1.0 < t < 1.1 else 0); b.ekspresi(takut=.4 + .5 * q, kaget=.35 * q); a.kepala(z=-44 * ease((t - t0 - .9) / 1.1), x=2); b.kepala(z=16 * q - 6, x=2); h.ikut((.2, 9.5, .1)); a.rambut(t, .1); b.rambut(t, .1); p, r = shake(t, .006); e = ease(t / d); c.at((.10 + p, 9.05 - .35 * e, 1.50 + r), (.0, 6.7, 1.27))
    return u
def s05b():
    suasana(.04); A = Alam(pulau=False, pasir=False); k = Kunti((.10, 5.2, 0), pi); m = k.m; em = mat('emas', (.55, .36, .09), .25, metal=1); gl = []
    for q in 'lr':
        b = m.r.data.bones['foot_' + q]; e = empty('gelang'); e['tempel'] = 1; z = b.head_local; o = torus(.052 * m.S, .0048, em, e, (z.x, z.y + .004, z.z + .012), 'Z', 40, 8); [ball((z.x + .055 * m.S * cos(a), z.y + .004 + .055 * m.S * sin(a), z.z + .002), .0085, em, e, 2) for a in np.linspace(0, 2 * pi, 9)[:-1]]; gl.append(('calf_' + q, e))
    W = Air(.17, (-.20, 6.35, .0014), (.010, .016, .020), 60); light('AREA', (-.9, 7.2, .9), 7, BL, .4, target=(0, 6, 0), gl=False); light('AREA', (1.0, 5.6, .7), 5, WR, .3, target=(.1, 5.9, .05), gl=False); K = Kabut(14, (-1.5, 1.5, 3.6, 5.2, .1, .5), (.4, .8), .08, 9); c = Cam(44)
    def u(t, d): j = .34 * max(0, t - .3); m.r.location.y = 5.05 + min(j, 1.0); jalan(m, min(j, 1.0) * 1.15, t, ayun=.2); bpy.context.view_layer.update(); [tempel(m, n, e) for n, e in gl + k.k]; m.rambut(t, .2); W.update(t, [(.02 * (-1) ** i, .02, i * .85, .0022) for i in range(9)]); K.update(t, 1); p, q = shake(t, .003); e = ease(t / d); c.at((-.55 + p, 7.55 - .15 * e, .30 + q), (.0, 5.95, .10))
    return u
def s06a():
    suasana(.03); A = Alam(); a = bagas((-.44, 11.2, 0), pi); h, V = senter(a, kuat=600, sudut=30, maju=(.02, .46, 1.34)); I = isi((-.44, 11.2, 0), .45); K = Kabut(18, (-3, 4, 12, 15, -1.2, -.2), (.7, 1.4), .06, 3); c = Cam(27)
    def u(t, d): A.update(t, .15, 1.2); K.update(t, .9); q = ease((t - .8) / 1.9); a.diam(t); pasang(a, 'r', V); genggam(a, 'r'); a.kepala(z=16 * (1 - q) - 12 * q, x=-4); h.ikut((-1.8 + 3.6 * q, 15.6, .7 + 1.5 * q - .5 * ease((t - 3.2) / 1.5))); a.rambut(t, .3); p, r = shake(t, .010); e = ease(t / d); c.at((.10 + p, 8.95 + .3 * e, 1.05 + r), (.75, 15.4, 1.95))
    return u
def s06b():
    suasana(.03); A = Alam(sub=5); k = Kunti((.72, 15.15, 0), .12); m = k.m; f = min(o.z for o in [Vector(v.co) for v in []] or [Vector((0, 0, 0))]); S = light('SPOT', (.1, 11.9, 1.35), 150, PT, .02, target=(.75, 15.2, 1.12), angle=34, blend=.7); light('AREA', (2.6, 16.6, 3.0), 26, BL, .6, target=(.7, 15.1, 1.4), gl=False); K = Kabut(12, (-1.5, 2.5, 13.6, 15, -.5, .2), (.5, 1.0), .07, 3); r_ = mat('ranting', (.03, .025, .018), .8); D = [tube([(-.75, 13.4, 2.25), (-.2, 13.35, 2.12), (.25, 13.3, 1.95)], .020, r_, None, 12, [1, .7, .3]), tube([(1.6, 13.3, .35), (1.15, 13.35, .75), (1.0, 13.3, 1.15)], .016, r_, None, 12, [1, .7, .3])]; g = random.Random(5); [daun_waru((x + g.uniform(-.12, .12), 13.32 + g.uniform(-.05, .05), z + g.uniform(-.12, .08)), g.uniform(.05, .08), (g.uniform(.8, 1.7), g.uniform(-.5, .5), g.uniform(0, 6)), None, i) for i, (x, z) in enumerate([(-.55, 2.15), (-.3, 2.08), (-.1, 2.02), (.1, 1.98), (.25, 1.90), (1.5, .45), (1.3, .62), (1.12, .8), (1.0, 1.05), (1.02, 1.2)])]; c = Cam(58)
    def u(t, d): A.update(t, .15, 1); K.update(t, .9); m.diam(t * .4); q = ease((t - 1.5) / 1.6); m.putar('spine_03', 4 + 1.5 * sin(t)); m.kepala(x=14 - 10 * q, y=-15 * q, z=-4 * q); k.ikut(t, .55); m.ekspresi(senyum=.8 * ease((t - d + 1.6) / .8), marah=.4); S.data.energy = 150 * kedip(t, 6, .16); p, r = shake(t, .009); e = ease(t / d); c.at((.12 + p, 11.75 + .85 * e, 1.42 + r), (.66, 15.1, 1.36 + .10 * e))
    return u
def s07a():
    suasana(); pantai(6); bulan((13, 30, 14)); light('AREA', (6, 12, 7), 900, BL, 3, target=(0, -4, 0)); light('AREA', (-3.5, -9, 3), 60, WR, 1.4, target=(0, -5, .4), gl=False); a = bagas((.35, 0, 0), 0); b = niko((-.40, .9, 0), 0); I = isi((0, 0, 0), .35, -1); g = np.random.default_rng(3); n = 90; q0 = g.uniform(size=(n, 4)); P = mesh('cipratan_pasir', np.zeros((n * 4, 3)), [tuple(4 * i + q for q in f) for i in range(n) for f in ((0, 1, 2), (0, 1, 3), (1, 2, 3), (2, 0, 3))], bahan()['ps']); P['tempel'] = 1; bb = np.array([(1, 0, -.5), (-.5, .87, -.5), (-.5, -.87, -.5), (0, 0, 1)]); c = Cam(28)
    def u(t, d):
        j = 2.7 * t; y = 2.6 - j
        for q, x, dy, f in ((a, .36, 0, 0), (b, -.42, 1.0, .9)): q.r.location = (x, y + dy, q.z); jalan(q, j + f, t, lari=.95); q.ekspresi(teriak=.6, takut=.8); q.kepala(x=-4, z=-24 * (sin(t * 1.4) > .6) * (q is b)); q.rambut(t, .8)
        I.location.y = y; u_ = (t * 1.9 + q0[:, 0]) % 1; C = np.stack([(q0[:, 1] - .5) * 1.1, y + .35 + .9 * u_ + .5 * q0[:, 2], .02 + 1.3 * q0[:, 3] * u_ - 1.5 * u_ ** 2], 1); P.data.vertices.foreach_set('co', (C[:, None] + bb[None] * (.004 + .009 * q0[:, 2])[:, None, None]).astype(np.float32).ravel()); P.data.update(); p, r = shake(t * 2, .025); c.at((-.75 + p, y - 2.55, .34 + r), (.05, y + .3, .66))
    return u
def s07b():
    suasana(.03); pantai(9); bulan((-9, 30, 15)); light('AREA', (-5, 7, 8), 620, BL, 2.6, target=(-1.6, 0, 1)); light('AREA', (2.4, -4.6, 3.0), 230, TL, 1, target=(-1.5, 0, 2.0), gl=False); light('AREA', (-.4, -1.9, 2.0), 13, WR, .4, target=(-1.5, .4, 2.3), gl=False); light('AREA', (-4.2, 1.4, 2.2), 110, BL, .6, target=(-1.7, .3, 1.8), gl=False); karang((-1.35, -.95, -.25), (1.35, .75, 1.45), 31, 5); karang((-5.6, 3.8, 0), (3.0, 3.2, 5.4), 32, 6); karang((2.9, 4.6, 0), (3.2, 3.0, 5.8), 33, 6); karang((.75, -.6, -.3), (.65, .55, .75), 34, 4); G = Genderuwo((-1.45, .65, 0), .12); K = Kabut(16, (-3.5, 2, -.6, 3, .0, .8), (.6, 1.3), .06, 4); c = Cam(37)
    def u(t, d): G.napas(t); q = ease((t - .5) / 1.2); G.m.r.location.x = -1.45 - .22 * (1 - q); G.m.r.rotation_euler.z = .12 + .16 * q; K.update(t, .8); p, r = shake(t * 1.6, .016); e = ease(t / d); c.at((.55 - .15 * e + p, -4.3 + .70 * e, 1.45 + r), (-1.22, .3, 1.92))
    return u
def duduk_tanah(n, x, y, rz, z=.0):
    duduk(n, x, y, z + .30, rz, 14, 9, 70); [n.putar('calf_' + k, 62) for k in 'lr']
def s08a():
    suasana(.012, (.018, .016, .016), (.006, .010, .018)); P = Parkiran(); motor((-2.5, .9, 0), .25); motor((-1.6, 1.0, 0), .30, (.03, .06, .16)); a = bagas((1.5, -2.6, 0), pi); b = niko((2.2, -3.2, 0), pi); r1 = ransel((0, 0, -9)); light('AREA', (4, -6, 5), 330, BL, 2, target=(.5, -1, .8), gl=False); c = Cam(28)
    def u(t, d):
        P.update(t); j = .8 * min(t, 3.6)
        for n, x, y, f in ((a, .55, -2.9, 0), (b, 1.25, -3.5, .7)): n.r.location.x, n.r.location.y = x - .12 * j, y + j; (jalan(n, j + f, t) if t < 3.6 else n.diam(t)); n.r.location.x, n.r.location.y = x - .12 * j, y + j; n.kepala(x=14, z=14 * sin(t + f)); n.rambut(t, .2)
        p, r = shake(t, .006); e = ease(t / d); c.at((-1.7 + .25 * e + p, -5.9 + .5 * e, 1.75 + r), (.35, 2.2, 1.12))
    return u
def s08b():
    suasana(.012, (.018, .016, .016), (.006, .010, .018)); P = Parkiran(); motor((-.95, 1.25, 0), pi + .1); bk = mat('bangku', (.22, .13, .06), .6, color2=(.12, .07, .035), nscale=5); e_ = empty('bangku', (.55, .30, 0)); box((0, 0, .42), (1.7, .34, .05), bk, e_, .008); [box((q * .72, 0, .20), (.06, .30, .40), bk, e_, .004) for q in (-1, 1)]; a = bagas(); b = niko(); V = {}
    for n, x, rz in ((a, .20, .10), (b, .92, -.12)):
        duduk(n, x, .26, .475, rz, 14, 6, 84); bpy.context.view_layer.update(); L = {k: n.r.matrix_world @ n.r.pose.bones['calf_' + k].head for k in 'lr'}; V[n.n] = {k: raih(n, k, (L[k].x, L[k].y + .02, L[k].z + .085), 'middle_02', awal=(-25, 0, -45, 0)) for k in 'lr'}
    light('AREA', (1.8, -1.6, 2.0), 9, WR, .5, target=(.5, .2, 1.0), gl=False); light('AREA', (-1.6, -2.0, 1.8), 9, BL, .6, target=(.5, .2, 1.0), gl=False); c = Cam(38)
    def u(t, d):
        P.update(t)
        for n, f in ((a, 0), (b, 1.3)): n.putar('spine_01', 12 + 1.2 * sin(t * 1.3 + f)); [pasang(n, k, V[n.n][k]) for k in 'lr']; [n.jari(k, 12) for k in 'lr']; n.kepala(x=2 + 2 * sin(t * .7 + f), z=(6 if n is a else -4) + (22 if n is b else -18) * ease((t - 1.6 - f) / .7) * (1 - ease((t - 3.4 - f) / .7))); n.ekspresi(takut=.55, sedih=.25, kedip=1 if (t + f) % 2.6 < .11 else 0); n.rambut(t, .1)
        p, r = shake(t, .005); e = ease(t / d); c.at((-.25 + .15 * e + p, -2.75 + .25 * e, 1.18 + r), (.45, .35, .92))
    return u
def pagi(): suasana(.010, (.30, .34, .36), (.36, .43, .48)); light('AREA', (4, -2, 6), 420, (1, .86, .66), 2.4, target=(0, 0, .8)); light('AREA', (-4, -3, 4), 90, (.7, .85, 1), 2, target=(0, 0, .8), gl=False)
def s09a():
    pagi(); a_ = mat('aspal', (.10, .10, .095), .8, color2=(.07, .07, .066), nscale=2, bump=.5, bscale=26); box((0, 0, -.05), (18, 14, .1), a_, bevel=0); motor((0, 0, 0), 0); e = ransel((-.30, .0, .845), 0); e.rotation_euler = (.0, 0, .12); n = bagas((-.30, -.66, 0), pi); n.diam(); n.putar('spine_01', 12); n.putar('spine_03', 8); bpy.context.view_layer.update(); V = {k: raih(n, k, (-.30 - g * .16, -.06, 1.350), 'middle_02', awal=(-50, 0, -40, 0)) for k, g in (('l', 1), ('r', -1))}; W = {k: raih(n, k, (-.30 - g * .19, -.14, 1.39), 'middle_02', awal=V[k]) for k, g in (('l', 1), ('r', -1))}; c = Cam(36)
    def u(t, d): n.diam(t); n.putar('spine_01', 12 + sin(t)); n.putar('spine_03', 8); [pasang(n, k, campur(V[k], W[k], .5 + .5 * sin(t * 2.1 + i * 1.9))) for i, k in enumerate('lr')]; [n.jari(k, 18) for k in 'lr']; n.kepala(x=26, z=6 * sin(t)); n.ekspresi(kedip=1 if t % 2.5 < .1 else 0); n.rambut(t, .3); p, r = shake(t, .005); q = ease(t / d); c.at((.62 - .10 * q + p, .95 - .12 * q, 2.32 - .10 * q + r), (-.25, -.12, 1.16))
    return u
def s09b():
    pagi(); a_ = mat('aspal', (.10, .10, .095), .8); box((0, 0, -.95), (18, 14, .1), a_, bevel=0); motor((.30, 0, -.845), 0); e = ransel((0, 0, 0)); daun_waru((-.045, -.168, .286), .060, (.80, .12, 1.25), None, 3); daun_waru((.050, -.172, .276), .054, (.90, -.18, 1.95), None, 7); pasir_hitam((0, -.128, .268), 2600, (.050, .006, .0035), 4); pasir_hitam((.02, -.143, .20), 500, (.045, .002, .035), 6, (.0006, .0014)); g = random.Random(2); m = mat('tetes_d', (.4, .45, .45), .03, coat=1); w = ball((.047, -.165, .20), (.0035, .003, .0048), m, None, 3); c = Cam(70, fstop=5.6)
    def u(t, d): q = (t * .35) % 1; w.location = (.047, -.158 - .004 * q, .205 - .16 * max(0, q - .5) ** 2 * 4); p, r = shake(t, .0015); e_ = ease(t / d); c.at((.16 - .05 * e_ + p, -.72 + .10 * e_, .46 - .02 * e_ + r), (.005, -.13, .245), .62)
    return u
def s10a():
    suasana(.04); A = Alam(); K = Kabut(46, (-7, 7, -1, 13, -1.7, -.3), (1.1, 2.4), .09, 6); k = Kunti((.0, 13.1, 0), 0, 5); c = Cam(33)
    def u(t, d): A.update(t, .5); K.update(t, 1, .3); k.m.diam(t * .3); k.ikut(t, .4); [o.__setattr__('hide_render', True) for o in []]; p, r = shake(t, .006); e = ease(t / d); c.at((-.10 + p, -3.6 + 1.5 * e, 1.62 + r), (.0, 6, .95))
    return u
def s10b():
    suasana(.03); pantai(8); bulan((-9, 30, 12)); L1 = light('AREA', (-4, 7, 5), 260, BL, 2, target=(0, 0, 0)); b = bahan(); e = empty('hp', (0, 0, .035)); box((0, 0, 0), (.074, .152, .009), b['ht'], e, .006, seg=3); e.rotation_euler = (pi - .05, .03, .55); e.location.z = -.008; g = random.Random(7); led = mat('led', (1, 1, 1), .3, emit=PT, power=90); ball((.022, .058, -.0055), (.0052, .0052, .002), led, e, 2); S = light('SPOT', (-.03, -.045, .085), 14, PT, .01, target=(-.65, -1.0, .0), angle=70, blend=.6); melati([(.16, -.13, .020, 1), (-.13, .07, .018, 2), (.22, .06, .017, 4)], .012); jj = []
    for i in range(5): x, y = .30 + .10 * (-1) ** i, .25 + i * .42; jj += [ball((x + dx, y + dy, -.004), (p, q, .012), mat('jejak_p', (.055, .046, .034), .8), None, 3) for dx, dy, p, q in ((0, .07, .034, .045), (0, -.01, .028, .06), (0, -.09, .045, .045))]
    c = Cam(44)
    def u(t, d): f = 1 - ease((t - d * .30) / (d * .45)); k = f * (1 if (t * 2.2) % 1 < .8 else .35); S.data.energy = 14 * k; terang(led, 90 * k); L1.data.energy = 260 * (1 - ease((t - d + 1.3) / 1.0)); bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[1].default_value = 1 - ease((t - d + 1.3) / 1.0); p, r = shake(t, .003); e_ = ease(t / d); c.at((-.55 + p, -.85 + .10 * e_, .34 - .03 * e_ + r), (.05, .10, .035))
    return u
try: KATA = json.load(open(os.path.join(B, 'pantai', 'kata.json')))
except Exception: KATA = {}
def J(k):
    f = sys._getframe(1).f_code; s = [n for n, g in SHOTS.items() if any(c is f for c in g.__code__.co_consts)]; return KATA.get(s[0] if s else '', {}).get(k, 0)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f)}
