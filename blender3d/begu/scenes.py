"""Begu Ganjang: teras belakang rumah kayu beratap seng, kebun gerimis, pohon besar, sosok yang memanjang. Rumah di y>0, kebun ke arah -Y, pohon di (0,-16)."""
import os, sys, math, random, json
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B)
import kit, bpy, numpy as np
from kit import *; from alat import *; from prop import kabut_bahan, genggam; from manusia import Manusia
from mathutils import Vector, Matrix
TB = os.path.join(B, 'begu', 'tokoh.blend'); sin, cos, pi = math.sin, math.cos, math.pi
BL = (.45, .58, .90); WR = (1, .60, .22); HPB = (.35, .60, 1); PH = (0, -16)
HJ, BERSIH = [], []
class Cam(Cam):
    def at(s, loc, tgt, focus=None): super().at(loc, tgt, focus); [h.saring(np.array([float(q) for q in loc])) for h in HJ]
def suasana(k=.045, c=(.012, .017, .020), langit=(.012, .018, .022)):
    HJ.clear(); BERSIH.clear(); kit.FOG.update(color=c, k=k); bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (*langit, 1)
def bahan():
    return dict(ky=mat('papan_r', (.120, .090, .062), .72, color2=(.050, .040, .030), nscale=5, stretch=(5, 5, .5), bump=.6, bscale=22, coat=.1), kt=mat('kayu_t', (.085, .052, .030), .55, color2=(.036, .024, .016), nscale=5, stretch=(.8, 5, 5), bump=.4, bscale=30, coat=.25), sg=mat('seng', (.16, .13, .11), .48, metal=.65, color2=(.13, .058, .026), nscale=2.2, bump=.3, bscale=30), tn=mat('tanah_b', (.046, .036, .026), .42, color2=(.022, .019, .015), nscale=1.6, bump=.9, bscale=11, coat=.5), rp=mat('rumput', (.034, .058, .022), .7, color2=(.052, .050, .022), nscale=1.6, coat=.2), kl=mat('kulit_k', (.082, .064, .046), .8, color2=(.030, .026, .021), nscale=3.2, stretch=(1.6, 1.6, .35), bump=1, bscale=9, coat=.25), dn=mat('daun', (.022, .046, .020), .42, color2=(.040, .056, .018), nscale=1.4, coat=.4), ht=mat('hitam', (.010, .010, .011), .5), sm=mat('semen', (.13, .125, .115), .5, color2=(.070, .068, .064), nscale=2.4, bump=.4, bscale=26, coat=.3), kr=mat('kertas', (.56, .54, .48), .8), bs=mat('besi', (.06, .05, .04), .45, metal=.8))
def balok(L, m, e=None, nm='papan'):
    V, F = [], []
    for cx, cy, cz, sx, sy, sz in L:
        i = len(V); V += [(cx + a * sx / 2, cy + b * sy / 2, cz + c * sz / 2) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]; F += [tuple(i + q for q in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    return mesh(nm, V, F, m, e, False)
def seng(x0, x1, y0, z0, y1, z1, e=None):
    U = int((x1 - x0) / .024); X = np.linspace(x0, x1, U); n = 7; V = [(x, y0 + (y1 - y0) * j / n, z0 + (z1 - z0) * j / n + .016 * sin(x * 2 * pi / .11)) for j in range(n + 1) for x in X]; o = mesh('atap', V, [(j * U + i, j * U + i + 1, (j + 1) * U + i + 1, (j + 1) * U + i) for j in range(n) for i in range(U - 1)], bahan()['sg'], e, False); o.modifiers.new('t', 'SOLIDIFY').thickness = .004; return o
class Hujan:
    """Gerimis; beku=1 -> tetes berhenti menggantung."""
    def __init__(s, n, d, sd=1, w=.0013, L=.17):
        g = np.random.default_rng(sd); s.d = d; s.n = n; s.x = g.uniform(d[0], d[1], n); s.y = g.uniform(d[2], d[3], n); s.f = g.uniform(0, 1, n); s.v = g.uniform(.85, 1.15, n); s.w, s.L = w, L; s.o = mesh('hujan', np.zeros((n * 8, 3)), [tuple(i * 8 + q for q in f) for i in range(n) for f in ((0, 1, 2, 3), (4, 5, 6, 7))], mat('tetes', (.5, .56, .62), .1, emit=(.50, .62, .80), power=.42, coat=1), None, False); s.o['tempel'] = 1; s.o.visible_shadow = False; HJ.append(s)
    def saring(s, K): V = s.V; d = np.linalg.norm(V.mean(1) - K, axis=1); q = np.clip((d - 1.1) / .8, 0, 1)[:, None, None]; c = V.mean(1, keepdims=True); s.o.data.vertices.foreach_set('co', np.where(q > 0, c + (V - c) * [1, 1, 1] * q, c - [0, 0, 50]).astype(np.float32).ravel()); s.o.data.update()
    def update(s, tau, beku=0):
        H = s.d[5] - s.d[4]; z = s.d[4] + ((s.f - tau * 5.5 * s.v / H) % 1) * H; L = s.L * (1 - beku) + .016 * beku; w = s.w * (1 + 1.6 * beku); mr = .06 * (1 - beku) * s.L * 5; V = np.zeros((s.n, 8, 3))
        for i, (dx, dy, dz) in enumerate(((-w, 0, 0), (w, 0, 0), (w, 0, L), (-w, 0, L), (0, -w, 0), (0, w, 0), (0, w, L), (0, -w, L))): V[:, i, 0] = s.x + dx + mr * dz * 5; V[:, i, 1] = s.y + dy; V[:, i, 2] = z + dz
        s.V = V
class Kabut:
    def __init__(s, n, d, r=(1.0, 2.4), k=.07, sd=2):
        g = random.Random(sd); x0, x1, y0, y1, z0, z1 = d; M = kabut_bahan(k * .8); s.p = [(ball((0, 0, -90), 1, M, None, 3), g.uniform(x0, x1), g.uniform(y0, y1), g.uniform(z0, z1), g.uniform(*r), g.uniform(0, 6.3)) for _ in range(n)]
        for o, *_ in s.p: o['tempel'] = 1; o.visible_shadow = False
    def update(s, t, k=1):
        for o, x, y, z, r, f in s.p: w = r * (.3 + .7 * k); o.hide_render = bool(k < .03); o.location = (x + .5 * sin(t * .3 + f) + .15 * t, y + .3 * sin(t * .24 + f * 2), z); o.scale = (w * 1.45, w * 1.35, w * .85)
def bulan_(k=1): light('AREA', (8, -28, 18), 1700 * k, BL, 6, target=(0, -10, 0)); light('AREA', (-10, 4, 14), 520 * k, BL, 5, target=(0, -10, 0), gl=False)
def tinggi(x, y): return (.016 * np.sin(x * 2.7 + y * 1.1) * np.sin(y * 2.1 + .5) + .010 * np.sin(x * 7 + y * 5)) * (.15 + .85 * np.clip((np.abs(x) - .5) / .9, 0, 1)) - .003 - .020 * np.clip((np.abs(x) - .8) / .8, 0, 1) - .05 * np.exp(-(((x - 1.5) / .8) ** 2 + ((y + 5.5) / 1.1) ** 2)) - .05 * np.exp(-(((x + 1.7) / .7) ** 2 + ((y + 10) / 1.4) ** 2)) + .10 * np.clip((np.abs(x) - 3.5) / 3, 0, 1)
class Kebun:
    def __init__(s, rumah=True, pohon=True, bohlam=1, sd=2):
        m = bahan(); g = np.random.default_rng(sd); X = np.linspace(-14, 14, 130); Y = np.linspace(-34, 1, 160); XX, YY = np.meshgrid(X, Y, indexing='ij'); n2 = len(Y); mesh('lantai_tanah', np.stack([XX, YY, tinggi(XX, YY)], -1).reshape(-1, 3), [(i * n2 + j, (i + 1) * n2 + j, (i + 1) * n2 + j + 1, i * n2 + j + 1) for i in range(129) for j in range(n2 - 1)], m['tn']); q = mesh('genangan', [(-3, -13, -.050), (3, -13, -.050), (3, -3, -.050), (-3, -3, -.050)], [(0, 1, 2, 3)], mat('air_g', (.010, .012, .014), .04, coat=1), None, False); q['tempel'] = 1
        n = 12000; x = g.uniform(-9, 9, n); y = g.uniform(-30, -2.9, n); ok = (np.abs(x - .5 * np.sin(y * .35)) > .75 + .35 * np.sin(y * 3 + x)) & (np.hypot(x - PH[0], y - PH[1]) > 1.3); x, y = x[ok], y[ok]; n = len(x); l = g.uniform(.07, .34, n) * np.clip(.5 + np.abs(x) * .25, .5, 1.5); th = g.uniform(0, 6.28, n); s.P = np.stack([x, y, tinggi(x, y) - .01], 1); s.D = np.stack([np.cos(th) * .45, np.sin(th) * .45, np.ones(n)], 1) * l[:, None]; hc = bpy.data.hair_curves.new('r'); hc.add_curves([4] * n); s.ro = link(bpy.data.objects.new('rumput.helai', hc), None, m['rp']); hc.attributes.new('radius', 'FLOAT', 'POINT').data.foreach_set('value', np.tile(np.array([.0045, .004, .0026, .0005]), n).astype(np.float32))
        # semak & batang pisang-pisangan di tepi
        for i in range(26):
            a = g.uniform(2.9, 9) * g.choice([-1, 1]); b = g.uniform(-26, -3.6)
            if math.hypot(a - PH[0], b - PH[1]) < 2.6: continue
            s.semak(a, b, g, m)
        for i in range(16): a = g.uniform(4.5, 12) * g.choice([-1, 1]); b = g.uniform(-33, -8); h = g.uniform(6, 10); tube([(a, b, -.1), (a + g.uniform(-.3, .3), b, h * .5), (a + g.uniform(-.5, .5), b, h)], .13, m['kl'], None, 10, [1.3, .9, .5]); s.rimbun([(a, b, h - g.uniform(0, 2)) for _ in range(1)], 420, 1.7, g, m)
        s.angin(0); s.T = Pohon() if pohon else None; s.R = Belakang(bohlam) if rumah else None
    def semak(s, a, b, g, m):
        n = 60; th = g.uniform(0, 6.28, n); el = g.uniform(.3, 1.35, n); L = g.uniform(.35, .85, n); V = []
        for t, e, l in zip(th, el, L): d = np.array([cos(t) * cos(e), sin(t) * cos(e), sin(e)]); w = np.array([-sin(t), cos(t), 0]) * .055; p = np.array([a, b, 0]); V += [p + d * l * .25, p + d * l * .62 + w, p + d * l + [0, 0, -.12 * l], p + d * l * .62 - w]
        mesh('semak.helai', V, [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], m['dn'], None, False)
    @staticmethod
    def rimbun(C, n, R, g, m, e=None):
        V = []; C = np.asarray(C, float); k = g.integers(0, len(C), n); p = C[k] + g.normal(0, 1, (n, 3)) * [R * .48, R * .48, R * .30]; 
        for A_, B_, r_ in BERSIH: q = p + ([PH[0], PH[1], 0] if e else [0, 0, 0]); A_, B_ = np.array(A_, float), np.array(B_, float); u = np.clip(((q - A_) @ (B_ - A_)) / ((B_ - A_) @ (B_ - A_)), 0, 1)[:, None]; p = p[np.linalg.norm(q - A_ - u * (B_ - A_), axis=1) > r_]
        n = len(p); a = g.uniform(0, 6.28, n); d = np.stack([np.cos(a), np.sin(a), g.uniform(-.9, .1, n)], 1); w = np.stack([-np.sin(a), np.cos(a), g.uniform(-.4, .4, n)], 1); l = g.uniform(.09, .17, n)[:, None]; V = np.stack([p, p + d * l * .5 + w * l * .32, p + d * l, p + d * l * .5 - w * l * .32], 1).reshape(-1, 3); return mesh('daun.helai', V, [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], m['dn'], e, False)
    def angin(s, t): u = np.linspace(0, 1, 4)[None, :, None]; P = s.P[:, None] + s.D[:, None] * u; w = .025 * np.sin(t * 1.8 + s.P[:, 0] * 1.5 + s.P[:, 1]); P[..., 0] += w[:, None] * u[..., 0] ** 2; s.ro.data.attributes['position'].data.foreach_set('vector', P.astype(np.float32).ravel()); s.ro.data.update_tag()
class Pohon:
    """Pohon hariara besar: banir akar, dahan, akar gantung."""
    def __init__(s):
        m = bahan(); g = np.random.default_rng(7); e = s.e = empty('pohon', (*PH, 0)); e['tempel'] = 1; L = [('c', (0, 0, -.2), (.08, 0, 3.2), .62, .46), ('c', (.08, 0, 3.0), (-.10, .05, 6.4), .46, .28), ('c', (-.10, .05, 6.3), (.12, 0, 9.0), .28, .10)]
        for i in range(9): a = i * .7 + .2; r = g.uniform(1.1, 1.75); L += [('c', (.38 * cos(a), .38 * sin(a), .75), (r * .62 * cos(a + .1), r * .62 * sin(a + .1), .16), .20, .12), ('c', (r * .62 * cos(a + .1), r * .62 * sin(a + .1), .16), (r * cos(a + .25), r * sin(a + .25), -.06), .12, .05)]
        s.U = []
        for z, a, l, u in ((3.0, .5, 2.6, 1.3), (3.5, 2.6, 2.9, 1.2), (4.3, 4.3, 2.6, 1.4), (5.0, 5.9, 2.5, 1.3), (5.8, 1.4, 2.2, 1.2), (6.5, 3.3, 2.0, 1.1), (7.4, .1, 1.5, .8), (7.9, 2.4, 1.4, .8)): p = (l * .5 * cos(a), l * .5 * sin(a), z + u * .35); q = (l * cos(a + .2), l * sin(a + .2), z + u); L += [('c', (0, 0, z - .3), p, .20, .13), ('c', p, q, .13, .045)]; s.U += [q, tuple(np.array(p) * .7 + np.array(q) * .3 + [0, 0, .4])]
        organic(L, .055, m['kl'], e, 4, 'batang'); s.D = []
        for i in range(4): f = empty('ranting', (0, 0, 0), e); f['tempel'] = 1; Kebun.rimbun([q for j, q in enumerate(s.U + [(.1, 0, 9.1), (.1, .1, 8.6)]) if j % 4 == i], 2500, 1.25, g, m, f); s.D.append(f)
        s.G = []
        for i in range(22): a = g.uniform(0, 6.28); r = g.uniform(.7, 2.3); z = 3.3 + r * .45; l = g.uniform(.8, 2.1); f = empty('akar_g', (r * cos(a), r * sin(a), z), e); f['tempel'] = 1; tube([(0, 0, 0), (g.uniform(-.05, .05), .02, -l * .5), (g.uniform(-.08, .08), 0, -l)], .011, m['kl'], f, 6, [1, .8, .3]); s.G.append(f)
    def angin(s, t, k=1): [f.__setattr__('rotation_euler', (.012 * k * sin(t * 1.3 + i), .012 * k * sin(t * 1.1 + i * 2), .010 * k * sin(t * .9 + i))) for i, f in enumerate(s.D)]; [f.__setattr__('rotation_euler', (.06 * k * sin(t * 1.2 + i), .05 * k * sin(t * 1.5 + i * 2), 0)) for i, f in enumerate(s.G)]
class Belakang:
    """Dinding belakang rumah + teras semen. Muka ke -Y di y=0."""
    def __init__(s, k=1, meja=True):
        m = bahan(); g = random.Random(5); L = []
        for i in range(42):
            x = -4.1 + i * .2
            if .72 < x < 1.68: L.append((x, 0, 2.62, .195, .03, 1.0)); continue
            if -2.55 < x < -1.45: L += [(x, 0, .47, .195, .03, .94), (x, 0, 2.60, .195, .03, 1.04)]; continue
            L.append((x, g.uniform(-.004, .004), 1.56, .195, .03, 3.12))
        balok(L, m['ky'], None, 'dinding'); balok([(q, -.02, 1.06, .08, .07, 2.12) for q in (.66, 1.74)] + [(1.2, -.02, 2.14, 1.16, .07, .08)] + [(q, -.02, 1.51, .07, .07, 1.22) for q in (-2.60, -1.40)] + [(-2.0, -.02, z, 1.27, .07, .07) for z in (.92, 2.10)] + [(-2.0, -.005, 1.51, .03, .02, 1.12)] + [(x, -2.45, 1.22, .11, .11, 2.44) for x in (-3.9, -.35, 2.6)] + [(-.6, -2.45, 2.47, 7.4, .09, .10)] + [(x, -1.2, 2.66, .06, 2.6, .07) for x in (-3.4, -1.9, -.35, 1.2, 2.5)], m['kt'], None, 'rangka'); balok([(-2.29, .004, 1.51, .53, .02, 1.12), (-1.71, .004, 1.51, .53, .02, 1.12)], m['ky'], None, 'daun_jendela'); balok([(-.6, -1.25, -.02, 7.2, 2.7, .08)], m['sm'], None, 'lantai'); seng(-4.4, 3.2, .1, 2.92, -2.85, 2.50); seng(-4.6, 4.4, 2.6, 4.7, -.25, 3.06); balok([(1.2, 1.6, 1.3, 3, .03, 2.6)], m['ht'], None, 'gelap')
        s.p = empty('engsel', (.70, .01, .03)); balok([(.04 + .1 + i * .196, 0, 1.03, .19, .03, 2.04) for i in range(5)] + [(.52, -.022, z, .96, .02, .10) for z in (.35, 1.7)], m['ky'], s.p, 'pintu'); s.p.rotation_euler.z = 1.15
        s.b = mat('bohlam', (1, .8, .5), .3, emit=WR, power=26 * k); s.g = empty('gantung', (.35, -1.35, 2.62)); tube([(0, 0, 0), (0, 0, -.42)], .004, m['ht'], s.g); tube([(0, 0, -.40), (0, 0, -.47)], .017, m['ht'], s.g); ball((0, 0, -.505), .034, s.b, s.g, 3); s.l = light('POINT', (0, 0, -.56), 58 * k, WR, .04, s.g); s.k = k; s.k0 = 58 * k
        if meja: s.meja(m)
    def meja(s, m): e = empty('meja', (-1.95, -1.29, .02)); balok([(0, 0, .71, 1.25, .62, .035)] + [(a * .56, b * .25, .345, .055, .055, .69) for a in (-1, 1) for b in (-1, 1)] + [(0, b * .25, .65, 1.1, .02, .07) for b in (-1, 1)], m['kt'], e, 'meja_k'); e = empty('bangku', (-1.95, -.52, .02)); balok([(0, 0, .43, 1.2, .30, .035)] + [(a * .52, 0, .21, .05, .24, .42) for a in (-1, 1)], m['kt'], e, 'bangku_k')
    def nyala(s, k, t=0): s.l.data.energy = s.k0 * k; terang(s.b, 26 * s.k * k); s.g.rotation_euler = (.03 * sin(t * 1.4), .04 * sin(t * 1.1), 0)
def mangkuk(e):
    f = lambda S, T: np.stack([np.interp(S, [0, .08, .5, .97, 1], [0, .034, .064, .078, .076]) * np.cos(T), np.interp(S, [0, .08, .5, .97, 1], [0, .034, .064, .078, .076]) * np.sin(T), np.interp(S, [0, .08, .5, .97, 1], [0, .002, .018, .052, .052])], -1).reshape(-1, 3); lathe('mangkuk_k', f, 40, 24, mat('keramik', (.50, .49, .45), .25, coat=1, color2=(.30, .30, .29), nscale=12), e, .003); g = random.Random(2); [ball((g.uniform(-.05, .05), g.uniform(-.05, .05), .044), (.017, .013, .006), mat(f'kembang{i % 3}', ((.42, .03, .04), (.52, .46, .30), (.46, .26, .05))[i % 3], .6), e, 2) for i in range(17)]; tube([(.01, 0, .04), (.022, .01, .155)], .0016, mat('dupa', (.22, .10, .05), .9), e, 6); ball((.022, .01, .157), .0030, mat('bara_d', (1, .2, .05), .5, emit=(1, .22, .04), power=9, fog=False), e, 2)
class Begu:
    """Sosok hitam sangat tinggi; update(H, t). Dasar kaki di P, muka -Y."""
    def __init__(s, P, rz=0, m=None, pipih=1):
        s.tb = 1; s.K, s.U = 34, 14; s.n = 6; e = s.e = empty('begu', P); e['tempel'] = 1; e.rotation_euler.z = rz; e.scale.y = pipih; K, U = s.K, s.U; F = [(b * K * U + i * U + j, b * K * U + i * U + (j + 1) % U, b * K * U + (i + 1) * U + (j + 1) % U, b * K * U + (i + 1) * U + j) for b in range(s.n) for i in range(K - 1) for j in range(U)]; s.o = mesh('begu_b', np.zeros((s.n * K * U, 3)), F, m or mat('begu', (.0035, .0035, .004), .85, bump=.6, bscale=7), e); s.o['tempel'] = 1; s.up(3, 0)
    def up(s, H, t=0, gy=1, tunduk=0):
        w = (H / 3) ** .32 * s.tb; q = .030 * H * gy; sw = lambda z: q * .35 * sin(t * .7 + z / H * 2.2) * (z / H) ** 1.5; hp, sh = .49 * H, .835 * H; h_ = .185 * w; hy = -.10 * w - tunduk; ts = sh + .12 * w
        P = [([(a * .10 * w, 0, 0), (a * .13 * w, -.02 * w, hp * .5), (a * .085 * w, 0, hp * 1.06)], [.042 * w, .052 * w, .095 * w]) for a in (-1, 1)] + [([(0, 0, hp * .97), (0, .03 * w, (hp + sh) / 2), (0, 0, sh)], [.165 * w, .112 * w, .165 * w])] + [([(a * .115 * w, 0, sh - .035 * w), (a * .30 * w, .03 * w, sh - .22 * H), (a * .25 * w, -.05 * w, sh - .50 * H)], [.085 * w, .042 * w, .012 * w]) for a in (-1, 1)] + [([(0, 0, sh - .05 * w), (0, hy * .5, H - 2 * h_), (0, hy, H)], [.15 * w, .058 * w, .05 * w])]
        V = np.zeros((s.n, s.K, s.U, 3)); u = np.linspace(0, 1, s.K); a = np.linspace(0, 2 * pi, s.U, endpoint=False)
        for b, (p, r) in enumerate(P):
            p = np.array(p); B_ = np.stack([(1 - u) ** 2, 2 * u * (1 - u), u ** 2], 1); c = B_ @ np.array([p[0], 2 * p[1] - (p[0] + p[2]) / 2, p[2]]); R = np.interp(u, [0, .5, 1], r)
            if b == 5: z = (c[:, 2] - (H - 1.9 * h_)) / (1.9 * h_); R = np.interp(u, [0, .10, .30, 1], [.165 * w, .10 * w, .058 * w, .046 * w]); R = np.where(z > 0, .118 * w * np.sqrt(np.clip(1 - (z * 2 - 1) ** 2, 0, 1)) + .030 * w * (1 - np.clip(z, 0, 1)), R); R[-1] = .001
            elif b == 2: R = R * np.sqrt(np.clip((1 - u) * 9, .05, 1))
            elif b > 2: R = R * np.sqrt(np.clip(u * 10, .15, 1)) * np.sqrt(np.clip((1 - u) * 14, .02, 1))
            else: R = R * np.sqrt(np.clip(.35 + u * 14, 0, 1))
            x = c[:, 0] + np.array([sw(max(0, z)) for z in c[:, 2]]); V[b, :, :, 0] = x[:, None] + R[:, None] * np.cos(a); V[b, :, :, 1] = c[:, 1][:, None] + R[:, None] * np.sin(a) * (.62 if b == 2 else 1); V[b, :, :, 2] = c[:, 2][:, None]
        s.o.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); s.o.data.update()
def togar(loc, rz=0): return Manusia(TB, 'togar', loc, rz, warna={'baju': (.150, .165, .170), 'celana': (.045, .042, .040), 'sepatu': (.05, .035, .025), 'sol': (.05, .035, .025)})
# ---------- ruang dalam dengan jendela ke kebun (kamera di y>0 melihat ke -Y)
def kamar(siang=False):
    m = bahan(); L = []
    for i in range(24):
        x = -2.3 + i * .2
        if abs(x) < .62: L += [(x, 0, .46, .195, .03, .92), (x, 0, 2.55, .195, .03, .7)]
        else: L.append((x, 0, 1.45, .195, .03, 2.9))
    L += [(q * 2.35, .1 + i * .2, 1.45, .03, .195, 2.9) for q in (-1, 1) for i in range(20)]; balok(L, m['ky'], None, 'dinding'); balok([(q * .66, 0, 1.55, .08, .09, 1.40) for q in (-1, 1)] + [(0, 0, z, 1.40, .09, .08) for z in (.89, 2.21)] + [(0, .06, .845, 1.5, .16, .03)], m['kt'], None, 'kusen'); balok([(0, 2, 2.92, 4.8, 4.2, .04)], m['kt'], None, 'plafon'); balok([(-2.3 + i * .2, 2, -.02, .195, 4.2, .04) for i in range(24)], m['kt'], None, 'lantai')
    for q in (-1, 1): e = empty('daun_j', (q * .62, -.055, 1.55)); e.rotation_euler.z = q * 1.95; balok([(-q * (.30), 0, 0, .58, .025, 1.24)] + [(-q * .30, -.02, z, .54, .02, .07) for z in (-.45, .45)], m['kt'], e, 'daun_jk')
    T = []; km = mat('gorden', (.30, .27, .22) if siang else (.17, .15, .125), .95, color2=(.17, .15, .12), nscale=5)
    for q in (-1, 1): N, M_ = 36, 24; o = mesh('gorden', np.zeros((N * M_, 3)), [(i * M_ + j, (i + 1) * M_ + j, (i + 1) * M_ + j + 1, i * M_ + j + 1) for i in range(N - 1) for j in range(M_ - 1)], km, None); o['tempel'] = 1; T.append((o, q, N, M_))
    tube([(-1.0, .13, 2.30), (1.0, .13, 2.30)], .010, m['bs'])
    e = empty('meja', (0, .62, 0)); balok([(0, 0, .74, 1.35, .62, .035)] + [(a * .6, b * .25, .36, .055, .055, .72) for a in (-1, 1) for b in (-1, 1)], m['kt'], e, 'meja_k')
    def tiup(t, k=1):
        for o, q, N, M_ in T: a = np.linspace(0, 1, N)[:, None] * np.ones((1, M_)); v = np.ones((N, 1)) * np.linspace(0, 1, M_)[None]; x = q * (.92 - a * (.36 - .05 * v)); y = .135 + .022 * np.sin(a * 30 + v * 1.5) * (.4 + .6 * v) + k * v ** 2 * (.05 + .045 * np.sin(t * 1.9 + a * 3 + q)); z = 2.29 - v * 1.36; o.data.vertices.foreach_set('co', np.stack([x, y, z], -1).astype(np.float32).ravel()); o.data.update()
    tiup(0); return tiup
# ---------- shot
def s01a():
    suasana(.040); R = Kebun(pohon=False); bulan_(.8); n = togar((.62, -.75, .02)); K = Kabut(16, (-7, 7, -7, -3.4, .1, .9), (.7, 1.5), .045); H = Hujan(620, (-4, 4, -9.5, -3.0, -.02, 5.2)); light('AREA', (2.4, -5.5, 2.6), 16, BL, .8, target=(.4, -1.5, 1), gl=False); c = Cam(29)
    def u(t, d):
        tk = (J('menyerah') or 8) - .3; j = .62 * max(0, t - tk) * ease((t - tk) / .7 + .2); R.R.nyala(kedip(t, 4, .05), t); n.r.location.y = -.75 - min(j, 1.45)
        if t > tk and j < 1.45: n.langkah(j, 0, .6); n.r.location.z += .02
        else: n.diam(t * .3); n.r.location.z = n.z
        n.kepala(x=16 - 6 * ease((t - tk) / 1), z=-10 * sin(t * .5)); n.ekspresi(sedih=.6, kedip=1 if int(t * 24) % 77 < 3 else 0); n.rambut(t, .15); K.update(t); H.update(t); R.angin(t); a, b = shake(t, .007); e = ease(t / d); c.at((-1.15 + .35 * e + a, -8.4 + 2.2 * e, 1.62 - .08 * e + b), (.05 + .2 * e, 0, 1.52))
    return u
def lembar(P, rz, i, m, e=None):
    f = empty('nota', P, e); f['tempel'] = 1; f.rotation_euler.z = rz; g = random.Random(i); mesh('kertas_k', [(x * .105, y * .148, .0015 + .0009 * abs(x) * (i % 3)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3)], m['kr'], f, False); tt = mat('tinta', (.03, .03, .04), .8); r = (0, 0, 0); teks('RUMAH SAKIT UMUM', .0145, tt, f, (0, .122, .0045), r); teks('TAGIHAN PERAWATAN', .0125, tt, f, (0, .098, .0045), r); balok([(-.02 + g.uniform(-.02, .02), .068 - k * .017, .0045, g.uniform(.09, .14), .0035, .0004) for k in range(6)], tt, f, 'baris'); teks('Rp ' + ('48.650.000', '31.200.000', '12.875.000', '56.400.000')[i % 4], .017, tt, f, (.01, -.062, .0045), r)
    if i % 2 == 0: teks('BELUM LUNAS', .0205, mat('cap', (.50, .02, .02), .7), f, (0, -.105, .0048), (0, 0, .16))
    return f
def s02a():
    suasana(.0, (.01, .01, .01)); m = bahan(); R = Kebun(pohon=False); n = togar((0, 0, 0)); duduk(n, -1.95, -.52, .468, 0, 14, 7, 84); n.diam_ = 0; bpy.context.view_layer.update(); n.kepala(x=16); bpy.context.view_layer.update(); h = titik(n, 'head', False); V = {}; [n.jari(k, 14) for k in 'lr']
    V['r0'] = raih(n, 'r', (h.x - .02, h.y - .180, h.z + .135), 'middle_01', awal=(-70, 0, -95, 0)); V['r1'] = raih(n, 'r', (h.x - .02, h.y - .180, h.z + .010), 'middle_01', awal=tuple(V['r0'])); V['l'] = raih(n, 'l', (-1.72, -1.16, .795), 'middle_01', awal=(-35, 0, -45, 0)); S = []
    g = random.Random(4); [S.append(lembar((-2.0 + g.uniform(-.05, .05) + (i > 6) * (-.02), -1.33 + g.uniform(-.03, .03), .7485 + i * .0052), g.uniform(-.22, .22), i, m)) for i in range(9)]; S += [lembar((-2.36, -1.30, .7485), .35, 11, m), lembar((-1.55, -1.36, .7485), -.30, 12, m)]; e = empty('mk', (-1.50, -1.10, .7480)); mangkuk(e); light('AREA', (-1.1, -2.4, 2.1), 6, WR, .5, target=(-1.95, -1.0, 1.0), gl=False); light('AREA', (-3.3, -2.0, 1.9), 7, BL, .6, target=(-1.95, -.8, 1.1), gl=False); H = Hujan(260, (-3.4, .2, -4.4, -2.9, 0, 3)); P0 = S[8].location.copy(); P1 = S[10].location.copy(); c = Cam(44)
    def u(t, d):
        q = ease((t - .5) / 1.0); r = .5 - .5 * cos(max(0, t - 1.2) * 1.5); p = ease((t - d + 2.6) / 1.2); duduk(n, -1.95, -.52, .468, 0, 14 + 1.0 * sin(t * 1.3) + 3 * p, 7, 84); n.kepala(x=16 + 5 * r + 7 * p, z=3 * sin(t * .6)); pasang(n, 'l', V['l']); pasang(n, 'r', campur(V['r0'], V['r1'], r * .9)); n.jari('l', 10); n.jari('r', 14); n.ekspresi(sedih=.75, kedip=.85 * (r > .25) + .1); n.rambut(t, .05); tg = (J('tagihan') or 6); w = ease((t - tg) / .5); S[8].location = P0 + Vector((.05 * w, -.035 * w, .001)); S[8].rotation_euler.z = -.10 + .22 * w; S[10].rotation_euler.x = .05 * abs(sin(t * 2.3)) * (sin(t * .7) > 0); R.R.nyala(kedip(t, 7, .04), t); H.update(t); a, b = shake(t, .004); f = ease(t / d); c.at((-1.60 - .10 * f + a, -2.52 + .14 * f, 1.52 + b), (-1.95, -1.05, .97 + .03 * f))
    return u
def s03a():
    suasana(.040, (.012, .017, .020)); R = Kebun(rumah=False); bulan_(1.25); tp = kamar(); K = Kabut(34, (-8, 8, -26, -4, .1, 2.0), (1.1, 2.6), .07, 3); H = Hujan(420, (-3, 3, -7, -1.2, 0, 4)); G = Begu((-1.75, -14.5, 0), pi); l = light('POINT', (1.25, 1.5, 1.5), 9, WR, .10); light('AREA', (-1.6, 1.6, 2.3), 6, BL, .6, target=(0, .1, 1.4), gl=False); e = empty('mk', (.33, .66, .7580)); mangkuk(e); c = Cam(31)
    def u(t, d):
        ts = (J('ganjangsosok') or 3.6); q = ease((t - ts + .2) / 1.6) * (1 - ease((t - d + 1.9) / 1.0)); G.up(5.6 + .5 * q, t); G.e.hide_render = False; G.o.hide_render = bool(q < .03); G.e.location.x = -1.75 + .35 * (1 - q); tp(t, 1); R.angin(t); R.T.angin(t); K.update(t, 1); H.update(t); l.data.energy = 9 * (1 + .12 * sin(t * 8) + .08 * sin(t * 21)); a, b = shake(t, .006); f = ease(t / d); c.at((.34 - .26 * f + a, 3.25 - .75 * f, 1.52 + b), (-.02, 0, 1.52))
    return u
def s04a():
    suasana(.040); R = Kebun(rumah=False); bulan_(1.1); n = togar((0, -6, 0)); K = Kabut(26, (-6, 6, -22, -9, .05, .9), (.8, 1.9), .055, 4); H = Hujan(520, (-2.4, 2.4, -13, -4, 0, 3.4), w=.0012); light('AREA', (1.4, -4.4, 2.0), 13, WR, .5, target=(0, -8, .3), gl=False); lb = light('SPOT', (.0, -1.5, 2.4), 240, WR, .1, target=(0, -9, 0), angle=46, blend=.8); c = Cam(50)
    def u(t, d):
        tk = (J('tapi') or 6); tr = J('takut') or 2.0; v = lambda q: .46 * q; ragu = ease((t - tr) / .5) * (1 - ease((t - tk) / .6)); j = 0; N = 40
        for i in range(N): q = t * (i + .5) / N; j += .47 * (1 - .93 * ease((q - tr) / .6) * (1 - ease((q - tk) / .7))) * t / N
        n.r.location.y = -5.9 - j; n.langkah(j, 0, .7); n.kepala(z=26 * ragu, x=6); n.rambut(t, .1); K.update(t); H.update(t); R.angin(t); R.T.angin(t); a, b = shake(t, .008); y = n.r.location.y; f = ease(t / d); c.at((.46 - .12 * f + a, y + 1.45 + .15 * f, .44 + .06 * f + b), (.03, y - .2, .20 + .04 * f))
    return u
def s05a():
    suasana(.034); R = Kebun(rumah=False); bulan_(1.0); n = togar((0, 0, 0)); X, Y = .10, -13.62; berlutut(n, X, Y, 0, 96); e = empty('mk'); e['tempel'] = 1; mangkuk(e); tgt = Vector((X - .02, Y - .60, .075)); bpy.context.view_layer.update(); W = {}
    for q, w, mj in (('1', tgt, 96), ('0', tgt + Vector((0, .16, .30)), 48)): berlutut(n, X, Y, 0, mj); [W.__setitem__(k + q, raih(n, k, tuple(w + Vector((s_ * .088, .02, .035))), 'middle_01', awal=(-55, 0, -25, 0))) for k, s_ in (('l', 1), ('r', -1))]
    light('AREA', (1.5, -13.6, 1.5), 9, WR, .4, target=(X, Y - .5, .2), gl=False); light('AREA', (-1.4, -15.4, 1.6), 12, BL, .5, target=(X, Y - .4, .3), gl=False); H = Hujan(420, (-1.5, 1.6, -15.6, -13.2, 0, 1.9), w=.0012, L=.10); K = Kabut(8, (-3, 3, -21, -17, .1, .8), (.8, 1.6), .05, 5); c = Cam(42)
    def u(t, d):
        q = ease((t - .5) / 2.0); tb = (J('berhenti') or 6) - .25; gm = (1 - .6 * ease((t - tb) / .5)); berlutut(n, X, Y, 0, 48 + 48 * q - 52 * ease((t - 2.9) / 1.1)); lp = ease((t - 2.9) / .8); z0 = [campur(W[k + '0'], W[k + '1'], q) for k in 'lr']
        for k, v, s_ in zip('lr', z0, (1, -1)): v = campur(v, W[k + '0'], lp); pasang(n, k, [v[0] + .5 * gm * sin(t * 41 + s_), v[1] + s_ * 5 * lp, v[2] + .7 * gm * sin(t * 37 + s_ * 2), v[3]]); n.jari(k, 24)
        p = tgt + Vector((0, .16, .30)) * (1 - q); e.location = (p.x + .0015 * gm * sin(t * 40) * (1 - lp), p.y, max(.002, p.z - .012 - .052 * q + .0015 * gm * sin(t * 43) * (1 - lp))); n.kepala(x=26 - 30 * ease((t - tb - .3) / .9)); n.ekspresi(takut=.7, bicara=.5 * abs(sin(t * 11)) * (3.2 < t < tb - .4), kaget=.5 * ease((t - tb) / .4)); n.rambut(t, .05 * (t < tb)); bk = ease((t - tb) / .35); H.update(min(t, tb + .10), bk); K.update(min(t, tb + 1)); R.angin(min(t, tb + .5)); R.T.angin(min(t, tb + .5)); a, b = shake(t, .004); f = ease(t / d); c.at((-1.34 + .12 * f + a, Y - 1.42, .70 + .10 * f + b), (X - .02, Y - .44, .22 + .18 * ease((t - 3) / 2.5)))
    return u
def s06a():
    suasana(.026, (.014, .021, .027), (.026, .040, .050)); BERSIH.append(((-.1, -12.3, 1.45), (-1.0, -16.3, 8.6), .95)); R = Kebun(rumah=False); light('AREA', (3, -24, 14), 1700, BL, 5, target=(0, -16, 6)); light('AREA', (-5, -9, 9), 300, BL, 4, target=(0, -16, 5), gl=False); K = Kabut(22, (-7, 7, -26, -18, 5, 13), (1.6, 3.2), .055, 6); H = Hujan(360, (-1.8, 1.8, -15.4, -11.5, .8, 6), w=.0016); H.update(0, 1); G = Begu((-1.0, -16.3, 7.42), pi); g = Begu.up; G.tb = 1.25; G.up(2.35, 0); light('AREA', (-1.6, -22, 11), 420, BL, 2.4, target=(-1, -16.3, 8.6)); m = bahan(); tube([(0, -16.0, 6.75), (-.6, -16.2, 7.28), (-1.9, -16.45, 7.42)], .085, m['kl'], None, 10, [1.2, 1, .5]); c = Cam(30)
    def u(t, d):
        tk = (J('mendongak') or 3.4) - .2; q = ease((t - tk) / 2.3); ts = (J('bayangan') or 6) - .2; G.up(2.35, t * .4, .5, .25 * ease((t - ts - .8) / 1.4)); R.T.angin(0); K.update(t * .5); a, b = shake(t, .006); zoom = ease((t - ts) / 2.6); c.d.lens = 30 + 22 * zoom; c.at((-.1 + a, -12.3 - .25 * t / d, 1.45 + b), (-1.0 * q, -16.3, 2.3 + 6.15 * q))
    return u
def s07a():
    suasana(.020, (.016, .024, .031), (.030, .046, .058)); R = Kebun(rumah=False); light('AREA', (4, -34, 20), 5200, BL, 7, target=(0, -16, 8)); light('AREA', (-6, -8, 9), 260, BL, 4, target=(0, -16, 3), gl=False); K = Kabut(30, (-12, 12, -34, -21, .2, 4.5), (1.8, 3.6), .045, 7); H = Hujan(300, (-1.6, 1.6, -12.5, -8.2, 0, 5), w=.0016); H.update(0, 1); G = Begu((3.35, -16.9, 0), pi); G.tb = 1.45; n = togar((.72, -10.3, 0), 0); light('AREA', (-1.4, -11.4, 2.4), 16, BL, .5, target=(.7, -10.3, 1.3), gl=False); c = Cam(23)
    def u(t, d):
        tm = (J('memanjang') or 4) - .4; tl = (J('langit') or 8); q = ease((t - tm) / max(2.5, tl - tm)); G.up(6.2 + .5 * ease(t / 2) + 11.3 * q, t, .8 + .4 * q, .9 * q); n.diam(t * .3); n.kepala(x=-24 - 16 * q); n.putar('spine_03', -6 * q); n.rambut(t, .05); R.T.angin(t * .3); K.update(t); a, b = shake(t, .007 + .006 * q); f = ease(t / d); c.at((.16 + a, -7.3 + .15 * f, .92 + b), (1.55 + .35 * q, -16, 5.4 + 3.6 * q))
    return u
def s08a():
    suasana(.032); R = Kebun(pohon=False, bohlam=2.6); bulan_(.45); X, Y = 0, -11.4; n = togar((X, Y, 0)); n.diam(); bpy.context.view_layer.update(); C = Vector((X - .03, Y - .33, 1.27)); hv = empty('hp'); hv['tempel'] = 1; m = bahan(); box((0, 0, 0), (.074, .152, .009), mat('hp_b', (.014, .014, .016), .25, coat=.6), hv, .006, seg=3); ly = mat('layar', (.1, .2, .3), .2, emit=(.35, .58, 1), power=3.2, fog=False); mesh('layar', [(x, y, .0052) for x, y in ((-.034, -.071), (.034, -.071), (.034, .071), (-.034, .071))], [(0, 1, 2, 3)], ly, hv, False); box((-.020, .055, -.006), (.022, .030, .004), mat('kamera_h', (.03, .03, .034), .15, coat=1), hv, .003); n.jari('r', 0); V1 = raih(n, 'r', tuple(C + Vector((-.012, .012, -.045))), 'middle_01', awal=(-40, 0, -85, 0)); V0 = [4, -n.ln, -14, 0]; l = light('AREA', (0, 0, .012), 0.55, HPB, .10, hv, gl=True); l.rotation_euler = (pi, 0, 0); light('AREA', (X + 1.2, Y + .9, 2.1), 9, WR, .4, target=(X, Y, 1.5), gl=False); light('AREA', (X - 1.3, Y - .7, 2.0), 3.0, BL, .5, target=(X, Y, 1.5), gl=False); H = Hujan(260, (-1.6, 1.6, -13, -9.2, .4, 2.9), w=.0014); H.update(0, 1); c = Cam(56, fstop=2.2)
    def u(t, d):
        tg = (J('bergetarada') or 7); q = ease((t - tg - .15) / .75); gt = (tg - .1 < t < tg + 1.9) * (sin((t - tg) * 7) > -.3); p = ease((t - 1.0) / 1.0) * (1 - ease((t - tg + .3) / .4)); n.diam(t * .3); n.putar('spine_01', -2 * p); v = campur(V0, V1, q); pasang(n, 'r', [v[0] + .25 * gt * sin(t * 60), v[1], v[2] + .4 * gt * sin(t * 63), v[3]]); n.jari('r', 30); [n.putar(f'thumb_{z}_r', 0, 0, -20) for z in ('02', '03')]; n.kepala(x=-14 * (1 - p) * (1 - q) + 21 * q, z=34 * p); bl = ease((t - d + 2.6) / .8); n.ekspresi(takut=.55 * (1 - q) + .2, kaget=.4 * q * (1 - bl), sedih=.85 * bl, kedip=1 if 2.2 < t < 2.32 or tg + 1.7 < t < tg + 1.84 else 0); n.rambut(t, .03); bpy.context.view_layer.update(); h = titik(n, 'head', False); g = titik(n, 'middle_01_r', False) + Vector((0, -.012, .006)); z = (Vector((h.x, h.y - .10, h.z + .05)) - g).normalized(); y = (Vector((0, 0, 1)) - z * z.z).normalized(); x = y.cross(z); hv.matrix_world = Matrix((x, y, z)).transposed().to_4x4(); hv.matrix_world.translation = g + z * .026 + y * .022 + x * .0012 * gt * sin(t * 70); [o.__setattr__('hide_render', bool(t < tg)) for o in hv.children]; l.data.energy = .55 * (t >= tg) * (1 + .05 * sin(t * 9)); a, b = shake(t, .004); f = ease(t / d); c.at((-.44 + .10 * f + a, Y - 1.62 + .10 * f, 1.50 + b), (X - .02, Y - .06, 1.49), focus=1.55)
    return u
def s09a():
    suasana(.030); R = Kebun(pohon=False, bohlam=2.2); bulan_(.5); X, Y = 0, -11.4; n = togar((X, Y, 0)); K = Kabut(10, (-5, 5, -9.6, -5, .2, 2.0), (.8, 1.6), .05, 9); H = Hujan(240, (-1.6, 1.6, -13, -9.4, .4, 3.0), w=.0014); H.update(0, 1); kl = light('AREA', (X - .9, Y - 1.5, 3.0), 16, BL, .6, target=(X, Y, 1.55), gl=True); light('AREA', (X + 1.1, Y + .8, 2.2), 6, WR, .4, target=(X, Y, 1.5), gl=False); by = Begu((X + .25, Y - 1.2, 1.9), 0); by.o.visible_camera = False; c = Cam(58, fstop=2.4)
    def u(t, d): q = ease((t - .4) / 2.6); by.up(2 + 2.5 * q, t); by.e.location.x = X + .9 - 1.35 * q; n.diam(t * .3); n.kepala(x=-20 - 9 * q); n.ekspresi(takut=.65, kaget=.30 + .25 * q); n.rambut(t, .03); kl.data.energy = 16 * (1 - .55 * q); R.R.nyala(1 - .92 * ease((t - 2.2) / .25) if t > 2.2 else 1, t); K.update(t); a, b = shake(t, .004); f = ease(t / d); c.at((-.36 + .08 * f + a, Y - 1.45 + .12 * f, 1.36 + b), (X, Y - .04, 1.585), focus=1.40)
    return u
def s09b():
    suasana(.012, (.085, .10, .11), (.15, .185, .21)); m = bahan(); R = Kebun(rumah=False); tp = kamar(True); light('AREA', (-5, -9, 9), 1100, (1, .82, .58), 1.2, target=(.1, .6, .8), gl=False); light('AREA', (0, -1.0, 2.2), 15, (.80, .90, 1), 1.4, target=(0, 1.4, .8), gl=False); light('AREA', (1.4, 3.2, 2.5), 6, (.9, .93, 1), 1.2, target=(0, .5, 1), gl=False); K = Kabut(10, (-6, 6, -22, -8, .1, 1.4), (1.2, 2.4), .04, 10); q = next(x for x in kabut_bahan().node_tree.nodes if x.type == 'EMISSION'); q.inputs[0].default_value = (.75, .82, .88, 1); q.inputs[1].default_value = .16; e = empty('amplop', (.02, .66, .7600)); e.rotation_euler.z = -.24; e['tempel'] = 1; w = mat('amplop', (.62, .61, .57), .75, bump=.15, bscale=60); box((0, 0, .013), (.245, .125, .022), w, e, .008, seg=3); mesh('tutup', [(-.121, .0615, .0252), (.121, .0615, .0252), (.0, -.022, .0268)], [(0, 1, 2)], mat('amplop2', (.36, .35, .31), .8), e, False); balok([(.127, .003, .013 + (i - 2) * .003, .022, .098, .0022) for i in range(5)], mat('uang', (.40, .10, .10), .7, color2=(.30, .06, .07), nscale=30), e, 'uang'); g = empty('gelas', (-.42, .72, .7575)); lathe('gelas_k', lambda S, T: np.stack([np.interp(S, [0, .05, 1], [0, .030, .036]) * np.cos(T), np.interp(S, [0, .05, 1], [0, .030, .036]) * np.sin(T), np.interp(S, [0, .05, 1], [0, .001, .105])], -1).reshape(-1, 3), 30, 16, mat('enamel', (.30, .36, .33), .3, coat=1), g, .002); rn = random.Random(3); dm = mat('debu', (.9, .85, .7), .9, emit=(1, .9, .7), power=.5); D = [(ball((0, 0, 0), rn.uniform(.0012, .0026), dm, None, 1), rn.uniform(-.8, .8), rn.uniform(.15, 1.2), rn.uniform(.8, 2.0), rn.uniform(0, 6)) for _ in range(46)]; [o.__setattr__('visible_shadow', False) or o.__setitem__('tempel', 1) for o, *_ in D]; c = Cam(37)
    def u(t, d): tp(t, 1.1); R.angin(t); R.T.angin(t); K.update(t); [o.__setattr__('location', (x + .06 * sin(t * .5 + f), y + .05 * sin(t * .4 + f * 2), z + .05 * sin(t * .3 + f))) for o, x, y, z, f in D]; a, b = shake(t, .004); f = ease(t / d); c.at((.46 - .20 * f + a, 2.15 - .55 * f, 1.68 - .05 * f + b), (.02, .50, 1.00 - .12 * f))
    return u
def s10a():
    suasana(.026, (.012, .015, .021), (.012, .017, .026)); m = bahan(); g = np.random.default_rng(3); X = np.linspace(-9, 9, 80); Y = np.linspace(-9, 9, 80); XX, YY = np.meshgrid(X, Y, indexing='ij'); mesh('lantai_lorong', np.stack([XX, YY, .008 * np.sin(XX * 5 + YY * 3) * np.sin(YY * 4) - .012], -1).reshape(-1, 3), [(i * 80 + j, (i + 1) * 80 + j, (i + 1) * 80 + j + 1, i * 80 + j + 1) for i in range(79) for j in range(79)], m['tn']); D = 5.0; L = []
    for i in range(34): x = -3.3 + i * .2; h = 3.0 + (3.4 - abs(x)) * .62; L.append((x, D, h / 2, .195, .03, h))
    balok(L, m['ky'], None, 'dinding'); balok([(q * 2.15, D - .03, 1.45, .06, .05, 1.1) for q in (-1.27, -.73, .73, 1.27)] + [(q * 2.15, D - .03, z, 1.2, .05, .06) for q in (-1, 1) for z in (.92, 1.98)] + [(q * 2.15, D - .02, 1.45, 1.08, .02, 1.0) for q in (-1, 1)], m['kt'], None, 'jendela'); e = empty('atap_i')
    for q in (-1, 1): V = [(q * a, y, 5.13 - a * .62 + .012 * sin(y * 57)) for a in (0, 3.9) for y in np.linspace(D - .45, D + 5, 160)]; mesh('atap', V, [(i, i + 1, 161 + i, 160 + i) for i in range(159)], m['sg'], None, False).modifiers.new('t', 'SOLIDIFY').thickness = .03
    for q in (-1, 1): balok([(q * 4.6, -6 + i * .22, .62, .03, .16, 1.24 + .08 * (i % 3)) for i in range(48)] + [(q * 4.63, -.8, z, .04, 10.6, .07) for z in (.4, .95)], m['ky'], None, 'pagar'); [Kebun.semak(None, q * 5.4, y, g, m) for y in np.linspace(-4, 4, 7)]
    tube([(1.55, -2.1, -.1), (1.55, -2.1, 4.5)], .055, m['bs']); tube([(1.55, -2.1, 4.45), (1.3, -2.05, 4.75), (.75, -1.95, 4.72)], .028, m['bs']); lathe('kap', lambda S, T: np.stack([.75 + .17 * S ** .7 * np.cos(T), -1.95 + .17 * S ** .7 * np.sin(T), 4.72 - .10 * S], -1).reshape(-1, 3), 30, 10, m['bs'], None, .004); bm = mat('lampu_j', (1, .8, .5), .3, emit=(1, .70, .34), power=26); ball((.75, -1.95, 4.60), .055, bm, None, 3); l = light('SPOT', (.75, -1.95, 4.58), 2600, (1, .70, .36), .06, target=(.1, 2.6, 0), angle=150, blend=.5, gl=False); light('AREA', (-5, -7, 7), 160, BL, 4, target=(0, 3, 1), gl=False); n = togar((.12, -1.0, 0), pi); [o.__setattr__('visible_shadow', False) for o in n.o.values()]; [h['ob'].__setattr__('visible_shadow', False) for h in n.hr]
    bh = mat('bayang', (.001, .001, .001), 1, alpha=.86, fog=False); G = Begu((-.05, D - .035, 0), pi, bh, .003); G.tb = 1.5; G.o.visible_shadow = False; N = 24; lt = mesh('bayang_t', np.zeros((4 * N, 3)), [(b * 2 * N + i * 2, b * 2 * N + i * 2 + 1, b * 2 * N + i * 2 + 3, b * 2 * N + i * 2 + 2) for b in (0, 1) for i in range(N - 1)], bh, None, False); lt['tempel'] = 1; lt.visible_shadow = False; K = Kabut(12, (-5, 5, 1, 4.2, .05, .5), (.7, 1.4), .03, 11); c = Cam(26)
    def u(t, d):
        ts = (J('bayangan') or 6) - .3; j = .55 * min(t, ts) ; y = -1.35 + j * .52; n.r.location.y = y
        if t < ts: n.langkah(j * .52, 0, .7)
        else: n.diam(t * .3); n.napak()
        q = ease((t - ts - .4) / max(3, d - ts - 1.6)); n.kepala(x=-20 * ease((t - ts - .3) / 1.2)); n.rambut(t, .05); G.up(2.7 + .3 * sin(t * .3) * (1 - q) + 3.0 * q, t, .7); v = kedip(t, 9, .06); l.data.energy = 2600 * v; terang(bm, 26 * v); u_ = np.linspace(0, 1, N); V = np.zeros((2, N, 2, 3)); w = (G.o.dimensions.x and (((2.7 + 3 * q) / 3) ** .32))
        for b, a in enumerate((-1, 1)): cx = .12 + a * .085 + u_ * ((-.05 + a * .10 * w) - (.12 + a * .085)); r = .045 + u_ * (.050 * w - .045) + .012 * np.sin(u_ * pi); V[b, :, 0, 0] = cx - r; V[b, :, 1, 0] = cx + r; V[b, :, :, 1] = (y + .05 + u_ * (D - .03 - y - .05))[:, None]; V[b, :, :, 2] = .006
        lt.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); lt.data.update(); K.update(t); a, b = shake(t, .007); f = ease(t / d); c.at((-1.55 + .45 * f + a, -4.75 + .25 * f, 1.60 + b), (-.02, 3.0, 2.10 + .55 * q))
    return u
try: KATA = json.load(open(os.path.join(B, 'begu', 'kata.json')))
except Exception: KATA = {}
def J(k):
    f = sys._getframe(1).f_code; s = [n for n, g in SHOTS.items() if any(c is f for c in g.__code__.co_consts)]; return KATA.get(s[0] if s else '', {}).get(k, 0)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f)}
