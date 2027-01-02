"""Lampor: kampung kayu Jawa Tengah malam angin kencang, keranda melayang + pengiring berobor. Jalan searah +Y di x=0, rumah di x=+-5.8 menghadap jalan."""
import os, sys, math, random, json
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B)
import kit, bpy, numpy as np
from kit import *; from alat import *; from prop import kabut_bahan; from manusia import Manusia
from mathutils import Vector, Matrix
TB = os.path.join(B, 'lampor', 'tokoh.blend'); sin, cos, pi = math.sin, math.cos, math.pi
BL = (.42, .56, .92); WR = (1, .62, .25); AP = (1, .36, .08)
def suasana(k=.045, c=(.013, .017, .023), langit=(.0095, .0135, .020)):
    kit.FOG.update(color=c, k=k); bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (*langit, 1)
def bahan():
    return dict(ky=mat('kayu', (.150, .098, .060), .75, color2=(.060, .042, .030), nscale=5, stretch=(5, 5, .6), bump=.6, bscale=24), kt=mat('kayu_tua', (.075, .050, .034), .7, color2=(.030, .022, .017), nscale=5, stretch=(4, 4, .8), bump=.6, bscale=26), gt=mat('genteng', (.170, .070, .040), .8, color2=(.060, .038, .028), nscale=3, bump=.5, bscale=22), lp=mat('lumpur', (.070, .050, .034), .55, color2=(.034, .026, .020), nscale=1.3, bump=.9, bscale=9, coat=.2), rp=mat('rumput', (.040, .060, .024), .9, color2=(.060, .052, .026), nscale=1.6), ht=mat('hitam', (.010, .010, .011), .6), bs=mat('besi', (.05, .045, .04), .45, metal=.8, bump=.3, bscale=60), dn=mat('daun', (.030, .060, .024), .5, color2=(.055, .065, .022), nscale=2, coat=.2), bt=mat('batang', (.085, .072, .045), .85, color2=(.040, .034, .024), nscale=4, bump=.6, bscale=14), kn=mat('kain_h', (.020, .019, .021), .95, color2=(.009, .009, .010), nscale=3, bump=.5, bscale=40))
def balok(L, m, e=None, nm='papan'):
    """Banyak balok (cx,cy,cz,sx,sy,sz) jadi satu mesh."""
    V, F = [], []
    for cx, cy, cz, sx, sy, sz in L:
        i = len(V); V += [(cx + a * sx / 2, cy + b * sy / 2, cz + c * sz / 2) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]; F += [tuple(i + q for q in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    return mesh(nm, V, F, m, e, False)
def salin(o, e): q = o.copy(); bpy.context.scene.collection.objects.link(q); q.parent = e; return q
# ---------- rumah panggung (lokal: muka ke -Y, tengah di 0,0)
class Rumah:
    asal = None
    def __init__(s, x, y, buka=0, celah=0):
        e = s.e = empty('rumah', (x, y, 0)); e.rotation_euler.z = pi / 2 if x < 0 else -pi / 2; m = bahan()
        if Rumah.asal is None: Rumah.asal = s.bangun(m)
        s.o = [salin(q, e) for q in Rumah.asal]; h = s.h = empty('engsel', (-.45, -2.10, .60), e); L = [(.075 + i * .15, 0, .93, .146, .035, 1.84) for i in range(6)] + [(.45, .028, z, .88, .025, .10) for z in (.35, 1.5)]; balok(L, m['kt'], h, 'pintu'); ball((.82, -.03, .95), .022, m['bs'], h, 2); h.rotation_euler.z = buka
        if buka: balok([(0, -1.35, 1.75, 2.6, .03, 2.4), (-.95, -1.75, 1.75, .03, .75, 2.4), (.95, -1.75, 1.75, .03, .75, 2.4), (0, -1.75, 2.75, 1.9, .75, .03)], mat('gelap', (.004, .004, .004), 1, fog=False), e, 'gelap')
        s.c = None
        if celah: s.c = mat(f'celah{y}', (1, .7, .3), .5, emit=WR, power=celah); s.ck = celah; balok([(0, -2.135, .605, .84, .012, .016), (-1.65, -2.17, 1.70, .010, .012, .86), (1.65, -2.17, 1.70, .010, .012, .86)], s.c, e, 'cahaya'); s.cl = light('AREA', (0, -2.35, .75), celah * .10, WR, .7, e, gl=False); s.cl.rotation_euler = (0, 0, 0)
    def nyala(s, k): terang(s.c, s.ck * k); s.cl.data.energy = s.ck * .10 * k
    def bangun(s, m):
        O = []; W, D = 5.4, 4.2; g = random.Random(4); L = []
        for i in range(30):
            x = -W / 2 + .09 + i * .18
            if abs(x) < .50: L.append((x, -2.10, 2.76, .176, .03, .62))
            else: L.append((x, -2.10 + g.uniform(-.004, .004), 1.835, .176, .03, 2.47))
        for q in (-1, 1): L += [(q * W / 2, -2.1 + .0875 + i * .175, 1.8 + max(0, 2.1 - abs(-2.1 + .0875 + i * .175)) * .40, .03, .171, 2.4 + max(0, 2.1 - abs(-2.1 + .0875 + i * .175)) * .80) for i in range(24)]
        L += [(0, 2.10, 1.83, W, .03, 2.47)]; O.append(balok(L, m['ky'])); K = [(0, -.45, .57, W + .1, 5.1, .06)] + [(x, y, .27, .13, .13, .58) for x in (-2.55, -.85, .85, 2.55) for y in (-2.85, -2.0, 0, 2.0)] + [(q * 2.55, -2.86, 1.62, .11, .11, 2.05) for q in (-1, 1)] + [(0, -2.86, 2.60, W, .08, .09)] + [(0, -3.16, .14, 1.1, .30, .28), (0, -3.02, .36, 1.1, .05, .30)] + [(q * .49, -2.125, 1.55, .07, .06, 1.95) for q in (-1, 1)] + [(0, -2.125, 2.49, 1.05, .06, .08)]
        for q in (-1, 1): x = q * 1.65; K += [(x + a * .215, -2.135, 1.70, .415, .03, .90) for a in (-1, 1)] + [(x + a * .46, -2.14, 1.70, .06, .05, 1.02) for a in (-1, 1)] + [(x, -2.14, 1.70 + a * .48, .98, .05, .06) for a in (-1, 1)] + [(x, -2.158, 1.70 + a * .28, .82, .016, .07) for a in (-1, 1)]; K += [(q * 1.65, -2.80, 1.00, 1.75, .04, .05)] + [(q * 1.65 + i * .2, -2.80, .80, .035, .03, .40) for i in range(-4, 5)]
        O.append(balok(K, m['kt'])); U, R = 150, 15; X = np.linspace(-3.05, 3.05, U)
        for q in (-1, 1):
            V, F = [], []; ye = 3.05 if q < 0 else 2.75
            for r in range(R):
                for a in (0, 1): t = (r + a) / R; V += [(x, q * t * ye, 4.62 - 2.02 * t + .035 * (1 - a) * (r > 0) - .0 + .020 * sin(x * 27)) for x in X]
            for r in range(2 * R - 1): F += [((r * U + i), (r * U + i + 1), ((r + 1) * U + i + 1), ((r + 1) * U + i)) for i in range(U - 1)]
            o = mesh('atap', V, F, m['gt'], None, False); O.append(o)
        O.append(tube([(-3.08, 0, 4.66), (3.08, 0, 4.66)], .085, m['gt'])); [o.__setattr__('hide_render', False) for o in O]
        for o in O: bpy.context.scene.collection.objects.unlink(o)
        return O
def pisang(x, y, sd, h=2.0):
    m = bahan(); g = random.Random(sd); e = empty('pisang', (x, y, 0)); tube([(0, 0, -.1), (.04, 0, h * .5), (.02, .03, h)], .095, m['bt'], e, 12, [1.2, 1, .55]); D = []
    for i in range(8):
        a = i * 2.4 + g.uniform(-.3, .3); L = g.uniform(1.0, 1.45); q = empty('daun', (.02, .03, h - .04), e); q.rotation_euler.z = a; N = 22; V, F = [], []; el = g.uniform(.9, 1.35)
        for j in range(N): t = j / (N - 1); ph = el - 1.9 * t ** 1.3; r = L * t * cos(el * .55); z = L * (.75 * t - 1.05 * t * t * (1.5 - el * .6)); w = .19 * sin(pi * min(1, t * .93 + .07)) ** .6 * (1 - .35 * (g.random() < .25)); V += [(r, -w, z - .05 * w), (r, 0, z + .02), (r, w, z - .05 * w)]
        for j in range(N - 1): F += [(3 * j, 3 * j + 1, 3 * j + 4, 3 * j + 3), (3 * j + 1, 3 * j + 2, 3 * j + 5, 3 * j + 4)]
        mesh('d.helai', V, F, m['dn'], q); D.append(q)
    e['tempel'] = 1; return e, D, sd
def kelapa(x, y, sd, h=8.5):
    m = bahan(); g = random.Random(sd); e = empty('kelapa', (x, y, 0)); tube([(0, 0, -.2), (.25, .1, h * .5), (.05, .2, h)], .15, m['bt'], e, 12, [1.3, .9, .7]); D = []; V, F = [], []; L = 2.7
    for j in range(46):
        t = (j + 1) / 47; r = L * t; z = .75 * t * L * .5 - .42 * r * r * .5; l = .62 * sin(pi * (.12 + .86 * t)) ** .7
        for q in (-1, 1): i = len(V); V += [(r - .025, 0, z), (r + .025, 0, z), (r + .25 * l, q * l, z - .35 * l)]; F.append((i, i + 1, i + 2))
    b = mesh('pelepah.helai', V, F, m['dn'], None, False); bpy.context.scene.collection.objects.unlink(b)
    for i in range(15): q = empty('pelepah', (.05, .2, h), e); q.rotation_euler = (0, g.uniform(-.55, .45), i * 2.4); salin(b, q); D.append(q)
    e['tempel'] = 1; return e, D, sd
class Kampung:
    def __init__(s, sd=2, kiri=(0, 8.4, 16.8, 25.2), kanan=(-3.4, 5.0, 13.4, 21.8), celah=None, buka=None, tiang=(-8.5, 5.2, 18)):
        Rumah.asal = None; m = bahan(); g = np.random.default_rng(sd); nx, ny = 150, 190; X = np.concatenate([np.linspace(-16, -3.2, 25)[:-1], np.linspace(-3.2, 3.2, 100), np.linspace(3.2, 16, 27)[1:]]); Y = np.linspace(-14, 44, ny); XX, YY = np.meshgrid(X, Y, indexing='ij'); H = s.h(XX, YY); V = np.stack([XX, YY, H], -1).reshape(-1, 3); nx = len(X); mesh('lantai_jalan', V, [(i * ny + j, (i + 1) * ny + j, (i + 1) * ny + j + 1, i * ny + j + 1) for i in range(nx - 1) for j in range(ny - 1)], m['lp']); o = mesh('genangan', [(-2.1, -14, -.100), (2.1, -14, -.100), (2.1, 44, -.100), (-2.1, 44, -.100)], [(0, 1, 2, 3)], mat('air_g', (.010, .012, .015), .05, coat=1), None, False); o['tempel'] = 1
        n = 9000; x = g.uniform(1.95, 9, n) * g.choice([-1, 1], n); y = g.uniform(-10, 24, n); ok = np.ones(n, bool)
        for sg, D in ((-1, kiri), (1, kanan)):
            for q in D: ok &= ~((np.sign(x) == sg) & (np.abs(y - q) < 2.8) & (np.abs(x) > 2.45))
        x, y = x[ok], y[ok]; n = len(x); l = g.uniform(.08, .30, n); th = g.uniform(0, 6.28, n); s.P = np.stack([x, y, s.h(x, y) - .01], 1); s.D = np.stack([np.cos(th) * .4, np.sin(th) * .4, np.ones(n)], 1) * l[:, None]; hc = bpy.data.hair_curves.new('r'); hc.add_curves([4] * n); s.ro = link(bpy.data.objects.new('rumput.helai', hc), None, m['rp']); hc.attributes.new('radius', 'FLOAT', 'POINT').data.foreach_set('value', np.tile(np.array([.004, .0034, .0022, .0004]), n).astype(np.float32))
        s.R = {}
        for q in kiri: s.R[('l', q)] = Rumah(-5.8, q, (buka or {}).get(('l', q), 0), (celah or {}).get(('l', q), 0))
        for q in kanan: s.R[('r', q)] = Rumah(5.8, q, (buka or {}).get(('r', q), 0), (celah or {}).get(('r', q), 0))
        s.T = [pisang(-4.0, 4.2, 1), pisang(-5.6, 4.5, 2, 2.4), pisang(4.1, .8, 3), pisang(5.7, .9, 4, 2.3), pisang(-4.2, 12.7, 5), pisang(4.3, 9.2, 6), pisang(-4.2, -4.3, 7, 1.8), kelapa(-10.5, 6, 8), kelapa(10.8, 9, 9, 9.5), kelapa(-11, 17, 10, 10), kelapa(11, 22, 11, 9), kelapa(-10, -2, 12, 9)]
        for y in tiang: e = empty('tiang', (-2.32, y, 0)); tube([(0, 0, -.2), (0, 0, 5.1)], .075, m['kt'], e); box((0, 0, 4.72), (.95, .07, .08), m['kt'], e, .005); [ball((q * .4, 0, 4.80), (.03, .03, .05), mat('isolator', (.4, .4, .38), .2, coat=1), e, 2) for q in (-1, 1)]
        for a, b in zip(tiang, tiang[1:]): [tube([(-2.32 + q * .4, a, 4.86), (-2.32 + q * .4, (a + b) / 2, 4.05), (-2.32 + q * .4, b, 4.86)], .009, m['ht']) for q in (-1, 1)]
        s.angin(0)
    @staticmethod
    def h(x, y): a = np.abs(x); return np.where(a < 2.2, .022 * np.sin(x * 3.1 + y * .9) + .030 * np.sin(y * 1.7 + x * 1.1) * np.sin(x * 2.3 + .4) + .016 * np.sin(y * 5.1 + x * 7) - .055 * np.exp(-((a - .80) / .20) ** 2), 0) + .05 * np.clip((a - 1.7) / .7, 0, 1) - .06
    def angin(s, t, k=1):
        u = np.linspace(0, 1, 4)[None, :, None]; P = s.P[:, None] + s.D[:, None] * u; w = k * (.05 + .05 * np.sin(t * 3.1 + s.P[:, 0] * 1.2 + s.P[:, 1] * .8)); P[..., 1] += w[:, None] * u[..., 0] ** 2; s.ro.data.attributes['position'].data.foreach_set('vector', P.astype(np.float32).ravel()); s.ro.data.update_tag()
        for e, D, sd in s.T:
            e.rotation_euler = (k * (-.018 + .022 * sin(t * 1.5 + sd)), k * .012 * sin(t * 1.9 + sd * 2), sd)
            for i, q in enumerate(D):
                if 'y0' not in q: q['y0'] = q.rotation_euler.y
                q.rotation_euler.y = q['y0'] + k * (.10 * sin(t * 2.6 + i * 1.7 + sd) + .05 * sin(t * 6.3 + i)); q.rotation_euler.x = k * .10 * sin(t * 3.3 + i * 2.1)
class Kabut:
    def __init__(s, n, d, r=(1.0, 2.4), k=.07, sd=2, warna=None):
        g = random.Random(sd); x0, x1, y0, y1, z0, z1 = d; M = kabut_bahan(k * .8); s.p = [(ball((0, 0, -90), 1, M, None, 3), g.uniform(x0, x1), g.uniform(y0, y1), g.uniform(z0, z1), g.uniform(*r), g.uniform(0, 6.3)) for _ in range(n)]
        if warna: q = next(n for n in M.node_tree.nodes if n.type == 'EMISSION'); q.inputs[0].default_value = (*warna[0], 1); q.inputs[1].default_value = warna[1]
        for o, *_ in s.p: o['tempel'] = 1; o.visible_shadow = False
    def update(s, t, k=1):
        for o, x, y, z, r, f in s.p: w = r * (.3 + .7 * k); o.hide_render = bool(k < .03); o.location = (x + .5 * sin(t * .4 + f) + .32 * t, y + .3 * sin(t * .3 + f * 2), z); o.scale = (w * 1.45, w * 1.35, w * .85)
class Butir:
    """Debu jatuh / bara naik. mulai = detik-detik luruhan."""
    def __init__(s, n, d, r=(.003, .008), m=None, sd=1, naik=0):
        g = random.Random(sd); m = m or mat('debu', (.42, .36, .28), .9); a = ball((0, 0, 0), 1, m, None, 1); bpy.context.scene.collection.objects.unlink(a); s.naik = naik; s.p = []
        for _ in range(n): o = salin(a, None); o['tempel'] = 1; o.visible_shadow = False; w = g.uniform(*r); o.scale = (w,) * 3; s.p.append((o, [g.uniform(d[2 * i], d[2 * i + 1]) for i in range(3)], g.uniform(0, 6.3), g.uniform(0, 1)))
    def jatuh(s, t, mulai):
        for i, (o, c, f, u) in enumerate(s.p): a = t - mulai[i % len(mulai)] - u * .35; o.hide_render = bool(a < 0); q = max(0, a); o.location = (c[0] + .05 * sin(q * 2 + f), c[1] + .05 * cos(q * 2.3 + f), c[2] - .62 * q - .5 * q * q * u)
    def bara(s, t, P, T=2.2):
        for o, c, f, u in s.p: a = ((t / T + u) % 1); o.location = (P[0] + c[0] + .22 * sin(t * 1.7 + f) * a, P[1] + c[1] + .9 * a, P[2] + c[2] + 1.3 * a); w = .011 * (1 - a) ** .7 * (.6 + .4 * sin(t * 13 + f)); o.scale = (max(1e-4, w),) * 3
def bulan_(k=1): light('AREA', (9, 14, 17), 1500 * k, BL, 6, target=(0, 3, 0)); light('AREA', (-8, -14, 12), 520 * k, BL, 5, target=(0, 2, 0), gl=False)
# ---------- keranda + pengiring
def api(e, loc, s=1):
    m1 = mat('api1', (1, .4, .1), .5, emit=(1, .17, .012), power=1.0, fog=False); m2 = mat('api2', (1, .8, .4), .5, emit=(1, .42, .06), power=1.8, fog=False); q = empty('api', loc, e); f = lambda w, h: (lambda S, T: np.stack([w * np.sin(np.pi * np.clip(S, .02, 1) ** .62) * (1 + .22 * np.sin(3 * T + S * 7)) * np.cos(T), w * np.sin(np.pi * np.clip(S, .02, 1) ** .62) * (1 + .22 * np.sin(3 * T + S * 7)) * np.sin(T), S * h], -1).reshape(-1, 3)); a = lathe('nyala1', f(.062 * s, .34 * s), 24, 20, m1, q, 0); b = lathe('nyala2', f(.036 * s, .20 * s), 20, 14, m2, q, 0); q['tempel'] = 1; a['tempel'] = b['tempel'] = 1; return q
def goyang_api(q, t, f): q.scale = (1 + .12 * sin(t * 19 + f), 1 + .12 * sin(t * 23 + f * 2), 1 + .22 * sin(t * 13 + f) + .10 * sin(t * 31 + f)); q.rotation_euler = (-.30 + .16 * sin(t * 9 + f), .16 * sin(t * 11 + f * 3), t * 2)
class Keranda:
    """Panjang searah Y lokal; z=0 di alas."""
    def __init__(s, kuat=1):
        m = bahan(); e = s.e = empty('keranda'); e['tokoh'] = 1; K = mat('kayu_k', (.13, .080, .046), .7, color2=(.040, .027, .019), nscale=5, stretch=(4, .7, 4), bump=.7, bscale=26)
        [tube([(q * .34, -1.55, 0), (q * .34, 1.55, 0)], .036, K, e) for q in (-1, 1)]; balok([(0, y, .035, .74, .10, .028) for y in np.linspace(-1.0, 1.0, 11)] + [(q * .34, 0, .16, .035, 2.1, .16) for q in (-1, 1)] + [(0, q * 1.05, .16, .70, .035, .16) for q in (-1, 1)] + [(q * .33, r * 1.03, -.17, .05, .05, .34) for q in (-1, 1) for r in (-1, 1)], K, e); [tube([(.34 * cos(a), y, .24 + .42 * sin(a)) for a in np.linspace(0, pi, 11)], .016, K, e) for y in np.linspace(-1.0, 1.0, 6)]; [tube([(.34 * cos(a), -1.04, .24 + .42 * sin(a)), (.34 * cos(a), 1.04, .24 + .42 * sin(a))], .012, K, e) for a in (.5, 1.1, pi / 2, 2.04, 2.64)]
        U, W = 70, 46; s.U, s.W = U, W; s.kain = mesh('kain', np.zeros((U * W, 3)), [(i * W + j, (i + 1) * W + j, (i + 1) * W + j + 1, i * W + j + 1) for i in range(U - 1) for j in range(W - 1) if not (sin(i * 1.9) * sin(j * 1.3 + i * .4) > .86 or (j in (0, 1, 2, W - 2, W - 3, W - 4) and sin(i * 2.7) > .15))], mat('kain_k', (.034, .050, .040), .95, color2=(.014, .016, .015), nscale=4, bump=.6, bscale=40), e); s.kain.modifiers.new('t', 'SOLIDIFY').thickness = .004
        s.br = mat('bara', (.05, .01, .0), .8, emit=(1, .16, .02), power=5, fog=False); g = random.Random(3); [ball((g.uniform(-.26, .26), g.uniform(-.9, .9), .075), (g.uniform(.03, .06), g.uniform(.03, .06), .022), s.br, e, 1) for _ in range(44)]; s.l = light('POINT', (0, 0, -.30), 26 * kuat, AP, .12, e); s.l2 = light('POINT', (0, 0, .30), 9 * kuat, AP, .1, e); s.k = kuat; s.bb = Butir(46, (-.3, .3, -.9, .9, 0, .2), m=mat('percik', (1, .4, .1), .5, emit=(1, .30, .06), power=14, fog=False), sd=6); s.update(0, (0, 0, 2))
    def update(s, t, P, rz=0):
        s.e.location = (P[0], P[1], P[2] + .05 * sin(t * 1.3)); s.e.rotation_euler = (.030 * sin(t * 1.1), .045 * sin(t * .9 + 1), rz); y = np.linspace(-1.12, 1.12, s.U)[:, None] * np.ones((1, s.W)); a = np.linspace(-.42, pi + .42, s.W)[None] * np.ones((s.U, 1)); d = np.clip(np.abs(a - pi / 2) - pi / 2, 0, 1); c = np.clip(a, 0, pi); x = (.385 + .045 * d * (1 + np.sin(y * 9 + t * 4))) * np.cos(c) + .02 * np.sin(y * 14) * np.sin(c) ** 2 * 0; z = .24 + .465 * np.sin(c) - d * (.95 + .15 * np.sin(y * 11)); x = np.where(d > 0, x + np.sign(x) * d * .10 * np.sin(t * 5 + y * 6), x); s.kain.data.vertices.foreach_set('co', np.stack([x, y, z], -1).astype(np.float32).ravel()); s.kain.data.update()
        k = 1 + .22 * sin(t * 11) + .14 * sin(t * 27); s.l.data.energy = 26 * s.k * k; s.l2.data.energy = 9 * s.k * k; terang(s.br, 4 + 2.2 * sin(t * 7)); s.bb.bara(t, s.e.location)
class Pengiring:
    """Siluet berjubah melayang, muka -Y, memegang obor di sisi q."""
    def __init__(s, q=1, sd=0, tinggi=1.72):
        m = bahan(); e = s.e = empty('pengiring'); e['tokoh'] = 1; s.sd = sd; s.T = tinggi / 1.72; T = s.T; s.q = q; s.j = lathe('jubah', s.kain(0), 72, 60, m['kn'], e, .006, lambda u, th: not (u > .845 and u < .965 and abs(((th + pi / 2 + pi) % (2 * pi)) - pi) < .95)); ball((0, .015, 1.55 * T), (.090 * T, .100 * T, .125 * T), mat('kosong', (.002, .002, .002), 1), e, 3); s.mt = mat('mata_p', (.05, .01, .0), .5, emit=(1, .20, .03), power=2.2, fog=False); [ball((a * .032, -.080, 1.575 * T), (.010, .006, .005), s.mt, e, 2) for a in (-1, 1)]
        h = s.H = Vector((q * .40, -.30, 1.16 * T)); organic([('c', (q * .19, 0, 1.36 * T), (q * .34, -.07, 1.12 * T), .075, .075), ('c', (q * .34, -.07, 1.12 * T), (q * .395, -.24, 1.14 * T), .072, .085)], .014, m['kn'], e, 4); organic([('s', tuple(h), (.036, .040, .040)), ('c', (q * .395, -.20, 1.145 * T), tuple(h), .030, .030)], .008, mat('kulit_g', (.030, .026, .024), .8), e, 3); tube([tuple(h + Vector((0, 0, -.42))), tuple(h + Vector((0, -.02, .74)))], .017, m['kt'], e); ball(tuple(h + Vector((0, -.02, .76))), (.040, .040, .070), mat('sumbu', (.04, .025, .015), .9), e, 2); s.a = api(e, tuple(h + Vector((0, -.02, .79)))); s.l = light('POINT', tuple(h + Vector((0, -.05, 1.0))), 13, AP, .10, e)
    def kain(s, t):
        T_ = s.T; kz = np.array([0, .10, .30, .55, .72, .80, .835, .87, .93, .975, 1]); rx = np.array([.40, .36, .29, .245, .235, .215, .105, .115, .135, .095, .004]); ry = np.array([.36, .32, .25, .20, .165, .140, .105, .130, .150, .110, .004]); sd = s.sd
        def f(S, T): q = np.clip((.6 - S) / .6, 0, 1); w = 1 + q * (.09 * np.sin(T * 8 + sd) + .05 * np.sin(T * 17 + S * 6)); z = 1.76 * T_ * S + np.where(S < .02, .075 * np.sin(T * 13 + sd) + .045 * np.sin(T * 31), 0); return np.stack([np.interp(S, kz, rx) * w * np.cos(T) + q ** 2 * .06 * np.sin(t * 2.3 + sd), np.interp(S, kz, ry) * w * np.sin(T) + q ** 2 * (.16 + .08 * np.sin(t * 2.9 + T * 2 + sd)) + .02 * (S > .82), z], -1).reshape(-1, 3)
        return f
    def update(s, t, P, rz=0): s.e.location = (P[0], P[1], P[2] + .035 * sin(t * 1.6 + s.sd)); s.e.rotation_euler = (.05 + .02 * sin(t * 1.2 + s.sd), .02 * sin(t + s.sd), rz); lathe_update(s.j.data, s.kain(t), 72, 60); goyang_api(s.a, t, s.sd); s.l.data.energy = 13 * (1 + .22 * sin(t * 12 + s.sd) + .12 * sin(t * 29 + s.sd))
# ---------- ruang dalam
def ruang(jendela=True):
    m = bahan(); L = [(-2.2 + .1 + i * .2, 2.2, 1.35, .194, .03, 2.7) for i in range(22) if not (jendela and abs(-2.1 + i * .2) < .55)]
    if jendela: L += [(-.5 + i * .2, 2.2, .50, .194, .03, 1.0) for i in range(6)] + [(-.5 + i * .2, 2.2, 2.4, .194, .03, .6) for i in range(6)]
    L += [(q * 2.2, -2.1 + i * .2, 1.35, .03, .194, 2.7) for q in (-1, 1) for i in range(22)]; balok(L, m['ky']); balok([(-2.1 + i * .2, 0, -.02, .195, 4.6, .04) for i in range(22)], m['kt'], None, 'lantai'); balok([(0, 0, 2.72, 4.5, 4.5, .04)] + [(0, y, 2.62, 4.5, .10, .14) for y in (-1, .4, 1.8)] + [(x, 2.16, 1.35, .10, .08, 2.7) for x in (-1.45, 1.45)], m['kt'], None, 'plafon')
def teplok(x, y, z, k=1):
    e = empty('teplok', (x, y, z)); m = bahan(); box((0, .055, .03), (.13, .012, .34), m['bs'], e, .004); lathe('tangki', lambda S, T: np.stack([np.interp(S, [0, .1, .6, .9, 1], [0, .045, .05, .022, .018]) * np.cos(T), np.interp(S, [0, .1, .6, .9, 1], [0, .045, .05, .022, .018]) * np.sin(T), -.10 + .09 * S], -1).reshape(-1, 3), 24, 14, mat('kuningan', (.35, .20, .07), .35, metal=1), e, .002); lathe('semprong', lambda S, T: np.stack([np.interp(S, [0, .3, .6, 1], [.02, .034, .022, .018]) * np.cos(T), np.interp(S, [0, .3, .6, 1], [.02, .034, .022, .018]) * np.sin(T), .0 + .17 * S], -1).reshape(-1, 3), 24, 16, mat('kaca_t', (.9, .85, .75), .05, alpha=.13, coat=1), e, 0); s = mat('nyala_t', (1, .7, .3), .5, emit=(1, .55, .16), power=26, fog=False); f = ball((0, 0, .055), (.009, .009, .026), s, e, 2); l = light('POINT', (x, y - .05, z + .07), 15 * k, WR, .03, gl=False); k0 = 15 * k
    def g(t, q=1): v = q * (1 + .10 * sin(t * 9) + .06 * sin(t * 23)); l.data.energy = k0 * v; f.scale = (.009, .009, .026 * v); terang(s, 26 * v)
    return g
# ---------- shot
def s01a():
    suasana(.040); R = Kampung(celah={('l', 0): 5, ('r', 5.0): 5}); bulan_(); K = Kabut(34, (-8, 6, 0, 30, .1, 2.2), (1.0, 2.6), .06); c = Cam(26); D = [R.R[('l', 0)], R.R[('r', 5.0)]]; dh = Butir(26, (-2, 2, -6, 6, .2, 2.2), (.012, .022), bahan()['dn'], 3)
    def u(t, d):
        R.angin(t, 1.2); K.update(t); tk = J('mengunci') or 5
        for i, r in enumerate(D): r.nyala(1 - ease((t - tk + .5 - i * .55) / .18))
        for o, p, f, q in dh.p: a = (t * .28 + q) % 1; o.location = (p[0] + .3 * sin(t * 3 + f), -8 + 18 * a, p[2] + .25 * sin(t * 4 + f)); o.scale = (.03, .012, .004); o.rotation_euler = (t * 5 + f, t * 3, f)
        a, b = shake(t, .009); e = ease(t / d); c.at((.55 + a, -11.2 + 2.6 * e, 1.62 + b), (-.25, 4, 1.85))
    return u
def s02a():
    suasana(.0, (.02, .02, .02)); m = bahan(); ruang(); n = Manusia(TB, 'jaka', (0, 1.55, 0), pi, warna={'baju': (.20, .19, .16), 'bawahan': (.085, .030, .028)}, pola={'bawahan': ('kotak', (.02, .025, .045), .10)}); e = empty('jendela', (0, 2.16, 1.6)); balok([(q * (.003 + i * .110 + .055), 0, 0, .108, .028, 1.16) for q in (-1, 1) for i in range(5)] + [(q * .28, -.022, z, .48, .02, .07) for q in (-1, 1) for z in (-.44, .44)], m['kt'], e, 'daun_j'); balok([(q * .60, 2.17, 1.6, .09, .066, 1.16) for q in (-1, 1)] + [(0, 2.17, 1.6 + q * .66, 1.56, .07, .15) for q in (-1, 1)], m['ky']); balok([(q * .66, 2.192, 2.2, .34, .02, .5) for q in (-1, 1)], m['ky'], None, 'tambal'); [tube([(q * .48, 2.10, 1.22), (q * .48, 2.03, 1.22)], .012, m['bs']) for q in (-1, 1)]; pl = tube([(-.66, 2.03, 1.22), (.66, 2.03, 1.22)], .021, m['ky']); pl['tempel'] = 1
    n.diam(); n.putar('spine_01', 5); bpy.context.view_layer.update(); V = {}
    for k, q in (('l', -1), ('r', 1)): n.jari(k, 0); V[k] = raih(n, k, (q * .24, 2.008, 1.265), 'middle_01', awal=(-45, 0, -30, 0)); n.jari(k, 48); [n.putar(f'thumb_{z}_{k}', 0, 0, 20 if k == 'l' else -20) for z in ('02', '03')]
    g = teplok(-1.05, 2.10, 1.72, .5); light('AREA', (-1.7, .3, 2.2), 15, (1, .74, .45), .6, target=(0, 1.5, 1.4), gl=False); light('AREA', (1.7, .6, 2.0), 8, BL, .6, target=(0, 1.6, 1.3), gl=False); light('AREA', (0, 2.6, 1.6), 30, BL, .8, target=(0, 0, 1.2)); gb = box((1.0, 2.165, 1.75), (.34, .025, .44), m['kt'], None, .006); box((1.0, 2.150, 1.75), (.27, .01, .37), mat('foto', (.23, .20, .15), .4, color2=(.07, .06, .05), nscale=7), None, 0); box((.95, .0, .36), (.9, .55, .05), m['kt'], None, .008); balok([(.95 + a * .4, b * .22, .17, .06, .06, .34) for a in (-1, 1) for b in (-1, 1)], m['kt']); dd = Butir(30, (-.6, .6, 1.8, 2.05, 2.2, 2.55), sd=4); c = Cam(54)
    def u(t, d):
        tk = J('kuda') or 2.5; tn = J('jangan') or 4.5; j = noise1(t * 11, 2) * (.35 + .65 * (abs(sin(t * 2.1)) > .6)); e.rotation_euler.x = .006 * j; e.location.y = 2.163 + .003 * j; n.putar('spine_01', 5 + .8 * sin(t * 1.5)); [pasang(n, k, V[k]) for k in 'lr']; q = ease((t - tk) / .6); r = ease((t - tn) / .9); n.kepala(z=48 * (1 - r) * ease(t / 1.2) + 14 * r, x=-14 * q + 26 * r); n.ekspresi(takut=.45 + .4 * q, kaget=.35 * q * (1 - r), kedip=1 if 1.4 < t < 1.52 or tn + 1 < t < tn + 1.13 else r * .25); n.rambut(t, .1); g(t, .6 if tk < t < tk + .25 else 1); dd.jatuh(t, [tk, tk + .5, tk + 1.1]); a, b = shake(t, .005); f = ease(t / d); c.at((-1.62 + .22 * f + a, .42 + .10 * f, 1.52 + b), (.02, 1.72, 1.60))
    return u
def s03a():
    suasana(.0, (.02, .02, .02)); m = bahan(); g = random.Random(2); T = []; al = atan = math.atan2(1.5, 2.6); GL = mat('langit_g', (.1, .15, .25), 1, emit=(.30, .45, .85), power=1.1, fog=False); by = mat('bayang', (0, 0, 0), 1, fog=False); N = 8; V = [(-.15 + .30 * i / N, j * .36, .035 * sin(2 * pi * i / N * 1.0)) for j in (0, 1) for i in range(N + 1)]; a0 = mesh('gt', V, [(i, i + 1, N + 2 + i, N + 1 + i) for i in range(N)], m['gt']); a0.modifiers.new('t', 'SOLIDIFY').thickness = .012; bpy.context.scene.collection.objects.unlink(a0)
    for q in (-1, 1):
        e = empty('sisi', (0, 1.4, 4.1)); e.rotation_euler = (0, 0, q * pi / 2); f = empty('miring', (0, 0, 0), e); f.rotation_euler.x = -al if True else 0   # lokal +Y turun ke luar
        for r in range(9):
            for k in range(22):
                if (r, k, q) in ((4, 9, 1), (5, 13, -1)): continue
                o = salin(a0, f); o.location = (-3.0 + k * .275 + g.uniform(-.008, .008), .02 + r * .325, .015 * (r % 2) + .02); o.rotation_euler = (.045, 0, g.uniform(-.03, .03)); T.append((o, o.location.copy(), g.uniform(0, 6.3), o.rotation_euler.z)); o['tempel'] = 1
        balok([(x, 1.5, -.075, .07, 3.1, .10) for x in np.arange(-2.8, 3, .7)] + [(0, y, -.012, 6, .045, .03) for y in np.arange(.05, 3.0, .325)], m['ky'], f, 'usuk'); mesh('langit', [(-4, -1, .55), (4, -1, .55), (4, 4, .55), (-4, 4, .55)], [(0, 1, 2, 3)], GL, f, False)
        if q > 0: s_ = balok([(0, 0, .32, .55, .9, .02)], by, f, 'lewat'); s_['tempel'] = 1
    balok([(0, 1.4, 3.98, .13, 6, .17)] + [(0, y, 2.62, 5.2, .13, .16) for y in (.3, 2.3)] + [(0, y, 3.3, .11, .11, 1.25) for y in (.3, 2.3)], m['kt'], None, 'kuda2'); L = []
    for i in range(27): x = -2.6 + i * .2; L.append((x, 4.2, (4.05 - abs(x) * .577) / 2, .194, .03, 4.05 - abs(x) * .577))
    balok(L, m['ky']); P = empty('gantung', (.42, .3, 2.53)); tube([(0, 0, 0), (0, 0, -.55)], .004, m['ht'], P); bm = mat('bohlam', (1, .8, .5), .3, emit=WR, power=20); ball((0, 0, -.62), .035, bm, P, 3); tube([(0, 0, -.52), (0, 0, -.59)], .018, m['ht'], P); l = light('POINT', (0, 0, -.68), 60, WR, .04, P); light('AREA', (-.8, -1.2, .6), 11, BL, 1.2, target=(0, 1.5, 3.5), gl=False)
    K = empty('kukusan', (-.62, .3, 2.53)); tube([(0, 0, .02), (0, 0, -.26)], .004, m['ht'], K); lathe('wajan', lambda S, Q: np.stack([.17 * S ** .6 * np.cos(Q), .055 * (1 - S ** 2) + 0 * Q, -.43 + .17 * S ** .6 * np.sin(Q)], -1).reshape(-1, 3), 36, 14, mat('wajan', (.03, .03, .032), .35, metal=.8), K, .004); dd = Butir(130, (-1.5, 1.5, -.2, 3.2, 3.0, 3.6), (.003, .009), sd=5); c = Cam(24)
    def u(t, d):
        tk = (J('bergetar') or 4) - .15; k = .10 * (.5 + .5 * sin(t * 2)) + ease((t - tk) / .25) * (1 - .45 * ease((t - tk - 1.6) / 1.4))
        for o, p, f, z in T: w = k * (.5 + .5 * sin(t * 5 + p.x * 1.4 - f * .2)); o.location = (p.x + .004 * w * sin(t * 47 + f), p.y, p.z + .020 * w * abs(sin(t * 39 + f))); o.rotation_euler.z = z + .035 * w * sin(t * 43 + f)
        s_.location = (3.0 - 1.9 * (t - tk), 1.2 + .1 * sin(t * 12), 0); P.rotation_euler = (.10 * sin(t * 2.4) * (.4 + k), .16 * sin(t * 2.9) * (.3 + k), 0); K.rotation_euler.y = .10 * sin(t * 3.3) * (.3 + k); v = kedip(t, 6, .10 + .5 * min(1, k)); l.data.energy = 60 * v; terang(bm, 20 * v); dd.jatuh(t, [tk, tk + .25, tk + .6, tk + 1.1, tk + 1.7, .8]); a, b = shake(t * 2, .006 + .016 * k); e = ease(t / d); c.at((.10 + a, -1.75 + .35 * e, 1.05 + b), (-.02, 1.5, 3.42))
    return u
def s04a():
    suasana(.021, (.014, .019, .028), (.016, .023, .036)); R = Kampung(); bulan_(1.5); light('AREA', (12, 40, 26), 3200, BL, 9, target=(0, 8, 3)); ball((5.5, 75, 27), 2.3, mat('bulan', (.8, .85, 1), 1, emit=(.72, .82, 1), power=2.2, fog=False), None, 4); K = Kabut(34, (-16, 10, 4, 38, 3.6, 7.0), (1.8, 3.8), .055, 3); K2 = Kabut(16, (-30, 16, 60, 72, 20, 34), (5, 10), .055, 5); g = random.Random(5); m = mat('titik_a', (1, .4, .1), .5, emit=(1, .34, .07), power=11, fog=False); A = [(ball((0, 0, 0), .10, m, None, 2), g.uniform(-1.6, 1.6), g.uniform(0, 5), g.uniform(-.3, .5), i) for i in range(5)]; [o.__setattr__('["tempel"]', 1) if False else o.update_tag() for o, *_ in A]; l = light('POINT', (0, 30, 7), 0, AP, .5); c = Cam(27)
    for o, *_ in A: o['tempel'] = 1
    def u(t, d):
        tk = J('derap') or 3; R.angin(t, 1.3); K.update(t); K2.update(t * 1.6); q = ease((t - tk) / 1.2); y = 34 - 1.7 * max(0, t - tk)
        for o, x, dy, z, i in A: o.location = (x + .2 * sin(t * 1.3 + i), y + dy, 6.3 + z + .22 * abs(sin(t * 5 + i))); w = .10 * q * (1 + .3 * sin(t * 15 + i * 2)); o.scale = (w, w, w * 1.7); o.hide_render = bool(q < .02)
        l.location = (0, y, 6.6); l.data.energy = 900 * q * (1 + .2 * sin(t * 13)); h = .012 * q * abs(sin((t - tk) * 7)); a, b = shake(t, .010); e = ease(t / d); c.at((.4 + a, -10.5 + 1.3 * e, 5.35 + .25 * e + b + h), (.2, 6, 6.75))
    return u
def rombongan(y, z=2.75, x=0): return Keranda(1), [Pengiring(q, i, h) for i, (q, h) in enumerate(((-1, 1.74), (1, 1.82), (-1, 1.80), (1, 1.70)))]
POSISI = ((-1.05, -1.9), (1.05, -1.7), (-1.05, 1.75), (1.05, 1.95))
def s05a():
    suasana(.042); R = Kampung(); bulan_(); K = Kabut(30, (-6, 5, 2, 26, .1, 2.2), (1.0, 2.4), .06, 4); k = Keranda(1.2); c = Cam(30); m = bahan(); q = empty('intip', (0, 0, 0), c.o); g = random.Random(8); q['tempel'] = 1; kd = mat('kayu_dkt', (.12, .072, .040), .8, color2=(.040, .026, .017), nscale=22, stretch=(5, .35, 5), bump=.8, bscale=90, fog=False)
    for s_ in (-1, 1): y = np.linspace(-.32, .32, 60); x = [.040 + .0014 * sin(v * 40 + s_) + .0008 * sin(v * 113) + .006 * math.exp(-((v - .05 * s_) / .04) ** 2) for v in y]; V = [(s_ * a, v, z) for z in (-.255, -.235) for a, v in zip(x, y)] + [(s_ * .4, v, -.235) for v in y]; F = [(i, i + 1, 61 + i, 60 + i) for i in range(59)] + [(60 + i, 61 + i, 121 + i, 120 + i) for i in range(59)]; mesh('papan_dkt', V, F, kd, q, False)
    [box((0, v, -.30), (.6, .011, .011), m['bs'], q, .003) for v in (-.075, .06)]; light('AREA', (0, .10, -.02), .035, WR, .10, c.o, gl=False)
    def u(t, d): R.angin(t, 1.2); K.update(t); e = ease(t / d); k.update(t, (.35, 14.5 - 3.0 * e, 3.1), .25); a, b = shake(t, .012); c.at((-2.15 + .10 * e + a, -3.2, 1.72 + b), (.10 + .1 * e, 9, 2.25 + .15 * e))
    return u
def s05b():
    suasana(.040); R = Kampung(tiang=(-8.5, 4.6, 18)); bulan_(1.1); K = Kabut(30, (-7, 5, 2, 24, .1, 2.6), (1.0, 2.4), .06, 6); K2 = Kabut(12, (-2, 1, 3, 8, 2.0, 2.8), (.5, 1.0), .05, 7); k = Keranda(1.5); light('AREA', (3.0, 0, 5.5), 60, BL, 1.5, target=(0, 4, 3.2), gl=False); c = Cam(34)
    def u(t, d): R.angin(t, 1.2); K.update(t); K2.update(t); P = (.15, 7.4 - .60 * t, 3.55); k.update(t, P, .62); a, b = shake(t, .010); e = ease(t / d); c.at((1.05 + a, -1.6 + .3 * e, 1.45 + b), (-.35, 4.2, 3.10 + .15 * e))
    return u
def s06a():
    suasana(.040); R = Kampung(); bulan_(); K = Kabut(26, (-7, 5, 8, 28, .1, 3.0), (1.2, 2.8), .07, 8); K2 = Kabut(16, (-4, 1.5, -3, 8, .0, .5), (.6, 1.2), .05, 9); k, G = rombongan(0); light('AREA', (-2.6, -5, 5), 70, BL, 1.6, target=(0, 1, 2), gl=False); c = Cam(33)
    def u(t, d):
        R.angin(t, 1.2); K.update(t); K2.update(t); y = 5.8 - .55 * t; k.update(t, (0, y, 1.62), 0)
        for g, (x, dy) in zip(G, POSISI): g.update(t, (x + .05 * sin(t * .7 + x), y + dy, .42))
        a, b = shake(t, .009); e = ease(t / d); c.at((.75 - .35 * e + a, -4.4 + .2 * e, 1.05 + b), (-.02, 4, 1.62))
    return u
def s07a():
    suasana(.0, (.02, .02, .02)); m = bahan(); e = empty('daun_pintu', (0, 0, 0)); g = random.Random(6); balok([(-.45 + .075 + i * .15, 0, 1.0, .1475, .035 + g.uniform(-.003, .003), 1.98) for i in range(6)], m['kt'], e, 'pintu'); balok([(0, -.030, z, .88, .028, .11) for z in (.35, 1.62)], m['ky'], e, 'lintang'); balok([(q * .52, 0, 1.05, .12, .12, 2.1) for q in (-1, 1)] + [(0, 0, 2.08, 1.16, .12, .14)] + [(q * (.68 + i * .2), .02, 1.35, .194, .03, 2.7) for q in (-1, 1) for i in range(5)] + [(0, .02, 2.4, 1.16, .03, .5)], m['ky'], None, 'kusen'); balok([(0, -.6, -.02, 4, 1.8, .04)], m['kt'], None, 'lantai')
    for q in (-1, 1): balok([(q * .52, -.100, 1.17, .09, .10, .035), (q * .52, -.145, 1.22, .09, .02, .13)], m['bs'], None, 'kait')
    p = empty('palang', (0, -.098, 1.235)); p['tempel'] = 1; box((0, 0, 0), (1.32, .055, .088), m['ky'], p, .008); h = empty('gagang', (.30, -.03, .98), e); torus(.050, .009, m['bs'], h, (0, -.025, -.05), 'Y', 36, 10); ball((0, -.018, 0), (.024, .014, .024), m['bs'], h, 2); box((0, -.004, 0), (.075, .006, .11), m['bs'], h, .003); GL = mat('sela', (1, .4, .1), .5, emit=AP, power=6, fog=False); balok([(0, .05, .98, 1.1, .004, 2.1)], GL, None, 'luar'); l0 = light('AREA', (0, .10, .05), 3, AP, .8, target=(0, -1, 0)); k = teplok(-.80, -.09, 1.62, .7); light('AREA', (.9, -1.4, 1.9), 5, BL, .6, target=(0, 0, 1.2), gl=False); light('AREA', (-.9, -1.1, 1.8), 5.0, WR, .5, target=(0, 0, 1.2), gl=False); dd = Butir(110, (-.55, .55, -.20, -.05, 1.75, 2.0), (.0018, .0045), sd=7); c = Cam(40)
    def u(t, d):
        t0 = (J('ketukan') or 1) - .02; K = [t0, t0 + .62, t0 + 1.24]; te = (J('berhenti') or 6); j = sum(math.exp(-(t - q) * 9) * sin((t - q) * 60) for q in K if t > q); i = sum(math.exp(-(t - q) * 7) for q in K if t > q); w = min(1, i); e.location.y = -.010 * abs(j); e.rotation_euler.z = .004 * j; p.location = (.002 * j, -.098 - .010 * abs(j), 1.235 + .008 * abs(j)); h.children[0].rotation_euler.x = -.45 * abs(j) if h.children else 0; q = 1 - ease((t - te) / .5); s = (1 + .18 * sin(t * 13) + .1 * sin(t * 31)) * q; terang(GL, .1 + 2.6 * s); l0.data.energy = .1 + 3 * s; k(t, 1 - .5 * w - .35 * (1 - q)); dd.jatuh(t, K); a, b = shake(t, .003); z = .020 * w; f = ease(t / d); c.at((-.22 + .10 * f + a + z * sin(t * 50), -1.58 + .18 * f, 1.42 + b + z * cos(t * 43)), (.02, 0, 1.44))
    return u
def s08a():
    suasana(.016, (.150, .170, .190), (.200, .232, .262)); R = Kampung(buka={('r', 5.0): -1.6}); light('AREA', (14, 26, 14), 4200, (1, .80, .58), 7, target=(0, 4, 1)); light('AREA', (-6, -10, 16), 1900, (.75, .85, 1), 12, target=(0, 4, 1), gl=False); K = Kabut(20, (-9, 6, 6, 30, .1, 1.8), (1.2, 2.8), .045, 9, ((.80, .86, .92), .26)); g = R.R[('r', 5.0)]; c = Cam(30)
    def u(t, d): R.angin(t, .45); K.update(t * .7); g.h.rotation_euler.z = -1.52 + .20 * sin(t * .9) * math.exp(-t * .10); a, b = shake(t, .008); e = ease(t / d); c.at((-1.45 + .45 * e + a, -1.2 + 1.9 * e, 1.62 + b), (2.7 + .4 * e, 5.0, 1.62))
    return u
try: KATA = json.load(open(os.path.join(B, 'lampor', 'kata.json')))
except Exception: KATA = {}
def J(k):
    f = sys._getframe(1).f_code; s = [n for n, g in SHOTS.items() if any(c is f for c in g.__code__.co_consts)]; return KATA.get(s[0] if s else '', {}).get(k, 0)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f)}
