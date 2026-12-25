"""Suara dari Sumur Tua: pemuda di kontrakan baru, sumur di belakang dapur. Halaman: sumur di (0,0); tembok rumah y=HY; dapur di y<HY."""
import os, sys, math, random
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B)
import kit, bpy, numpy as np
from kit import *; from alat import *; from manusia import Manusia
from mathutils import Vector, Matrix
TB = os.path.join(B, 'sumur', 'tokoh.blend'); sin, cos, pi = math.sin, math.cos, math.pi
BL = (.36, .52, 1); WR = (1, .60, .26); PT = (1, .90, .74); HY = -4.2; RI, RO, HT = .55, .77, .80
def suasana(k=.040):
    kit.FOG.update(color=(.007, .011, .022), k=k); bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.0045, .0080, .019, 1)
def bahan():
    return dict(bt=mat('batu', (.17, .165, .15), .75, color2=(.045, .070, .030), nscale=5, bump=.6, bscale=26, coat=.12), ky=mat('kayu_tua', (.20, .13, .075), .75, color2=(.075, .050, .032), nscale=6, stretch=(1, 6, 6), bump=.5, bscale=34), kp=mat('kayu_pintu', (.10, .19, .22), .6, color2=(.055, .10, .115), nscale=4, stretch=(5, 5, 1), bump=.3, bscale=30), tb=mat('tembok_l', (.40, .33, .24), .9, color2=(.20, .165, .12), nscale=1.8, bump=.3, bscale=22, moss=True), td=mat('tembok_d', (.46, .38, .27), .85, color2=(.31, .25, .17), nscale=1.6, bump=.2, bscale=20), kt=mat('karat', (.21, .095, .045), .65, color2=(.07, .045, .035), nscale=24, bump=.5, bscale=90), tl=mat('tali_r', (.33, .25, .145), .9, color2=(.18, .13, .075), nscale=60, bump=.8, bscale=240), hp=mat('hp_hitam', (.012, .012, .014), .25, coat=.5), kr=mat('krom', (.42, .42, .42), .25, metal=1), tn=mat('tanah', (.075, .058, .040), .85, color2=(.030, .034, .018), nscale=2.4, bump=.7, bscale=9), ub=mat('ubin_dpr', (.23, .115, .070), .35, color2=(.14, .070, .045), nscale=3, bump=.08, coat=.2))
# ---------- sumur
def dinding_batu(R, z0, z1, luar, m, U=260, tinggi=.17):
    """Dinding bundar dari batu kali: tiap batu menonjol, celah masuk."""
    g = np.random.default_rng(5); K = max(8, int((z1 - z0) / .024)); th = np.linspace(0, 2 * pi, U, endpoint=False); zz = np.linspace(z0, z1, K); V = []; F = []
    nb = int(2 * pi * R / .27)
    for z in zz:
        b = int((z - z0) / tinggi); f = ((z - z0) / tinggi) % 1; q = np.random.default_rng(100 + b); of = q.uniform(0, 1); c = (th / (2 * pi) * nb + of); i = np.floor(c).astype(int) % nb; u = c % 1; h = q.uniform(.45, 1, nb)[i]; d = (np.clip(np.minimum(u, 1 - u) / .20, 0, 1) * np.clip(min(f, 1 - f) / .24, 0, 1)) ** .5; r = R + (1 if luar else -1) * (.040 * h * d - .020) + .004 * np.sin(th * 31 + z * 50); V += [(a, b2, z) for a, b2 in zip(r * np.cos(th), r * np.sin(th))]
    for k in range(K - 1):
        for i in range(U): a, b = k * U + i, k * U + (i + 1) % U; F.append((a, b, b + U, a + U) if luar else (b, a, a + U, b + U))
    return mesh('dinding_sumur', V, F, m)
class Air:
    """Permukaan air dengan riak: update(t, [(x, y, mulai, kuat)])."""
    def __init__(s, R, loc, warna=(.004, .007, .010), N=70):
        a = np.linspace(-1, 1, N); X, Y = np.meshgrid(a, a, indexing='ij'); r = np.maximum(np.abs(X), np.abs(Y)); q = np.hypot(X, Y) + 1e-9; s.X, s.Y = X * r / q * R, Y * r / q * R; s.N = N; s.o = mesh('air', np.stack([s.X, s.Y, 0 * X], -1).reshape(-1, 3), [(i * N + j, (i + 1) * N + j, (i + 1) * N + j + 1, i * N + j + 1) for i in range(N - 1) for j in range(N - 1)], mat('air', warna, .035, coat=1)); s.o.location = loc; s.o['tempel'] = 1
    def update(s, t, riak=(), tenang=.0006):
        z = tenang * (np.sin(s.X * 23 + t * 2) + np.sin(s.Y * 19 - t * 1.7))
        for x, y, m, k in riak:
            u = t - m
            if u > 0: d = np.hypot(s.X - x, s.Y - y); z = z + k * np.sin(d * 70 - u * 15) * np.exp(-d * 3.2 - u * .8) * np.clip((u * .42 - d) / .05, 0, 1)
        s.o.data.vertices.foreach_set('co', np.stack([s.X, s.Y, z], -1).astype(np.float32).ravel()); s.o.data.update()
class Sumur:
    """papan='tutup' (tertutup miring) | 'separuh' (dua papan di sisi depan). Tali kanan (x=.07) turun ke dalam."""
    def __init__(s, papan='separuh', air=-2.6, ember=None, gembok=True):
        m = bahan(); dinding_batu(RO, -.05, HT - .02, True, m['bt']); dinding_batu(RI, air - .3, HT - .02, False, m['bt'], 200); g = np.random.default_rng(8); n = 15; s.cincin = []
        for i in range(n):   # batu bibir
            a = 2 * pi * (i + .5) / n; o = box(((RO + RI) / 2 * cos(a), (RO + RI) / 2 * sin(a), HT - .055), (RO - RI + .05 + g.uniform(0, .015), 2 * pi * .68 / n * .97, .11), m['bt'], bevel=.030, seg=4, rot=(0, 0, a)); s.cincin.append(o)
        s.air = Air(RI + .02, (0, 0, air)) if air else None
        for q in (-1, 1): box((q * .95, 0, 1.10), (.09, .09, 2.24), m['ky'], bevel=.012)
        box((0, 0, 2.20), (2.16, .10, .10), m['ky'], bevel=.012); [box((q * .80, 0, 2.02), (.05, .05, .42), m['ky'], rot=(0, -q * .8, 0), bevel=.006) for q in (-1, 1)]
        # katrol
        s.k = empty('katrol', (0, 0, 1.98)); s.k['tempel'] = 1; torus(.070, .011, m['kt'], s.k, (0, -.012, 0), 'Y', 40, 10); torus(.070, .011, m['kt'], s.k, (0, .012, 0), 'Y', 40, 10); torus(.052, .012, m['kt'], s.k, (0, 0, 0), 'Y', 40, 10); [tube([(-.055 * cos(a), 0, -.055 * sin(a)), (.055 * cos(a), 0, .055 * sin(a))], .007, m['kt'], s.k) for a in (0, pi / 3, 2 * pi / 3)]; tube([(0, -.04, 1.98), (0, .04, 1.98)], .010, m['kt']); [box((0, q * .036, 2.065), (.030, .007, .20), m['kt'], bevel=.002) for q in (-1, 1)]
        c = m['tl']; tube([(.066 * cos(a), 0, 1.98 + .066 * sin(a)) for a in np.linspace(0, pi, 14)], .0105, c); s.kiri = tube([(-.066, 0, 1.98), (-.20, -.015, 1.75), (-.905, -.055, 1.12)], .0105, c); torus(.066, .012, c, None, (-.95, 0, 1.11), 'Z', 40, 10, 1); torus(.067, .012, c, None, (-.95, 0, 1.135), 'Z', 40, 10, 1)
        s.z0 = -2.3; U = 60; s.zt = np.linspace(0, 1, U); s.tali = tube([(0, 0, -i * .07) for i in range(U)], .0105, c); s.tali.data.splines[0].order_u = 3; s.tali.location = (.066, 0, 1.98); s.ember = None
        if ember is not None: s.ember = s.buat_ember(m)
        s.papan = empty('papan', (0, 0, 0)); T = HT + .020
        if papan == 'tutup': L = [(-.52, .02, .24), (-.255, -.03, .25), (.27, .035, .25), (.53, -.025, .22)]
        else: L = [(-.60, .03, .22), (-.355, -.035, .22)]
        for i, (y, rz, w) in enumerate(L): box((.02 * (-1) ** i, y, T), (1.52 - .07 * i, w, .030), m['ky'], s.papan, .006, (0, 0, rz * .6))
        if papan == 'tutup': box((.42, 0, T + .031), (.09, 1.22, .024), m['ky'], s.papan, .005, (0, 0, .05))
        if gembok: s.gembok = G = empty('gembok', (.50, -.93, 0))
        s.atur(0, ember if ember is not None else -1.9)
    def buat_ember(s, m):
        e = empty('ember', (.066, 0, 1)); lathe('ember_b', lambda S, T: np.stack([(.105 + .035 * S) * np.cos(T), (.105 + .035 * S) * np.sin(T), -.44 + .25 * S], -1).reshape(-1, 3), 40, 6, m['ky'], e, .012); lathe('ember_a', lambda S, T: np.stack([.11 * S * np.cos(T), .11 * S * np.sin(T), -.435 + 0 * S], -1).reshape(-1, 3), 40, 3, m['ky'], e, .006); [torus(r, .006, m['kt'], e, (0, 0, z), 'Z', 48, 8, 1.6) for r, z in ((.121, -.38), (.143, -.23))]; tube([(-.143, 0, -.20), (-.13, 0, -.07), (0, 0, 0), (.13, 0, -.07), (.143, 0, -.20)], .006, m['kt'], e); return e
    def atur(s, ayun=0, bawah=-1.9, getar=0, t=0):
        """ayun rad, bawah = z ujung tali, getar = getaran tali tegang (m)."""
        L = 1.98 - bawah; u = s.zt; x = ayun * L * u ** 1.2; g = getar * np.sin(u * pi * 3) * sin(t * 75) + getar * .6 * np.sin(u * pi * 5) * sin(t * 113); P = s.tali.data.splines[0].points
        for i in range(len(u)): P[i].co = (x[i] + g[i], 0, -L * u[i], 1)
        if s.ember: s.ember.location = (.066 + x[-1], 0, bawah); s.ember.rotation_euler = (0, -ayun * 1.2, 0)
def gembok(loc, rz=0):
    m = bahan(); e = empty('gembok', loc); e.rotation_euler = (0, 0, rz); box((0, 0, .013), (.075, .062, .026), m['kt'], e, .007, seg=3); ball((0, -.012, .027), (.008, .008, .003), m['hp'], e, 2); tube([(-.024, .028, .013), (-.024, .066, .013), (-.012, .088, .014), (.012, .088, .016), (.024, .066, .018), (.030, .045, .020)], .0058, m['kr'], e); return e
# ---------- halaman
class Halaman:
    def __init__(s, rumput=9000, pintu=0, kaca=True, dapur=False, lampu=1):
        m = bahan(); g = np.random.default_rng(3); n = 60; a = np.linspace(-6, 6, n); b = np.linspace(HY + .02, 6.5, n); X, Y = np.meshgrid(a, b, indexing='ij'); r = np.hypot(X, Y); Z = (.03 * np.sin(X * 1.7) * np.sin(Y * 1.3 + 1) + .012 * np.sin(X * 5 + Y * 3)) * np.clip((r - 1.0) / .8, 0, 1) * np.clip((np.abs(X) - .5) / .5, .0, 1) - .030; dl = r < .66; q_ = np.where(dl, .66 / np.maximum(r, 1e-3), 1); X, Y = X * q_, Y * q_; dl = dl.ravel(); mesh('lantai_tanah', np.stack([X, Y, Z], -1).reshape(-1, 3), [f for f in ((i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)) if not all(dl[k] for k in f)], m['tn'])
        for i in range(8): box((.05 * sin(i * 2.3), HY + .35 + i * .36, -.022), (.62 + .10 * sin(i * 5), .30, .044), m['bt'], bevel=.014, rot=(0, 0, .10 * sin(i * 3.7)), seg=3)   # jalan batu
        # rumput helai
        N = rumput; x = g.uniform(-4.4, 4.4, N * 3); y = g.uniform(HY + .1, 4.6, N * 3); k = (np.hypot(x, y) > .98) & ~((np.abs(x) < .46) & (y < -.6)); x, y = x[k][:N], y[k][:N]; N = len(x); K = 4; s.rb = np.stack([x, y, np.full(N, -.035)], 1); h = g.uniform(.06, .20, N) * (1 + .8 * (np.hypot(x, y) > 2.4)); th = g.uniform(0, 2 * pi, N); s.rl = np.stack([np.cos(th) * .5, np.sin(th) * .5, np.ones(N)], 1) * h[:, None]; s.rf = x * .9 + y * .7; hc = bpy.data.hair_curves.new('rumput'); hc.add_curves([K] * N); s.ro = link(bpy.data.objects.new('rumput.helai', hc), None, mat('rumput', (.050, .085, .026), .6, color2=(.095, .095, .035), nscale=1.4)); ra = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); ra.data.foreach_set('value', np.tile(np.array([.0035, .0030, .0020, .0004]), N).astype(np.float32)); s.K = K; s.angin(0)
        # pagar bata + pohon pisang
        box((0, 4.9, 1.0), (12, .16, 2.05), m['tb'], bevel=.01); box((0, 4.9, 2.06), (12.1, .24, .07), m['bt'], bevel=.01); [box((q * 4.9, .35, 1.0), (.16, 9.1, 2.05), m['tb'], bevel=.01) for q in (-1, 1)]; s.ps = [pisang((x, y, 0), sd, h) for x, y, sd, h in ((-2.6, 3.2, 1, 2.2), (-3.3, 2.0, 2, 1.8), (2.5, 3.3, 3, 2.4), (3.3, 2.3, 4, 1.7))]
        # tembok rumah dengan lubang pintu (x ±.45) dan jendela (x .95..1.95, z 1..2)
        T = .14; yb = HY - T / 2; b = lambda x0, x1, z0, z1: box(((x0 + x1) / 2, yb, (z0 + z1) / 2), (x1 - x0, T, z1 - z0), m['tb'], bevel=0)
        b(-5, -.45, -.1, 2.9); b(.45, .95, -.1, 2.9); b(1.95, 5, -.1, 2.9); b(-.45, .45, 2.08, 2.9); b(.95, 1.95, -.1, 1.0); b(.95, 1.95, 2.0, 2.9); f = lambda c, q: box(c, q, m['kp'], bevel=.005)
        [f((q * .475, HY - .06, 1.04), (.06, .19, 2.14)) for q in (-1, 1)]; f((0, HY - .06, 2.11), (1.01, .19, .06)); [f((x, HY - .06, 1.5), (.055, .18, 1.08)) for x in (.95, 1.45, 1.95)]; [f((1.45, HY - .06, z), (1.05, .18, .055)) for z in (1.0, 2.0)]
        box((0, HY + .42, 2.86), (8, 1.25, .025), m['kt'], bevel=0, rot=(-.14, 0, 0))
        s.d = empty('daun_pintu', (-.435, HY - .178, 0)); box((.434, 0, 1.035), (.862, .038, 2.06), m['kp'], s.d, .004)
        for z in (.35, 1.05, 1.75): box((.434, -.026, z), (.80, .014, .11), m['kp'], s.d, .003)
        s.pg = empty('pegangan', (.79, 0, 1.02), s.d); [tube([(0, q * .02, .05), (0, q * .062, .045), (0, q * .062, -.045), (0, q * .02, -.05)], .008, m['kr'], s.pg) for q in (-1, 1)]; s.pintu(pintu)
        s.bl = mat('bohlam', (1, .8, .5), .3, emit=WR, power=26 * lampu); tube([(.70, HY, 2.36), (.70, HY + .16, 2.40), (.70, HY + .16, 2.32)], .009, m['hp']); ball((.70, HY + .16, 2.275), .036, s.bl, None, 3); s.lb = light('POINT', (.70, HY + .26, 2.22), 30 * lampu, WR, .05)
        if kaca: s.kaca = box((1.45, HY - .075, 1.5), (.98, .006, .98), kaca_embun(), bevel=0)
        light('AREA', (-4.6, 7.0, 7.5), 900, BL, 2.6, target=(0, -.6, .4)); light('AREA', (3.8, 3.0, 4.0), 85, BL, 1.5, target=(0, -1, .6), gl=False)
        if dapur: Dapur()
        else: box((.8, HY - 1.6, 1.4), (3.4, .05, 2.8), mat('dapur_terang', (.5, .35, .2), .8, emit=(1, .62, .28), power=.20), bevel=0); light('AREA', (1.45, HY - .30, 1.55), 26, WR, .8, target=(1.3, 0, 0), gl=False)
    def pintu(s, q): s.d.rotation_euler.z = -math.radians(93) * q
    def angin(s, t):
        u = np.linspace(0, 1, s.K)[None, :, None]; P = s.rb[:, None] + s.rl[:, None] * u; w = (.018 + .022 * np.sin(t * .8 + s.rf * .6)) * np.sin(t * 2.3 + s.rf * 2); P[..., 0] += w[:, None] * u[..., 0] ** 2 * 1.4; P[..., 1] += .5 * w[:, None] * u[..., 0] ** 2; at = s.ro.data.attributes['position']; at.data.foreach_set('vector', P.astype(np.float32).ravel()); s.ro.data.update_tag()
        for i, e in enumerate(getattr(s, 'ps', ())): e.rotation_euler = (.012 * sin(t * 1.1 + i), .018 * sin(t * .9 + i * 2), 0)
def pisang(loc, seed, h):
    m = mat('daun_pisang', (.040, .095, .030), .45, color2=(.075, .095, .030), nscale=2, bump=.3, bscale=30, coat=.2); e = empty('pisang', loc); e['tempel'] = 1; g = random.Random(seed); tube([(0, 0, -.1), (.03, .02, h * .5), (0, 0, h)], .085, mat('batang_p', (.10, .105, .050), .7, color2=(.05, .04, .025), nscale=5, bump=.4), e, 12, [1.2, 1, .6]); V, F = [], []
    for i in range(8):
        a = i * 2.4 + g.random(); L = g.uniform(1.1, 1.6); N = 12; o = len(V)
        for j in range(N):
            u = j / (N - 1); r = L * (u * .85); z = h + L * (.75 * u - 1.05 * u * u); w = .17 * sin(pi * min(1, u * .93 + .06)) ** .6 * (1 + .10 * sin(j * 5 + i))
            for q in (-1, 0, 1): V.append((r * cos(a) - q * w * sin(a), r * sin(a) + q * w * cos(a), z + (.0 if q else -.035)))
            if j: k = o + j * 3; F += [(k - 3, k - 2, k + 1, k), (k - 2, k - 1, k + 2, k + 1)]
    mesh('daun', V, F, m, e); return e
def kaca_embun():
    if 'kaca_embun' in bpy.data.materials: return bpy.data.materials['kaca_embun']
    m = mat('kaca_embun', (.40, .44, .46), .35, fog=False); nt = m.node_tree; N = nt.nodes; L = nt.links; p = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); g = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 5; n.inputs['Detail'].default_value = 4; r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .32; r.color_ramp.elements[1].position = .72; r.color_ramp.elements[0].color = (.06, .06, .06, 1); r.color_ramp.elements[1].color = (.52, .52, .52, 1); L.new(g.outputs['Object'], n.inputs['Vector']); L.new(n.outputs[0], r.inputs[0]); L.new(r.outputs[0], p.inputs['Alpha']); return m
class Dapur:
    """Dapur kontrakan sederhana: kompor, rak, galon. Menempel di sisi dalam tembok y=HY-.14."""
    def __init__(s, terang_=1):
        m = bahan(); y1 = HY - .14; box((.7, y1 - 1.7, -.03), (4.6, 3.4, .06), m['ub'], bevel=0); [box((x, y1 - 1.7, 1.45), (.1, 3.4, 2.9), m['td'], bevel=0) for x in (-1.55, 2.95)]; box((.7, y1 - 3.45, 1.45), (4.6, .1, 2.9), m['td'], bevel=0); box((.7, y1 - 1.7, 2.93), (4.6, 3.6, .06), m['ky'], bevel=0)
        k = lambda x0, x1, z0, z1: box(((x0 + x1) / 2, y1 - .004, (z0 + z1) / 2), (x1 - x0, .008, z1 - z0), m['td'], bevel=0); k(-1.5, -.51, 0, 2.9); k(.51, .92, 0, 2.9); k(1.98, 2.9, 0, 2.9); k(-.51, .51, 2.15, 2.9); k(.92, 1.98, 0, .97); k(.92, 1.98, 2.03, 2.9)
        mj = empty('meja_dapur', (2.03, y1 - .33, 0)); box((0, 0, .78), (1.5, .55, .05), mat('keramik', (.42, .41, .37), .25, coat=.4), mj, .006); [box((x, 0, .38), (.08, .48, .75), m['td'], mj, .004) for x in (-.70, .05, .70)]
        kp = empty('kompor', (2.15, y1 - .33, .805)); box((0, 0, .055), (.62, .34, .10), m['kr'], kp, .012); [torus(.07, .008, m['hp'], kp, (q * .16, 0, .115), 'Z') for q in (-1, 1)]; lathe('panci', lambda S, T: np.stack([.16 + .10 * np.cos(T), .10 * np.sin(T), .125 + .13 * S], -1).reshape(-1, 3), 40, 6, m['kr'], kp, .004)
        r = empty('rak', (-1.32, y1 - .6, 0)); [box((0, 0, z), (.34, .80, .025), m['ky'], r, .004) for z in (.5, 1.0, 1.5)]; [box((a * .15, b * .38, .78), (.03, .03, 1.56), m['ky'], r, .003) for a in (-1, 1) for b in (-1, 1)]
        for i, (y, z, c) in enumerate(((-.25, .5125, (.35, .06, .04)), (-.02, .5125, (.40, .33, .10)), (.22, .5125, (.08, .16, .28)), (-.2, 1.0125, (.30, .30, .28)), (.12, 1.0125, (.12, .25, .12)))): ball((0, y, z + .075), (.07, .07, .075), mat(f'toples{i}', c, .3, coat=.5), r, 3)
        ball((1.0, y1 - 2.9, .24), (.16, .16, .24), mat('galon', (.10, .22, .34), .15, coat=.6), None, 3); s.b = mat('bohlam_d', (1, .8, .5), .3, emit=WR, power=24 * terang_); tube([(.6, y1 - 1.5, 2.9), (.6, y1 - 1.5, 2.50)], .005, m['hp']); ball((.6, y1 - 1.5, 2.46), .040, s.b, None, 3); s.l = light('POINT', (.6, y1 - 1.5, 2.36), 36 * terang_, (1, .74, .46), .06); s.k0 = 36 * terang_
    def nyala(s, k): s.l.data.energy = s.k0 * k; terang(s.b, 24 * k)
# ---------- tokoh
WRK = {'baju': (.24, .055, .045), 'celana': (.17, .145, .10), 'sepatu': (.05, .045, .04), 'sol': (.10, .10, .11)}
def raka(loc=(0, 0, 0), rz=0): return Manusia(TB, 'raka', loc, rz, warna=WRK)
class HP:
    """Ponsel bersenter di tangan k; sorot mengikuti arah target."""
    def __init__(s, m, k='r', kuat=120, sudut=44):
        b = bahan(); s.m, s.k = m, k; s.e = empty('hp', (0, 0, 0)); s.e['tempel'] = 1; box((0, 0, 0), (.074, .152, .009), b['hp'], s.e, .006, seg=3); s.led = mat('led', (1, 1, 1), .3, emit=PT, power=90); ball((.022, .058, -.0055), (.0052, .0052, .002), s.led, s.e, 2); mesh('layar', [(x, y, .0050) for x, y in ((-.034, -.071), (.034, -.071), (.034, .071), (-.034, .071))], [(0, 1, 2, 3)], mat('layar', (.1, .2, .3), .2, emit=(.4, .6, .9), power=.8), s.e, False); d = bpy.data.lights.new('sorot', 'SPOT'); d.energy = kuat; d.color = PT; d.spot_size = math.radians(sudut); d.spot_blend = .45; d.shadow_soft_size = .012; s.l = bpy.data.objects.new('sorot', d); bpy.context.scene.collection.objects.link(s.l); s.l.parent = s.e; s.l.location = (.022, .058, -.012); s.kuat = kuat
    def ikut(s, target, k=1):
        bpy.context.view_layer.update(); p = titik(s.m, 'middle_01_' + s.k, True); d = (Vector(target) - p).normalized(); y = Vector((0, 0, 1)) - d * d.z; y = y.normalized() if y.length > .05 else Vector((0, 1, 0)); x = y.cross(-d); s.e.matrix_world = Matrix((x, y, -d)).transposed().to_4x4(); s.e.matrix_world.translation = p + d * .014 + y * .02; s.l.data.energy = s.kuat * k
def genggam(m, k): m.jari(k, 38); [m.putar(f'thumb_{n}_{k}', 0, 0, (18 if k == 'l' else -18)) for n in ('02', '03')]
WPN = {'baju': (.15, .155, .12), 'bawahan': (.15, .155, .12)}
class Penunggu:
    """Perempuan penunggu sumur: kulit pucat berlumut, rambut basah, kuku panjang."""
    def __init__(s, loc, rz=0):
        m = s.m = Manusia(TB, 'penunggu', loc, rz, warna=WPN); m.r['tokoh'] = 1; kk = mat('kuku_p', (.050, .040, .022), .3, coat=.4); s.kuku = []; B = m.r.data.bones
        for k in 'lr':
            for j in ('thumb', 'index', 'middle', 'ring', 'pinky'):
                b = B[f'{j}_03_{k}']; a, c = b.head_local, b.tail_local; d = (c - a).normalized(); e = empty('kuku'); e['tempel'] = 1; tube([tuple(c - d * .008 + Vector((0, 0, .002))), tuple(c + d * .014 + Vector((0, 0, .001))), tuple(c + d * .034 + Vector((0, 0, -.010)))], .0050, kk, e, 8, [1, .8, .12]); s.kuku.append((b.name, e))
        k = m.o['mata'].data.materials[0]; p = next(n for n in k.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Emission Color'].default_value = (.85, .95, .80, 1); p.inputs['Emission Strength'].default_value = .42; [setattr(m.o[q], 'hide_render', True) for q in ('iris', 'pupil')]
        n = kit.mat('lumut_titik', (.05, .09, .03), .8)
    def ikut(s, t=0): bpy.context.view_layer.update(); [tempel(s.m, n, e) for n, e in s.kuku]; s.m.rambut(t, .05)
def kabut_bahan(k=.05):
    n = 'uap_s'
    if n in bpy.data.materials: return bpy.data.materials[n]
    um = bpy.data.materials.new(n); nt = um.node_tree; N = nt.nodes; L = nt.links; out = next(q for q in N if q.type == 'OUTPUT_MATERIAL'); tr = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (.42, .55, .80, 1); em.inputs[1].default_value = .34; lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; pw = N.new('ShaderNodeMath'); pw.operation = 'MULTIPLY_ADD'; pw.inputs[1].default_value = -k * 1.7; pw.inputs[2].default_value = k; pw.use_clamp = True; mx = N.new('ShaderNodeMixShader'); L.new(lw.outputs['Facing'], pw.inputs[0]); L.new(pw.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0]); return um
class Kabut:
    def __init__(s, n, k=.05, seed=2): g = random.Random(seed); s.p = []; M = kabut_bahan(k); s.p = [(ball((0, 0, -9), .1, M, None, 3), g.random(), g.uniform(0, 6.28), g.uniform(.5, 1)) for _ in range(n)]; [o.__setitem__('tempel', 1) for o, *_ in s.p]; [setattr(o, 'visible_shadow', False) for o, *_ in s.p]
    def sumur(s, t, naik=1):
        for o, f, a, q in s.p: u = (f + t * .085 * q) % 1; r = .16 + .30 * u; o.location = (r * cos(a + u * 2), r * sin(a + u * 2), -.35 + 1.75 * u * naik); w = (.12 + .26 * u) * min(1, (1 - u) * 5) * min(1, u * 6); o.scale = (w * 1.2 + 1e-4, w * 1.2 + 1e-4, w * .75 + 1e-4)
    def napas(s, t, p, arah):
        c = 2.1
        for o, f, a, q in s.p: u = ((t + f * .55) % c) / 1.25; o.hide_render = bool(u >= 1 or t < f * .5); u = min(u, 1); w = (.012 + .085 * u) * (1 - u) ** .5 + 1e-4; o.location = Vector(p) + Vector(arah) * (.04 + .30 * u ** .7) + Vector((.03 * cos(a) * u, .03 * sin(a) * u, .10 * u * u)); o.scale = (w, w, w * .8)
def isi(p, k=1, sy=1):
    e = empty('isi', p); light('AREA', (-1.0, .9 * sy, 2.2), 12 * k, BL, .5, e, target=(0, 0, 1.2), gl=False); light('AREA', (.9, 1.0 * sy, 1.8), 6 * k, WR, .5, e, target=(0, 0, 1.3), gl=False); light('AREA', (-.4, -1.0 * sy, 2.3), 12 * k, WR, .4, e, target=(0, 0, 1.4), gl=False); return e
# ---------- shot
def s01a():
    suasana(); H = Halaman(); S = Sumur('separuh', ember=1.45); c = Cam(33)
    def u(t, d):
        tj = J('jatuh'); q = max(0, t - tj); z = max(-1.9, 1.45 - 4.6 * q * q); S.atur(.055 * sin(t * 1.9) * (1 if q == 0 else math.exp(-q * 4)), z); S.k.rotation_euler.y = (1.45 - z) / .07; H.angin(t); a, b = shake(t, .006); e = ease(t / d); c.at((-1.15 + a, -3.35 + .75 * e, 1.50 + b), (.10, .3, 1.08))
    return u
def s01b():
    suasana(); H = Halaman(dapur=True, rumput=2500); n = raka((1.40, HY - .95, 0), pi); n.diam(); I = isi((1.40, HY - .95, 0), .18); light('AREA', (.6, HY + 1.5, 2.2), 5, BL, .5, target=(1.4, HY, 1.6), gl=False); c = Cam(56); g = random.Random(4); tt = mat('titik_air', (.35, .4, .45), .05, coat=1)
    for i in range(46): x, z, r = g.uniform(1.0, 1.9), g.uniform(1.06, 1.94), g.uniform(.0025, .0065); ball((x, HY - .0705, z), (r, .0022, r * 1.25), tt, None, 2)
    def u(t, d): n.diam(t); n.kepala(z=22 - 30 * ease((t - .5) / .9), x=2); n.ekspresi(takut=.5 * ease((t - .6) / .6), kedip=1 if 1.7 < t < 1.82 else 0); n.rambut(t, 0); a, b = shake(t, .004); c.at((.72 + .10 * t / d + a, HY + 2.05 - .30 * ease(t / d), 1.60 + b), (1.44, HY - .1, 1.52))
    return u
def s02a():
    suasana(); H = Halaman(rumput=13000); S = Sumur('separuh', ember=None); c = Cam(35)
    def u(t, d): H.angin(t * 1.2); S.atur(.012 * sin(t * 1.4), -1.9); a, b = shake(t, .006); q = ease(t / d); c.at((1.75 - .35 * q + a, 3.0 - .35 * q, .95 + b), (.05, -1.4, 1.02))
    return u
def genangan():
    m = bahan(); g = random.Random(6); mesh('lantai_alas', [(-3, -3, -.05), (3, -3, -.05), (3, 3, -.05), (-3, 3, -.05)], [(0, 1, 2, 3)], m['tn'], None, False)
    for i in range(-4, 5):
        for j in range(-4, 5): h = .0 if i * i + j * j < 6 else .035 * g.random() + .012; box((i * .235 + (j % 2) * .11, j * .20, -.035 + h * .5), (.225, .19, .05 + h * .4), m['bt'], bevel=.018, seg=3, rot=(g.uniform(-.03, .03), g.uniform(-.03, .03), g.uniform(-.05, .05)))
    return Air(.46, (0, 0, .004), (.012, .016, .022), 90)
def s02b():
    suasana(); A = genangan(); light('AREA', (.3, 2.6, 1.5), 13, WR, .7, target=(0, 0, 0)); light('AREA', (-1.6, 1.2, 2.0), 40, BL, .9, target=(0, 0, 0)); tt = ball((0, 0, 1), .007, mat('tetes', (.4, .45, .5), .04, coat=1), None, 3); c = Cam(62, fstop=3.5)
    def u(t, d):
        R = [(0, .02, .25, .010), (.10, -.06, 1.7, .007), (-.12, .05, 3.0, .009), (.04, .10, 4.3, .008), (-.05, -.08, 5.6, .009)]; A.update(t, R); h = [(x, y, m - t) for x, y, m, _ in R if 0 < m - t < .22]; tt.location = (h[0][0], h[0][1], 4.9 * h[0][2] ** 2 + 2.2 * h[0][2]) if h else (0, 0, -1); a, b = shake(t, .002); q = ease(t / d); c.at((.12 + a, -1.02 + .10 * q, .52 - .05 * q + b), (0, .02, .0), 1.08)
    return u
def s03a():
    suasana(); H = Halaman(lampu=.8); S = Sumur('tutup', ember=None); S.tali.hide_render = True; light('AREA', (1.2, -2.0, 2.2), 20, WR, .5, target=(0, -.2, .8), gl=False); c = Cam(42); g = [box((x, y, .848), (.05, .035, .004), mat('daun_kering', (.16, .10, .04), .8, color2=(.09, .06, .03)), None, 0, (0, .1, a)) for x, y, a in ((-.3, -.45, .5), (.12, .22, 1.9), (-.45, .5, 2.6), (.25, -.52, .9))]
    def u(t, d): H.angin(t); a, b = shake(t, .005); q = t / d; c.at((-1.30 + .75 * q + a, -1.75 - .10 * q, 1.72 + b), (0, 0, .80))
    return u
def s03b():
    suasana(); H = Halaman(lampu=.8, rumput=4000); S = Sumur('separuh', ember=None); S.papan.location.y = .06; gembok((.60, -.30, HT + .0365), .9); light('AREA', (1.1, -1.1, 1.5), 5, WR, .25, target=(.62, -.24, .8), gl=False); light('AREA', (.9, .7, 1.4), 7, BL, .4, target=(.62, -.24, .8), gl=False); c = Cam(68, fstop=4)
    def u(t, d): H.angin(t); S.atur(.01 * sin(t * 1.5), -1.9); a, b = shake(t, .002); q = ease(t / d); c.at((.96 - .06 * q + a, -.92 + .10 * q, 1.20 - .06 * q + b), (.60, -.28, .845), .80)
    return u
def s04a():
    suasana(); H = Halaman(dapur=True, rumput=5000); S = Sumur('separuh', ember=None); n = raka((.50, HY - 1.02, 0), pi); n.diam(); h = HP(n, 'r', 60, 40); bpy.context.view_layer.update(); Vh = raih(n, 'r', (.36, HY - .66, 1.18), 'middle_01', awal=(-35, 0, -55, 0)); D = [4, n.ln, 14, 6]; W = []
    for q in (0, .22, .42): H.pintu(q); bpy.context.view_layer.update(); p = H.pg.matrix_world @ Vector((0, -.080, 0)); W.append(raih(n, 'l', p, 'index_02', awal=(-50, 0, -30, 0)))
    c = Cam(27)
    def u(t, d):
        q = ease((t - 1.0) / 2.4); b_ = q * 1.0; H.pintu(b_); z = min(b_, .42) / .42 * 2; i = min(1, int(z)); V = campur(W[i], W[i + 1], z - i); V = campur(V, D, ease((b_ - .42) / .30)); V = campur(D, V, ease((t - .1) / .7)); n.diam(t); pasang(n, 'l', V); n.jari('l', 30); pasang(n, 'r', Vh); genggam(n, 'r'); n.putar('spine_03', 3, 0, 3 * sin(t)); n.kepala(z=10 * (1 - q) + 6, x=4); h.ikut((-.25 - .15 * sin(t * .9), HY + .2 + 2.6 * q, .5 - .3 * q)); n.rambut(t, .1); H.angin(t); a, b = shake(t, .008); c.at((1.02 + a, HY - 2.35 + .25 * t / d, 1.66 + b), (.02, HY + .6, 1.16))
    return u
def s04b():
    suasana(); H = Halaman(pintu=1, dapur=True, rumput=9000); n = raka((0, HY + .5, 0), pi); h = HP(n, 'r', 150, 46); n.diam(); bpy.context.view_layer.update(); V = raih(n, 'r', (-.24, HY + .92, 1.14), 'middle_01', awal=(-35, 0, -55, 0)); I = isi((0, 0, 0), .45); K = Kabut(14, .12); c = Cam(38)
    def u(t, d):
        v = .42; j = v * min(t, 4.6); w = n.r.location; w.y = HY + .45 + j; I.location.y = w.y
        if t < 4.6: n.langkah(j * 1.35, 0, .6)
        else: n.diam(t)
        w.y = HY + .45 + j; pasang(n, 'r', V); genggam(n, 'r'); n.kepala(z=14 * sin(t * .8), x=6); n.ekspresi(takut=.45, bicara=.25 * (sin(t * 3) > .3)); h.ikut((.25 * sin(t * 1.1), w.y + 2.6, .1)); n.rambut(t, .3); H.angin(t * 1.2); bpy.context.view_layer.update(); p = titik(n, 'head', False) + Vector((0, .15, .0)); K.napas(t, p, (-.15, 1, -.30)); a, b = shake(t, .010); c.at((.42 + a, w.y + 2.45, 1.32 + b), (.02, w.y, 1.18))
    return u
def di_tepi(kuat=120, y=-1.17, maju=14, sudut=32):
    """Raka berdiri di depan sumur menghadap +Y, senter ke dalam lubang."""
    n = raka((0, y, 0), pi); n.diam(); n.putar('spine_01', maju); n.putar('spine_03', maju * .5); h = HP(n, 'r', kuat, sudut); bpy.context.view_layer.update(); V = raih(n, 'r', (.13, -.52, 1.26), 'middle_01', awal=(-45, 0, -40, 0)); return n, h, V
def pose_tepi(n, h, V, t, target, maju=14, k=1, gemetar=0):
    n.diam(t); n.putar('spine_01', maju + .8 * sin(t * 1.3)); n.putar('spine_03', maju * .5); g = gemetar; pasang(n, 'r', [V[0] + g * noise1(t * 11, 3), V[1] + g * noise1(t * 13, 4), V[2] + g * noise1(t * 12, 5), V[3]]); genggam(n, 'r'); h.ikut(target, k)
def s05a():
    suasana(); H = Halaman(pintu=1, rumput=8000); S = Sumur('separuh', ember=None); n, h, V = di_tepi(170); I = isi((0, -1.17, 0), .5); light('AREA', (0, .2, .2), 5, PT, .5, target=(0, -1.2, 1.6), gl=False); c = Cam(33)
    def u(t, d): pose_tepi(n, h, V, t, (.04 + .05 * sin(t * 1.2), .46, .10)); n.kepala(z=5 * sin(t * .9), x=26); n.ekspresi(takut=.35, kedip=1 if 2 < t < 2.12 else 0); n.rambut(t, .2); H.angin(t); S.atur(.006 * sin(t * 1.4), -1.9); a, b = shake(t, .006); q = ease(t / d); c.at((-.55 + a, 1.30 - .22 * q, 2.34 - .06 * q + b), (.04, -.62, .92))
    return u
def lubang(air=-1.55, papan=True):
    """Bagian dalam sumur saja, untuk kamera di dalam/di atas lubang."""
    S = Sumur('separuh', air=air, ember=None); S.papan.hide_render = not papan
    for o in S.papan.children: o.hide_render = not papan
    return S
def s05b():
    suasana(.02); S = lubang(-1.55, False); light('SPOT', (.10, -.35, 1.3), 95, PT, .02, target=(.05, .10, -1.55), angle=34, blend=.5); light('AREA', (0, .3, 1.6), 8, BL, .5, target=(0, 0, -1.5), gl=False); c = Cam(44)
    def u(t, d):
        tn = J('mendadak') or 3.4; S.air.update(t, [(.1, .1, -.6, .020), (-.15, -.05, .3, .016), (.12, -.15, 1.2, .016), (0, .12, 2.1, .014)] if t < tn else ()); A = S.air
        if t < tn: A.update(t, [(x, y, m, k * (1 - ease((t - tn + .5) / .5))) for x, y, m, k in ((.1, .1, -.6, .020), (-.15, -.05, .3, .016), (.12, -.15, 1.2, .016), (0, .12, 2.1, .014))])
        else: A.update(t, (), .0001)
        S.atur(0, -1.75); a, b = shake(t, .003); q = ease(t / d); c.at((-.06 + a, -.26, .42 - .55 * q + b), (.03, .04, -1.55))
    return u
def s06a():
    suasana(); H = Halaman(pintu=1, rumput=7000); S = Sumur('separuh', ember=None); n, h, V = di_tepi(110); I = isi((0, -1.17, 0), .55); K = Kabut(26, .085); c = Cam(36)
    def u(t, d): q = ease((t - .9) / 1.2); pose_tepi(n, h, V, t, (.04 + .04 * sin(t), .46, .10), 14 - 8 * q); n.kepala(z=-6 + 8 * q, x=24 - 6 * q); n.ekspresi(takut=.4 + .4 * q, kaget=.35 * q); n.rambut(t, .2); H.angin(t); S.atur(.006 * sin(t * 1.4), -1.9); K.sumur(t + 3); a, b = shake(t, .006); c.at((.95 + a, 1.22 - .15 * t / d, 2.0 + b), (.02, -.50, 1.0))
    return u
def s06b():
    suasana(); H = Halaman(pintu=1, rumput=4000); S = Sumur('separuh', ember=None); n, h, V = di_tepi(45, maju=20); I = isi((0, -1.17, 0), .6); K = Kabut(16, .06, 5); light('AREA', (.1, -.2, .7), 3.2, BL, .3, target=(0, -1.0, 1.5), gl=False); c = Cam(50)
    def u(t, d): pose_tepi(n, h, V, t, (.04 + .06 * sin(t * 1.3), .46, .10), 20, 1, 5); n.kepala(z=4 * sin(t * 1.1), x=16); n.ekspresi(takut=.85, kaget=.25 + .1 * sin(t * 5), kedip=1 if 1.6 < t < 1.72 else 0); n.rambut(t, .15); H.angin(t); K.sumur(t + 2); a, b = shake(t, .006); q = ease(t / d); c.at((-.46 + a, .42 - .12 * q, 1.20 + b), (.03, -.90, 1.40))
    return u
def s07a():
    suasana(); H = Halaman(pintu=1, rumput=8000); S = Sumur('separuh', ember=None); Y = -1.20; M = 24; n = raka((0, Y, 0), pi); n.diam(); n.putar('spine_01', M); n.putar('spine_03', M * .5); [n.jari(k, 10) for k in 'lr']; bpy.context.view_layer.update(); W = {}
    for k, x in (('l', -.24), ('r', .24)): W[k] = [raih(n, k, (x, y, HT + .052), 'middle_02', awal=(-50, 0, -20, 0)) for y in (-.655, -.655)]
    h = empty('hp2', (.40, -.99, 0)); I = isi((0, Y, 0), .6); light('SPOT', (.45, -1.0, 1.55), 60, PT, .03, target=(0, .15, -.4), angle=60, blend=.6); c = Cam(36)
    def u(t, d):
        q = ease((t - 1.1) / 1.7) * .9 + .1 * ease((t - 3.0) / .5); n.diam(t); n.r.location.y = Y - .30 * q; I.location.y = Y - .30 * q; n.putar('spine_01', M); n.putar('spine_03', M * .5); [pasang(n, k, campur(W[k][0], W[k][1], q)) for k in 'lr']; [n.jari(k, 10) for k in 'lr']; n.kepala(x=16, z=5 * sin(t)); n.ekspresi(takut=.4, jijik=.25 * (0 < q < 1)); S.papan.location.y = -.30 * q; n.rambut(t, .2); H.angin(t); S.atur(.02 * sin(t * 1.6), -1.9); a, b = shake(t, .007); c.at((1.25 + a, 1.15 - .15 * t / d, 1.95 + b), (.0, -.62, .92))
    return u
def s07b():
    suasana(); H = Halaman(pintu=1, rumput=5000); S = Sumur('separuh', ember=None); S.papan.location.y = -.30; light('AREA', (.9, -1.3, 1.9), 11, PT, .3, target=(0, 0, 1.8), gl=False); light('AREA', (-.9, .9, 2.4), 12, BL, .4, target=(0, 0, 1.9), gl=False); c = Cam(46)
    def u(t, d):
        k = J('justru') or 2.6; q = max(0, t - k); S.k.rotation_euler.y = -(.5 * t + (4.5 * min(q, .35) + 1.1 * q)); S.atur(.030 * sin(t * 2.1) * (1 - ease(q / .15)), -1.9, .0075 * ease(q / .12) * (1 + .4 * sin(t * 3)), t); a, b = shake(t, .004 + .006 * (0 < q < .5)); e = ease(t / d); z = 1.98 - .55 * ease((t - k - 1.8) / 2.2); c.at((.62 + a, -1.25 + .1 * e, z + .02 + b), (.02, 0, z - .10))
    return u
def panjat(p, zr, kontak):
    """Dua pose lengan (tangan bergantian) relatif terhadap badan pada tinggi zr."""
    p.m.r.location.z = zr; bpy.context.view_layer.update(); return [{k: raih(p.m, k, (x, -RI + .035, zr + z), 'middle_02', awal=(-120, 0, -30, 0)) for k, x, z in (('l', .20, a), ('r', -.20, b))} for a, b in kontak]
def s08a():
    suasana(.03); S = lubang(-2.6, False); S.tali.location = (.27, .36, 1.98); p = Penunggu((0, .10, -2.45), 0); m = p.m; m.putar('spine_01', 4); W = panjat(p, -2.45, ((1.52, 1.26), (1.26, 1.52))); h = light('SPOT', (.12, -.30, 1.35), 70, PT, .02, target=(0, -.15, -1.0), angle=40, blend=.55); light('AREA', (.1, .3, .9), 5, BL, .4, target=(0, 0, -1), gl=False); c = Cam(27)
    def u(t, d):
        w = 5.7 * t / d; i = int(w); f = ease((w - i) / .55); q = f if i % 2 == 0 else 1 - f; z = -2.45 + .17 * (i + f); m.r.location.z = z; m.r.rotation_euler = (0, .05 * sin(w * pi), 0); [pasang(m, k, campur(W[0][k], W[1][k], q)) for k in 'lr']; [m.jari(k, 30) for k in 'lr']; m.kepala(x=-38 * ease((t - d * .42) / 1.2) + 14, z=6 * sin(t * 1.7)); m.ekspresi(teriak=.6 * ease((t - d * .55) / .8), marah=.6); [m.putar('thigh_' + k, -20 - 14 * sin(w * pi + g), 0, 4 * g2) for k, g, g2 in (('l', 0, 1), ('r', pi, -1))]; [m.putar('calf_' + k, 40) for k in 'lr']; p.ikut(t); S.atur(0, -2.2, .003, t); h.location.x = .12 + .02 * noise1(t * 6, 2); a, b = shake(t, .010); c.at((.03 + a, -.27, .74 + b), (.0, -.12, -1.1))
    return u
def s08b():
    suasana(.03); H = Halaman(pintu=1, rumput=2500, lampu=.6); S = Sumur('separuh', ember=None); S.papan.location = (0, .0, 0); [setattr(o, 'hide_render', True) for o in S.papan.children]; S.tali.location = (.27, .36, 1.98); Z0, Z1 = -.68, -.51; p = Penunggu((0, -.06, Z0), 0); m = p.m; m.r.location.z = Z0; bpy.context.view_layer.update(); T = {k: ((x, -.56, HT + .045), (x * .95, -.63, HT + .045)) for k, x in (('l', .19), ('r', -.19))}; W = {k: [raih(m, k, T[k][0], 'middle_02', awal=(-125, 0, -30, 0))] for k in 'lr'}; 
    for q in (.25, .5, .75, 1):   # pose antara, supaya lengan selalu lewat di atas bibir sumur
        m.r.location.z = Z0 + (Z1 - Z0) * q; bpy.context.view_layer.update()
        for k in 'lr': a_, b_ = T[k]; W[k].append(raih(m, k, (a_[0] + (b_[0] - a_[0]) * q, a_[1] + (b_[1] - a_[1]) * q, a_[2] + .015 * sin(pi * q)), 'middle_02', awal=W[k][-1]))
    h = light('SPOT', (.16, -1.0, 1.75), 26, PT, .02, target=(0, -.42, .78), angle=44, blend=.6); light('AREA', (-.7, .7, 1.7), 9, BL, .4, target=(0, -.4, .8), gl=False); c = Cam(56)
    def u(t, d):
        q = ease((t - 1.5) / max(1.5, d - 2.6)); m.r.location.z = Z0 + (Z1 - Z0) * q; i_ = min(3, int(q * 4)); [pasang(m, k, campur(W[k][i_], W[k][i_ + 1], q * 4 - i_)) for k in 'lr']
        for k, f in (('l', 0), ('r', 1.7)):
            for i, j in enumerate(('index', 'middle', 'ring', 'pinky')): g = 6 * max(0, sin(t * 5.5 - i * .8 + f)) * (t < d - 1.2); m.putar(f'{j}_01_{k}', -14 - g * 2.2); m.putar(f'{j}_02_{k}', 20 + g * 2); m.putar(f'{j}_03_{k}', 16)
        m.kepala(x=14 - 40 * ease((t - 2.4) / 1.6), z=5 * sin(t * 1.4)); m.ekspresi(teriak=.85 * ease((t - d + 1.4) / .5), marah=.6); p.ikut(t); S.atur(0, -1.9); h.location.x = .16 + .03 * noise1(t * 7, 2); a, b = shake(t, .008); e = ease(t / d); c.at((-.05 + a, -1.55 - .12 * q, 1.40 - .10 * q + b), (0, -.46, .81 + .12 * q))
    return u
def s09a():
    suasana(); H = Halaman(pintu=1, dapur=True, rumput=4000); n = raka((0, HY + 1.7, 0), 0); I = isi((0, 0, 0), .35, -1); c = Cam(26); n.diam(); n.r.location = (.86, HY - .84, n.z); n.r.rotation_euler.z = pi * .80; H.pintu(.35); bpy.context.view_layer.update(); W = {k: raih(n, k, (x, HY - .20 - .30, 1.18), 'middle_02', awal=(-60, 0, -20, 0)) for k, x in (('l', .36),)}; D = [4, n.ln, 14, 6]
    def u(t, d):
        tb = J('membanting') or 2.6; T0 = max(.2, tb - 1.55); s = max(0, t - T0); L = 2.75; j = min(L, 2.35 * s); f = j / L; y = HY + 1.7 - j; x = .03 + .83 * ease((f - .72) / .28); q = ease((s - 1.10) / .40); n.r.location = (x, max(y, HY - .84) if f > .9 else y, n.z)
        if f < 1: n.langkah(j, .9); ph = j / (2.14 * n.S) * 2 * pi; [(n.putar('upperarm_' + k, 4 + 34 * sin(ph + i * pi), (n.ln + 9) * g1), n.putar('lowerarm_' + k, -62, 2 * g1)) for i, (k, g1) in enumerate((('l', 1), ('r', -1)))]; n.r.rotation_euler.z = .35 * ease((f - .4) / .5)
        else: n.diam(t)
        if f >= 1: n.r.rotation_euler.z = .35 + (pi * .80 - .35) * q
        n.r.location.x = x; n.r.location.y = max(y, HY - .84 - .0) if y < HY - .84 else y; g = ease((t - tb - .02) / .20); H.pintu(1 - g + .02 * math.exp(-(t - tb) * 6) * abs(sin((t - tb) * 30)) * (t > tb + .2)); r = ease((t - tb + .10) / .16) * (1 - ease((t - tb - .55) / .5)); pasang(n, 'l', campur(D, W['l'], r)) if f >= 1 else None; n.kepala(x=4, z=0); n.ekspresi(teriak=.5 * (t < tb), takut=.8, kaget=.3); n.rambut(t, .6); I.location = (n.r.location.x, n.r.location.y, 0); H.angin(t); a, b = shake(t, .010 + .03 * math.exp(-max(0, t - tb - .15) * 7) * (t > tb + .15)); c.at((.46 + a, HY - 3.15, 1.52 + b), (.22, HY, 1.16))
    return u
class Grendel:
    def __init__(s, H): b = bahan(); e = s.e = empty('grendel', (0, 0, 0), H.d); e['tempel'] = 1; [box((x, -.0395, 1.22), (.020, .022, .036), b['kt'], e, .003) for x in (.60, .70, .80)]; s.b = empty('batang', (0, 0, 0), e); tube([(.58, -.047, 1.22), (.86, -.047, 1.22)], .0085, b['kr'], s.b); tube([(.65, -.047, 1.22), (.65, -.094, 1.222)], .0070, b['kr'], s.b); ball((.65, -.098, 1.222), .012, b['kr'], s.b, 3); box((.913, -.047, 1.22), (.030, .028, .05), b['kt'], e, .003)
    def geser(s, q): s.b.location.x = -.055 + .085 * q
def s09b():
    suasana(); H = Halaman(pintu=0, dapur=True, rumput=300); G = Grendel(H); n = raka((.62, HY - .84, 0), pi); n.diam(); G.geser(0); bpy.context.view_layer.update(); p = lambda q: (-.435 + .65 - .055 + .085 * q, HY - .178 - .128, 1.222); W = [raih(n, 'l', p(q), 'index_03', awal=(-60, 0, -40, 0)) for q in (0, 1)]; light('AREA', (-.3, HY - .9, 1.8), 6, WR, .3, target=(.25, HY - .1, 1.2), gl=False); c = Cam(60, fstop=5)
    def u(t, d): q = ease((t - .75) / .18); z = 1 - ease((t - .0) / .4); g = 1.6 * (1 - .5 * q); V = campur(W[0], W[1], q); n.diam(t); pasang(n, 'l', [V[0] + g * noise1(t * 12, 1) + 10 * z, V[1], V[2] + g * noise1(t * 13, 2) + 12 * z, V[3]]); [n.putar(f'{j}_{b}_l', a) for j in ('middle', 'ring', 'pinky') for b, a in (('01', 40), ('02', 50), ('03', 30))]; [n.putar(f'index_{b}_l', 6) for b in ('01', '02', '03')]; G.geser(q); H.pintu(.004 * math.exp(-t * 2) * abs(sin(t * 20))); n.rambut(t, 0); a, b_ = shake(t, .005); c.at((-.28 + a, HY - 1.02, 1.40 + b_), (.27, HY - .12, 1.215), 1.05)
    return u
def s09c():
    suasana(); H = Halaman(pintu=0, dapur=True, rumput=300); G = Grendel(H); G.geser(1); n = raka((.73, HY - .335, 0), .0); n.diam(); I = isi((.73, HY - .3, 0), .45, -1); c = Cam(46)
    def u(t, d): n.diam(t); n.putar('spine_03', -2.5 * abs(sin(t * 3.2))); n.putar('spine_01', -1); n.kepala(z=-38 * ease((t - 1.1) / .7) + 8, x=-3); n.ekspresi(takut=.9, kaget=.25 * (t < 1), kedip=1 if .7 < t < .82 or 2.3 < t < 2.42 else 0); n.rambut(t, .05); a, b = shake(t, .006); q = ease(t / d); c.at((.30 + a, HY - 1.75 + .16 * q, 1.52 + b), (.58, HY - .3, 1.42))
    return u
def s10a():
    suasana(); H = Halaman(pintu=0, dapur=True, rumput=1500, lampu=1.1); p = Penunggu((3.1, HY + .30, 0), 0); m = p.m; m.diam(); light('AREA', (.6, HY + .95, 1.75), 17, BL, .35, target=(1.5, HY + .3, 1.35), gl=False); r = next(n for n in kaca_embun().node_tree.nodes if n.type == 'VALTORGB'); r.color_ramp.elements[0].color = (.02, .02, .02, 1); r.color_ramp.elements[1].color = (.26, .26, .26, 1); K = [o for o in bpy.data.objects if o.name.startswith('sorot')]; light('AREA', (1.6, HY + 2.6, 1.9), 40, BL, .9, target=(1.45, HY, 1.4), gl=False); L = [o for o in bpy.data.objects if o.type == 'LIGHT' and abs(o.location.y - (HY - 1.64)) < .02]; c = Cam(38)
    def u(t, d): q = max(0, min(1, (t - 1.4) / (d - 2.0))); m.r.location.x = 2.75 - .91 * ease(q); m.putar('spine_03', 4, 3 * sin(t * 1.3)); m.kepala(z=-30 * ease((q - .75) / .2), x=4); p.ikut(t); [setattr(o.data, 'energy', 20 * kedip(t, 5, .10)) for o in L]; H.angin(t); a, b = shake(t, .005); c.at((.70 + a, HY - 2.45 + .35 * ease(t / d), 1.50 + b), (1.42, HY, 1.45))
    return u
def s10b():
    suasana(); H = Halaman(pintu=0, rumput=6000); S = Sumur('separuh', ember=None); [setattr(o, 'hide_render', True) for o in S.papan.children]; tt = mat('tetes', (.4, .45, .5), .04, coat=1); w = ball((0, -.805, HT - .10), .009, tt, None, 3); light('AREA', (.6, -1.6, 1.5), 6, BL, .4, target=(0, -.7, .9), gl=False); light('AREA', (-.8, -1.2, 2.2), 7, BL, .4, target=(0, 0, 1.9), gl=False); c = Cam(44); LG = [(o, o.data.energy) for o in bpy.data.objects if o.type == 'LIGHT']; bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND')
    def u(t, d):
        S.k.rotation_euler.y = -1.5 * t - .25 * sin(t * 3); S.atur(.004 * sin(t * 5), -1.9, .0015, t); H.angin(t); q = ease((t - 1.8) / 1.6); f = 1 - ease((t - d + 1.5) / 1.2); [setattr(o.data, 'energy', e * f) for o, e in LG]; bg.inputs[1].default_value = f; terang(H.bl, 26 * f); r = (t - 2.9) % 2.2 if t > 2.9 else 0; g = min(1, max(0, r) / 1.5); w.scale = (.004 + .006 * g, .004 + .006 * g, .005 + .009 * g); w.location = (.02, -.822, .690 - .012 * g - 4.9 * max(0, r - 1.5) ** 2); a, b = shake(t, .003); c.at((.42 - .34 * q + a, -1.62 + .02 * q, 1.95 - .86 * q + b), (.0, -.35 * q, 1.93 - 1.13 * q))
    return u
# waktu kata dari rencana (detik sejak awal shot)
import json
try: KATA = json.load(open(os.path.join(B, 'sumur', 'kata.json')))
except Exception: KATA = {}
def J(k):
    f = sys._getframe(1).f_code; s = [n for n, g in SHOTS.items() if any(c is f for c in g.__code__.co_consts)]; return KATA.get(s[0] if s else '', {}).get(k, 0)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f)}
