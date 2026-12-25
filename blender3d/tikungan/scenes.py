"""Tikungan Baturraden: pengendara motor malam, kabut, pos kayu, kuntilanak di spion. Jalan searah +Y, motor di lajur kiri x=-1.2, pos di x=-4.4."""
import os, sys, math, random, json
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B)
import kit, bpy, numpy as np
from kit import *; from alat import *; from prop import kabut_bahan; from manusia import Manusia
from mathutils import Vector, Matrix
TB = os.path.join(B, 'tikungan', 'tokoh.blend'); sin, cos, pi = math.sin, math.cos, math.pi
BL = (.42, .56, .92); WR = (1, .66, .27); PT = (1, .93, .80); MX = -1.2; PX = -4.6
def suasana(k=.052, c=(.0125, .0165, .0225), langit=(.0085, .0120, .0180)):
    kit.FOG.update(color=c, k=k); bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (*langit, 1)
def bahan():
    return dict(as_=mat('aspal', (.050, .050, .052), .42, color2=(.028, .028, .030), nscale=1.4, bump=.55, bscale=30, coat=.25), rp=mat('rumput', (.040, .062, .024), .9, color2=(.065, .058, .028), nscale=1.6, bump=.9, bscale=9), ky=mat('kayu_pos', (.20, .125, .070), .65, color2=(.085, .055, .034), nscale=6, stretch=(4, 4, .8), bump=.5, bscale=26), gt=mat('genteng', (.17, .065, .035), .75, color2=(.075, .040, .028), nscale=4, bump=.4, bscale=20), ht=mat('hitam_m', (.012, .012, .014), .32, coat=.4), kr=mat('krom', (.46, .46, .47), .2, metal=1), pt=mat('putih_m', (.50, .50, .47), .5), bd=mat('bodi', (.030, .060, .055), .22, coat=.9), kl=mat('jok', (.017, .017, .019), .55, bump=.2, bscale=120), kp=mat('kulit_pinus', (.10, .068, .045), .9, color2=(.045, .032, .024), nscale=5, stretch=(1, 1, .3), bump=1, bscale=16), dp=mat('daun_pinus', (.020, .042, .026), .7, color2=(.032, .050, .024), nscale=2))
def alur(y):   # sumbu jalan: lurus di dekat pos, lalu menanjak dan menikung ke kanan
    q = np.maximum(0, np.asarray(y, float) - 11); return .020 * q ** 2, .060 * q + .0035 * q ** 2
class Jalan:
    def __init__(s, y0=-32, y1=52, pohon=True, pos=True, lampu=1, sd=2):
        m = bahan(); N = 90; Y = np.linspace(y0, y1, N); cx, cz = alur(Y); dl = np.gradient(cx, Y); nx = 1 / np.sqrt(1 + dl * dl); ny = -dl * nx; tt = lambda o, h=0: np.stack([cx + nx * o, Y + ny * o, cz + h], 1); g = np.random.default_rng(sd)
        def pita(L, mt, nm): K = len(L); V = np.concatenate([tt(o, h) for o, h in L]); return mesh(nm, V, [(k * N + i, (k + 1) * N + i, (k + 1) * N + i + 1, k * N + i + 1) for k in range(K - 1) for i in range(N - 1)], mt)
        pita([(-2.75, -.02), (-2.6, -.004), (0, .0), (2.6, -.004), (2.75, -.02)], m['as_'], 'lantai_jalan')
        for sg in (-1, 1): K = 16; o = np.linspace(2.7, 24, K); V = []; [V.append(tt(sg * q, -.03 + (.10 * min(1, (q - 2.7) / .8)) + max(0, q - 6.5) * (.16 if sg < 0 else -.10)) + np.stack([0 * Y, 0 * Y, .05 * np.sin(Y * 1.7 + q * 2) * min(1, (q - 2.7)) * (q > 6.8 or sg > 0)], 1)) for q in o]; V = np.concatenate(V); mesh('tanah', V, [((k * N + i, (k + 1) * N + i, (k + 1) * N + i + 1, k * N + i + 1) if sg > 0 else (k * N + i, k * N + i + 1, (k + 1) * N + i + 1, (k + 1) * N + i)) for k in range(K - 1) for i in range(N - 1)], m['rp'])
        def garis(o, w, a, b): i = np.linspace(a, b, 6); x, z = alur(i); d = .04 * np.maximum(0, i - 11); n_ = 1 / np.sqrt(1 + d * d); V = [(x[j] + n_[j] * (o + q * w), i[j] - d[j] * n_[j] * (o + q * w), z[j] + .003) for j in range(6) for q in (-.5, .5)]; mesh('garis', V, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(5)], mat('cat_jalan', (.42, .42, .39), .6, color2=(.18, .18, .17), nscale=9), None, False)
        [garis(0, .11, a, a + 1.6) for a in np.arange(y0 + 1, y1 - 3, 3.6)]; [garis(q * 2.42, .09, a, a + 7) for q in (-1, 1) for a in np.arange(y0, y1 - 8, 7)]
        for a in np.arange(y0 + 2, y1 - 2, 6.5):   # patok
            for q in (1,) if -9 < a < 4 else (-1, 1): x, z = alur(a); e = empty('patok', (float(x) + q * 3.05, float(a), float(z))); box((0, 0, .32), (.13, .13, .72), m['pt'], e, .015); box((0, 0, .60), (.135, .135, .10), m['ht'], e, .012); box((0, -.068, .50), (.06, .006, .06), mat('pantul', (.5, .05, .03), .3, emit=(1, .12, .05), power=.5), e, 0)
        # rumput tepi
        n = 9000; x = g.uniform(2.75, 6.2, n) * g.choice([-1, 1], n); y = g.uniform(-14, 26, n); ax, az = alur(y); k = ~((np.abs(x - PX) < 1.35) & (np.abs(y - .6) < 1.3)); x, y, ax, az = x[k], y[k], ax[k], az[k]; n = len(x); h = g.uniform(.10, .34, n); th = g.uniform(0, 6.28, n); P0 = np.stack([x + ax, y, az + .03], 1); D = np.stack([np.cos(th) * .45, np.sin(th) * .45, np.ones(n)], 1) * h[:, None]; hc = bpy.data.hair_curves.new('rumput'); hc.add_curves([4] * n); s.ro = link(bpy.data.objects.new('rumput.helai', hc), None, m['rp']); s.rb, s.rl = P0, D; hc.attributes.new('radius', 'FLOAT', 'POINT').data.foreach_set('value', np.tile(np.array([.004, .0034, .0022, .0004]), n).astype(np.float32)); s.angin(0)
        if pohon: s.hutan(g)
        if pos: s.pos = Pos(lampu)
    def angin(s, t): u = np.linspace(0, 1, 4)[None, :, None]; P = s.rb[:, None] + s.rl[:, None] * u; w = .03 * np.sin(t * 1.9 + s.rb[:, 0] * 1.5 + s.rb[:, 1]); P[..., 0] += w[:, None] * u[..., 0] ** 2; s.ro.data.attributes['position'].data.foreach_set('vector', P.astype(np.float32).ravel()); s.ro.data.update_tag()
    def hutan(s, g):
        V = [pinus_mesh(i) for i in range(4)]
        for q in (-1, 1):
            for i in range(80):
                o = g.uniform(5.4, 21) ; y = g.uniform(-26, 48)
                if q < 0 and o < 8.6 and -3.2 < y < 4.5: continue
                x, z = alur(y); b, d = V[i % 4]; e = empty('pinus', (float(x) + q * o, y, float(z) + max(0, o - 6.5) * (.16 if q < 0 else -.10) - .1)); e.rotation_euler = (g.uniform(-.03, .03), g.uniform(-.03, .03), g.uniform(0, 6)); e.scale = (1, 1, 1) * np.array(g.uniform(.8, 1.25)); link(bpy.data.objects.new('batang', b), e); link(bpy.data.objects.new('jarum.helai', d), e)
def pinus_mesh(i):
    m = bahan(); g = np.random.default_rng(40 + i); H = 11 + i * .8; t = organic([('c', (0, 0, -.3), (.06, .03, H * .5), .20, .14), ('c', (.06, .03, H * .5), (0, 0, H), .14, .03)] + [('c', (0, 0, z), (.7 * cos(a), .7 * sin(a), z + .12), .035, .010) for z, a in zip(np.linspace(1.6, 5, 7), g.uniform(0, 6.28, 7))], .05, m['kp'], None, 2); n = 2600; z = H * (.36 + .64 * g.uniform(0, 1, n) ** .8); u = (z / H - .36) / .64; tk = np.round(z * 1.6) / 1.6; R = (2.3 * (1 - u) ** .8 + .15); a = g.uniform(0, 6.28, n); r = R * g.uniform(.25, 1, n); p = np.stack([r * np.cos(a), r * np.sin(a), tk - .22 * r + g.normal(0, .05, n)], 1); d = np.stack([np.cos(a), np.sin(a), np.full(n, -.45)], 1); w = np.stack([-np.sin(a), np.cos(a), g.uniform(-.4, .4, n)], 1); l = g.uniform(.22, .42, n)[:, None]; V = np.stack([p - w * l * .30, p + d * l * .2 + w * l * .30, p + d * l * 1.5], 1).reshape(-1, 3); o = mesh('jarum', V, [(3 * k, 3 * k + 1, 3 * k + 2) for k in range(n)], m['dp'], None, False); b, dd = t.data, o.data
    for q in list(t.modifiers): pass
    dg = bpy.context.evaluated_depsgraph_get(); b = bpy.data.meshes.new_from_object(t.evaluated_get(dg)); b.materials.clear(); b.materials.append(m['kp']); bpy.data.objects.remove(t); bpy.data.objects.remove(o); return b, dd
class Pos:
    """Pos ronda kayu tua di kiri jalan, menghadap jalan (+X)."""
    def __init__(s, k=1):
        m = bahan(); e = s.e = empty('pos', (PX, .6, .06)); e.rotation_euler.z = pi / 2; ky = m['ky']   # lokal: muka -Y
        [box((x, y, 1.12), (.10, .10, 2.3), ky, e, .008) for x in (-1.0, 1.0) for y in (-.8, .8)]; box((0, 0, .46), (2.1, 1.7, .06), ky, e, .006); [box((x, 0, .22), (.09, 1.5, .44), ky, e, .005) for x in (-.9, 0, .9)]
        [box((-.95 + i * .19, .80, 1.36), (.178, .025, 1.76), ky, e, .004) for i in range(11)]; [box((q * 1.0, -.70 + i * .2 + .1, .86), (.025, .186, .76), ky, e, .004) for q in (-1, 1) for i in range(7)]; [box((q * 1.0, 0, 1.26), (.05, 1.6, .05), ky, e, .004) for q in (-1, 1)]; box((0, .55, .74), (1.8, .36, .04), ky, e, .006)
        for q in (-1, 1): U = 40; X = np.linspace(-1.35, 1.35, U); V = [(x, q * y, z + .020 * abs(sin(x * 14))) for y, z in ((1.20, 2.12), (.60, 2.44), (0, 2.76)) for x in X]; o = mesh('atap', V, [(k * U + i, k * U + i + 1, (k + 1) * U + i + 1, (k + 1) * U + i) for k in range(2) for i in range(U - 1)], m['gt'], e); o.modifiers.new('t', 'SOLIDIFY').thickness = .03
        tube([(-1.38, 0, 2.79), (1.38, 0, 2.79)], .05, m['gt'], e); s.kt = tube([(-.72, -.70, 1.32), (-.72, -.70, 1.86)], .062, mat('kentongan', (.17, .095, .045), .5, coat=.2), e, 16); tube([(-.72, -.70, 1.86), (-.72, -.72, 2.12)], .005, m['ht'], e); box((-.72, -.765, 1.58), (.020, .012, .34), m['ht'], e, 0); pp = box((0, -.86, 2.02), (.95, .025, .20), mat('papan_p', (.13, .15, .10), .6), e, .005); teks('POS RONDA', .115, mat('cat_p', (.55, .52, .40), .6), e, (0, -.878, 2.02))
        s.b = mat('bohlam_p', (1, .8, .5), .3, emit=WR, power=30 * k); tube([(.25, -.1, 2.50), (.25, -.1, 2.14)], .005, m['ht'], e); ball((.25, -.1, 2.10), .042, s.b, e, 3); s.l = light('POINT', (PX + .16, .85, 2.02), 46 * k, WR, .05); s.k0 = 46 * k
        s.l2 = light('AREA', (PX + 1.3, .6, 1.9), 7 * k, WR, .8, target=(-1, .4, .4), gl=False); s.k2 = 7 * k
    def nyala(s, k): s.l.data.energy = s.k0 * k; s.l2.data.energy = s.k2 * k; terang(s.b, 30 * k)
class Kabut:
    def __init__(s, n, d, r=(1.0, 2.4), k=.07, sd=2):
        g = random.Random(sd); x0, x1, y0, y1, z0, z1 = d; M = kabut_bahan(k * .8); s.p = [(ball((0, 0, -90), 1, M, None, 3), g.uniform(x0, x1), g.uniform(y0, y1), g.uniform(z0, z1), g.uniform(*r), g.uniform(0, 6.3)) for _ in range(n)]
        for o, *_ in s.p: o['tempel'] = 1; o.visible_shadow = False
    def update(s, t, k=1, turun=0):
        for o, x, y, z, r, f in s.p: w = r * (.25 + .75 * k); o.hide_render = bool(k < .03); o.location = (x + .5 * sin(t * .3 + f) + .20 * t, y + .3 * sin(t * .24 + f * 2), z + turun * (1 - k)); o.scale = (w * 1.45, w * 1.35, w * .95)
def bulan_(k=1): light('AREA', (9, 16, 16), 1500 * k, BL, 6, target=(0, 2, 0)); light('AREA', (-10, -10, 12), 420 * k, BL, 5, target=(0, 2, 0), gl=False)
# ---------- motor + pengendara (induk P; motor menghadap +Y)
class Motor:
    def __init__(s, y=0, pengendara=True, lampu=1, spion=True):
        m = bahan(); P = s.P = empty('kendaraan', (MX, y, 0)); e = s.e = empty('motor', (0, 0, 0), P); e.rotation_euler.z = pi / 2; s.w = []
        for x in (-.62, .62):
            w = empty('roda', (x, 0, .287), e); s.w.append(w); torus(.235, .050, mat('ban', (.014, .014, .015), .8), w, (0, 0, 0), 'Y', 40, 12); torus(.180, .012, m['kr'], w, (0, 0, 0), 'Y', 36, 8); [tube([(-.18 * cos(a), 0, -.18 * sin(a)), (.18 * cos(a), 0, .18 * sin(a))], .0045, m['kr'], w) for a in np.linspace(0, pi, 7)[:-1]]; ball((0, 0, 0), (.045, .06, .045), m['kr'], w, 2)
        organic([('c', (.36, 0, .60), (.47, 0, .95), .090, .070), ('c', (.33, 0, .48), (-.05, 0, .36), .070, .075), ('c', (-.05, 0, .44), (-.66, 0, .72), .095, .070), ('s', (.62, 0, .56), (.18, .060, .045)), ('c', (.28, -.17, .72), (.30, -.18, .42), .035, .045), ('c', (.28, .17, .72), (.30, .18, .42), .035, .045), ('c', (.36, 0, .66), (.28, -.17, .70), .05, .035), ('c', (.36, 0, .66), (.28, .17, .70), .05, .035)], .013, m['bd'], e, 6); organic([('c', (.06, 0, .735), (-.30, 0, .755), .080, .10), ('c', (-.30, 0, .755), (-.68, 0, .810), .10, .070)], .013, m['kl'], e, 6); organic([('s', (.05, 0, .30), (.14, .12, .10)), ('c', (0, -.10, .27), (-.72, -.15, .36), .030, .048)], .011, m['kr'], e, 5); [tube([(.52, q * .055, .74), (.61, q * .065, .30)], .020, m['kr'], e) for q in (-1, 1)]; [tube([(-.02, q * .10, .27), (-.02, q * .25, .27)], .014, m['ht'], e) for q in (-1, 1)]
        tube([(.40, -.35, 1.01), (.44, -.14, 1.04), (.46, 0, .99), (.44, .14, 1.04), (.40, .35, 1.01)], .012, m['kr'], e); [tube([(.402, q * .33, 1.01), (.385, q * .44, 1.005)], .018, m['ht'], e) for q in (-1, 1)]; s.lm = mat('lampu_d', (.8, .8, .75), .1, emit=PT, power=26 * lampu); ball((.565, 0, .92), (.030, .070, .062), s.lm, e, 3); s.lb = mat('lampu_b', (.4, .01, .01), .2, emit=(1, .03, .015), power=9 * lampu); ball((-.745, 0, .74), (.020, .060, .032), s.lb, e, 3); box((-.75, 0, .57), (.012, .20, .13), m['ht'], e, .003); teks('R 2714 KB', .036, m['pt'], e, (-.758, 0, .57), (pi / 2, 0, -pi / 2))
        if spion:
            for q in (-1, 1): tube([(.41, q * .25, 1.03), (.40, q * .30, 1.15), (.38, q * .35, 1.24)], .005, m['ht'], e); ball((.385, q * .37, 1.275), (.014, .066, .042), m['ht'], e, 3)
        s.sp = light('SPOT', (0, .62, .92), 420 * lampu, PT, .03, P, target=(.15, 9, .15), angle=50, blend=.7); s.br = light('POINT', (0, -.86, .74), 3.2 * lampu, (1, .05, .02), .06, P); s.kl = lampu; s.n = None
        if pengendara: s.naik()
        P.location.y = y; s.y = y
    def naik(s):
        P = s.P; y = P.location.y; P.location.y = 0; bpy.context.view_layer.update(); n = s.n = Manusia(TB, 'reno', (0, 0, 0), pi, warna={'baju': (.022, .024, .030), 'celana': (.030, .034, .048), 'sepatu': (.03, .025, .02), 'sol': (.25, .25, .23)}, parent=P); duduk(n, 0, -.20, .845, pi, 10, 13, 74); [n.putar('calf_' + k, 82) for k in 'lr']; n.putar('spine_03', 6); bpy.context.view_layer.update(); W = P.matrix_world; s.V = {}
        for k, q in (('l', -1), ('r', 1)): n.jari(k, 0); s.V[k] = raih(n, k, W @ Vector((q * .385, .405, 1.045)), 'middle_01', awal=(-45, 0, -30, 0)); s.gg(k)
        [h['ob'].__setattr__('hide_render', True) for h in n.hr]; s.hl = helm(n); P.location.y = y; s.sisa = n.sisa
    def gg(s, k): s.n.jari(k, 48); [s.n.putar(f'thumb_{q}_{k}', 0, 0, 20 if k == 'l' else -20) for q in ('02', '03')]
    def update(s, t, y, z=0, x=0, goyang=1):
        d = y - s.y; xx, zz = alur(y); q_ = max(0, y - 11); s.P.location = (MX + float(xx), y, float(zz) + .006 + .003 * abs(noise1(t * 9, 1)) * goyang); s.P.rotation_euler = (math.atan(.060 + .007 * q_) * min(1, max(0, y - 10.4)), 0, -math.atan(.04 * q_)); [w.__setattr__('rotation_euler', (0, y / .285, 0)) for w in s.w]
        if s.n: n = s.n; n.putar('spine_01', 10 + .5 * sin(t * 1.4)); [pasang(n, k, s.V[k]) for k in 'lr']; n.kepala(z=z, x=x); bpy.context.view_layer.update(); tempel(n, 'head', s.hl)
def helm(n):
    m = bahan(); H = n.m; a, b, cy, t = H['a'], H['b'], H['cy'], H['top']; hS = H['hS']; c = np.array([0, cy - .002, t - .118 * hS]); R = np.array([a * 1.42, b * 1.30, .158 * hS]); e = empty('helm'); e['tempel'] = 1; U, K = 72, 40; V = []; F = []
    for k in range(K):
        ph = pi * (.02 + .80 * k / (K - 1))
        for i in range(U): th = 2 * pi * i / U; V.append(c + R * [sin(ph) * sin(th), -sin(ph) * cos(th), cos(ph)])
    V = np.array(V); mata = H['ez']
    def buka(q): p = V[list(q)].mean(0); an = math.atan2(p[0], -(p[1] - c[1])); return abs(an) < 1.12 and mata - .052 * hS < p[2] < mata + .048 * hS
    for k in range(K - 1):
        for i in range(U): F.append((k * U + i, k * U + (i + 1) % U, (k + 1) * U + (i + 1) % U, (k + 1) * U + i))
    sh = mesh('helm', V, [q for q in F if not buka(q)], mat('helm', (.045, .047, .052), .18, coat=1), e); w = sh.modifiers.new('t', 'SOLIDIFY'); w.thickness = .014; w.offset = 1; k_ = mat('kaca_helm', (.30, .34, .36), .06, alpha=.16, coat=1, fog=False); vi = [tuple(q) for q in F if abs(math.atan2(V[list(q)].mean(0)[0], -(V[list(q)].mean(0)[1] - c[1]))) < 1.20 and mata - .060 * hS < V[list(q)].mean(0)[2] < mata + .055 * hS]; s_ = mesh('kaca', c + (V - c) * 1.105, vi, k_, e); n.kaca = k_; [ball((q * R[0] * 1.10, c[1] - .01, mata), (.008, .022, .022), m['ht'], e, 2) for q in (-1, 1)]; return e
# ---------- kuntilanak
class Kunti:
    def __init__(s, loc, rz=0, mata=1.3, poni=True):
        m = s.m = Manusia(TB, 'kunti2', loc, rz, warna={'baju': (.47, .455, .38), 'bawahan': (.47, .455, .38)}); [m.o[q].__setattr__('hide_render', True) for q in ('iris', 'pupil') if q in m.o]; p = next(n for n in m.o['mata'].data.materials[0].node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Base Color'].default_value = (.06, .01, .01, 1); p.inputs['Emission Color'].default_value = (1, .010, .005, 1); p.inputs['Emission Strength'].default_value = mata; s.em = p; m.diam(); [m.jari(k, 8) for k in 'lr']; s.k = []; kk = mat('kuku_h', (.010, .008, .008), .25, coat=.5); B = m.r.data.bones
        for k in 'lr':
            for j in ('thumb', 'index', 'middle', 'ring', 'pinky'): b = B[f'{j}_03_{k}']; a, c = b.head_local, b.tail_local; d = (c - a).normalized(); e = empty('kuku'); e['tempel'] = 1; tube([tuple(c - d * .008), tuple(c + d * .016), tuple(c + d * .040)], .0048, kk, e, 8, [1, .8, .1]); s.k.append((b.name, e))
        # gaun luar longgar berlipit dari leher sampai mata kaki, keliman sobek
        S_ = m.S; H_ = m.m; zl = H_['leh'] + .010 * S_; hp = max(.17 * S_, H_['pinggul'] * 1.06); kz = np.array([0, .05, .13, .26, .40, .52, .75, 1]); rx = np.array([.062 * S_, .125 * S_, .165 * S_, .172 * S_, .165 * S_, hp + .012, hp + .055, hp + .105]); ry = np.array([.066 * S_, .098 * S_, .142 * S_, .152 * S_, .145 * S_, .168 * S_, .205 * S_, .25 * S_]); L_ = zl - .045
        def kain(A, T): f = np.clip((A - .12) / .5, 0, 1); q = 1 + f * (.050 * np.sin(T * 11 + 1.5 * np.sin(A * 5)) + .030 * np.sin(T * 23 + A * 7)); sb = np.where(A > .97, .020 * np.sin(T * 17) + .014 * np.sin(T * 41), 0); return np.stack([np.interp(A, kz, rx) * q * np.cos(T), -.012 + np.interp(A, kz, ry) * q * np.sin(T), zl - A * L_ + sb], -1).reshape(-1, 3)
        s.gaun = lathe('gaun_luar', kain, 120, 60, mat('kain_gaun', (.47, .455, .38), .92, color2=(.21, .185, .135), nscale=2.6, bump=.5, bscale=45), m.r, .004)
        if poni:   # rambut menutup sebagian wajah (sisi kiri layar)
            H = m.m; g = np.random.default_rng(5); n, K = 1500, 16; a, b, cy, tp, hS = H['a'], H['b'], H['cy'], H['top'], H['hS']; x0 = g.uniform(-.004, .020, n) * hS; x1 = a * (.02 + .95 * g.uniform(0, 1, n) ** .9); L = g.uniform(.30, .47, n) * hS; u = np.linspace(0, 1, K)[None]; z = tp + .004 - u * L[:, None]; x = x0[:, None] + (x1 - x0)[:, None] * np.clip(u * 3.2, 0, 1) ** .6; zz = np.clip((z - (tp - .118 * hS)) / (.125 * hS), -1, 1); fr = np.sqrt(np.clip(1 - zz ** 2, 0, 1)); fr = np.where(z < tp - .118 * hS, 1, fr); lx = np.clip(x / (a * 1.12), -1, 1); y = cy - (b * 1.10 * fr + .006) * np.sqrt(np.clip(1 - lx ** 2 * .75, .1, 1)); y += np.clip((tp - .20 * hS - z) / .10, 0, 1) * .010; q = g.normal(0, .0022, (n, 1)); P = np.stack([x + q + .003 * np.sin(u * 9 + x1[:, None] * 90), y + g.normal(0, .003, (n, 1)), z], -1); hc = bpy.data.hair_curves.new('poni'); hc.add_curves([K] * n); s.po = link(bpy.data.objects.new('poni.helai', hc), None, m.hr[0]['ob'].data.materials[0]); hc.attributes['position'].data.foreach_set('vector', P.astype(np.float32).ravel()); hc.attributes.new('radius', 'FLOAT', 'POINT').data.foreach_set('value', np.tile(np.linspace(1, .3, K) * .0006, n).astype(np.float32))
        else: s.po = None
    def ikut(s, t, angin=.4): bpy.context.view_layer.update(); [tempel(s.m, n, e) for n, e in s.k]; s.po and tempel(s.m, 'head', s.po); s.m.rambut(t, angin)
    def tampak(s, v): [o.__setattr__('hide_render', not v) for k, o in s.m.o.items() if k not in ('iris', 'pupil')]; [h['ob'].__setattr__('hide_render', not v) for h in s.m.hr]; s.gaun.__setattr__('hide_render', not v); s.po and s.po.__setattr__('hide_render', not v); [c.__setattr__('hide_render', not v) for _, e in s.k for c in e.children]
# ---------- shot
def s01a():
    suasana(.040); R = Jalan(); bulan_(); M = Motor(-3); K = Kabut(46, (-9, 9, -2, 30, .2, 3.4), (1.3, 3.0), .075); c = Cam(27); isi_ = light('AREA', (.6, 0, 2.4), 16, BL, .6, M.P, target=(0, 0, 1), gl=False)
    def u(t, d): y = -4.6 + 2.0 * t; M.update(t, y, z=6 * sin(t * .8)); q = ease((t - (J('kabut') or 3) + .6) / 2.6); K.update(t, .50 + .50 * q, 2.2); R.angin(t); a, b = shake(t, .010); e = ease(t / d); c.at((.85 + a, -9.4 + 2.6 * e, 1.75 - .25 * e + b), (.10 - .2 * e, 6, 1.75))
    return u
def s02a():
    suasana(.045); R = Jalan(); bulan_(.8); M = Motor(-5); K = Kabut(30, (-9, 6, -6, 9, .1, 1.6), (1.0, 2.2), .06, 3); light('AREA', (1.6, 1.0, 2.2), 24, BL, .7, target=(MX, 0, 1.1), gl=False); c = Cam(33)
    def u(t, d): T = 3.1; q = min(1, t / T); y = -5.6 + 5.6 * (1 - (1 - q) ** 2.2); M.update(t, y, z=30 * ease((t - 2.4) / .9), goyang=1 - .5 * q); K.update(t, 1); R.pos.nyala(kedip(t, 3, .07)); R.angin(t); a, b = shake(t, .007); e = ease(t / d); c.at((3.3 - .5 * e + a, 3.7 - .5 * e, 1.50 + b), (-2.15, .1, 1.12))
    return u
def s03a():
    suasana(.060); R = Jalan(pos=False); bulan_(1.1); K = Kabut(46, (-16, 2, 3, 24, .1, 3.0), (1.2, 2.8), .08, 4); k = Kunti((-6.2, 13.2, .30), .35, 2.2, poni=False); light('SPOT', (MX, .6, 1.0), 900, PT, .05, target=(-4.2, 12, .9), angle=46, blend=.8); c = Cam(33); [o.__setattr__('hide_render', True) for o in ()]
    def u(t, d): K.update(t, 1); R.angin(t * (1 - .8 * ease((t - 2) / 1.5))); k.m.r.location.x = -6.9 + .28 * max(0, t - 2.0); k.m.diam(t * .3); k.ikut(t, .3); a, b = shake(t, .008); e = ease(t / d); c.at((MX + .1 + a, .2 + .5 * e, 1.60 + b), (-3.0 - 1.9 * e, 12, 2.0))
    return u
def s04a():
    suasana(.045); R = Jalan(pohon=True); bulan_(.6); M = Motor(0, lampu=.6); n = M.n; K = Kabut(14, (-4, 2, -5, -1.5, .4, 2.2), (.6, 1.3), .06, 5); light('AREA', (MX - 1.0, .85, 1.85), 7, WR, .35, target=(MX, -.1, 1.6), gl=False); light('AREA', (MX + .9, .9, 1.9), 5, BL, .4, target=(MX, -.1, 1.6), gl=False); g = random.Random(3); tt = mat('titik_h', (.4, .45, .48), .05, coat=1); c = Cam(62); p = next(q for q in n.kaca.node_tree.nodes if q.type == 'BSDF_PRINCIPLED')
    def u(t, d): M.update(t, 0, z=-14 * ease((t - 2.2) / .9) + 4 * sin(t * .7), x=2, goyang=.4); q = .5 + .5 * sin(t * 1.9); p.inputs['Alpha'].default_value = .13 + .20 * q * ease(t / 1.5); n.ekspresi(takut=.45 + .3 * ease((t - 2) / .8), kaget=.15, kedip=1 if 1.5 < t < 1.62 or 3.6 < t < 3.72 else 0); K.update(t, 1); R.pos.nyala(kedip(t, 5, .10)); h = titik(n, 'head', False); a, b = shake(t, .004); e = ease(t / d); c.at((MX - .52 + .10 * e + a, h.y + .98 - .10 * e, h.z + .10 + b), (MX + .01, h.y + .02, h.z + .075))
    return u
def s05a():
    suasana(.045); R = Jalan(); bulan_(.9); M = Motor(0, pengendara=True, spion=False); m = bahan(); k = Kunti((-2.55, -3.9, .02), pi + .10, 1.6); C = Vector((MX - .02, .13, 1.42)); S = Vector((MX - .36, .46, 1.255)); T = Vector((-2.50, -3.9, 1.47)); nr = ((C - S).normalized() + (T - S).normalized()).normalized(); e = empty('spion', S); z = Vector((0, 0, 1)); x = z.cross(nr).normalized(); e.matrix_world = Matrix((x, nr.cross(x), nr)).transposed().to_4x4(); e.matrix_world.translation = S; e['tempel'] = 1
    def ov(rx, ry, zz, n=48, ex=.62): return [(rx * math.copysign(abs(cos(a)) ** ex, cos(a)), ry * math.copysign(abs(sin(a)) ** ex, sin(a)), zz) for a in np.linspace(0, 2 * pi, n, endpoint=False)]
    mesh('cermin', ov(.074, .050, 0), [tuple(range(48))], mat('cermin', (.86, .88, .90), .0, metal=1, fog=False), e, False); r1, r2, r3 = ov(.074, .050, .001), ov(.084, .060, .004), ov(.070, .046, -.034); mesh('rumah', r1 + r2 + r3 + [(0, 0, -.040)], [(i, (i + 1) % 48, 48 + (i + 1) % 48, 48 + i) for i in range(48)] + [(48 + i, 48 + (i + 1) % 48, 96 + (i + 1) % 48, 96 + i) for i in range(48)] + [(96 + i, 96 + (i + 1) % 48, 144) for i in range(48)], m['ht'], e); tube([tuple(S + Vector((.01, .01, -.055))), tuple(S + Vector((.05, -.01, -.13))), (MX - .25, .41, 1.03)], .0065, m['ht']); light('SPOT', (-1.4, .2, 2.4), 90, BL, .2, target=(-2.5, -3.9, 1.3), angle=30, blend=.8, gl=False); light('AREA', (-3.4, -5.4, 2.6), 34, BL, .8, target=(-2.5, -3.9, 1.3), gl=False); light('AREA', (MX - .9, -.1, 1.7), 1.2, WR, .3, target=tuple(S), gl=False); K = Kabut(10, (-6, 1, -9, -5, .1, 1.4), (.9, 1.7), .06, 6); c = Cam(58); n = M.n; [o.__setattr__('hide_render', q in ('kulit', 'mata', 'iris', 'pupil', 'gigi', 'bulumata') and False) for q, o in n.o.items()]; [o.__setattr__('hide_render', True) for o in M.hl.children]
    H0 = [o for q, o in n.o.items() if q in ('mata', 'iris', 'pupil', 'gigi', 'bulumata')]; [o.__setattr__('hide_render', True) for o in H0]
    def u(t, d): M.update(t, 0, goyang=0); tk = (J('ada') or 3) - .15; k.tampak(t > tk); k.m.diam(t * .3); k.m.kepala(x=10, y=-10 * ease((t - tk - 1.2) / 1.2)); k.ikut(t, .5); K.update(t, 1); a, b = shake(t, .0018); e_ = ease(t / d); c.at(C + Vector((a, .05 * e_, b)), S + Vector((.0, 0, .0)))
    return u
def s06a():
    suasana(.050); R = Jalan(); bulan_(.9); k = Kunti((-2.5, -4.4, .02), pi, 1.5); m = k.m; light('SPOT', (-1.0, -.6, 2.2), 60, BL, .15, target=(-2.5, -4.4, 1.35), angle=30, blend=.8, gl=False); light('AREA', (-3.7, -5.6, 2.8), 60, BL, .7, target=(-2.5, -4.4, 1.3), gl=False); light('AREA', (-4.4, -2.4, 1.7), 13, WR, .6, target=(-2.5, -4.4, 1.3), gl=False); K = Kabut(16, (-5, .5, -3.8, -1.6, .2, 1.7), (.5, 1.1), .045, 7); K2 = Kabut(20, (-9, 5, -14, -5.6, .1, 2.6), (1.0, 2.2), .07, 8); c = Cam(50)
    def u(t, d): m.diam(t * .3); q = ease((t - 1.6) / 1.8); m.putar('spine_03', 3 + sin(t)); m.kepala(x=16 - 13 * q, y=-13 * q, z=0); k.ikut(t, .55); k.em.inputs['Emission Strength'].default_value = .5 + 1.2 * ease((t - .7) / 1.2); K.update(t, 1); K2.update(t, 1); R.angin(t); a, b = shake(t, .008); e = ease(t / d); c.at((-1.75 - .35 * e + a, -.95 - 1.55 * e, 1.52 + b), (-2.47, -4.4, 1.24 + .16 * e))
    return u
def s07a():
    suasana(.026, (.012, .015, .020)); m = bahan(); R = Jalan(y1=30, pos=False); bulan_(); M = Motor(0); k = Kunti((-2.20, -4.2, .02), pi - .10, 1.5, poni=False); K = Kabut(34, (-9, 9, 2, 26, .1, 2.0), (1.1, 2.4), .065, 9); g = random.Random(6); W = [mat('kota0', (1, .7, .35), .4, emit=(1, .62, .26), power=2.4, fog=False), mat('kota1', (1, .9, .7), .4, emit=(1, .80, .52), power=2.2, fog=False), mat('kota2', (.7, .85, 1), .4, emit=(.65, .82, 1), power=1.6, fog=False)]; light('AREA', (-4.4, -6.8, 3.0), 24, BL, .8, target=(-2.2, -4.2, 1.3), gl=False); KT = empty('kota'); c = Cam(30)
    for _ in range(330): x, y = g.gauss(3, 26), g.uniform(95, 190); q = g.uniform(.10, .30); ball((x, y, 2.2 + (y - 95) * .055 + g.uniform(-.8, .8)), q, g.choice(W), KT, 1)
    def u(t, d): tg = (J('tarik') or 1) - .1; s = max(0, t - tg); y = -.6 + 1.7 * s * s if s < 2.6 else -.6 + 1.7 * 2.6 ** 2 + 8.84 * (s - 2.6); M.update(t, min(y, 46), goyang=1.5); [o.__setattr__('hide_render', y > 46) for o in M.P.children_recursive if o.type in ('MESH', 'CURVE', 'LIGHT')] if y > 46 else None; M.br.data.energy = 3.2 + 12 * ease(s); k.m.diam(t * .3); k.m.kepala(z=0, y=8 * ease((t - 3) / 1.5)); k.ikut(t, .9); K.update(t, 1 - .55 * ease((t - 2) / 3)); R.angin(t * 1.5); a, b = shake(t, .010); e = ease(t / d); c.at((-1.15 + .35 * e + a, -8.3 + .9 * e, 1.75 + .75 * e + b), (.35, 8, 1.75 + .35 * e))
    return u
def s08a():
    suasana(.045); R = Jalan(); bulan_(.55); K = Kabut(26, (-8, 1, -3.5, 5, .1, 1.5), (.9, 1.9), .06, 3); k = Kunti((PX + .30, .55, .55), pi / 2, 2.0); k.m.r['tempel'] = 1; c = Cam(36); LG = [(o, o.data.energy) for o in bpy.data.objects if o.type == 'LIGHT' and o is not R.pos.l and o is not R.pos.l2]; bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND')
    def u(t, d):
        tm = d - 2.3; v = kedip(t, 4, .10 + .35 * ease((t - tm + 2) / 2)); v = v if t < tm else (0 if t < tm + .35 or t > tm + .80 else 1); k.tampak(tm + .35 <= t <= tm + .80); R.pos.nyala(v); f = 1 - ease((t - tm - .85) / .9); [o.data.__setattr__('energy', e * f) for o, e in LG]; bg.inputs[1].default_value = f; k.em.inputs['Emission Strength'].default_value = 2.0; k.m.kepala(x=6); k.ikut(t, .1); K.update(t, 1); R.angin(t); a, b = shake(t, .006); e_ = ease(t / d); c.at((1.0 - .9 * e_ + a, -1.5 + .3 * e_, 1.50 + b), (PX + .2, .55, 1.32))
    return u
try: KATA = json.load(open(os.path.join(B, 'tikungan', 'kata.json')))
except Exception: KATA = {}
def J(k):
    f = sys._getframe(1).f_code; s = [n for n, g in SHOTS.items() if any(c is f for c in g.__code__.co_consts)]; return KATA.get(s[0] if s else '', {}).get(k, 0)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f)}
