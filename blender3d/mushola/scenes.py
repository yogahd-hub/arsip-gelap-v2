"""Suara dari Pengeras Mushola: teras rumah papan (A) dan halaman mushola tua + menara beton (B).
B: mushola muka y=0 (x -6.4..-.9), menara beton pusat (1.7, 1.3), muka y=.3, bordes + pintu besi z 6.3, jendela z 8.95-10.4, corong z 12."""
import os, sys, math, random, json
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B)
import kit, bpy, numpy as np
from kit import *; from alat import *; from prop import kabut_bahan, genggam; from manusia import Manusia
from mathutils import Vector, Matrix
TB = os.path.join(B, 'mushola', 'tokoh.blend'); sin, cos, pi = math.sin, math.cos, math.pi
BL = (.52, .80, .62); WR = (1, .66, .26); LT = (1, .76, .38); TX, TY = 1.7, 1.3; LZ = 8.05
def suasana(k=.026, c=(.0095, .0160, .0118), langit=(.0125, .0200, .0150)):
    kit.FOG.update(color=c, k=k); bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (*langit, 1); nt = bpy.context.scene.world.node_tree; N, L = nt.nodes, nt.links; tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.1, 2.0, 3.4); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.5; nz.inputs['Detail'].default_value = 4; rp = N.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .36; rp.color_ramp.elements[1].position = .70; rp.color_ramp.elements[0].color = (*[q * .42 for q in langit], 1); rp.color_ramp.elements[1].color = (*[q * 1.9 for q in langit], 1); L.new(tc.outputs['Generated'], mp.inputs[0]); L.new(mp.outputs[0], nz.inputs['Vector']); L.new(nz.outputs[0], rp.inputs[0]); L.new(rp.outputs[0], bg.inputs[0])
KB = ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))
def balok(L, m, e=None, nm='balok'):
    V, F = [], []
    for cx, cy, cz, sx, sy, sz in L: i = len(V); V += [(cx + a * sx / 2, cy + b * sy / 2, cz + c * sz / 2) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]; F += [tuple(i + q for q in f) for f in KB]
    return mesh(nm, V, F, m, e, False)
def batang(L, m, e=None, nm='rangka'):
    """Balok miring dari titik ke titik: [(a, b, tebal)]"""
    V, F = [], []
    for a, b, r in L:
        a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); u = np.cross(d, [0, 0, 1] if abs(d[2]) < .9 else [1, 0, 0]); u /= np.linalg.norm(u); w = np.cross(d, u); i = len(V); V += [tuple(p + (x * u + y * w) * r / 2) for p in (a, b) for x in (-1, 1) for y in (-1, 1)]; F += [tuple(i + q for q in f) for f in KB]
    return mesh(nm, V, F, m, e, False)
class Kabut:
    def __init__(s, n, d, r=(1.0, 2.4), k=.05, sd=2):
        g = random.Random(sd); x0, x1, y0, y1, z0, z1 = d; M = kabut_bahan(k * .8); next(q for q in M.node_tree.nodes if q.type == 'EMISSION').inputs[0].default_value = (.36, .60, .47, 1); s.p = [(ball((0, 0, -90), 1, M, None, 3), g.uniform(x0, x1), g.uniform(y0, y1), g.uniform(z0, z1), g.uniform(*r), g.uniform(0, 6.3)) for _ in range(n)]
        for o, *_ in s.p: o['tempel'] = 1; o.visible_shadow = False
    def update(s, t):
        for o, x, y, z, r, f in s.p: o.location = (x + .5 * sin(t * .3 + f) + .12 * t, y + .3 * sin(t * .24 + f * 2), z); o.scale = (r * 1.45, r * 1.35, r * .85)
def raih2(m, k, T, tulang='middle_01'):
    H = []
    for aw in ((-40, 0, -40, 0), (-20, 0, -100, 0), (-70, 0, -30, 0), (-45, (25 if k == 'l' else -25), -80, (-25 if k == 'l' else 25))): v = raih(m, k, T, tulang, awal=aw); H.append((m.sisa, v))
    q = min(H, key=lambda h: h[0]); m.sisa = q[0]; print('sisa', k, round(q[0], 3)); pasang(m, k, q[1]); return q[1]
def bahan():
    return dict(hj=mat('cat_hijau', (.105, .185, .115), .8, color2=(.23, .235, .195), nscale=1.7, bump=.45, bscale=16, moss=False), hj2=mat('cat_tua', (.050, .105, .066), .7, color2=(.115, .125, .095), nscale=2.4, bump=.35, bscale=20), bt=mat('beton', (.155, .165, .140), .85, color2=(.070, .092, .068), nscale=.9, stretch=(1, 1, .35), bump=.6, bscale=11), sm=mat('semen', (.145, .142, .122), .75, color2=(.075, .080, .066), nscale=1.8, bump=.4, bscale=22), bs=mat('besi', (.070, .062, .050), .55, metal=.5, color2=(.130, .055, .024), nscale=5, bump=.4, bscale=34), pb=mat('pintu_besi', (.085, .100, .080), .5, metal=.4, color2=(.135, .058, .026), nscale=3.2, bump=.45, bscale=26), cr=mat('toa', (.190, .185, .150), .5, metal=.35, color2=(.145, .062, .028), nscale=5, bump=.4, bscale=36), gl=mat('gelap', (.004, .005, .0045), .95), ps=mat('pasir', (.092, .082, .058), .85, color2=(.050, .050, .037), nscale=.9, bump=.8, bscale=16), rp=mat('rumput', (.036, .060, .024), .8, color2=(.060, .056, .024), nscale=1.4), kd=mat('kayu_pintu', (.140, .078, .040), .55, color2=(.070, .043, .026), nscale=4, stretch=(5, 5, .5), bump=.45, bscale=26, coat=.15), kp=mat('papan_t', (.165, .150, .105), .75, color2=(.085, .082, .060), nscale=4, stretch=(.5, 5, 5), bump=.5, bscale=24), kt=mat('kayu_t', (.098, .062, .036), .55, color2=(.048, .032, .020), nscale=5, stretch=(4, 4, .8), bump=.35, bscale=28, coat=.2), gt=mat('genteng', (.115, .060, .040), .8, color2=(.044, .044, .034), nscale=2.6, bump=.4, bscale=18), sg=mat('kubah', (.21, .225, .19), .4, metal=.6, color2=(.10, .085, .055), nscale=3, bump=.2, bscale=30), rt=mat('rotan', (.300, .190, .085), .5, color2=(.165, .098, .045), nscale=9, bump=.7, bscale=120, coat=.2), dn=mat('daun', (.024, .052, .022), .45, color2=(.042, .062, .022), nscale=1.5, coat=.3), bb=mat('bambu', (.085, .100, .042), .5, color2=(.060, .052, .026), nscale=4, coat=.2), kn=mat('gembok_b', (.21, .20, .18), .36, metal=.9, color2=(.13, .062, .03), nscale=22, bump=.15, bscale=90), kr=mat('krom', (.36, .36, .34), .3, metal=1), ht=mat('hitam', (.012, .012, .013), .4, coat=.3), pt=mat('cat_putih', (.42, .42, .35), .8), ku=mat('kuning_l', (.42, .27, .04), .4, coat=.4))
def daun_pita(V, F, p, d, L, w, tk=1.1, n=7):
    d = np.array([d[0], d[1], 0.]) / math.hypot(d[0], d[1]); s_ = np.array([-d[1], d[0], 0]); j = len(V)
    for i in range(n): u = i / (n - 1); q = np.array(p) + d * L * u * .75 + [0, 0, L * (.75 * u - tk * u * u)]; b = w * sin(pi * min(1, .08 + u * .92)) ** .6; V += [tuple(q - s_ * b + [0, 0, .25 * b]), tuple(q), tuple(q + s_ * b + [0, 0, .25 * b])]
    F += [(j + 3 * i + k, j + 3 * i + k + 1, j + 3 * i + k + 4, j + 3 * i + k + 3) for i in range(n - 1) for k in (0, 1)]
def pisang(x, y, sd, h=2.2):
    m = bahan(); g = np.random.default_rng(sd); e = empty('pisang', (x, y, 0)); e['tempel'] = 1; tube([(0, 0, -.1), (.05, 0, h * .5), (.08, .03, h)], .12, m['bb'], e, 10, [1.25, 1, .55]); V, F = [], []; [daun_pita(V, F, (.08, .03, h - .1), (cos(i * 2.4 + sd), sin(i * 2.4 + sd)), g.uniform(1.5, 2.3), g.uniform(.20, .28), g.uniform(.75, 1.25)) for i in range(9)]; mesh('daun.helai', V, F, m['dn'], e)
def bambu(x, y, sd, n=16, h=8):
    m = bahan(); g = np.random.default_rng(sd); e = empty('rumpun', (x, y, 0)); e['tempel'] = 1; V, F = [], []
    for i in range(n):
        a = g.uniform(0, 6.28); r = g.uniform(.1, .8); l = g.uniform(.7, 1) * h; b = np.array([r * cos(a), r * sin(a), 0]); o = np.array([cos(a), sin(a), 0]) * g.uniform(.8, 2.6); P = [b, b + o * .25 + [0, 0, l * .5], b + o * .6 + [0, 0, l * .85], b + o + [0, 0, l * .93]]; tube([tuple(p) for p in P], .045, m['bb'], e, 6, [1, .8, .5, .15])
        for _ in range(26): u = g.uniform(.35, 1); q = b + o * u ** 2 + [0, 0, l * min(.93, u * .98)]; t = g.uniform(0, 6.28); daun_pita(V, F, q + g.normal(0, .12, 3), (cos(t), sin(t)), g.uniform(.4, .75), .035, 1.5, 4)
    mesh('daun.helai', V, F, m['dn'], e, False)
def tanah(x0, x1, y0, y1, bersih, sd=2, n=4200, e=None):
    m = bahan(); X = np.linspace(x0, x1, 80); Y = np.linspace(y0, y1, 110); A, C = np.meshgrid(X, Y, indexing='ij'); Z = -.012 + .011 * np.sin(A * 1.7 + C * .8) * np.sin(C * 1.5); mesh('lantai_pasir', np.stack([A, C, Z], -1).reshape(-1, 3), [(i * 110 + j, (i + 1) * 110 + j, (i + 1) * 110 + j + 1, i * 110 + j + 1) for i in range(79) for j in range(109)], m['ps'], e); g = np.random.default_rng(sd); c = g.uniform(0, 1, (210, 2)) * [min(x1 - x0, 24), min(y1 - y0, 24)] + [max(x0, -12), max(y0, y1 - 24)]; p = c[g.integers(0, 210, n)] + g.normal(0, .15, (n, 2)); p = p[[not bersih(a, b) for a, b in p]]; n = len(p); h = g.uniform(.05, .22, n); th = g.uniform(0, 6.28, n); P0 = np.stack([p[:, 0], p[:, 1], np.full(n, -.02)], 1); D = np.stack([np.cos(th) * .5, np.sin(th) * .5, np.ones(n)], 1) * h[:, None]; hc = bpy.data.hair_curves.new('r'); hc.add_curves([4] * n); link(bpy.data.objects.new('rumput.helai', hc), e, m['rp']); hc.attributes.new('radius', 'FLOAT', 'POINT').data.foreach_set('value', np.tile(np.array([.0042, .0036, .0024, .0005]), n).astype(np.float32)); hc.attributes['position'].data.foreach_set('vector', (P0[:, None] + D[:, None] * np.linspace(0, 1, 4)[None, :, None]).astype(np.float32).ravel())
class Toa:
    """Corong pengeras suara. Mulut ke -Y lokal; arah(pan, tunduk)."""
    def __init__(s, loc, k=1, pan=0, tunduk=0, e=None):
        m = bahan(); s.p = empty('toa', loc, e); s.p['tempel'] = 1; s.p.scale = (k,) * 3; r = lambda q: .06 + .33 * q ** 1.9 + .035 * np.exp(-((q - 1) / .05) ** 2); lathe('mulut', lambda S, T: np.stack([r(S) * np.cos(T), .22 - S * .74, r(S) * np.sin(T) * .92], -1).reshape(-1, 3), 60, 30, m['cr'], s.p, .008); lathe('badan', lambda S, T: np.stack([np.interp(S, [0, .04, .8, 1], [0, .115, .125, .07]) * np.cos(T), .56 - S * .36, np.interp(S, [0, .04, .8, 1], [0, .115, .125, .07]) * np.sin(T)], -1).reshape(-1, 3), 32, 16, m['bs'], s.p, 0); lathe('lidah', lambda S, T: np.stack([np.interp(S, [0, .08, .75, 1], [0, .045, .105, .095]) * np.cos(T), -.30 + S * .32, np.interp(S, [0, .08, .75, 1], [0, .045, .105, .095]) * np.sin(T)], -1).reshape(-1, 3), 28, 14, m['cr'], s.p, 0); ball((0, .15, 0), (.065, .02, .065), m['gl'], s.p, 2); torus(.17, .014, m['bs'], s.p, (0, .02, 0), 'Y', 36, 8); batang([((a * .17, .02, 0), (a * .10, .02, -.40), .024) for a in (-1, 1)] + [((-.11, .02, -.40), (.11, .02, -.40), .03)], m['bs'], s.p); s.L = Vector(loc); s.arah(pan, tunduk)
    def arah(s, pan, tunduk, getar=0, t=0): s.p.rotation_euler = (tunduk + getar * sin(t * 73), 0, pan + getar * .7 * sin(t * 81 + 1)); s.p.location = s.L + Vector((getar * .4 * sin(t * 95), 0, getar * .5 * sin(t * 88)))
class Rantai:
    """Rantai melilit dua gagang pintu + gembok baja."""
    def __init__(s, c, e=None):
        m = bahan(); s.e = empty('rantai', c, e); s.e['tempel'] = 1; P = [np.array([.115 * cos(a) * 1.15, -.035 - .030 * abs(sin(a)) , .055 * sin(a) - .03 * (1 - abs(cos(a)))]) for a in np.linspace(pi * 1.5, pi * 3.5, 23)[:-1]]
        for i, p in enumerate(P): q = P[(i + 1) % len(P)]; o = torus(.0135, .0035, m['kr'], s.e, tuple((p + q) / 2), 'Y', 16, 6); d = Vector(q - p); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('X', 'Z') @ Matrix.Rotation(pi / 2 * (i % 2), 3, 'X').to_quaternion(); o.scale = (1.45, 1, 1)
        g = s.g = empty('gb', (0, -.075, -.105), s.e); box((0, 0, -.055), (.082, .036, .070), m['kn'], g, .009, seg=3); ball((0, -.0195, -.055), (.008, .003, .008), m['gl'], g, 2); box((0, -.0195, -.068), (.005, .003, .016), m['gl'], g, 0); [box((0, -.0185, z), (.066, .002, .004), m['ht'], g, 0) for z in (-.030, -.082)]; tube([(-.025, 0, -.025), (-.025, 0, .012), (-.015, 0, .034), (0, 0, .040), (.015, 0, .034), (.025, 0, .012), (.025, 0, -.025)], .0068, m['kr'], g, 12)
class Mushola:
    def __init__(s, lampu=0, jauh=True, e=None, tanah_=True):
        m = bahan(); g = random.Random(4); s.e = e; s.k = lampu; ob = lambda L, mt, nm, p=e: balok(L, mt, p, nm)
        if tanah_: tanah(-22, 22, -24, 24, lambda a, b: (b > -.9 and -7 < a < 6) or abs(a + 3.6) < .9 and b > -6, e=e)
        # badan mushola: pintu x -3.6, dua jendela lengkung
        W = [(-5.95, .09, 1.6, .9, .18, 3.2), (-4.55, .09, 1.6, .5, .18, 3.2), (-2.65, .09, 1.6, .5, .18, 3.2), (-1.25, .09, 1.6, .7, .18, 3.2), (-5.15, .09, .50, .7, .18, 1.0), (-2.0, .09, .50, .8, .18, 1.0), (-5.15, .09, 2.78, .7, .18, .84), (-2.0, .09, 2.78, .8, .18, .84), (-3.6, .09, 2.73, 1.4, .18, .94), (-6.31, 3.0, 1.6, .18, 6, 3.2), (-.99, 3.0, 1.6, .18, 6, 3.2), (-3.65, 5.9, 1.6, 5.3, .18, 3.2)]; ob(W, m['hj'], 'dinding'); ob([(-3.65, -.03, .30, 5.56, .06, .60)] and [(-5.36, -.02, .30, 2.12, .05, .62), (-1.90, -.02, .30, 2.0, .05, .62)], m['hj2'], 'plin'); ob([(-3.65, -.55, .05, 6.0, 1.30, .14), (-3.6, -1.30, -.01, 1.8, .34, .08)], m['sm'], 'lantai_teras')
        for x, w in ((-5.15, .7), (-2.0, .8)): ob([(x, .10, 1.68, w, .03, 1.36)], m['gl'], 'kaca'); ob([(x + (i - 1.5) * w / 4, .03, 1.68, .035, .03, 1.36) for i in range(4)] + [(x, .02, z, w + .1, .08, .07) for z in (1.0, 2.36)] + [(x + q * (w / 2 + .03), .02, 1.68, .07, .08, 1.40) for q in (-1, 1)], m['hj2'], 'kisi')
        ob([(-3.6 + q * .69, .02, 1.17, .09, .12, 2.12) for q in (-1, 1)] + [(-3.6, .02, 2.24, 1.47, .12, .09)], m['kt'], 'kusen')
        for q in (-1, 1): ob([(-3.6 + q * .325, .03, 1.16, .635, .05, 2.06)], m['kd'], 'daun_pintu'); ob([(-3.6 + q * .325, -.002, z, .44, .03, h) for z, h in ((.62, .70), (1.62, .84))], m['kt'], 'panel'); tube([(-3.6 + q * .085, .005, 1.05), (-3.6 + q * .085, -.045, 1.06), (-3.6 + q * .085, -.045, 1.24), (-3.6 + q * .085, .005, 1.25)], .011, m['bs'], e)
        s.r = Rantai((-3.6, -.030, 1.17), e); ob([(-3.6, -.02, 2.62, 1.5, .04, .30)], m['pt'], 'papan'); teks('MUSHOLA', .17, m['hj2'], e, (-3.6, -.045, 2.62))
        # atap tumpang + kubah
        def limas(z0, z1, a, b, cx=-3.65, cy=3.0): mesh('atap', [(cx - a, cy - a * 1.08, z0), (cx + a, cy - a * 1.08, z0), (cx + a, cy + a * 1.08, z0), (cx - a, cy + a * 1.08, z0), (cx - b, cy - b, z1), (cx + b, cy - b, z1), (cx + b, cy + b, z1), (cx - b, cy + b, z1)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)], m['gt'], e, False)
        limas(3.10, 4.45, 3.55, 1.7); ob([(-3.65, 3.0, 4.65, 2.9, 2.9, .5)], m['hj'], 'leher'); limas(4.85, 5.75, 2.0, .62); lathe('kubah', lambda S, T: np.stack([-3.65 + .78 * np.interp(S, [0, .12, .35, .6, .85, 1], [.80, .98, 1.0, .74, .26, .02]) * np.cos(T), 3.0 + .78 * np.interp(S, [0, .12, .35, .6, .85, 1], [.80, .98, 1.0, .74, .26, .02]) * np.sin(T), 5.70 + 1.25 * S], -1).reshape(-1, 3), 48, 26, m['sg'], e, 0); tube([(-3.65, 3, 6.9), (-3.65, 3, 7.5)], .022, m['bs'], e); batang([((-3.65 + .15 * cos(a), 3, 7.66 + .15 * sin(a)), (-3.65 + .15 * cos(a + .32), 3, 7.66 + .15 * sin(a + .32)), .035) for a in np.arange(-3.9, .5, .3)], m['sg'], e, 'bulan_s')
        s.b = mat('bohlam_m', (.8, .7, .5), .3, emit=WR, power=20 * lampu); tube([(-3.6, .0, 2.95), (-3.6, -.35, 3.0), (-3.6, -.42, 2.92)], .014, m['bs'], e); ball((-3.6, -.42, 2.86), .05, s.b, e, 3); s.l = light('POINT', (-3.6, -.50, 2.80), 70 * lampu, WR, .06, e)
        s.menara(m, ob); s.sekitar(m, ob, jauh)
    def nyala(s, q): s.l.data.energy = 70 * s.k * q; terang(s.b, 20 * s.k * q)
    def menara(s, m, ob):
        e = s.e; h = 1.0; y0 = TY - h + .08; F = lambda x0, x1, z0, z1: ((x0 + x1) / 2, y0, (z0 + z1) / 2, x1 - x0, .16, z1 - z0); a, b = TX - h, TX + h
        ob([F(a, b, -.1, 6.3), F(a, 1.92, 6.3, 7.95), F(2.54, b, 6.3, 7.95), F(a, b, 7.95, 8.95), F(a, 1.20, 8.95, 10.4), F(2.20, b, 8.95, 10.4), F(a, b, 10.4, 11.2)] + [(TX + q * (h - .08), TY + .08, 5.55, .16, 2 * h - .16, 11.3) for q in (-1, 1)] + [(TX, TY + h - .08, 5.55, 2 * h - .32, .16, 11.3)], m['bt'], 'menara'); ob([(TX, TY, LZ - .06, 1.68, 1.68, .12), (TX, TY, 6.24, 1.68, 1.68, .12), (TX, TY, 10.95, 1.68, 1.68, .1)], m['bt'], 'lantai_m'); ob([(TX, TY, 11.25, 2.36, 2.36, .16)] + [(TX, TY, z, 2.10, 2.10, .10) for z in (3.1, 5.9)] + [(TX + q * 1.02, TY, 8.45, .06, 2.10, .10) for q in (-1, 1)] + [(TX, TY + q * 1.02, 8.45, 2.10, .06, .10) for q in (-1, 1)], m['sm'], 'lis'); ob([(TX + q * 1.08, TY, 11.55, .10, 2.26, .46) for q in (-1, 1)] + [(TX, TY + q * 1.08, 11.55, 2.06, .10, .46) for q in (-1, 1)], m['hj'], 'pagar_a'); ob([(1.17, .20, 9.67, .07, .10, 1.52), (2.23, .20, 9.67, .07, .10, 1.52), (1.7, .20, 8.92, 1.2, .16, .07), (1.7, .20, 10.43, 1.2, .12, .07)], m['hj2'], 'kusen_j')
        batang([((TX, .60, 11.3), (TX, .60, 12.35), .06), ((TX, TY, 11.3), (TX, TY, 14.0), .035), ((TX, .60, 12.0), (TX, TY, 11.4), .03)], m['bs'], e, 'tiang_t'); s.c = Toa((TX, .42, 12.42), 1.15, 0, .08, e); s.c2 = Toa((TX + .55, TY + .4, 12.3), .8, 2.1, .1, e); batang([((TX + .55, TY + .4, 11.3), (TX + .55, TY + .4, 12.0), .05)], m['bs'], e, 'tiang_u'); tube([(TX + .1, .35, 12.0), (TX - .4, .12, 11.0), (TX - .72, .26, 9.0), (TX - .80, .27, 4), (TX - .85, .28, .2)], .012, m['ht'], e)
        # bordes + tangga besi sempit di muka menara
        L = [((1.55, -.70, 6.22), (3.05, -.70, 6.22), .07), ((1.55, .28, 6.22), (3.05, .28, 6.22), .07)] + [((x, -.70, 6.22), (x, .28, 6.22), .05) for x in (1.55, 3.05)] + [((1.6, -.70, 6.2), (1.6, .28, 5.3), .05), ((2.6, -.70, 6.2), (2.6, .28, 5.3), .05)] + [((x, -.70, 6.24), (x, -.70, 7.15), .035) for x in (1.55, 2.05, 2.55)] + [((1.55, -.70, z), (2.62, -.70, z), .03) for z in (6.7, 7.13)] + [((1.55, -.70, z), (1.55, .28, z), .03) for z in (6.7, 7.13)]; ob([(1.58 + i * .115, -.21, 6.265, .09, .96, .02) for i in range(13)], m['bs'], 'pelat_b'); A_, B_ = np.array([5.75, 0]), np.array([3.05, 6.25]); n = 26; s.tg = lambda u: A_ + (B_ - A_) * u
        for y in (-.62, -.04): L += [((5.75, y, 0), (3.05, y, 6.25), .055), ((5.75, y, .92), (3.05, y, 7.15), .03)] + [((*(lambda q: (q[0], y, q[1]))(s.tg(u)),), (*(lambda q: (q[0], y, q[1] + .92))(s.tg(u)),), .026) for u in np.linspace(.06, .98, 8)]
        L += [((4.4, y, 0), (4.4, y, 3.1), .06) for y in (-.62, -.04)] + [((4.4, -.62, 1.2), (4.4, -.04, 2.6), .03)]; batang(L, m['bs'], e, 'tangga'); ob([(*(lambda q: (q[0], -.33, q[1]))(s.tg((i + 1) / (n + 1))), .20, .54, .02) for i in range(n)], m['bs'], 'anak_t')
        s.p = empty('engsel', (1.93, .27, 6.32), e); s.p['tempel'] = 1; balok([(.30, 0, .80, .59, .03, 1.58)], m['pb'], s.p, 'daun_b'); batang([((.03, -.022, z), (.57, -.022, z), .03) for z in (.12, .80, 1.48)] + [((.03, -.022, .12), (.57, -.022, .80), .022)], m['bs'], s.p, 'rusuk'); tube([(.50, -.02, .70), (.50, -.07, .72), (.50, -.07, .86), (.50, -.02, .88)], .009, m['kr'], s.p); s.buka(0)
    def buka(s, a): s.p.rotation_euler.z = -a
    def sekitar(s, m, ob, jauh):
        e = s.e; tube([(-1.75, -2.1, -.1), (-1.75, -2.1, 4.1)], .05, m['bs'], e); tube([(-1.75, -2.1, 4.05), (-1.75, -2.4, 4.35), (-1.75, -3.0, 4.38)], .028, m['bs'], e); organic([('c', (-1.75, -2.95, 4.37), (-1.75, -3.35, 4.34), .06, .085)], .02, m['bs'], e, 3); ball((-1.75, -3.20, 4.28), (.055, .13, .03), mat('kaca_l', (.20, .22, .19), .15, coat=1), e, 3)
        ob([(-7.6, -1.2, .45, .3, 3.0, .9), (-7.25, -1.2, .06, .5, 3.0, .12)], m['hj'], 'wudhu'); [tube([(-7.45, y, .72), (-7.33, y, .72), (-7.33, y, .64)], .014, m['kr'], e) for y in (-2.2, -1.5, -.8, -.1)]
        if not jauh: return
        ob([(0, 9.5, .7, 40, .16, 1.5)], m['hj'], 'tembok'); [ob([(x, 9.42, .8, .3, .3, 1.75)], m['sm'], 'pilar') for x in range(-18, 20, 4)]
        P0 = [o for o in bpy.data.objects]
        for i, (x, y) in enumerate(((5.6, 4.2), (6.6, 5.6), (-8.4, 5.5), (7.8, 2.6), (-9.6, 2.2), (9.2, -3.5), (-9.5, -5.5), (-8.3, -8.6))): pisang(x, y, i, 1.8 + .25 * (i % 4))
        for i, (x, y) in enumerate(((9.5, 11.5), (-9, 12), (3.2, 12.5), (13, 4), (-14, 0), (12.5, -9), (-12.5, -10.5))): bambu(x, y, i + 3, 15, 8.5 + i % 3)
        if e: [o.__setattr__('parent', e) for o in bpy.data.objects if o not in P0 and o.parent is None]
def bulan_(k=1, d=0): light('AREA', (-10, -15, 18), 2100 * k, BL, 5, target=(0, 0, 4)); light('AREA', (12, 8, 15), 900 * k, BL, 4, target=(0, 0, 5), gl=False)
class Rumah:
    """Teras rumah papan mendatar. Muka y=0, lantai .20, tepi teras y=-2.3; halaman ke -Y."""
    def __init__(s, lampu=1, dinding=True):
        m = bahan(); g = random.Random(7); s.k = lampu; L = []
        for i in range(17):
            z = .30 + i * .175
            for x0, x1 in (((-3.4, -.95), (.05, 1.35), (2.45, 3.4)) if .85 < z < 2.05 else ((-3.4, -.95), (.05, 3.4)) if z < 2.25 else ((-3.4, 3.4),)): L.append(((x0 + x1) / 2, g.uniform(-.006, .004), z, x1 - x0, .03, .170))
        if dinding: balok(L, m['kp'], None, 'dinding')
        balok([(q, -.02, 1.24, .09, .08, 2.12) for q in (-.99, .09)] + [(-.45, -.02, 2.30, 1.18, .08, .09)] + [(q, -.02, 1.48, .08, .08, 1.36) for q in (1.33, 2.47)] + [(1.9, -.02, z, 1.22, .08, .08) for z in (.84, 2.12)] + [(1.9 + q * .28, -.01, 1.48, .04, .03, 1.24) for q in (-1, 0, 1)], m['kt'], None, 'kusen'); s.jd = mat('kaca_j', (.035, .045, .038), .1, emit=WR, power=.45 * lampu, coat=1); balok([(1.9, .025, 1.48, 1.14, .01, 1.24)], s.jd, None, 'kaca'); balok([(-.4, 2.8, 1.4, 4, .04, 2.8), (3.42, 1.4, 1.6, .04, 2.8, 3), (-3.42, 1.4, 1.6, .04, 2.8, 3)], m['gl'], None, 'dalam')
        e = empty('pintu', (-.97, .04, .21)); e.rotation_euler.z = 1.30; balok([(.50, 0, 1.0, .98, .04, 1.98)], m['kd'], e, 'daun_p'); balok([(.50, q * .026, z, .66, .014, h) for q in (-1, 1) for z, h in ((.52, .66), (1.46, .72))], m['kt'], e, 'panel')
        tl = mat('ubin', (.215, .165, .105), .32, color2=(.130, .105, .072), nscale=3.5, coat=.35); balok([(0, -1.15, .09, 6.8, 2.32, .18)], m['sm'], None, 'lantai_teras'); balok([(-3.2 + i * .40, -.20 - j * .40, .192, .392, .392, .016) for i in range(17) for j in range(6)], tl, None, 'lantai_u'); rt = []
        for _ in range(16):
            p = np.array([g.uniform(-2.9, 2.9), g.uniform(-2.1, -.2)]); a = g.uniform(0, 6)
            for _ in range(5): a += g.uniform(-.9, .9); q = p + .12 * np.array([cos(a), sin(a)]); (-2.2 < q[1] < -.05) and rt.append(((*p, .2003), (*q, .2003), .004)); p = q
        batang(rt, m['gl'], None, 'lantai_retak'); T = [(q, -2.15, 1.36, .12, .12, 2.36) for q in (-3.1, -1.25, 3.1)] + [(0, -2.15, 2.56, 6.8, .10, .12), (-2.18, -2.15, .98, 1.75, .07, .06), (-2.18, -2.15, .34, 1.75, .06, .05)] + [(-2.95 + i * .22, -2.15, .66, .035, .035, .60) for i in range(8)]; balok(T, m['kt'], None, 'tiang_t'); n = 210; X = np.linspace(-3.9, 3.9, n)
        for a, b, c, d in ((-2.75, 2.42, .2, 3.16), (.0, 3.14, 3.4, 4.8)): V = [(x, a + (c - a) * j / 8, b + (d - b) * j / 8 + .022 * abs(sin(x * 13)) + .02 * (j % 2)) for j in range(9) for x in X]; o = mesh('atap', V, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(8) for i in range(n - 1)], m['gt'], None, False); o.modifiers.new('t', 'SOLIDIFY').thickness = .02
        # kursi rotan (1.05, -.85) dan meja (.30, -.95)
        e = s.ku = empty('kursi', (1.05, -.85, .20)); an = lambda S, T: np.stack([(.33 + .03 * S) * np.cos(T), (.33 + .05 * S) * np.sin(T), .44 + S * np.interp(np.sin(T), [-1, .05, .5, 1], [.20, .22, .46, .55])], -1).reshape(-1, 3); lathe('sandaran', an, 64, 12, mat('anyam', (.31, .20, .09), .55, pola=('kotak', (.12, .07, .03), .035), bump=.5, bscale=90), e, .014, lambda a, t: t < pi + .32 or t > 2 * pi - .32); lathe('dudukan', lambda S, T: np.stack([.345 * S * np.cos(T), .345 * S * np.sin(T), .435 + .012 * S], -1).reshape(-1, 3), 48, 6, m['rt'], e, .03); [tube([(.27 * cos(a), .27 * sin(a), .43), (.30 * cos(a), .30 * sin(a), 0)], .019, m['rt'], e, 8) for a in (pi / 4, 3 * pi / 4, 5 * pi / 4, 7 * pi / 4)]; torus(.27, .010, m['rt'], e, (0, 0, .20), 'Z', 40, 8); [tube([((.36) * cos(t), (.38) * sin(t), .44 + float(np.interp(sin(t), [-1, .05, .5, 1], [.20, .22, .46, .55]))) for t in np.linspace(-.32, pi + .32, 22)], .017, m['rt'], e, 8)]
        e = empty('meja', (.30, -1.02, .20)); balok([(0, 0, .52, .46, .46, .03)] + [(a * .18, b * .18, .25, .04, .04, .50) for a in (-1, 1) for b in (-1, 1)] + [(0, 0, .18, .38, .38, .02)], m['kt'], e, 'meja_k')
        s.b = mat('bohlam', (1, .8, .5), .3, emit=WR, power=24 * lampu); tube([(.6, -1.1, 2.85), (.6, -1.1, 2.38)], .004, m['ht']); ball((.6, -1.1, 2.33), .036, s.b, None, 3); s.l = light('POINT', (.6, -1.1, 2.25), 52 * lampu, WR, .05)
        tanah(-26, 26, -52, 2.4, lambda a, b: abs(a) < 3.7 and b > -2.8, 4); [pisang(x, y, i + 20, 2) for i, (x, y) in enumerate(((-4.6, -.6), (4.9, .5), (-5.4, 1.4), (5.7, -1.4)))]
    def nyala(s, k): s.l.data.energy = 52 * s.k * k; terang(s.b, 24 * s.k * k); terang(s.jd, .45 * s.k * k)
class Lentera:
    """Lentera baterai bergagang; digantung di tangan atau diletakkan."""
    def __init__(s, kuat=26):
        m = bahan(); s.p = empty('lentera'); s.p['tempel'] = 1; e = s.e = empty('lt', (0, 0, -.245), s.p); L = lambda r, z: lambda S, T: np.stack([np.interp(S, *r) * np.cos(T), np.interp(S, *r) * np.sin(T), z[0] + (z[1] - z[0]) * S], -1).reshape(-1, 3); lathe('alas', L(([0, .02, .1, .85, .95, 1], [0, .062, .066, .064, .052, 0]), (0, .062)), 36, 20, m['ku'], e, 0); lathe('topi', L(([0, .05, .4, .85, 1], [.0, .056, .060, .030, 0]), (.165, .215)), 36, 20, m['ku'], e, 0); [tube([(.052 * cos(a), .052 * sin(a), .055), (.052 * cos(a), .052 * sin(a), .172)], .0032, m['ht'], e, 6) for a in (.5, 2.07, 3.64, 5.21)]; s.b = mat('tabung', (1, .85, .6), .3, emit=LT, power=22, fog=False); o = lathe('tabung', L(([0, .05, .95, 1], [0, .026, .026, 0]), (.062, .165)), 24, 10, s.b, e, 0); o.visible_shadow = False; tube([(.054, 0, .175), (.058, 0, .215), (.03, 0, .243), (0, 0, .247), (-.03, 0, .243), (-.058, 0, .215), (-.054, 0, .175)], .0035, m['bs'], e, 8); s.l = light('POINT', (0, 0, .115), kuat, LT, .022, e, gl=False); s.k = kuat
    def redup(s, k): s.l.data.energy = s.k * k; terang(s.b, 22 * k)
    def tangan(s, n, k='r', ay=0, k2=1): bpy.context.view_layer.update(); p = titik(n, 'middle_01_' + k, True) + Vector((0, 0, -.012)); s.p.rotation_mode = 'XYZ'; s.p.location = p; s.p.rotation_euler = (ay, ay * .4, n.r.rotation_euler.z); s.redup(k2)
    def lantai(s, x, y, z, rz=0): s.p.location = (x, y, z + .245); s.p.rotation_euler = (0, 0, rz)
class Bayang:
    """Sosok abu-abu ramping tanpa wajah. Menghadap -Y; lengan panjang lewat raih(sisi, titik)."""
    A, L2 = .52, .50
    def __init__(s, loc, rz=0):
        M = mat('bayang', (.030, .034, .032), .9, color2=(.012, .014, .013), nscale=4, bump=.7, bscale=22); r = s.r = empty('bayang', loc); r['tempel'] = 1; r.rotation_euler.z = rz; organic([('c', (0, .02, .05), (0, 0, 1.05), .11, .095), ('c', (0, 0, 1.05), (0, -.02, 1.62), .085, .125), ('c', (-.165, -.01, 1.69), (.165, -.01, 1.69), .050, .050), ('c', (0, -.02, 1.68), (0, -.075, 1.90), .042, .036), ('s', (0, -.105, 2.02), (.074, .092, .135)), ('s', (0, -.140, 1.94), (.045, .055, .075))], .014, M, r, 5); s.L = {}
        for k, q in (('l', 1), ('r', -1)):
            a = empty('lengan', (0, 0, 0)); b = empty('hasta', (0, 0, 0)); a['tempel'] = b['tempel'] = 1; organic([('c', (0, 0, 0), (0, 0, -s.A), .040, .026)], .010, M, a, 4); J_ = [('c', (0, 0, 0), (0, 0, -.42), .026, .018), ('c', (0, 0, -.42), (0, 0, -.50), .026, .030)]
            for i in range(4): x = (i - 1.5) * .019; J_ += [('c', (x, 0, -.50), (x * 1.5, -.012, -.60), .0095, .0080), ('c', (x * 1.5, -.012, -.60), (x * 1.6, -.045, -.69 + .01 * abs(i - 1.5)), .0080, .0045)]
            J_ += [('c', (.03 * q, 0, -.45), (.055 * q, -.03, -.54), .010, .006)]; organic(J_, .0055, M, b, 3); s.L[k] = (a, b, Vector((.170 * q, -.01, 1.69)))
        [s.raih(k, None) for k in 'lr']
    def raih(s, k, T, siku=(0, 0, -1)):
        bpy.context.view_layer.update(); a, b, p = s.L[k]; W = s.r.matrix_world; S = W @ p; T = Vector(T) if T is not None else W @ (p + Vector((.06 if k == 'l' else -.06, -.03, -.98))); d = T - S; n = min(d.length, s.A + s.L2 - .012); d.normalize(); c = (s.A ** 2 + n * n - s.L2 ** 2) / (2 * s.A * n); h = Vector(siku); h = (h - d * h.dot(d)); h = h.normalized() if h.length > .05 else d.orthogonal().normalized(); E = S + d * s.A * c + h * s.A * math.sqrt(max(0, 1 - c * c))
        for o, u, v in ((a, S, E), (b, E, S + d * n)): o.matrix_world = Matrix.Translation(u) @ (v - u).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
def ayah(loc, rz=0): return Manusia(TB, 'ayah', loc, rz, warna={'baju': (.060, .066, .074), 'bawahan': (.105, .066, .036), 'sepatu': (.012, .012, .013), 'sol': (.016, .016, .017), 'kancing': (.18, .17, .14)}, pola={'baju': ('kotak', (.105, .050, .036), .070), 'bawahan': ('kotak', (.055, .032, .018), .11)})
def anak(loc, rz=0): return Manusia(TB, 'anak', loc, rz, warna={'baju': (.205, .212, .205), 'celana': (.020, .020, .023)})
def kd(t, s=0): return 1 if int(t * 24 + s * 31) % 83 < 3 else 0
def lampu_muka(p, k=6, w=BL, d=(-.9, -1.3, .7), sz=.5): return light('AREA', tuple(Vector(p) + Vector(d)), k, w, sz, target=p, gl=False)
def redup_l(t): return 1 + .06 * sin(t * 9) + .05 * sin(t * 23)
KX, KY, KZ = 1.05, -.83, .665   # kursi rotan
def duduk_t(n, q=1, maju=5):
    """q=1 duduk di kursi rotan, 0 berdiri di depannya; telapak kaki tetap."""
    b = n.r.data.bones; L = (b['calf_l'].head_local - b['thigh_l'].head_local).length; duduk(n, KX, KY, KZ, 0, maju, 6, 84)
    if q >= 1: return
    zd, yd = n.r.location.z, n.r.location.y; z0 = .20 + n.m['sol']; yk = yd - L * sin(math.radians(84)); th = 84 * q
    for k, a in (('l', 1), ('r', -1)): n.putar('thigh_' + k, -th, 0, 6 * a * q); n.putar('calf_' + k, th); n.putar('foot_' + k)
    c = lambda a: L * cos(math.radians(a)); zz = zd + c(th) - c(84); n.r.location = (KX, yk + L * sin(math.radians(th)), zd + (z0 - zd) * (c(th) - c(84)) / (L - c(84))); n.z = n.r.location.z; lean = 30 * sin(pi * min(1, max(0, q))) + maju * q; n.putar('spine_01', lean); n.putar('spine_02', lean * .5)
def pangku(n): duduk_t(n); bpy.context.view_layer.update(); [n.jari(k, 16) for k in 'lr']; return {k: raih2(n, k, (KX + a * .16, KY - .36, KZ + .20), 'middle_01') for k, a in (('l', 1), ('r', -1))}
LM = (.30, -1.02, .735)   # titik lentera di meja
# ---------- shot
def s01a():
    suasana(.020); R = Mushola(1); bulan_(.95); K = Kabut(18, (-10, 10, -3, 8, .1, 1.1), (1.2, 2.6), .045); c = Cam(27); tp = (J('padam') or 2.9) + .15
    def u(t, d): R.nyala(kedip(t, 3, .10 + .4 * (t > tp - .7)) if t < tp else (.3 if tp + .12 < t < tp + .20 else 0)); K.update(t); a, b = shake(t, .009); e = ease(t / d); c.at((-4.6 + .8 * e + a, -14.6 + 1.7 * e, 1.5 + b), (-.75, 0, 4.9 + .4 * e))
    return u
def s02a():
    suasana(.024); R = Mushola(0); bulan_(1.1); K = Kabut(8, (-8, 2, -3.5, -1, .05, .5), (.6, 1.3), .03, 5); c = Cam(33)
    def u(t, d): K.update(t); a, b = shake(t, .006); e = ease(t / d); c.at((-4.7 + 1.25 * e + a, -7.6 + .5 * e, 1.45 + b), (-3.2 + .45 * e, 0, 1.95))
    return u
def s03a():
    suasana(.024); R = Rumah(1); light('AREA', (-6, -11, 9), 700, BL, 3, target=(0, 0, 1)); n = ayah((0, 0, .2)); V = pangku(n); lt = Lentera(9); lt.lantai(*LM, .4); lampu_muka(titik(n, 'head', False), 3.5, WR, (-.8, -1.4, .3), .5); c = Cam(36)
    def u(t, d): duduk_t(n, 1, 5 + sin(t * 1.3)); [pasang(n, k, V[k]) for k in 'lr']; n.kepala(x=6 + 8 * ease((t - 2.6) / .8), z=-14 + 30 * ease((t - .8) / 1.2) - 22 * ease((t - 3.0) / 1)); n.ekspresi(sedih=.25, kedip=kd(t)); n.rambut(t, .1); R.nyala(kedip(t, 6, .03)); a, b = shake(t, .006); e = ease(t / d); c.at((-.55 + .35 * e + a, -4.75 + .35 * e, 1.40 + b), (.62, -.6, 1.02))
    return u
def s04a():
    suasana(.024); R = Rumah(1); light('AREA', (-5, -9, 7), 420, BL, 2, target=(1, -.8, 1.2)); n = ayah((0, 0, .2)); V = pangku(n); h = titik(n, 'head', False); lt = Lentera(10); lt.lantai(*LM, .4); lampu_muka(h + Vector((0, -.05, .08)), 7, BL, (.9, -1.1, .3), .4); c = Cam(58, fstop=2.8); tm = (J('mati') or 1.6) + .12
    def u(t, d): R.nyala(kedip(t, 4, .10) if t < tm else (.35 if tm + .10 < t < tm + .17 else 0)); duduk_t(n); [pasang(n, k, V[k]) for k in 'lr']; w = ease((t - tm - .30) / .25); n.putar('spine_03', 3 * w, 0, -10 * w); n.kepala(x=12 - 14 * w, z=20 - 46 * w); n.ekspresi(kaget=.5 * w, takut=.35 * w, kedip=kd(t) if t < tm else 0); n.rambut(t, .1); lt.redup(redup_l(t)); a, b = shake(t, .004); e = ease(t / d); c.at((h.x - .42 + a, h.y - 1.62 + .14 * e, h.z + .05 + b), (h.x, h.y, h.z + .055), 1.62 - .14 * e)
    return u
def s04b():
    suasana(.0125, (.0100, .0175, .0130), (.0145, .0230, .0175)); R = Rumah(0, False); [o.__setattr__('hide_render', True) for o in bpy.data.objects if o.name.split('.')[0] in ('kusen', 'kaca', 'dalam', 'atap', 'tiang_t')]; n = ayah((0, 0, .2)); V = pangku(n); lt = Lentera(9); lt.lantai(*LM, .4); e0 = empty('jauh', (.4, -31, 0)); e0.rotation_euler.z = pi; Q = Mushola(0, False, e0, False); light('AREA', (9, -14, 17), 2600, BL, 4, target=(-1.2, -32, 5)); light('AREA', (-12, -44, 15), 1300, BL, 4, target=(-1, -32, 6), gl=False); [bambu(x, y, i + 40, 14, 8) for i, (x, y) in enumerate(((-8.5, -36), (9.5, -37), (6, -40), (-13, -27), (13.5, -26)))]; h = titik(n, 'head', False); c = Cam(38); K = Kabut(12, (-10, 10, -27, -16, .1, 1.0), (1.3, 2.8), .045, 4)
    def u(t, d): duduk_t(n); [pasang(n, k, V[k]) for k in 'lr']; n.kepala(x=-4, z=-14 + 3 * sin(t * .7)); n.rambut(t, .1); lt.redup(redup_l(t)); K.update(t); Q.c.arah(0, .05, .002, t); a, b = shake(t, .006); e = ease(t / d); c.at((1.44 - .04 * e + a, .85 - .12 * e, 1.74 + b), (-.35, -20, 4.0 + .4 * e))
    return u
def s05a():
    suasana(.024); R = Rumah(0); light('AREA', (-5, -9, 7), 520, BL, 2, target=(.8, -.8, 1.2)); n = ayah((0, 0, .2)); V = pangku(n); lt = Lentera(16); lt.lantai(*LM, 0); G = Vector((LM[0], LM[1], LM[2] + .26)); tb = (J('berdiri') or 3.6) - .35; duduk_t(n, 0); bpy.context.view_layer.update(); V1 = raih2(n, 'r', (.44, -1.32, 1.02), 'middle_01'); Vm = None; duduk_t(n, .55); bpy.context.view_layer.update(); Vm = raih2(n, 'r', G, 'middle_01'); lampu_muka((1.0, -1.1, 1.6), 5, BL, (.6, -1.5, .5), .5); c = Cam(34)
    def u(t, d):
        s = t - tb; q = 1 - .45 * ease(s / .75) - .55 * ease((s - 1.05) / .75); r = ease(s / .7); r2 = ease((s - 1.0) / .75); duduk_t(n, q); L0 = [4, n.ln, 14, 6]; pasang(n, 'l', campur(V['l'], L0, 1 - q)); pasang(n, 'r', campur(campur(V['r'], Vm, r), V1, r2)); n.jari('r', 16 + 40 * ease((s - .65) / .25)); n.kepala(x=4 + 16 * r * (1 - r2) - 4 * r2, z=-22 - 14 * r * (1 - r2)); n.ekspresi(takut=.5, kaget=.35 * (t < 1.5), kedip=kd(t)); n.rambut(t, .1); lt.redup(redup_l(t))
        if s > .95: bpy.context.view_layer.update(); H = titik(n, 'middle_01_r', True); k = ease((s - .95) / .25); p = Vector((LM[0], LM[1], LM[2] + .245)).lerp(H + Vector((0, 0, -.012)), k); lt.p.location = p; lt.p.rotation_euler = (.06 * sin(t * 6) * k, .05 * sin(t * 5) * k, 0)
        else: lt.lantai(*LM, 0)
        a, b = shake(t, .006); e = ease(t / d); c.at((-.75 + .1 * e + a, -4.55 + .2 * e, 1.38 + b), (.68, -.8, 1.10 + .14 * e))
    return u
def jalan_l(n, lt, V, t, j, rz, x, y, cepat=.25): n.r.rotation_euler.z = rz; n.r.location.x, n.r.location.y = x, y; n.langkah(j, cepat, .7); pasang(n, 'r', V); n.jari('r', 58); lt.tangan(n, 'r', .10 * sin(j * 5), redup_l(t))
def bawa(n, z=.92): n.diam(); bpy.context.view_layer.update(); w = n.r.matrix_world; return raih2(n, 'r', w @ Vector((-.24, -.24, z)), 'middle_01')
def s06a():
    suasana(.024); R = Mushola(0); bulan_(.9); n = ayah((-3.1, -9.2, 0), pi); lt = Lentera(34); V = bawa(n); c = Cam(31); X, Y = Vector((-2.75, -9.0, 0)), Vector((-3.45, -3.0, 0)); r = pi + math.atan2(-(Y - X).x, (Y - X).y) * 1.0
    def u(t, d): j = 1.72 * t; q = X + (Y - X).normalized() * j; jalan_l(n, lt, V, t, j, r, q.x, q.y); n.kepala(x=-2, z=6 * sin(t * 1.7)); n.rambut(t, .3); a, b = shake(t, .014); c.at((q.x + .62 + a, q.y - 2.15, 1.72 + b), (q.x - .15, q.y + 2.5, 1.38))
    return u
def s06b():
    suasana(.024); R = Mushola(0, False); bulan_(.55); n = ayah((-3.05, -2.05, 0), pi + .12); lt = Lentera(30); V = bawa(n, 1.0); c = Cam(34)
    def u(t, d): n.diam(t * .4); pasang(n, 'r', V); n.jari('r', 58); n.kepala(z=8 * sin(t * 1.4), x=6); lt.tangan(n, 'r', .05 * sin(t * 4), redup_l(t)); n.rambut(t, .2); a, b = shake(t, .007); e = ease(t / d); c.at((-4.55 + .15 * e + a, -4.45 + .35 * e, 1.50 + b), (-3.45, -.1, 1.38))
    return u
def s07a():
    suasana(.024); R = Mushola(0, False); bulan_(.35); l = light('POINT', (-2.9, -1.0, 1.25), 20, LT, .03, gl=False); c = Cam(56)
    def u(t, d): l.data.energy = 30 * redup_l(t); l.location = (-2.95 + .05 * sin(t * 2), -1.0, 1.22 + .03 * sin(t * 3)); s = math.exp(-t * .9); R.r.g.rotation_euler = (.05 * s * sin(t * 7), .20 * s * sin(t * 6), 0); a, b = shake(t, .005); e = ease(t / d); c.at((-4.10 + .10 * e + a, -1.42 + .22 * e, 1.30 + b), (-3.585, -.05, 1.10))
    return u
def s07b():
    suasana(.012); R = Mushola(0); bulan_(.95); c = Cam(40); ts = J('salam') or 1.5
    def u(t, d): R.c.arah(.05, .10, .006 * (t > ts) + .0005, t); a, b = shake(t, .009); e = ease(t / d); c.at((-.55 + a, -4.6, 1.2 + b), (1.55, .2, 9.1 + 1.0 * e))
    return u
def s08a():
    suasana(.024); R = Mushola(0); bulan_(1.0); n = ayah((.55, -3.3, 0), pi - .25); latar(); lt = Lentera(9); V = bawa(n, .98); n.kepala(x=-26); bpy.context.view_layer.update(); h = titik(n, 'head', False); f = Vector((sin(pi - .25), -cos(pi - .25), 0)); sd = Vector((-f.y, f.x, 0)); VL = raih2(n, 'l', h + f * .17 + sd * .085 + Vector((0, 0, .05)), 'middle_01'); lampu_muka(h, 7, BL, (.9, 1.4, .3), .5); c = Cam(36); tb = J('berteriak') or 2.2
    def u(t, d): n.diam(t * .3); pasang(n, 'r', V); n.jari('r', 58); q = ease((t - tb + .6) / .5); pasang(n, 'l', campur([4, n.ln, 14, 6], VL, q)); n.jari('l', 12); ad = tb - .1 < t < d - .15; n.putar('spine_03', -8 * q); n.kepala(x=-12 - 16 * q, z=4 * sin(t)); n.ekspresi(takut=.45, teriak=(.35 + .6 * abs(sin(t * 8))) * ad, kedip=kd(t) * (not ad)); lt.tangan(n, 'r', .05 * sin(t * 5), redup_l(t)); n.rambut(t, .25); a, b = shake(t, .007 + .005 * ad); e = ease(t / d); c.at((1.75 - .1 * e + a, -1.35 - .15 * e, 1.12 + b), (.50, -3.25, 1.36))
    return u
def s08b():
    suasana(.018); R = Mushola(0); bulan_(.75); K = Kabut(16, (-9, 9, -4, 6, .1, 1.0), (1.1, 2.4), .045, 7); n = ayah((.55, -3.3, 0), pi - .25); lt = Lentera(20); V = bawa(n); c = Cam(26)
    def u(t, d): n.diam(t * .3); pasang(n, 'r', V); n.jari('r', 58); n.kepala(x=-26); lt.tangan(n, 'r', .03 * sin(t * 3), redup_l(t)); n.rambut(t, .2); K.update(t); a, b = shake(t, .007); e = ease(t / d); c.at((7.6 + .5 * e + a, -11.6 - .8 * e, 1.6 + b), (-.75, 0, 4.7))
    return u
def s09a():
    suasana(.014); R = Mushola(0); bulan_(1.05); light('AREA', (-.5, -4.5, 9), 60, BL, .8, target=(2.2, .2, 7), gl=False); c = Cam(54); tp = (J('pintu') or 3) - .15
    def u(t, d): w = ease((t - tp) / 1.6); R.buka(1.75 * w); R.c.arah(.05, .1); a, b = shake(t, .009); e = ease(t / d); c.at((.55 + .2 * e + a, -8.6 + .3 * e, 1.1 + b), (2.15, 0, 6.2 + .7 * e))
    return u
def s09b():
    suasana(.024); R = Mushola(0); bulan_(.8); latar(); n = ayah((1.05, -3.0, 0), pi); n.diam(); n.kepala(x=-24); bpy.context.view_layer.update(); h = titik(n, 'head', False); lampu_muka(h, 7, BL, (-.7, 1.2, .5), .4); light('POINT', (1.35, -2.55, .95), 5, LT, .04); c = Cam(62, fstop=3.2)
    def u(t, d): n.diam(t * .3); n.kepala(x=-20 - 6 * ease(t / 1.0), z=-4); n.ekspresi(takut=.75, kaget=.45, kedip=0); n.rambut(t, .2); a, b = shake(t, .005); e = ease(t / d); c.at((h.x - .42 + a, h.y + 1.48 - .12 * e, h.z - .10 + b), (h.x, h.y, h.z + .06), 1.52 - .12 * e)
    return u
def s10a():
    suasana(.024); R = Mushola(0); bulan_(.75); n = ayah((1.15, -1.75, 0), pi); lt = Lentera(15); V = bawa(n, 1.02); h = titik(n, 'head', False); lampu_muka(h, 6, BL, (1.3, .7, .4), .5); c = Cam(33); tm = (J('sendirian') or 2.8) + .1
    def u(t, d):
        q = ease((t - tm) / 1.0); g = sin(pi * q); n.diam(t * .3); n.putar('thigh_r', 16 * g, -4); n.putar('calf_r', 22 * g); n.putar('thigh_l', -10 * g, 4); n.r.location.y = -1.75 - .42 * q; pasang(n, 'r', V); n.jari('r', 58); gm = ease((t - tm) / .6); n.putar('spine_03', -5 * gm); n.kepala(x=-14 - 12 * gm, z=8 * sin(t * .9) * (1 - gm)); n.ekspresi(takut=.45 + .4 * gm, kaget=.5 * gm, kedip=kd(t) * (1 - gm)); lt.tangan(n, 'r', (.03 + .09 * gm) * sin(t * 21), redup_l(t) * (1 - .25 * gm * abs(sin(t * 17)))); n.rambut(t, .2); a, b = shake(t, .007); e = ease(t / d); c.at((4.05 - .15 * e + a, -2.95 - .1 * e, 1.35 + b), (1.25, -1.62, 1.34))
    return u
ANX, ANY_ = 1.70, 1.02
def latar(): [bambu(x, y, i + 60, 14, 7.5) for i, (x, y) in enumerate(((-3.5, -15), (1.2, -17), (-7.5, -12), (6, -15)))]; [pisang(x, y, i + 70, 2) for i, (x, y) in enumerate(((-1.4, -11.5), (-4.6, -10.5), (3.4, -12.5)))]
def kain(): ball((1.05, -4.93, .085), (.235, .40, .13), mat('sarung_k', (.105, .066, .036), .86, color2=(.055, .034, .019), nscale=9, pola=('kotak', (.055, .032, .018), .11), bump=.3, bscale=40), None, 4)['tempel'] = 1
def ruang_atas(k=1): light('AREA', (1.35, 1.35, 8.2), 24 * k, (.50, .82, .60), .5, target=(1.7, 2.12, 9.9), gl=False); light('AREA', (2.2, 1.2, 8.3), 13 * k, (.50, .82, .60), .4, target=(1.9, 2.1, 9.6), gl=False)
def s11a():
    suasana(.012); R = Mushola(0, False); bulan_(.55); ruang_atas(); n = anak((ANX + .06, ANY_, LZ), pi / 2); T_ = Toa((2.24, ANY_, LZ + 1.62), .55, -pi / 2, 0); g = Bayang((1.17, 1.62, LZ), pi / 2 - .5); c = Cam(47); tb = (J('bayangan') or 3)
    def u(t, d): n.diam(0); n.kepala(x=-6); n.rambut(t, .05); T_.arah(-pi / 2, 0, .003, t); q = ease((t - tb) / 1.5); g.r.location = (1.12 + .24 * q, 1.62, LZ); g.r.rotation_euler.y = .02 * sin(t); [g.raih(k, None) for k in 'lr']; a, b = shake(t, .006); e = ease(t / d); c.at((1.45 + a, -3.0 + .7 * e, 9.20 + b), (1.70, .9, 9.62))
    return u
def s11b():
    suasana(.013); R = Mushola(0); bulan_(.8); ruang_atas(1.6); n = anak((ANX + .06, .72, LZ), pi / 2); n.diam(); n.rambut(0); y = ayah((1.25, -8.4, 0), pi); lt = Lentera(20); V = bawa(y); y.r['a'] = 1; c = Cam(28)
    def u(t, d): y.diam(t * .1); pasang(y, 'r', V); y.jari('r', 58); y.kepala(x=-26); lt.tangan(y, 'r', .015 * sin(t * 15), redup_l(t)); y.rambut(t, .15); R.buka(1.7); a, b = shake(t, .006); e = ease(t / d); c.at((1.75 + a, -10.4 + .35 * e, 1.62 + b), (1.55, 0, 5.3 + .3 * e))
    return u
def s12a():
    suasana(.012); R = Mushola(0, False); bulan_(.55); ruang_atas(1.1); n = anak((ANX + .10, ANY_, LZ), pi / 2); n.diam(); T_ = Toa((2.24, ANY_, LZ + 1.62), .55, -pi / 2, 0); g = Bayang((1.30, 1.42, LZ), pi / 2 - .35); bpy.context.view_layer.update(); S = titik(n, 'upperarm_r', False); T0 = S + Vector((-.25, .05, -.75)); T1 = S + Vector((-.01, -.07, .055)); c = Cam(54)
    def u(t, d): n.diam(0); q = ease((t - .15) / 1.2); g.r.location.x = 1.28 + .08 * q; m_ = T0.lerp(T1, q); m_.z += .28 * sin(pi * q); g.raih('r', m_, (-.3, -.4, .6)); g.raih('l', None); n.kepala(x=-6 + 4 * q, z=0); n.rambut(t, .05); a, b = shake(t, .006); e = ease(t / d); c.at((1.50 + a, -2.75 + .35 * e, 9.32 + b), (1.66, .9, 9.66))
    return u
def s12b():
    suasana(.012); R = Mushola(0, False); bulan_(.35); lb = light('AREA', (2.35, 1.75, 8.3), 24, (.50, .82, .60), .3, target=(1.5, 2.12, 9.7), gl=False); n = anak((1.70, .74, LZ), .10); n.diam(); bpy.context.view_layer.update(); h = titik(n, 'head', False); l = lampu_muka(h, 11, (.62, .86, .72), (-.55, -1.3, -.15), .35); g = Bayang((1.52, 1.45, LZ), .1); g2 = Vector((0, 0, 0)); c = Cam(47, fstop=3.5); tk = 1.50
    def u(t, d):
        w = ease((t - .10) / .55); p = min(1, max(0, (t - tk) / 1.25)) ** 1.9; x, y = 1.70 - .12 * p, .74 + .80 * p; n.r.location = (x, y, LZ + n.m['sol']); n.diam(0); n.putar('spine_03', 7 * w - 20 * p); n.kepala(x=26 * w - 34 * p, z=62 * (1 - w) - 6 * w, y=8 * p); n.ekspresi(takut=.85, kaget=.35 + .4 * p, teriak=.55 * p); n.rambut(t, .2); bpy.context.view_layer.update(); S = titik(n, 'upperarm_r', False); g.r.location = (x - .20, min(1.72, y + .62), LZ); g.raih('r', S + Vector((.035, -.075, .035)), (-.6, 0, .5)); S2 = titik(n, 'upperarm_l', False); g.raih('l', S2 + Vector((-.03, -.075, .035)), (.6, 0, .5)); l.data.energy = 11 * (1 - p) ** 2; lb.data.energy = 24 * (1 - .8 * p); a, b = shake(t, .005 + .006 * (p > 0)); e = ease(t / d); c.at((h.x - .20 + a, -.98 + .08 * e, h.z - .10 + b), (h.x - .02, .6, h.z + .05), 1.62)
    return u
def s13a():
    suasana(.010); R = Mushola(0, False); bulan_(.95); light('AREA', (-1.6, -3.0, 13.5), 80, BL, .8, target=(TX, .3, 12.4), gl=False); c = Cam(46)
    def u(t, d): q = ease((t - .5) / 2.0); R.c.arah(.55 - .75 * q, -.05 + .50 * q, .0035 + .004 * q, t); a, b = shake(t, .007); e = ease(t / d); c.at((.75 + a, -3.3 + .4 * e, 10.9 + b), (TX - .02, .25, 12.42))
    return u
def s13b():
    suasana(.024); R = Mushola(0, False); bulan_(.8); n = ayah((1.05, -4.2, 0), pi); lt = Lentera(26); V = bawa(n, .80); lt.tangan(n, 'r'); P0 = lt.p.location.copy(); c = Cam(36); tj = 1.1
    def u(t, d):
        n.diam(t * .1); s = max(0, t - tj); pasang(n, 'r', V); n.jari('r', 58 - 50 * ease((t - tj + .15) / .2)); n.rambut(t, .1)
        if s <= 0: lt.tangan(n, 'r', .06 * sin(t * 22), redup_l(t))
        else:
            H = P0.z - .245; tf = math.sqrt(2 * H / 9.8); z = max(0, H - 4.9 * s * s) if s < tf else 0; b1 = s - tf; z += .06 * max(0, 1 - ((b1 - .11) / .11) ** 2) if 0 < b1 < .22 else 0; g = ease((b1 - .12) / .30); an = 1.50 * g - .10 * sin(min(1, max(0, b1 - .42) / .3) * pi); ax = Vector((P0.x + .07 * g, P0.y - .02, z + .066 * sin(min(an, pi / 2)))); lt.p.rotation_euler = (0, an, .35); q = lt.p.rotation_euler.to_matrix() @ Vector((0, 0, .245)); lt.p.location = ax + q; kk = 1 if b1 < 0 else (.25 if b1 < .07 or .16 < b1 < .22 or .5 < b1 < .56 else .72); lt.redup(kk)
        a, b = shake(t, .005 + .012 * math.exp(-max(0, s - .4) * 6) * (s > .4)); e = ease(t / d); c.at((2.75 - .15 * e + a, -5.75 + .15 * e, .42 + b), (1.22, -4.2, .42))
    return u
def tidur_l(lt, x, y): lt.p.rotation_euler = (0, 1.5, .35); lt.p.location = Vector((x, y, .066)) + lt.p.rotation_euler.to_matrix() @ Vector((0, 0, .245))
def s14a():
    suasana(.018); R = Mushola(0); bulan_(.9); n = ayah((1.05, -4.6, 0), pi); lt = Lentera(24); tidur_l(lt, 1.62, -4.75); kain(); K = Kabut(16, (-9, 9, -2, 7, .1, 1.0), (1.1, 2.4), .04, 8); c = Cam(27); tt = (J('menutup') or 3.4) - .1; [n.jari(k, 22) for k in 'lr']
    def u(t, d): R.buka(1.70 * (1 - min(1, max(0, (t - tt + .5) / .5)) ** 2)); berlutut(n, 1.05, -4.6, pi, -6); n.kepala(x=-30 + 3 * sin(t * .8)); n.putar('upperarm_l', 6, n.ln); n.putar('upperarm_r', 6, -n.ln); n.rambut(t, .2); lt.redup(.75 * redup_l(t)); K.update(t); R.c.arah(-.05, .45, .004 * (t > tt + 1), t); a, b = shake(t, .007); e = ease(t / d); c.at((-2.1 + .5 * e + a, -13.4 + .9 * e, 1.55 + b), (.55, 0, 4.9))
    return u
def s15a():
    suasana(.016); R = Mushola(0); bulan_(1.0); n = ayah((1.05, -4.6, 0), pi); lt = Lentera(17); tidur_l(lt, 1.62, -4.75); kain(); c = Cam(46)
    def u(t, d): berlutut(n, 1.05, -4.6, pi, 34); [n.jari(k, 24) for k in 'lr']; n.putar('upperarm_l', -16, n.ln); n.putar('upperarm_r', -16, -n.ln); n.kepala(x=34); n.rambut(t, .15); q = ease((t - d + 1.6) / 1.2); lt.redup((.70 - .55 * q) * (redup_l(t) if t < d - 1.6 else kedip(t, 5, .3))); a, b = shake(t, .006); e = ease(t / d); c.at((.75 + a, -6.4 - .4 * e, 5.4 + 2.2 * e + b), (1.20, -4.35, .3))
    return u
try: KATA = json.load(open(os.path.join(B, 'mushola', 'kata.json')))
except Exception: KATA = {}
def J(k):
    f = sys._getframe(1).f_code; s = [n for n, g in SHOTS.items() if g.__code__ is f]; return KATA.get(s[0] if s else '', {}).get(k, 0)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f)}
