"""Jangan Sebut Namanya: teras rumah kayu (A) dan halaman balai desa dengan menara besi (B). Menara di (0,0), pintu muka y=-1.1 menghadap -Y, corong setinggi 11,4 m."""
import os, sys, math, random, json
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B)
import kit, bpy, numpy as np
from kit import *; from alat import *; from prop import kabut_bahan, genggam; from manusia import Manusia
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
TB = os.path.join(B, 'jangan', 'tokoh.blend'); sin, cos, pi = math.sin, math.cos, math.pi
BL = (.50, .80, .66); WR = (1, .66, .26); PT = (1, .90, .70); HC = Vector((0, -.62, 11.45))
def suasana(k=.030, c=(.0085, .0165, .0130), langit=(.0110, .0200, .0165)):
    kit.FOG.update(color=c, k=k); bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (*langit, 1); nt = bpy.context.scene.world.node_tree; N, L = nt.nodes, nt.links; tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.6, 1.6, 4.2); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.5; nz.inputs['Detail'].default_value = 4; rp = N.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .36; rp.color_ramp.elements[1].position = .70; rp.color_ramp.elements[0].color = (*[q * .42 for q in langit], 1); rp.color_ramp.elements[1].color = (*[q * 1.9 for q in langit], 1); L.new(tc.outputs['Generated'], mp.inputs[0]); L.new(mp.outputs[0], nz.inputs['Vector']); L.new(nz.outputs[0], rp.inputs[0]); L.new(rp.outputs[0], bg.inputs[0])
def bahan():
    return dict(bs=mat('besi_t', (.075, .085, .072), .55, metal=.45, color2=(.115, .048, .022), nscale=3.2, bump=.4, bscale=30), pl=mat('pelat', (.050, .085, .060), .55, metal=.25, color2=(.110, .046, .020), nscale=2.6, stretch=(1, 1, .45), bump=.5, bscale=24), pp=mat('pelat_p', (.060, .105, .074), .5, metal=.25, color2=(.120, .050, .022), nscale=4, stretch=(1, 1, .5), bump=.4, bscale=30), cr=mat('corong', (.155, .150, .125), .5, metal=.35, color2=(.135, .055, .022), nscale=5, bump=.45, bscale=34), gl=mat('gelap', (.004, .005, .005), .95), tn=mat('tanah', (.060, .056, .042), .75, color2=(.034, .036, .027), nscale=1.1, bump=.8, bscale=12), rp=mat('rumput', (.034, .060, .024), .8, color2=(.056, .056, .024), nscale=1.4), ky=mat('kayu_r', (.150, .098, .058), .62, color2=(.070, .048, .031), nscale=5, stretch=(5, 5, .5), bump=.5, bscale=24, coat=.1), kt=mat('kayu_k', (.110, .060, .032), .5, color2=(.052, .031, .019), nscale=5, stretch=(4, 4, .8), bump=.35, bscale=28, coat=.25), kd=mat('kayu_d', (.150, .072, .034), .5, color2=(.080, .040, .022), nscale=4, stretch=(4, 4, .5), bump=.3, bscale=26, coat=.3), gt=mat('genteng', (.130, .062, .038), .8, color2=(.050, .046, .034), nscale=3, bump=.4, bscale=18), sm=mat('semen', (.150, .152, .135), .75, color2=(.080, .088, .074), nscale=1.8, bump=.4, bscale=22), ct=mat('cat_dinding', (.26, .28, .22), .8, color2=(.150, .165, .125), nscale=1.5, bump=.2, bscale=18), dn=mat('daun', (.020, .046, .022), .5, color2=(.036, .056, .020), nscale=1.5, coat=.25), kl=mat('kulit_k', (.080, .068, .050), .85, color2=(.040, .036, .028), nscale=4, stretch=(1, 1, 2), bump=.8, bscale=14), kn=mat('kuningan', (.40, .29, .10), .34, metal=.85, color2=(.17, .10, .04), nscale=30, bump=.15, bscale=90), kr=mat('krom', (.42, .42, .41), .25, metal=1), ht=mat('hitam', (.012, .012, .013), .4, coat=.3), kp=mat('kertas', (.46, .44, .36), .85))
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
def gelombang(p, ux, L, H, m, e=None, a=.014, w=.10):
    """Seng bergelombang tegak: mulai p, arah ux, panjang L, tinggi H."""
    n = int(L / w * 6); ux = np.array(ux, float); ny = np.array([ux[1], -ux[0], 0]); V = [tuple(np.array(p) + ux * L * i / n + ny * a * sin(i / n * L / w * 2 * pi) + [0, 0, z]) for z in (0, H) for i in range(n + 1)]; o = mesh('seng', V, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], m, e, False); o.modifiers.new('t', 'SOLIDIFY').thickness = .006; return o
class Kabut:
    def __init__(s, n, d, r=(1.0, 2.4), k=.05, sd=2):
        g = random.Random(sd); x0, x1, y0, y1, z0, z1 = d; M = kabut_bahan(k * .8); next(q for q in M.node_tree.nodes if q.type == 'EMISSION').inputs[0].default_value = (.36, .60, .47, 1); s.p = [(ball((0, 0, -90), 1, M, None, 3), g.uniform(x0, x1), g.uniform(y0, y1), g.uniform(z0, z1), g.uniform(*r), g.uniform(0, 6.3)) for _ in range(n)]
        for o, *_ in s.p: o['tempel'] = 1; o.visible_shadow = False
    def update(s, t):
        for o, x, y, z, r, f in s.p: o.location = (x + .5 * sin(t * .3 + f) + .12 * t, y + .3 * sin(t * .24 + f * 2), z); o.scale = (r * 1.45, r * 1.35, r * .85)
class Corong:
    """Corong pengeras suara; mulut ke -Y lokal. arah(pan, tunduk) dalam radian."""
    def __init__(s, loc, R=.36, pan=0, tunduk=0):
        m = bahan(); s.p = empty('corong', loc); s.p['tempel'] = 1; rr = lambda q: R * (.15 + .85 * q ** 2.3); lathe('lonceng', lambda S, T: np.stack([rr(S) * np.cos(T), .30 - S * .78, rr(S) * np.sin(T)], -1).reshape(-1, 3), 56, 26, m['cr'], s.p, .007); torus(R * 1.005, .012, m['cr'], s.p, (0, -.48, 0), 'Y', 56, 8)
        o = lathe('leher', lambda S, T: np.stack([np.interp(S, [0, .1, .85, 1], [0, .10, .10, .055]) * R / .36 * np.cos(T), .62 - S * .34, np.interp(S, [0, .1, .85, 1], [0, .10, .10, .055]) * R / .36 * np.sin(T)], -1).reshape(-1, 3), 30, 14, m['bs'], s.p, 0); ball((0, .20, 0), (R * .15, .02, R * .15), m['gl'], s.p, 3); lathe('tengah', lambda S, T: np.stack([R * .30 * np.sqrt(np.clip(1 - (S * 2 - 1) ** 2, 0, 1)) * np.cos(T), .06 - S * .34, R * .30 * np.sqrt(np.clip(1 - (S * 2 - 1) ** 2, 0, 1)) * np.sin(T)], -1).reshape(-1, 3), 26, 14, m['cr'], s.p, 0)
        batang([((a * R * .52, .06, 0), (a * R * .52, .06, -R * 1.05), .026) for a in (-1, 1)] + [((-R * .55, .06, -R * 1.05), (R * .55, .06, -R * 1.05), .030)], m['bs'], s.p); s.L = Vector(loc); s.arah(pan, tunduk)
    def arah(s, pan, tunduk, getar=0, t=0): s.p.rotation_euler = (tunduk + getar * sin(t * 71), 0, pan + getar * .7 * sin(t * 83 + 1)); s.p.location = s.L + Vector((getar * .4 * sin(t * 97), 0, getar * .5 * sin(t * 89)))
class Gembok:
    def __init__(s, loc, besar=1.25):
        m = bahan(); s.p = empty('gembok', loc); s.p['tempel'] = 1; e = empty('gb', (0, 0, 0), s.p); e.scale = (besar,) * 3; s.e = e; box((0, 0, -.062), (.074, .030, .066), m['kn'], e, .007, seg=3); box((0, -.0155, -.062), (.050, .003, .040), m['kn'], e, .001); ball((0, -.0165, -.062), (.0065, .0022, .0065), m['gl'], e, 2); box((0, -.0170, -.074), (.0045, .002, .014), m['gl'], e, 0); s.sk = empty('sk', (0, 0, 0), e); tube([(-.022, 0, -.034), (-.022, 0, -.004), (-.014, 0, .016), (0, 0, .022), (.014, 0, .016), (.022, 0, -.004), (.022, 0, -.034)], .0062, m['kr'], s.sk, 12)
class Menara:
    HT = 11.0
    def __init__(s, pintu=True, lantai_dalam=True):
        m = bahan(); H = s.HT; W = lambda z: 1.10 - .66 * z / H; L = []; Z = [0, 2.55, 4.5, 6.3, 7.95, 9.5, H]; K = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; P = lambda k, z: (K[k % 4][0] * W(z), K[k % 4][1] * W(z), z)
        for k in range(4):
            L.append((P(k, -.1), P(k, H), .11))
            for i, (a, b) in enumerate(zip(Z, Z[1:])):
                L.append((P(k, b), P(k + 1, b), .065))
                if i: L += [(P(k, a), P(k + 1, b), .045), (P(k + 1, a), P(k, b), .045)]
        batang(L, m['bs']); T = [((q * .19, .50, .1), (q * .19, .12, H + .1), .032) for q in (-1, 1)] + [((-.19, .50 - .38 * z / H, z), (.19, .50 - .38 * z / H, z), .024) for z in np.arange(.35, H, .33)]; batang(T, m['bs'], None, 'tangga')
        # puncak: lantai, pagar, tiang corong
        w = W(H) + .16; balok([(0, 0, H + .03, 2 * w, 2 * w, .05)], m['pl'], None, 'puncak'); batang([((a * w, b * w, H), (a * w, b * w, H + .55), .035) for a in (-1, 1) for b in (-1, 1)] + [((a * w, -w, H + .53), (a * w, w, H + .53), .03) for a in (-1, 1)] + [((-w, w, H + .53), (w, w, H + .53), .03)] + [((0, 0, H), (0, 0, H + 1.55), .07), ((0, 0, H + .08), (0, -.68, H + .08), .05), ((0, -.68, H + .06), (0, -.68, H + .10), .05), ((0, 0, H + 1.5), (0, 0, H + 2.3), .022)], m['bs'], None, 'tiang_c')
        s.c = Corong(HC); s.lain = [Corong((.10, .45, H + .95), .27, pi * .75, .05), Corong((-.12, .15, H + 1.25), .25, -pi * .55, .08)]
        # kabel menjuntai
        tube([(.05, -.05, H + 1.2), (.35, -.35, H + .2), (.55, -.52, 8.5), (.80, -.80, 5.5), (1.02, -1.0, 2.7)], .011, m['ht'])
        # rumah kaki menara (seng), pintu di muka -Y
        for p, u, l in (((-1.12, 1.12, 0), (0, -1, 0), 2.24), ((1.12, -1.12, 0), (0, 1, 0), 2.24), ((1.12, 1.12, 0), (-1, 0, 0), 2.24), ((-1.12, -1.14, 0), (1, 0, 0), .64), ((.48, -1.14, 0), (1, 0, 0), .64)): gelombang(p, u, l, 2.5, m['pl'])
        balok([(0, -1.14, 2.32, .98, .03, .38), (0, 0, 2.53, 2.34, 2.34, .04)], m['pl'], None, 'atap_k'); balok([(q * .465, -1.14, 1.06, .07, .09, 2.12) for q in (-1, 1)] + [(0, -1.14, 2.12, 1.0, .09, .07)], m['bs'], None, 'kusen'); balok([(0, 0, -.045, 2.5, 2.5, .10)], m['sm'], None, 'alas'); balok([(0, 1.08, 1.25, 2.1, .02, 2.5)], m['gl'], None, 'dalam')
        s.p = empty('engsel', (-.425, -1.14, 0)); s.gb = None
        if pintu:
            balok([(.425, 0, .56, .80, .022, .98)], m['pp'], s.p, 'daun'); batang([((.02, 0, .04), (.02, 0, 2.05), .042), ((.83, 0, .04), (.83, 0, 2.05), .042)] + [((.02, 0, z), (.83, 0, z), .042) for z in (.05, 1.06, 2.04)], m['pp'], s.p, 'rangka_p'); [tube([(.02 + .81 * i / 7, 0, 1.06), (.02 + .81 * i / 7, 0, 2.04)], .0085, m['bs'], s.p, 8) for i in range(1, 7)]; balok([(.80, -.035, 1.12, .10, .008, .05), (.845, -.048, 1.12, .012, .030, .034)], m['kr'], s.p, 'grendel'); balok([(.470, -1.200, 1.12, .012, .030, .034)], m['kr'], None, 'mata_g')
            s.gb = Gembok((.444, -1.200, 1.112))
        s.buka(0)
    def buka(s, a): s.p.rotation_euler.z = a
def kelapa(x, y, h, sd, e=None):
    m = bahan(); g = np.random.default_rng(sd); a = g.uniform(-.9, .9); e = empty('kelapa', (x, y, 0)); e['tempel'] = 1; tube([(0, 0, -.1), (a * .3, 0, h * .4), (a, .2, h)], .15, m['kl'], e, 10, [1.3, .85, .6]); V = []; F = []
    for i in range(13):
        th = i * 2.4 + g.uniform(-.2, .2); L = g.uniform(1.9, 2.7); el = g.uniform(-.1, 1.0); n = 15; pr = np.array([a, .2, h]); d = np.array([cos(th), sin(th), 0]); w = np.array([-sin(th), cos(th), 0])
        for k in range(n):
            u = (k + 1) / n; q = np.array([a, .2, h]) + d * L * u * cos(el * .5) + [0, 0, L * (sin(el) * u - 1.15 * u ** 2.2)]; l = .62 * sin(pi * min(1, u * .85 + .12)) + .05
            for sg in (-1, 1): j = len(V); V += [tuple(pr), tuple(q), tuple(q + w * sg * l + d * .16 + [0, 0, -.42 * l])]; F.append((j, j + 1, j + 2))
            pr = q
    mesh('pelepah.helai', V, F, m['dn'], e, False); return e
def rimbun(x, y, h, R, sd):
    m = bahan(); g = np.random.default_rng(sd); e = empty('pohon', (x, y, 0)); e['tempel'] = 1; tube([(0, 0, -.1), (.1, 0, h * .4), (0, .1, h * .8)], .17, m['kl'], e, 8, [1.2, .8, .4]); n = 2600; c = g.normal(0, 1, (9, 3)) * [R * .55, R * .55, R * .35] + [0, 0, h]; p = c[g.integers(0, 9, n)] + g.normal(0, 1, (n, 3)) * R * .26; a = g.uniform(0, 6.28, n); d = np.stack([np.cos(a), np.sin(a), g.uniform(-.8, .2, n)], 1); w = np.stack([-np.sin(a), np.cos(a), g.uniform(-.4, .4, n)], 1); l = g.uniform(.13, .26, n)[:, None]; V = np.stack([p, p + d * l * .5 + w * l * .35, p + d * l, p + d * l * .5 - w * l * .35], 1).reshape(-1, 3); mesh('daun.helai', V, [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], m['dn'], e, False)
def tanah(x0, x1, y0, y1, lubang=None, n=5200, sd=2):
    m = bahan(); X = np.linspace(x0, x1, 90); Y = np.linspace(y0, y1, 90); A, C = np.meshgrid(X, Y, indexing='ij'); Z = -.012 + .010 * np.sin(A * 1.9 + C) * np.sin(C * 1.3); mesh('lantai_tanah', np.stack([A, C, Z], -1).reshape(-1, 3), [(i * 90 + j, (i + 1) * 90 + j, (i + 1) * 90 + j + 1, i * 90 + j + 1) for i in range(89) for j in range(89)], m['tn'])
    g = np.random.default_rng(sd); q = g.uniform(0, 1, (260, 2)) * [min(x1 - x0, 26), min(y1 - y0, 26)]; o = np.array([max(x0, -13), max(y0, -16)]); c = o + q; p = c[g.integers(0, 260, n)] + g.normal(0, .16, (n, 2)); k = np.array([not (lubang and lubang(a, b)) for a, b in p]); p = p[k]; n = len(p); h = g.uniform(.05, .20, n); th = g.uniform(0, 6.28, n); P0 = np.stack([p[:, 0], p[:, 1], np.full(n, -.02)], 1); D = np.stack([np.cos(th) * .5, np.sin(th) * .5, np.ones(n)], 1) * h[:, None]; hc = bpy.data.hair_curves.new('r'); hc.add_curves([4] * n); ob = link(bpy.data.objects.new('rumput.helai', hc), None, m['rp']); hc.attributes.new('radius', 'FLOAT', 'POINT').data.foreach_set('value', np.tile(np.array([.0042, .0036, .0024, .0005]), n).astype(np.float32)); u = np.linspace(0, 1, 4)[None, :, None]; hc.attributes['position'].data.foreach_set('vector', (P0[:, None] + D[:, None] * u).astype(np.float32).ravel())
class Balai:
    """Halaman balai desa: menara, pendopo di belakang kiri, papan pengumuman, bangku beton, tiang lampu."""
    def __init__(s, lampu=0, jauh=True, **k):
        m = bahan(); tanah(-22, 22, -20, 26, lambda a, b: (abs(a) < 1.6 and b > -1.6) or (abs(a) < 1.1 and b > -7 and b < 0)); s.M = Menara(**k); g = random.Random(5)
        balok([(-.8 + (i % 4) * .53 + g.uniform(-.02, .02), -1.75 - (i // 4) * .56, -.028, .48, .50, .05) for i in range(32)], m['sm'], None, 'lantai_paving')
        # papan pengumuman
        e = empty('papan', (-3.3, .2, 0)); e.rotation_euler.z = .35; balok([(q * .85, 0, 1.0, .08, .08, 2.0) for q in (-1, 1)] + [(0, 0, 1.45, 1.62, .04, .95), (0, -.02, 2.06, 1.95, .34, .04)], m['kt'], e, 'papan_k'); [balok([(x, -.024, z, w, .003, h)], m['kp'], e, 'kertas') for x, z, w, h in ((-.52, 1.55, .30, .42), (-.12, 1.42, .28, .38), (.26, 1.60, .32, .24), (.58, 1.38, .24, .34))]; teks('PENGUMUMAN', .085, m['kp'], e, (0, -.026, 1.85))
        e = empty('bangku', (3.4, -3.6, 0)); e.rotation_euler.z = -.5; balok([(0, 0, .43, 1.5, .42, .09)] + [(q * .55, 0, .20, .14, .36, .40) for q in (-1, 1)], m['sm'], e, 'bangku_b')
        # tiang lampu
        tube([(-2.7, -5.4, -.1), (-2.7, -5.4, 3.7)], .045, m['bs']); tube([(-2.7, -5.4, 3.65), (-2.55, -5.4, 3.95), (-2.15, -5.4, 3.98)], .026, m['bs']); lathe('kap', lambda S, T: np.stack([-2.10 + (.03 + .19 * S) * np.cos(T), -5.4 + (.03 + .19 * S) * np.sin(T), 3.99 - .12 * S], -1).reshape(-1, 3), 30, 6, m['bs'], None, .004); s.b = mat('bohlam', (.8, .7, .5), .3, emit=WR, power=24 * lampu); ball((-2.10, -5.4, 3.86), .06, s.b, None, 3); s.l = light('POINT', (-2.10, -5.4, 3.74), 150 * lampu, WR, .06); s.k = lampu
        if jauh: s.jauh(m)
    def nyala(s, q): s.l.data.energy = 150 * s.k * q; terang(s.b, 24 * s.k * q)
    def jauh(s, m):
        e = empty('pendopo', (-7.2, 8.2, 0)); balok([(0, 0, .16, 9, 6, .36)], m['sm'], e, 'lantai_p'); balok([(x, y, 1.75, .20, .20, 2.9) for x in (-4, -1.35, 1.35, 4) for y in (-2.6, 2.6)] + [(0, -2.6, 3.15, 8.6, .16, .24)], m['ct'], e, 'tiang_p'); balok([(0, 1.0, 1.7, 8.2, .12, 2.8)], m['ct'], e, 'dinding_p'); balok([(-1.6, .92, 1.3, .95, .05, 2.1), (1.9, .92, 1.75, 1.5, .05, 1.1)], m['kd'], e, 'pintu_p'); mesh('atap_p', [(-5.2, -3.9, 2.95), (5.2, -3.9, 2.95), (5.2, 3.9, 2.95), (-5.2, 3.9, 2.95), (-2.2, 0, 5.4), (2.2, 0, 5.4)], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4), (3, 2, 1, 0)], m['gt'], e, False); balok([(0, -2.72, 3.12, 3.2, .05, .42)], m['pl'], e, 'papan_n'); teks('BALAI DESA', .27, m['kp'], e, (0, -2.75, 3.12))
        batang([((x, 13.5, 0), (x, 13.5, 1.3), .09) for x in np.arange(-20, 21, 2)] + [((-20, 13.5, z), (20, 13.5, z), .06) for z in (.5, 1.1)], m['kt'], None, 'pagar')
        [kelapa(x, y, h, i) for i, (x, y, h) in enumerate(((4.6, 10.5, 8.5), (7.4, 6.8, 7.2), (-12.5, 3.5, 7.8), (10.5, 12, 9.5), (-2.4, 16, 9), (7.5, -10.5, 7.5), (12.5, -7, 8.2), (-10, -3.8, 7)))]; [rimbun(x, y, h, r, i + 9) for i, (x, y, h, r) in enumerate(((7.2, 14.5, 4.4, 2.8), (12.5, 5.5, 3.8, 2.4), (-14.5, 12, 4.8, 3), (1.6, 18, 4, 2.8), (-8, 17, 5, 3), (10.5, -12.5, 3.4, 2.4), (6.6, -15.5, 3.8, 2.4), (-12.5, .2, 3.6, 2.4), (14, -3, 3.2, 2.2)))]
def bulan_(k=1): light('AREA', (-9, -15, 17), 1900 * k, BL, 5, target=(0, -1, 3)); light('AREA', (12, 9, 14), 900 * k, BL, 4, target=(0, 0, 4), gl=False)
LR = 1.9   # tepi teras (y = -LR)
class Rumah:
    """Teras rumah kayu tua. Dinding muka y=0, lantai teras tinggi .18 sampai y=-1.9."""
    def __init__(s, lampu=1, menara=False, luar=True):
        m = bahan(); g = random.Random(8); L = []; s.k = lampu
        for i in range(36):
            x = -3.42 + i * .1955
            if .92 < x < 1.88: L.append((x, 0, 2.62, .19, .03, .90)); continue
            if -2.12 < x < -.92: L += [(x, 0, .60, .19, .03, .85), (x, 0, 2.62, .19, .03, .90)]; continue
            L.append((x, g.uniform(-.004, .004), 1.62, .19, .03, 2.90))
        balok(L, m['ky'], None, 'dinding'); balok([(q, -.02, 1.18, .08, .07, 2.02) for q in (.88, 1.92)] + [(1.40, -.02, 2.20, 1.12, .07, .08)] + [(q, -.02, 1.62, .07, .07, 1.22) for q in (-2.16, -.88)] + [(-1.52, -.02, z, 1.36, .07, .07) for z in (1.02, 2.20)] + [(-1.52, -.01, 1.62, .04, .03, 1.15), (-1.52, -.01, 1.75, 1.25, .03, .03)], m['kt'], None, 'kusen'); s.jd = mat('kaca_j', (.035, .045, .040), .1, emit=WR, power=.55 * lampu, coat=1); balok([(-1.52, .02, 1.62, 1.25, .01, 1.16)], s.jd, None, 'kaca'); balok([(1.4, 2.6, 1.4, 3.6, .04, 2.8), (3.45, 1.3, 1.6, .04, 2.6, 3), (-3.45, 1.3, 1.6, .04, 2.6, 3)], m['gl'], None, 'dalam_r')
        e = empty('pintu', (1.86, .03, .20)); e.rotation_euler.z = pi - 1.25 * 1; e.rotation_euler.z = pi - 1.35; balok([(.47, 0, .97, .92, .035, 1.94)], m['kd'], e, 'daun_p'); balok([(.47, q * .022, z, .62, .012, .66) for q in (-1, 1) for z in (.50, 1.42)], m['kt'], e, 'panel')
        t1, t2 = mat('ubin1', (.20, .175, .125), .35, color2=(.12, .112, .085), nscale=4, coat=.3), mat('ubin2', (.13, .145, .115), .35, color2=(.085, .095, .075), nscale=4, coat=.3); U = [(-3.15 + i * .30, -.17 - j * .30, .172, .292, .292, .016) for i in range(22) for j in range(6)]; balok([(0, -.95, .08, 6.66, 1.92, .17)], m['sm'], None, 'lantai_teras'); balok([u for n, u in enumerate(U) if (n // 6 + n % 6) % 2], t1, None, 'lantai_u'); balok([u for n, u in enumerate(U) if not (n // 6 + n % 6) % 2], t2, None, 'lantai_v'); rt = []
        for _ in range(12):
            p = np.array([g.uniform(-2.8, 2.8), g.uniform(-1.8, -.2)]); a = g.uniform(0, 6)
            for _ in range(5): a += g.uniform(-.8, .8); q = p + .11 * np.array([cos(a), sin(a)]); (-1.85 < q[1] < -.05) and rt.append(((*p, .1803), (*q, .1803), .004)); p = q
        batang(rt, m['gl'], None, 'lantai_retak'); balok([(1.4, -2.12, .045, 1.5, .42, .10)], m['sm'], None, 'lantai_undak')
        balok([(q * 3.0, -1.72, 1.32, .11, .11, 2.30) for q in (-1, 1)] + [(0, -1.72, 2.44, 6.5, .10, .12)] + [(x, -1.0, 2.62, .06, 2.3, .07) for x in (-3, -1.8, -.6, .6, 1.8, 3)], m['kt'], None, 'tiang_t'); n = 70
        for a, b, c, d in ((-2.35, 2.30, .35, 3.05), (.0, 3.02, 3.6, 4.9)): X = np.linspace(-3.8, 3.8, n * 3); V = [(x, a + (c - a) * j / 8, b + (d - b) * j / 8 + .022 * abs(sin(x * 13)) + .02 * (j % 2)) for j in range(9) for x in X]; q = n * 3; o = mesh('atap', V, [(j * q + i, j * q + i + 1, (j + 1) * q + i + 1, (j + 1) * q + i) for j in range(8) for i in range(q - 1)], m['gt'], None, False); o.modifiers.new('t', 'SOLIDIFY').thickness = .02
        # kursi kayu + meja kecil
        s.kursi(m); e = empty('meja', (-.02, -.52, .18)); balok([(0, 0, .53, .50, .42, .03)] + [(a * .20, b * .16, .26, .04, .04, .52) for a in (-1, 1) for b in (-1, 1)], m['kt'], e, 'meja_k'); lathe('gelas', lambda S, T: np.stack([-.13 + .030 * np.cos(T), .08 + .030 * np.sin(T), .546 + .10 * S], -1).reshape(-1, 3), 24, 4, mat('kopi', (.10, .06, .035), .15, coat=1), e, .003)
        for i, (x, y, h) in enumerate(((-2.62, -1.25, .75), (2.55, -1.35, .85), (2.62, -.55, .6), (-2.65, -.45, .5))): s.pot(x, y, h, i, m)
        s.b = mat('bohlam', (1, .8, .5), .3, emit=WR, power=26 * lampu); s.g = empty('gantung', (.35, -1.0, 2.60)); s.g['tempel'] = 1; tube([(0, 0, 0), (0, 0, -.26)], .004, m['ht'], s.g); lathe('kap', lambda S, T: np.stack([(.02 + .13 * S) * np.cos(T), (.02 + .13 * S) * np.sin(T), -.24 - .09 * S], -1).reshape(-1, 3), 30, 6, m['pl'], s.g, .003); ball((0, 0, -.33), .035, s.b, s.g, 3); s.l = light('POINT', (0, 0, -.40), 62 * lampu, WR, .05, s.g)
        tanah(-24, 24, -18, 2.2, lambda a, b: abs(a) < 3.6 and b > -2.6, 5200, 4); [rimbun(x, y, h, r, i + 30) for i, (x, y, h, r) in enumerate(((-5.6, 1.5, 3.2, 1.6), (6.4, 3.5, 3.8, 1.9), (-8, 5, 4.4, 2.4)))] if luar else None; kelapa(5.4, 6.5, 6.5, 41) if luar else None
        if luar: batang([((x, -7.6, 0), (x, -7.6, .9), .05) for x in np.arange(-12, 12, .5)] + [((-12, -7.6, z), (12, -7.6, z), .04) for z in (.3, .75)], m['kt'], None, 'pagar') if menara == 'depan' else None
    def kursi(s, m):
        e = s.ku = empty('kursi', (-.92, -.62, .18)); balok([(0, 0, .43, .54, .50, .035)] + [(a * .24, .22, .52, .045, .045, 1.04) for a in (-1, 1)] + [(a * .24, -.22, .315, .045, .045, .63) for a in (-1, 1)] + [(a * .25, -.01, .645, .06, .50, .03) for a in (-1, 1)] + [(0, .235, z, .46, .022, .09) for z in (.62, .78, .95)], m['kt'], e, 'kursi_k')
    def pot(s, x, y, h, i, m):
        e = empty('pot', (x, y, .18)); e['tempel'] = 1; lathe('pot_k', lambda S, T: np.stack([np.interp(S, [0, .02, .85, .88, 1], [0, .095, .14, .155, .155]) * np.cos(T), np.interp(S, [0, .02, .85, .88, 1], [0, .095, .14, .155, .155]) * np.sin(T), .26 * np.clip(S * 1.02 - .02, 0, 1)], -1).reshape(-1, 3), 36, 20, mat('tembikar', (.20, .085, .045), .8, color2=(.10, .075, .05), nscale=6), e, .006); g = np.random.default_rng(i); V, F = [], []
        for k in range(16):
            th = k * 2.4; L = h * g.uniform(.6, 1); q = g.uniform(.2, .75); w = np.array([-sin(th), cos(th), 0]) * .035; d = np.array([cos(th), sin(th), 0]); j = len(V); P = [np.array([0, 0, .22]) + d * L * u * q + [0, 0, L * (u - .55 * q * u * u)] for u in (0, .35, .7, 1)]; V += [tuple(p + a * w * b) for p, b in zip(P, (.4, 1, .8, .05)) for a in (-1, 1)]; F += [(j + 2 * r, j + 2 * r + 1, j + 2 * r + 3, j + 2 * r + 2) for r in range(3)]
        mesh('daun.helai', V, F, m['dn'], e, False)
    def nyala(s, k, t=0): s.l.data.energy = 62 * s.k * k; terang(s.b, 26 * s.k * k); terang(s.jd, .55 * s.k * k); s.g.rotation_euler = (.02 * sin(t * 1.4), .03 * sin(t * 1.1), 0)
# ---------- benda di tangan
class Senter:
    def __init__(s, m, k='r', kuat=230, sudut=34):
        b = bahan(); s.m, s.k, s.kuat = m, k, kuat; e = s.e = empty('senter'); e['tempel'] = 1; tube([(0, 0, -.055), (0, 0, .115)], .0165, b['pl'], e, 16); tube([(0, 0, -.055), (0, 0, -.075), (0, 0, -.108)], .026, b['kr'], e, 16, [.65, .9, 1]); s.led = mat('led', (1, 1, 1), .3, emit=PT, power=60, fog=False); ball((0, 0, -.1085), (.021, .021, .004), s.led, e, 3); d = bpy.data.lights.new('sorot', 'SPOT'); d.color = PT; d.spot_size = math.radians(sudut); d.spot_blend = .55; d.shadow_soft_size = .02; s.l = bpy.data.objects.new('sorot', d); bpy.context.scene.collection.objects.link(s.l); s.l.parent = e; s.l.location = (0, 0, -.125); d.energy = kuat; um = kabut_bahan(.05).copy(); pw = next(q for q in um.node_tree.nodes if q.type == 'MATH'); pw.inputs[1].default_value = -.045; pw.inputs[2].default_value = .030; em = next(q for q in um.node_tree.nodes if q.type == 'EMISSION'); em.inputs[0].default_value = (1, .84, .42, 1); em.inputs[1].default_value = .5; s.sr = lathe('sinar', lambda S, T: np.stack([(.02 + .85 * S) * np.cos(T), (.02 + .85 * S) * np.sin(T), -.13 - 5.2 * S], -1).reshape(-1, 3), 40, 12, um, e, 0); s.sr['tempel'] = 1; s.sr.visible_shadow = False; s.sr.visible_diffuse = False
    def taruh(s, p, d):
        d = Vector(d).normalized(); y = Vector((0, 0, 1)) - d * d.z; y = y.normalized() if y.length > .05 else Vector((0, 1, 0)); x = y.cross(-d); s.e.matrix_world = Matrix((x, y, -d)).transposed().to_4x4(); s.e.matrix_world.translation = p
    def ikut(s, target, k=1): bpy.context.view_layer.update(); a, b = titik(s.m, 'middle_01_' + s.k, False), titik(s.m, 'middle_02_' + s.k, True); p = a.lerp(b, .55); s.taruh(p, Vector(target) - p); s.l.data.energy = s.kuat * k; terang(s.led, 60 * k); s.sr.hide_render = bool(k < .1)
class Ponsel:
    def __init__(s):
        b = bahan(); e = s.e = empty('ponsel'); e['tempel'] = 1; box((0, 0, 0), (.072, .150, .009), b['ht'], e, .006, seg=3); s.ly = mat('layar', (.1, .2, .16), .2, emit=(.45, .80, .66), power=1.3); mesh('layar', [(x, y, .0052) for x, y in ((-.033, -.070), (.033, -.070), (.033, .070), (-.033, .070))], [(0, 1, 2, 3)], s.ly, e, False); s.l = light('AREA', (0, 0, .02), 1.0, (.45, .85, .68), .09, e); s.l.rotation_euler = (pi, 0, 0)
    def taruh(s, p, n, atas): n = Vector(n).normalized(); y = Vector(atas); y = (y - n * y.dot(n)).normalized(); x = y.cross(n); s.e.matrix_world = Matrix((x, y, n)).transposed().to_4x4(); s.e.matrix_world.translation = p
class Tas:
    """Tas selempang: tali dari bahu kiri ke pinggul kanan, menempel di permukaan kaus."""
    def __init__(s, m):
        s.m = m; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); r = m.r; o = m.o['baju'].evaluated_get(dg); me = o.to_mesh(); iv = np.array((r.matrix_world.inverted() @ m.o['baju'].matrix_world)); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3) @ iv[:3, :3].T + iv[:3, 3]; T = BVHTree.FromPolygons([tuple(x) for x in v], [tuple(p.vertices) for p in me.polygons]); b = r.data.bones; S_ = m.S; n, p = b['neck_01'].head_local, b['pelvis'].head_local; at = Vector((.088 * S_, n.y, n.z)); c = Vector((-.020 * S_, (n.y + p.y) / 2, p.z + (n.z - p.z) * .58)); A = (at - c).normalized(); Y = Vector((0, 1, 0)); N_ = A.cross(Y).normalized(); K = 72; V = []
        for q in (-.019, .019):
            R_ = []
            for i in range(K):
                th = 2 * pi * i / K; d = A * cos(th) + Y * sin(th); a = c + N_ * q; far = None; u = a.copy()
                for _ in range(6):
                    h = T.ray_cast(u, d, .55)
                    if h[0] is None: break
                    if h[1].dot(d) > 0: far = h[0]; break
                    u = h[0] + d * .001
                R_.append(((far - a).length if far else np.nan, a, d))
            L = np.array([x[0] for x in R_]); ok = ~np.isnan(L); L = np.interp(np.arange(K), np.arange(K)[ok], L[ok], period=K); L = np.maximum(L, np.convolve(np.r_[L[-3:], L, L[:3]], np.ones(7) / 7, 'valid')); V += [tuple(a + d * (l + .010)) for l, (_, a, d) in zip(L, R_)]
        o.to_mesh_clear(); bh = bahan(); kn = mat('kain_tas', (.085, .075, .050), .85, color2=(.050, .046, .034), nscale=8, bump=.4, bscale=140); s.t = mesh('tali_tas', V, [(i, (i + 1) % K, K + (i + 1) % K, K + i) for i in range(K)], kn, None); s.t.modifiers.new('t', 'SOLIDIFY').thickness = .004; s.t['tempel'] = 1; V = np.array(V); lo = (V[:K] + V[K:]) / 2; i = int(np.argmin(lo[:, 2] - .25 * lo[:, 1])); q = Vector(lo[i]); s.q = q; s.g = empty('tas'); s.g['tempel'] = 1; e = empty('tas_b', q + Vector((-.035, .02, -.10)), s.g); e.rotation_euler = (0, .10, pi / 2 - .35); box((0, 0, 0), (.30, .085, .23), kn, e, .022, seg=4); box((0, .040, .035), (.302, .020, .155), kn, e, .010, seg=3); box((.0, .054, -.035), (.030, .006, .040), bh['kn'], e, .002); fr = V[:K].mean(0); dada = min(range(K), key=lambda j: abs(lo[j][2] - (p.z + (n.z - p.z) * .66)) + (9 if lo[j][1] > n.y - .02 else 0)); s.dada = Vector(lo[dada])
    def ikut(s): bpy.context.view_layer.update(); [tempel(s.m, 'spine_03' if o is s.t else 'spine_01', o) for o in (s.t, s.g)]
    def di(s, v): p = s.m.r.pose.bones['spine_03']; return s.m.r.matrix_world @ p.matrix @ p.bone.matrix_local.inverted() @ v
def ayah(loc, rz=0): return Manusia(TB, 'ayah', loc, rz, warna={'baju': (.072, .092, .074), 'celana': (.085, .058, .036), 'sepatu': (.012, .012, .013), 'sol': (.016, .016, .017), 'kancing': (.20, .18, .14)}, pola={'baju': ('kotak', (.020, .024, .022), .062)})
def bima(loc, rz=0): return Manusia(TB, 'bima', loc, rz, warna={'baju': (.215, .220, .215), 'celana': (.020, .020, .023), 'sepatu': (.030, .034, .032), 'sol': (.36, .35, .31)})
def raih2(m, k, T, tulang='middle_01'):
    H = []
    for aw in ((-40, 0, -40, 0), (-20, 0, -100, 0), (-70, 0, -30, 0), (-45, (25 if k == 'l' else -25), -80, (-25 if k == 'l' else 25))): v = raih(m, k, T, tulang, awal=aw); H.append((m.sisa, v))
    q = min(H, key=lambda h: h[0]); m.sisa = q[0]; print('sisa', k, round(q[0], 3)); pasang(m, k, q[1]); return q[1]
def lebar(m, k='r', a=9): q = 1 if k == 'l' else -1; m.putar('upperarm_' + k, 4, (m.ln - a) * q)
def kd(t, s=0): return 1 if int(t * 24 + s * 31) % 83 < 3 else 0
def lampu_muka(p, k=6, w=BL, d=(-.9, -1.3, .7), sz=.5): return light('AREA', tuple(Vector(p) + Vector(d)), k, w, sz, target=p, gl=False)
# ---------- shot
def s01a():
    suasana(.024); R = Balai(1); bulan_(1.0); K = Kabut(20, (-10, 10, -4, 12, .1, 1.3), (1.2, 2.6), .045); c = Cam(28); tp = (J('padam') or 1.1)
    def u(t, d): v = kedip(t, 3, .12) if t < tp else (.35 if tp + .10 < t < tp + .17 else 0); R.nyala(v); R.M.c.arah(.28, .10); K.update(t); a, b = shake(t, .010); e = ease(t / d); c.at((3.3 - .7 * e + a, -15.6 + 2.2 * e, 1.7 + b), (-.25, 0, 6.0 + .25 * e))
    return u
def sore(k=1): light('AREA', (-15, -13, 8), 5200 * k, (1, .60, .26), 5, target=(0, -7, 2)); light('AREA', (6, -20, 12), 1500 * k, (.62, .78, .62), 9, target=(0, -6, 2), gl=False)
def s02a():
    suasana(.016, (.105, .088, .050), (.125, .110, .066)); R = Balai(0); sore(.50); n = ayah((-.18, -8.6, 0), .10); c = Cam(40, fstop=2.8)
    def u(t, d): n.diam(t * .5); w = ease((t - .5) / .5); n.kepala(z=5, x=3 + 11 * w * max(0, sin((t - .55) * 4.6)) * (1 if t < 2.7 else .2)); n.ekspresi(senyum=.22 * w, kedip=kd(t)); n.rambut(t, .15); a, b = shake(t, .006); e = ease(t / d); c.at((.42 + a, -11.15 + .18 * e, 1.52 + b), (.0, -8.6, 1.36), 2.6)
    return u
def s02b():
    suasana(.016, (.105, .088, .050), (.125, .110, .066)); R = Balai(0); sore(.50); n = bima((.50, -8.6, 0), -.12); s = Tas(n); y = ayah((-.42, -8.52, 0), .10); y.diam(); y.rambut(0); n.diam(); s.ikut(); V = raih2(n, 'r', s.di(s.dada) + Vector((.075, -.050, .01)), 'middle_02'); c = Cam(58, fstop=2.4)
    def u(t, d): n.diam(t * .5); s.ikut(); pasang(n, 'r', V); n.jari('r', 78); n.kepala(z=-5 + 9 * ease((t - .7) / .7), x=2, y=3 * ease((t - .7) / .8)); n.ekspresi(senyum=.18 + .50 * ease((t - .5) / .7), kedip=kd(t, 1)); n.rambut(t, .2); a, b = shake(t, .004); e = ease(t / d); c.at((.72 + a, -10.35 + .12 * e, 1.62 + b), (.42, -8.6, 1.46), 1.74)
    return u
def s03a():
    suasana(.020, (.030, .042, .030), (.050, .066, .046)); R = Balai(0); bulan_(1.5); light('AREA', (-14, -6, 7), 1700, (1, .62, .30), 4, target=(0, 0, 6)); c = Cam(26)
    def u(t, d): R.M.c.arah(.15, .06); a, b = shake(t, .008); e = ease(t / d); c.at((1.55 - .3 * e + a, -4.3 + .3 * e, .55 + b), (.05, 0, 6.6 + 1.1 * e))
    return u
def s03b():
    suasana(.020, (.030, .042, .030), (.050, .066, .046)); R = Balai(0, jauh=False); bulan_(1.2); light('AREA', (-4.5, -5, 3.2), 150, (1, .62, .30), 1.2, target=(0, -1.1, 1.1)); c = Cam(36)
    def u(t, d): R.M.gb.p.rotation_euler = (0, .05 * sin(t * 1.6), 0); a, b = shake(t, .006); e = ease(t / d); c.at((.95 - .10 * e + a, -3.95 + 1.15 * e, 1.40 + b), (.10 + .18 * e, -1.14, 1.12))
    return u
def duduk_teras(n, lihat=0): duduk(n, -.92, -.62, .644, 0, 4, 6, 86); [n.jari(k, 16) for k in 'lr']
def pose_duduk(n): duduk_teras(n); bpy.context.view_layer.update(); return {k: raih(n, k, (-.92 + q * .185, -1.0, .795), 'middle_01', awal=(-22, 0, -35, 0)) for k, q in (('l', 1), ('r', -1))}
def s04a():
    suasana(.026); R = Rumah(1); light('AREA', (-7, -10, 9), 1300, BL, 3, target=(0, 0, 1)); n = ayah((0, 0, .18)); V = pose_duduk(n); c = Cam(29); tp = J('padam') or 1.3
    def u(t, d): v = kedip(t, 9, .06) if t < tp else (.4 if tp + .08 < t < tp + .15 else 0); R.nyala(v, t); duduk_teras(n); [pasang(n, k, V[k]) for k in 'lr']; w = ease((t - tp - .25) / .6); n.kepala(x=12 - 20 * w + 8 * ease((t - tp - 1.6) / .8), z=18 * w - 40 * ease((t - tp - 1.7) / .9)); n.ekspresi(kaget=.3 * w * (1 - ease((t - tp - 1) / 1)), kedip=kd(t)); n.rambut(t, .1); a, b = shake(t, .007); e = ease(t / d); c.at((1.55 - .4 * e + a, -6.6 + .7 * e, 1.62 + b), (-.10 - .2 * e, 0, 1.36))
    return u
def s04b():
    suasana(.026); R = Rumah(0); light('AREA', (-5, -8, 7), 380, BL, 2, target=(-.9, -.6, 1.2)); n = ayah((0, 0, .18)); V = pose_duduk(n); h = titik(n, 'head', False); lampu_muka(h + Vector((0, -.05, .08)), 9, BL, (.9, -1.0, .35), .4); lampu_muka(h, 3.5, WR, (-1.0, .1, .5), .3); c = Cam(62, fstop=2.8); tk = J('berbunyi') or 1.2
    def u(t, d): duduk_teras(n); [pasang(n, k, V[k]) for k in 'lr']; w = ease((t - tk - .12) / .22); f = ease((t - tk) / 1.2); n.putar('spine_03', 3 * w, 0, 12 * w); n.kepala(x=9 - 9 * w, z=-26 + 66 * w); n.ekspresi(kaget=.55 * w * (1 - .4 * f), takut=.55 * f, kedip=kd(t) if t < tk else 0); n.rambut(t, .1); a, b = shake(t, .004 + .004 * w); e = ease(t / d); c.at((-.52 + a, h.y - 1.62 + .16 * e, h.z + .06 + b), (h.x + .02, h.y, h.z + .055), 1.62 - .16 * e)
    return u
def s05(b_=False):
    R = Rumah(0); n = ayah((-.72, -1.38, .18), .22); light('AREA', (-5, -8, 7), 380, BL, 2, target=(-.9, -.9, 1.2)); P = Ponsel(); n.diam(); n.kepala(x=6, z=8); bpy.context.view_layer.update(); return R, n, P
def telinga(n):
    H = n.m; b = n.r.pose.bones['head']; W = n.r.matrix_world @ b.matrix @ b.bone.matrix_local.inverted(); p = Vector((-(H['a'] + .020), H['cy'] - .012, H['ez'] - .050)); return W @ p, W.to_3x3() @ Vector((1, .10, .16)), W.to_3x3() @ Vector((0, .22, 1)), W.to_3x3() @ Vector((-1, 0, 0))
def s05a():
    suasana(.026); R, n, P = s05(); p, nr, up, o = telinga(n); V = raih(n, 'r', p + o * .030 + Vector((0, 0, -.015)), 'middle_01', awal=(-35, 0, -125, 0)); h = titik(n, 'head', False); lampu_muka(h, 9, BL, (1.0, -1.1, .5), .5); c = Cam(40)
    def u(t, d): n.diam(t * .4); pasang(n, 'r', V); n.jari('r', 26); n.kepala(x=6 + 2 * sin(t * 1.1), z=8 + 5 * sin(t * .8)); n.ekspresi(takut=.45, kedip=kd(t)); bpy.context.view_layer.update(); p, nr, up, o = telinga(n); P.taruh(p, nr, up); q = titik(n, 'middle_01_r'); P.l.data.energy = .05; n.rambut(t, .15); a, b = shake(t, .006); e = ease(t / d); c.at((-1.30 + .16 * e + a, -3.85 + .20 * e, 1.62 + b), (-.72, -1.35, 1.40))
    return u
def s05b():
    suasana(.026); R, n, P = s05(); p, nr, up, o = telinga(n); V0 = raih(n, 'r', p + o * .030 + Vector((0, 0, -.015)), 'middle_01', awal=(-35, 0, -125, 0)); n.kepala(x=20, z=0); bpy.context.view_layer.update(); h = titik(n, 'head', False); f = Vector((sin(.22), -cos(.22), 0)); g = h + f * .34 + Vector((-.045, 0, -.13)); V1 = raih(n, 'r', g + f * .035, 'middle_01', awal=(-30, 0, -100, 0)); lampu_muka(h, 7, BL, (1.0, -1.0, .5), .5); c = Cam(56, fstop=4); nm = mat('teks_l', (.7, .1, .05), .5, emit=(1, .25, .12), power=3); tx = teks('TIDAK ADA SINYAL', .0066, nm, P.e, (0, .02, .0058), (0, 0, 0))
    def u(t, d):
        q = ease((t - .15) / .75); n.diam(t * .4); pasang(n, 'r', campur(V0, V1, q)); n.jari('r', 26); n.kepala(x=6 + 14 * q, z=8 * (1 - q)); n.ekspresi(takut=.45, marah=.45 * q, sedih=.3 * q, kedip=kd(t)); bpy.context.view_layer.update(); p, nr, up, o = telinga(n); hh = titik(n, 'head', False) + Vector((0, 0, .08)); k = titik(n, 'middle_01_r'); nn = (hh - k).normalized(); p1 = k + nn * .030 + Vector((0, 0, .012)); P.taruh(p.lerp(p1, q), nr.lerp(nn, q), Vector((0, 0, 1))); P.l.data.energy = .05 + .30 * q; n.rambut(t, .15); a, b = shake(t, .004); e = ease(t / d); c.at((-.08 + a, -3.00 + .1 * e, h.z - .02 + b), (h.x + .03, h.y - .10, h.z - .02), 1.62)
    return u
def s06a():
    suasana(.024); R = Rumah(0); light('AREA', (-7, -12, 9), 1700, BL, 3, target=(1, -2, 1)); light('AREA', (6, -9, 5), 260, BL, 2, target=(1.5, -2.2, 1), gl=False); n = ayah((.42, -.95, .18), 0); S = Senter(n, 'r', 420, 40); n.r.rotation_euler.z = .35; bpy.context.view_layer.update(); n.diam(); V0 = raih(n, 'r', (.10, -.62, .775), 'middle_01', awal=(-30, 0, -20, 0)); V1 = raih(n, 'r', (.36, -1.42, 1.18), 'middle_01', awal=(-15, 0, -75, 0)); c = Cam(30); tl = (J('lalu') or 1.7) - .15
    A_, B_, C_, D_ = [np.array(q) for q in ((.42, -.95), (1.15, -1.45), (1.30, -3.6), (9.0, -3.7))]; U = np.linspace(0, 1, 300)[:, None]; Q = (1 - U) ** 3 * A_ + 3 * (1 - U) ** 2 * U * B_ + 3 * (1 - U) * U ** 2 * C_ + U ** 3 * D_; LL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
    def u(t, d):
        s = max(0, t - tl); j = .5 * 2.0 * min(s, 1.2) ** 2 + 2.7 * max(0, s - 1.2); lr = ease((s - .5) / .9)
        if s <= 0:
            q = ease((t - .55) / .6); n.diam(t * .3); n.r.rotation_euler.z = .35; pasang(n, 'r', campur(V0, V1, q)); n.jari('r', 40); n.kepala(x=16 * (1 - q), z=-14 * (1 - q) + 20 * q); n.r.location = (.42, -.95, .18 + n.m['sol']); bpy.context.view_layer.update(); S.ikut(titik(n, 'middle_01_r') + Vector((.5 * q + .05, -1, -.25)), 1 if t > .95 else 0)
        else:
            j = min(j, LL[-1] - .01); x = np.interp(j, LL, Q[:, 0]); y = np.interp(j, LL, Q[:, 1]); x2 = np.interp(j + .08, LL, Q[:, 0]); y2 = np.interp(j + .08, LL, Q[:, 1]); rz = math.atan2(x2 - x, -(y2 - y)); n.r.rotation_euler.z = .35 + (rz - .35) * ease(s / .4); n.r.location.x, n.r.location.y = x, y; n.langkah(j, lr * .9); lt = .18 if y > -1.86 else .095 if y > -2.30 else 0; lt = float(np.interp(y, [-2.42, -2.24, -1.98, -1.80], [0, .095, .095, .18])); n.r.location.z += lt; n.jari('r', 40); n.kepala(x=2); bpy.context.view_layer.update(); f = Vector((sin(rz), -cos(rz), 0)); S.ikut(titik(n, 'middle_01_r') + f * 2 + Vector((0, 0, -.35)), 1)
        n.ekspresi(takut=.6, kedip=kd(t)); n.rambut(t, .3); a, b = shake(t, .008); xf = n.r.location.x; q_ = ease((t - tl - .2) / .8); cx = max(.25, .92 * xf - .1); c.at((cx + a, -8.9, 1.45 + b), (.42 + (cx + .15 * (xf - cx) - .42) * q_, -1.8, 1.25))
    return u
def sorot(loc, tgt, kuat=130, sudut=24): return light('SPOT', loc, kuat, PT, .03, target=tgt, angle=sudut, blend=.7, gl=False)
def arah_l(l, tgt): l.rotation_euler = (Vector(tgt) - l.location).to_track_quat('-Z', 'Y').to_euler()
def s07a():
    suasana(.026); R = Balai(0, jauh=False); bulan_(.35); l = sorot((-.75, -3.0, 1.5), (.40, -1.16, 1.08), 120, 26); c = Cam(52)
    def u(t, d): q = 1 - ease(t / .8); arah_l(l, (.42 - .7 * q + .05 * noise1(t * 1.3, 4), -1.16, 1.06 + .3 * q + .04 * noise1(t * 1.2, 7))); s = math.exp(-t * .9); R.M.gb.p.rotation_euler = (.10 * s * sin(t * 7), .22 * s * sin(t * 6), 0); a, b = shake(t, .006); e = ease(t / d); c.at((.98 - .10 * e + a, -2.35 + .30 * e, 1.30 + b), (.36, -1.16, 1.06))
    return u
def ketuk(t, m): s = t - m; return max(0, *[math.exp(-(s - q) * 11) if s >= q else 0 for q in (0, .42, .84, 1.7, 2.12, 2.54)]) if s >= 0 else 0
def s07b():
    suasana(.012); R = Balai(0); bulan_(.55); l = sorot((.7, -3.2, 1.5), (0, -.8, 11.3), 1500, 13); light('AREA', (5, -5, 16), 260, BL, 1.5, target=tuple(HC), gl=False); c = Cam(66); tk = (J('mengetuk') or 2.1) + .05
    def u(t, d): k = ketuk(t, tk); R.M.c.arah(.12, .12, .016 * k + .0015, t); [o.arah(p, .06, .012 * k, t + i) for i, (o, p) in enumerate(zip(R.M.lain, (pi * .75, -pi * .55)))]; arah_l(l, (.25 * noise1(t, 3), -.8, 11.3 + .3 * noise1(t * .8, 5))); a, b = shake(t, .010); e = ease(t / d); c.at((1.5 + a, -4.4, 1.5 + b), (.0, -.35, 10.4 + .5 * e))
    return u
def s08a():
    suasana(.026); R = Balai(0); bulan_(1.0); n = ayah((-.12, -2.30, 0), pi - .08); S = Senter(n, 'r', 300, 30); n.diam(); V = raih(n, 'r', (.16, -1.92, 1.42), 'middle_01', awal=(-40, 0, -70, 0)); h = titik(n, 'head', False); lampu_muka(h, 11, BL, (1.5, .55, .1), .6); c = Cam(34); ta = J('atas') or 1; tj = J('tidak') or 2.3
    def u(t, d): n.diam(t * .4); pasang(n, 'r', V); n.jari('r', 52); w = ease((t - ta - .5) / .8); n.putar('spine_03', -8); n.kepala(x=-34 + 4 * sin(t * .7), z=-10 + 6 * sin(t * .9) * w); n.ekspresi(takut=.4 + .2 * w, bicara=(max(0, .6 * sin(t * 15) + .5 * sin(t * 24 + 1)) ** .7) * (.1 < t < ta + .45), kedip=kd(t)); S.ikut((.15 + .2 * noise1(t, 2), -.9, 8), 1); n.rambut(t, .2); a, b = shake(t, .007); e = ease(t / d); c.at((2.75 - .2 * e + a, -2.45 + .1 * e, 1.02 + b), (-.10, -1.86, 1.56))
    return u
def s08b():
    suasana(.014); R = Balai(0, jauh=False); bulan_(.7); light('AREA', (3.4, -4.4, 13.5), 170, BL, 1.0, target=tuple(HC), gl=False); l = sorot((-.5, -3.6, 5.5), (0, -.9, 11.4), 520, 22); c = Cam(46); ty = J('yah') or 2.4
    def u(t, d): q = ease((t - .45) / 2.0); sb = (abs(sin(t * 13)) * .6 + .4) * (ty < t < ty + .5 or ty + .8 < t < ty + 2.0); R.M.c.arah(-.95 + 1.30 * q, -.05 + .72 * q, .0045 * sb + .001, t); a, b = shake(t, .008); e = ease(t / d); c.at((1.05 + a, -3.65 + .55 * e, 10.05 + b), (.06, -.85, 11.38))
    return u
def s09a():
    suasana(.026); R = Balai(0); bulan_(.8); n = ayah((0, -1.62, 0), pi); n.diam(); V = {}; bpy.context.view_layer.update(); xs = {'l': -.425 + .02 + .81 * 2 / 7, 'r': -.425 + .02 + .81 * 5 / 7}
    for k, z in (('l', 1.50),): n.jari(k, 62); V[k] = raih2(n, k, (xs[k], -1.205, z), 'middle_01')
    h = titik(n, 'head', False); light('SPOT', (.42, -.45, 1.10), 30, PT, .05, target=tuple(h + Vector((0, 0, .05))), angle=60, blend=.9, gl=False); light('AREA', (-.9, -2.3, 2.3), 20, BL, .5, target=tuple(h), gl=False); c = Cam(30); ta = J('tapi') or 3.3
    def u(t, d):
        n.diam(t * .3); [(n.jari(k, 80), pasang(n, k, V[k])) for k in 'l']; q = ease((t - ta) / 1.0); w = ease((t - (J('kubiarkan') or 6.4) + .5) / .7); n.putar('spine_03', 2 + sin(t * 1.5)); n.kepala(x=22 - 12 * q - 16 * w, z=-16 * (1 - q) + 6 * q); n.ekspresi(sedih=.35 + .45 * q, takut=.35, kedip=max(kd(t), ease(1 - abs(t - ta + .5) / .35))); n.rambut(t, .15); a, b = shake(t, .005); e = ease(t / d); c.at((a * .6, .12 - .18 * e, 1.50 + b), (0, -1.6, 1.50))
    return u
def s10a():
    suasana(.018); R = Balai(0); bulan_(.9); n = ayah((-.18, -3.35, 0), pi); S = Senter(n, 'r', 90, 30); light('SPOT', (-2.6, -6.5, 7), 900, BL, .3, target=(-.18, -3.35, .8), angle=26, blend=.8, gl=False); n.diam(); V = raih(n, 'r', (.22, -3.02, 1.35), 'middle_01', awal=(-40, 0, -60, 0)); h = titik(n, 'head', False); VL = raih(n, 'l', (-.32, -3.17, h.z - .02), 'middle_01', awal=(-60, 0, -110, 0)); c = Cam(66); tb = J('bima') or 2.8
    def u(t, d): n.diam(t * .3); n.jari('r', 52); pasang(n, 'r', V); n.jari('l', 14); q = ease((t - tb + .7) / .5); D0 = [4, n.ln, 14, 6]; pasang(n, 'l', campur(D0, VL, q)); ada = tb - .05 < t < tb + .7 or tb + .95 < t < tb + 2.3; n.putar('spine_03', -10 - 4 * ada); n.kepala(x=-38); n.ekspresi(teriak=(.55 + .45 * abs(sin(t * 9))) * ada, takut=.4); S.ikut((.3, -2.0, 9), 1); R.M.c.arah(.1, .85 * ease((t - tb - .2) / 1.6), .002, t); n.rambut(t, .3); a, b = shake(t, .010 + .01 * ada); e = ease(t / d); c.at((1.05 + a, -1.05, 12.3 - .7 * e + b), (-.02, -3.15, 1.0))
    return u
AY = (0, -2.75); BM = (.08, -3.62)
def s11a():
    suasana(.026); R = Balai(0); bulan_(.75); y = ayah((*AY, 0), pi); n = bima((.31, -3.25, 0), pi - .03); s = Tas(n); y.diam(); n.diam(); bh = titik(y, 'upperarm_r', False); T1 = bh + Vector((-.030, .060, .080)); V1 = raih2(n, 'l', T1, 'middle_02'); V0 = raih(n, 'l', T1 + Vector((.10, -.36, -.30)), 'middle_02', awal=tuple(V1)); h = titik(y, 'head', False); lampu_muka(h, 6, BL, (-.9, 1.0, .4), .4); light('AREA', (1.1, -2.3, 1.9), 4.5, BL, .3, target=tuple(T1), gl=False); c = Cam(76, fstop=4)
    def u(t, d):
        tg = d - 1.05; q = ease((t - tg + .35) / .85); y.diam(t * .2); n.diam(0); w = ease((t - tg - .45) / .3); y.kepala(x=-26 + 22 * ease((t - 1.3) / 1.2) + 4 * w, z=6 * sin(t * .8) * (1 - w) - 9 * w); y.ekspresi(takut=.45, kaget=.75 * w, kedip=kd(t) * (1 - w)); pasang(n, 'l', campur(V0, V1, q)); n.jari('l', 8 + 20 * w); n.kepala(x=4); s.ikut(); y.rambut(t, .15); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((.74 - .04 * e + a, -1.36 - .06 * e, 1.56 + b), (T1.x - .07, T1.y, T1.z + .03), 1.48)
    return u
def s11b():
    suasana(.026); R = Balai(0); bulan_(1.5); y = ayah((*AY, 0), pi); n = bima((*BM, 0), pi - .06); s = Tas(n); hb = titik(n, 'head', False); lampu_muka(hb, 11, BL, (-1.0, 1.3, .45), .5); lampu_muka(hb, 3.0, WR, (1.3, .3, .6), .4); c = Cam(37); ty = J('yah') or 2.4
    def u(t, d):
        q = ease((t - .12) / .75); y.r.rotation_euler.z = pi + (pi - .25) * q; y.diam(0); g = sin(q * pi); y.putar('thigh_l', -14 * g, 4); y.putar('calf_l', 26 * g); y.putar('spine_03', -5 * q, 0, 14 * g); y.kepala(z=26 * g, x=-4 * q); y.ekspresi(kaget=.9 * q * (1 - .5 * ease((t - 2) / 1)), takut=.4); y.putar('lowerarm_r', -20 * q); y.putar('lowerarm_l', -6 * q); n.diam(t * .3); lebar(n, 'r', 10); bc = ty - .05 < t < ty + .45 or ty + .72 < t < ty + 2.0; n.kepala(x=2, y=-5 * ease((t - ty) / .6)); n.ekspresi(bicara=.75 * max(0, .6 * sin(t * 15) + .5 * sin(t * 25 + 1)) ** .7 * bc, kedip=1 if abs(t - 1.4) < .05 else 0); s.ikut(); y.r.location.y = AY[1] + .12 * q; y.rambut(t, .2); n.rambut(t, .15); a, b = shake(t, .006); e = ease(t / d); c.at((-2.10 + .15 * e + a, -1.75 - .15 * e, 1.52 + b), (.05, -3.12, 1.40))
    return u
def s12a():
    suasana(.022); R = Balai(0); bulan_(1.1); y = ayah((-.62, -4.9, 0), pi / 2 - .1); n = bima((.62, -4.9, 0), -pi / 2 + .1); s = Tas(n); light('AREA', (3, -11, 6), 160, BL, 1.5, target=(0, -4.9, 1), gl=False); K = Kabut(16, (-9, 9, 1.5, 12, .1, 1.0), (1.1, 2.4), .045, 5); c = Cam(27)
    def u(t, d): y.diam(t * .3); n.diam(t * .2); lebar(n, 'r', 10); y.kepala(z=0, x=4 + 12 * ease((t - 2.4) / .6) * (1 - ease((t - 4.0) / .6))); y.ekspresi(takut=.4); s.ikut(); y.rambut(t, .2); n.rambut(t, .15); R.M.c.arah(.5, .1); K.update(t); a, b = shake(t, .008); e = ease(t / d); c.at((.75 - .3 * e + a, -12.6 + .9 * e, 1.75 + b), (.0, 0, 5.0))
    return u
def s12b():
    suasana(.012); R = Balai(0, jauh=False); bulan_(.9); light('AREA', (3.5, -6, 14), 260, BL, 1.2, target=tuple(HC), gl=False); c = Cam(78); kelapa(3.2, 7, 11, 3)
    def u(t, d): q = ease((t - .25) / 2.3); tr = 1 - q; tm = J('memanggil') or 3; R.M.c.arah(1.55 * tr - .02 + .05 * tr * sin(t * 9), .05 + .75 * ease((t - .9) / 2.0), .004 * (t > tm), t); a, b = shake(t, .008); e = ease(t / d); c.at((.55 + a, -5.9, 2.0 + b), (.02, -.55, 11.05 + .15 * e))
    return u
def s13a():
    suasana(.024); R = Balai(0); bulan_(1.4); y = ayah((-.62, -5.35, 0), pi + .20); n = bima((.22, -4.15, 0), .45); s = Tas(n); hb = titik(n, 'head', False); light('AREA', (1.4, -5.6, 2.3), 14, BL, .6, target=tuple(hb), gl=False); K = Kabut(12, (-9, 9, 2, 12, .1, .9), (1.1, 2.2), .04, 6); c = Cam(29); tn = J('naik') or 1; tj = (J('berjalan') or 3.6) - .85
    X = Vector((.22, -4.15, 0)); Y = Vector((.02, -1.86, 0))
    def u(t, d):
        k = ease((t - tn) / .45); p = ease((t - tj + .25) / .9); r0 = .45; r1 = pi + .087; j = min(max(0, t - tj) * .56 * ease((t - tj) / .8 + .1), (Y - X).length); n.r.rotation_euler.z = r0 + (r1 - r0) * p; q = X + (Y - X).normalized() * j; n.r.location.x, n.r.location.y = q.x, q.y
        if t > tj and j < (Y - X).length - .01: n.langkah(j, 0, .35); lebar(n, 'r', 10)
        elif t <= tj: n.diam(0); lebar(n, 'r', 10); n.r.location.z = n.z; [n.putar('thigh_' + a_, -9 * sin(p * pi) * (a_ == 'l'), 4 * (1 if a_ == 'l' else -1)) for a_ in 'lr']
        else: n.diam(0); lebar(n, 'r', 10); n.r.location.z = n.z
        n.kepala(x=-10 * k * (1 - p), z=0); n.ekspresi(sedih=.15 * (1 - k)); s.ikut(); y.diam(t * .3); y.kepala(z=-6 + 5 * p, x=-14 * ease((t - .3) / .5) * (1 - ease((t - tj) / .8))); y.rambut(t, .2); n.rambut(t, .1); R.M.c.arah(0, .62, .005 * (.1 < t < 1.9), t); K.update(t); a, b = shake(t, .006); e = ease(t / d); c.at((-.40 + .08 * e + a, -6.70 + .25 * e, 1.74 + b), (.14, -2.6, 1.42))
    return u
def s14a():
    suasana(.024); R = Balai(0, jauh=False); bulan_(1.1); light('AREA', (1.9, -3.4, 1.5), 12, BL, .5, target=(.3, -1.4, .3), gl=False); n = bima((-.02, -1.92, 0), pi); s = Tas(n); c = Cam(30); g = R.M.gb; G0 = g.p.location.copy(); tf = .62; g.p.parent = None
    def u(t, d):
        f = max(0, t - tf); th = .425; q = f / th; P = Vector((.50, -1.50, .030))
        if q <= 0: g.p.location = G0; g.p.rotation_euler = (0, .16 * sin(t * 24) * ease(t / tf), 0); g.sk.rotation_euler.z = 0
        else:
            g.sk.rotation_euler.z = 1.1; lo = f - th; z = G0.z + (P.z - G0.z) * min(1, q) ** 2; z = z + (.11 * max(0, 1 - ((lo - .13) / .13) ** 2) if 0 < lo < .26 else 0) + (.03 * max(0, 1 - ((lo - .33) / .07) ** 2) if .26 < lo < .40 else 0); m = min(1, q * .75 + max(0, min(lo, .4)) * .62); g.p.location = (G0.x + (P.x - G0.x) * m, G0.y + (P.y - G0.y) * m, z); g.p.rotation_euler = (-1.52 * min(1, f / (th + .30)) - (.6 * sin(min(1, lo / .4) * pi * 2) * (1 - lo / .4) if 0 < lo < .4 else 0), .25 * sin(min(f, 1) * 9) * max(0, 1 - f), .9 * min(1, f / .7))
        w = ease((t - 1.05) / .85); R.M.buka(1.50 * w); ts = 1.40; j = max(0, t - ts) * .75
        if j > 0: n.langkah(j, 0, .3); n.r.location.y = -1.92 + j; n.r.location.z += .02 * ease((j - .1) / .3)
        else: n.diam(0); n.r.location.z = n.z
        lebar(n, 'r', 6); s.ikut(); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((1.20 + a, -3.30 + .1 * e, .42 + b), (.14, -1.2, .78))
    return u
def s14b():
    suasana(.024); R = Balai(0); bulan_(.95); R.M.gb.p.location = (.50, -1.50, .030); R.M.gb.p.rotation_euler = (-1.52, 0, .9); R.M.gb.sk.rotation_euler.z = 1.1; y0, y1 = -3.7, -1.92; n = ayah((.0, y1, 0), pi); n.diam(); V = raih(n, 'r', (.12, -1.36, 1.36), 'middle_02', awal=(-70, 0, -20, 0)); VL = raih(n, 'l', (-.16, -1.50, 1.24), 'middle_02', awal=(-60, 0, -20, 0)); h = titik(n, 'head', False); light('AREA', (1.9, -1.6, 2.1), 7, BL, .5, target=tuple(h), gl=False); c = Cam(33); tt = J('tertutup') or .43; tp = 1.75
    def u(t, d):
        w = ease((t - .02) / (tt + .10)); R.M.buka(1.50 * (1 - min(1, ((t + .05) / (tt + .15)) ** 2)) if t < tt + .10 else .012 * math.exp(-(t - tt) * 9) * abs(sin(t * 60))); s = min(1, t / tp); q = 1 - (1 - s) ** 1.6; y = y0 + (y1 - y0) * q; r = ease((t - .45) / 1.05); tr = ease((t - 3.4) / 1.6)
        if s < 1: n.langkah((y - y0), .45 * (1 - s), 1)
        else: n.diam(0); n.r.location.z = n.z
        n.r.location.y = y; D0 = [4, -n.ln, 14, -6]; L0 = [4, n.ln, 14, 6]; pasang(n, 'r', campur(campur(D0, V, r), D0, tr * .75)); pasang(n, 'l', campur(campur(L0, VL, r), L0, tr)); n.jari('r', 6 + 26 * tr); n.jari('l', 10 + 22 * tr); n.putar('spine_03', 6 - 2 * r + 5 * tr); n.kepala(x=2 - 14 * ease((t - 3.2) / .8) + 34 * ease((t - 4.6) / 1.2)); n.ekspresi(takut=.5, teriak=.55 * (.4 < t < 1.7), sedih=.8 * tr, kedip=kd(t)); n.rambut(t, .25); a, b = shake(t, .007); e = ease(t / d); c.at((2.05 + .15 * e + a, -3.05 - .25 * e, 1.40 + b), (.02, -1.55, 1.34))
    return u
def s15a():
    suasana(.026); R = Rumah(1); light('AREA', (-5, -8, 7), 380, BL, 2, target=(-.9, -.6, 1.2)); n = ayah((0, 0, .18)); V = pose_duduk(n); h = titik(n, 'head', False); lampu_muka(h + Vector((0, 0, .06)), 8, BL, (.9, -1.1, .4), .4); c = Cam(60, fstop=2.8); tp = J('padam') or 1.24
    def u(t, d): R.nyala(kedip(t, 5, .15) if t < tp else (.4 if tp + .09 < t < tp + .16 else 0), t); duduk_teras(n); [pasang(n, k, V[k]) for k in 'lr']; n.kepala(x=3); n.ekspresi(sedih=.55, takut=.15, kedip=1 if abs(t - tp - .45) < .06 else 0); n.rambut(t, .1); a, b = shake(t, .003); e = ease(t / d); c.at((-.86 + a, h.y - 1.66 + .22 * e, h.z + .05 + b), (h.x, h.y, h.z + .055), 1.62 - .22 * e)
    return u
def s15b():
    suasana(.0125, (.010, .020, .0155), (.014, .026, .021)); R = Rumah(0); light('AREA', (-6, -11, 6), 950, BL, 3, target=(0, -.5, .8)); n = ayah((0, 0, .18)); V = pose_duduk(n); P = Vector((2.7, 12, 0)); L0 = set(bpy.data.objects); M = Menara(pintu=False); e_ = empty('jauh', P); [o.__setattr__('parent', e_) for o in set(bpy.data.objects) - L0 if o.parent is None and o is not e_]; e_.scale = (1.2,) * 3; light('AREA', (P.x - 7, P.y - 9, 19), 1500, BL, 2.5, target=(P.x, P.y, 10)); light('AREA', (P.x + 5, P.y + 6, 15), 700, BL, 2, target=(P.x, P.y, 10), gl=False); c = Cam(37); ty = J('yah') or 2; [kelapa(x, y, h_, i + 50) for i, (x, y, h_) in enumerate(((-6, 20, 8), (9.5, 22, 8.5), (-1.5, 26, 9)))]
    def u(t, d): duduk_teras(n); [pasang(n, k, V[k]) for k in 'lr']; n.kepala(x=2 + 3 * ease((t - ty) / .6)); n.rambut(t, .1); q = ease((t - .3) / 1.7); M.c.arah(-1.7 + 2.0 * q, .05 + .28 * q, .006 * (t > ty), t); a, b = shake(t, .007); e = ease(t / d); c.at((-1.75 + .35 * e + a, -8.9 + .5 * e, 1.75 + b), (.30, 0, 3.05 + .15 * e))
    return u
try: KATA = json.load(open(os.path.join(B, 'jangan', 'kata.json')))
except Exception: KATA = {}
def J(k):
    f = sys._getframe(1).f_code; s = [n for n, g in SHOTS.items() if any(c is f for c in g.__code__.co_consts) or g.__code__ is f]; return KATA.get(s[0] if s else '', {}).get(k, 0)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f)}
