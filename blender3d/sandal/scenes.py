"""Sandal Terbalik Part 1: satu rumah kayu, teras (A, y -3..0) menyambung ruang tamu + lorong (B, y .1..9.5). Pintu di x=0, engsel x=-.45, membuka ke dalam (+Y)."""
import os, sys, math, random, json
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B)
import kit, bpy, numpy as np
from kit import *; from alat import *; from prop import kabut_bahan; from manusia import Manusia
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
TB = os.path.join(B, 'sandal', 'tokoh.blend'); sin, cos, pi = math.sin, math.cos, math.pi
BL = (.42, .58, 1); WR = (1, .74, .44); DP = (1, .62, .28)
def suasana(k=.012, c=(.0080, .0115, .0220), langit=(.0110, .0160, .0320)):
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
    return dict(pp=mat('papan_krem', (.330, .270, .180), .7, color2=(.215, .170, .110), nscale=4, stretch=(5, 5, .5), bump=.4, bscale=24), jt=mat('jati', (.185, .092, .040), .45, color2=(.095, .048, .023), nscale=4, stretch=(5, 5, .5), bump=.35, bscale=26, coat=.3), kt=mat('kayu_tua', (.115, .064, .034), .55, color2=(.060, .035, .021), nscale=5, stretch=(4, 4, .8), bump=.35, bscale=28, coat=.2), lt=mat('lantai_kayu', (.165, .098, .052), .5, color2=(.085, .052, .031), nscale=4, stretch=(5, .5, 5), bump=.4, bscale=24, coat=.25), dl=mat('dinding_krem', (.400, .345, .250), .85, color2=(.300, .255, .185), nscale=1.3, bump=.2, bscale=30), ub=mat('keramik', (.400, .395, .360), .22, color2=(.290, .285, .255), nscale=2.2, coat=.5), nt=mat('nat', (.090, .085, .075), .9), bb=mat('bambu', (.330, .235, .105), .45, color2=(.200, .135, .060), nscale=6, bump=.3, bscale=40, coat=.3), rt=mat('rotan', (.270, .165, .075), .5, color2=(.150, .088, .040), nscale=9, bump=.6, bscale=110, coat=.2), ay=mat('anyaman', (.290, .180, .080), .55, pola=('kotak', (.120, .070, .030), .030), bump=.4, bscale=90), kr=mat('krem_kain', (.400, .340, .240), .9, color2=(.300, .250, .170), nscale=6, bump=.2, bscale=120), gd=mat('gorden', (.330, .255, .165), .9, color2=(.220, .165, .105), nscale=5), kc=mat('kuning_k', (.42, .30, .11), .32, metal=.85), ht=mat('hitam', (.012, .012, .014), .45, coat=.2), gl=mat('gelap', (.003, .0035, .005), .95), tn=mat('tanah', (.070, .056, .040), .85, color2=(.040, .036, .030), nscale=1.2, bump=.8, bscale=13), dn=mat('daun', (.022, .048, .024), .5, color2=(.038, .058, .022), nscale=1.5, coat=.25), gt=mat('genteng', (.130, .066, .040), .8, color2=(.055, .042, .034), nscale=3, bump=.4, bscale=18), kp=mat('kertas', (.50, .47, .38), .8), bs=mat('besi', (.05, .05, .055), .5, metal=.6), bt=mat('bantal', (.205, .075, .045), .9, color2=(.130, .050, .032), nscale=8, bump=.3, bscale=110), kca=mat('kaca_l', (.10, .13, .16), .08, coat=1, alpha=.35), pr=mat('piring', (.45, .46, .44), .2, coat=1))
GR, HJ, CK, BR = (.150, .155, .160), (.080, .150, .095), (.170, .085, .040), (.060, .170, .330)
class Sandal:
    """Sepasang sandal jepit; ujung (jari) ke +Y lokal. putar(rz) memutar dua-duanya di tempat."""
    def __init__(s, x, y, rz=0, warna=GR, L=.255, z=0, debu=False, basah=False, tali=None):
        s.p = empty('sandal', (x, y, z)); s.p['tempel'] = 1; nm = 'sol_%d%d%d' % tuple(int(q * 200) for q in warna) + ('d' if debu else 'b' if basah else ''); m = mat(nm, warna, .08 if basah else .75, color2=(.23, .235, .22) if debu else tuple(q * .7 for q in warna), nscale=9 if debu else 6, bump=.2, bscale=90, coat=1 if basah else 0); m2 = mat(nm + 't', tuple(min(1, q * 1.5) for q in warna) if not tali else tali, .1 if basah else .55, coat=1 if basah else .1); s.k = []; w = L * .20; n = 48; h = L * .075
        for q in (-1, 1):
            e = empty('sdl', (q * L * .27, 0, 0), s.p); s.k.append(e); P = []
            for i in range(n): a = 2 * pi * i / n; yy = sin(a); lb = w * (1.0 + .16 * yy - .12 * max(0, 1 - abs(yy + .15) * 2.2)); P.append((lb * math.copysign(abs(cos(a)) ** .8, cos(a)) - q * .10 * w * yy, L * .5 * math.copysign(abs(yy) ** .9, yy)))
            V = [(x_, y_, z_) for z_ in (0, h) for x_, y_ in P]; o = mesh('sol', V, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, e, False); b = o.modifiers.new('b', 'BEVEL'); b.width = h * .25; b.segments = 2; b.limit_method = 'ANGLE'; o.data.shade_smooth(); o.modifiers.new('w', 'WEIGHTED_NORMAL'); f = (-q * .012 * L / .25, L * .27, h)
            for r in (-1, 1): tube([f, (f[0] + r * w * .35, L * .20, h + L * .085), (r * w * .82, L * .05, h + L * .095), (r * w * .96, -L * .07, h)], L * .017, m2, e, 10, [.8, 1.1, 1.2, .9])
            tube([(f[0], f[1], h * .5), (f[0], f[1], h + L * .03)], L * .012, m2, e, 8)
        s.putar(rz)
    def putar(s, rz): s.p.rotation_euler.z = rz
def jendela_tirai(x0, x1, y, z0, z1, m, e=None):
    N, M_ = 60, 14; X = np.linspace(x0, x1, N); V = [(x, y + .022 * sin(x * 42) * (1 - .3 * j / M_), z1 + (z0 - z1) * j / (M_ - 1)) for x in X for j in range(M_)]; mesh('tirai', V, [(i * M_ + j, (i + 1) * M_ + j, (i + 1) * M_ + j + 1, i * M_ + j + 1) for i in range(N - 1) for j in range(M_ - 1)], m, e)
class Rumah:
    def __init__(s, teras=1, dalam=1, dapur=1, atap=True, plafon=True, luar=True, celah=0):
        m = bahan(); g = random.Random(12); s.kt, s.kd = teras, dalam; L = []; I = []
        for i in range(27):   # papan muka tegak
            x = -2.6 + i * .2
            if abs(x) < .52: L.append((x, 0, 2.62, .196, .05, .92)); continue
            if .95 < x < 1.95: L += [(x, 0, .46, .196, .05, .92), (x, 0, 2.62, .196, .05, .92)]; continue
            L.append((x, g.uniform(-.004, .004), 1.54, .196, .05, 3.08))
        balok(L, m['pp'], None, 'dinding_l'); balok([(-1.32, .055, 1.45, 1.6, .05, 2.9), (.74, .055, 1.45, .44, .05, 2.9), (2.03, .055, 1.45, .14, .05, 2.9), (1.46, .055, .46, 1.0, .05, .92), (1.46, .055, 2.56, 1.0, .05, .80), (0, .055, 2.52, 1.04, .05, .78)], m['dl'], None, 'dinding_d')
        balok([(q * .49, .02, 1.05, .08, .16, 2.10) for q in (-1, 1)] + [(0, .02, 2.12, 1.06, .16, .08)] + [(q, .02, 1.54, .08, .16, 1.26) for q in (.94, 1.98)] + [(1.46, .02, z, 1.12, .16, .08) for z in (.92, 2.16)] + [(1.46, .0, 1.54, .04, .05, 1.2)], m['kt'], None, 'kusen'); s.jd = mat('kaca_j', (.03, .035, .05), .12, emit=WR, power=.30 * dalam, coat=1, alpha=.55); balok([(1.46, .0, 1.54, 1.0, .008, 1.2)], s.jd, None, 'kaca'); jendela_tirai(.94, 1.98, .15, .88, 2.2, m['gd'])
        s.p = empty('engsel', (-.45, .05, .035 if celah else .012)); balok([(.45, 0, 1.02, .885, .045, 2.03)], m['jt'], s.p, 'daun'); balok([(.45, q * .026, z, w, .014, h) for q in (-1, 1) for z, h, w in ((.45, .62, .62), (1.12, .42, .62), (1.68, .42, .62))], m['kt'], s.p, 'panel'); [ball((.83, q * .065, 1.0), .026, m['kc'], s.p, 3) for q in (-1, 1)]; [tube([(.83, q * .02, 1.0), (.83, q * .06, 1.0)], .010, m['kc'], s.p) for q in (-1, 1)]; balok([(.80, .035, 1.22, .13, .02, .035)], m['bs'], s.p, 'selot'); s.buka(0)
        # teras
        balok([(-2.45 + i * .14, -1.5, -.02, .135, 3.0, .04) for i in range(36)], m['lt'], None, 'lantai_teras'); balok([(0, -3.02, -.14, 5.1, .05, .24), (0, -3.25, -.19, 1.3, .42, .12)], m['kt'], None, 'lantai_tepi'); balok([(q, -2.9, 1.3, .11, .11, 2.6) for q in (-2.4, -1.0, 1.0, 2.4)] + [(0, -2.9, 2.6, 5.4, .10, .12)] + [(a, -2.9, .78, 1.3, .07, .06) for a in (-1.7, 1.7)] + [(a + (i - 3) * .19, -2.9, .38, .03, .03, .76) for a in (-1.7, 1.7) for i in range(7)], m['kt'], None, 'tiang')
        if atap: n = 170; X = np.linspace(-3.2, 3.2, n); V = [(x, -3.5 + 3.75 * j / 9, 2.52 + .72 * j / 9 + .022 * abs(sin(x * 13)) + .02 * (j % 2)) for j in range(10) for x in X]; o = mesh('atap', V, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(9) for i in range(n - 1)], m['gt'], None, False); o.modifiers.new('t', 'SOLIDIFY').thickness = .02
        s.b = mat('bohlam', (1, .8, .5), .3, emit=WR, power=24 * teras); tube([(0, -.03, 2.42), (0, -.20, 2.50), (0, -.30, 2.44)], .012, m['bs']); lathe('kap', lambda S, T: np.stack([(.02 + .11 * S) * np.cos(T), -.30 + (.02 + .11 * S) * np.sin(T), 2.45 - .07 * S], -1).reshape(-1, 3), 28, 6, m['bs'], None, .003); ball((0, -.30, 2.36), .034, s.b, None, 3); s.l = light('POINT', (0, -.34, 2.27), 46 * teras, WR, .05); s.rak(m); [s.kursi_r(x, m) for x in (1.22, 2.03)]
        if luar: s.luar(m)
        # ruang tamu 4 x 6 + lorong
        balok([(0, 4.9, -.03, 4.2, 9.7, .05)], m['nt'], None, 'lantai_nat'); balok([(-1.80 + i * .40, .31 + j * .40, -.004, .392, .392, .010) for i in range(10) for j in range(24) if j < 15 or 5 <= i <= 8], m['ub'], None, 'lantai_ubin'); W = [(-2.03, 3.05, 1.45, .06, 6.0, 2.9), (2.03, 2.30, 1.45, .06, 4.5, 2.9), (2.03, 5.75, 1.45, .06, .6, 2.9), (2.03, 5.0, 2.5, .06, .92, .8), (-.85, 6.03, 1.45, 2.32, .06, 2.9), (1.80, 6.03, 1.45, .42, .06, 2.9), (.95, 6.03, 2.58, 1.3, .06, .64), (.28, 7.8, 1.45, .06, 3.5, 2.9), (1.62, 7.8, 1.45, .06, 3.5, 2.9), (.40, 9.53, 1.45, .2, .06, 2.9), (1.50, 9.53, 1.45, .2, .06, 2.9), (.95, 9.53, 2.5, .92, .06, .8)]; balok(W, m['dl'], None, 'dinding_i'); balok([(-2.0 + .015, 3.05, .06, .02, 6, .12), (2.0 - .015, 2.3, .06, .02, 4.5, .12), (-.85, 5.99, .06, 2.3, .02, .12)] + [(.30 + q * 1.30, 6.03, 1.13, .07, .12, 2.26) for q in (0, 1)] + [(.95, 6.03, 2.28, 1.40, .12, .07)] + [(.95 + q * .47, 9.50, 1.03, .08, .10, 2.06) for q in (-1, 1)] + [(.95, 9.50, 2.09, 1.02, .10, .08)] + [(.32, 7.6 + q * .45, 1.03, .06, .08, 2.06) for q in (-1, 1)] + [(.32, 7.6, 2.08, .06, .98, .08)], m['kt'], None, 'lis'); balok([(.95, 9.51, 1.02, .87, .045, 2.02), (.315, 7.6, 1.02, .02, .83, 2.02)], m['jt'], None, 'pintu_k'); balok([(.95, 9.482, z, .60, .014, .72) for z in (.55, 1.45)], m['kt'], None, 'panel_k'); ball((1.31, 9.44, 1.0), .026, m['kc'], None, 3)
        if plafon: balok([(0, 4.8, 2.93, 4.2, 9.6, .05)], m['dl'], None, 'plafon')
        balok([(3.3, 5.0, 1.45, .04, 2.2, 2.9), (2.68, 4.10, 1.45, 1.3, .04, 2.9), (2.68, 5.90, 1.45, 1.3, .04, 2.9), (2.68, 5.0, 2.93, 1.3, 1.9, .05), (2.68, 5.0, -.03, 1.3, 1.9, .06)], m['dl'], None, 'dapur'); s.dp = light('AREA', (2.45, 5.0, 1.75), 26 * dapur, DP, .8, target=(.2, 4.6, .4), gl=False); s.bd = mat('bohlam_d', (1, .85, .6), .3, emit=WR, power=16 * dalam); tube([(0, 3.0, 2.9), (0, 3.0, 2.62)], .005, m['ht']); ball((0, 3.0, 2.57), .045, s.bd, None, 3); s.ld = light('POINT', (0, 3.0, 2.46), 75 * dalam, WR, .07)
        # perabot
        e = s.mj = empty('meja', (-.80, 2.95, 0)); balok([(0, 0, .43, 1.05, .56, .035)] + [(a * .46, b * .22, .21, .05, .05, .42) for a in (-1, 1) for b in (-1, 1)] + [(0, b * .22, .385, .9, .025, .06) for b in (-1, 1)], m['kt'], e, 'meja_k'); lathe('vas', lambda S, T: np.stack([.18 + np.interp(S, [0, .02, .4, .8, 1], [0, .035, .055, .025, .032]) * np.cos(T), .05 + np.interp(S, [0, .02, .4, .8, 1], [0, .035, .055, .025, .032]) * np.sin(T), .448 + .16 * S], -1).reshape(-1, 3), 28, 16, m['pr'], e, 0)
        e = empty('kursi_t', (.85, 4.05, 0)); balok([(0, 0, .40, .58, .56, .05), (0, .25, .72, .58, .05, .46)] + [(a * .26, b * .24, .19, .05, .05, .38) for a in (-1, 1) for b in (-1, 1)] + [(a * .27, -.02, .60, .055, .50, .035) for a in (-1, 1)] + [(a * .27, -.23, .50, .045, .045, .20) for a in (-1, 1)], m['jt'], e, 'kursi_k'); box((0, -.02, .445), (.48, .46, .055), m['bt'], e, .02, seg=3)
        e = empty('lemari', (-1.76, 1.35, 0)); balok([(0, 0, .30, .42, .92, .60), (-.19, 0, 1.15, .03, .92, 1.15), (0, .45, 1.15, .40, .03, 1.15), (0, -.45, 1.15, .40, .03, 1.15), (0, 0, 1.73, .44, .96, .04), (0, 0, 1.12, .36, .88, .02)], m['jt'], e, 'lemari_k'); balok([(.20, 0, 1.16, .006, .86, 1.08)], m['kca'], e, 'kaca_l')
        for i in range(6): y, z = -.32 + (i % 3) * .32, (.605, 1.13)[i // 3]; o = torus(.075, .010, m['pr'], e, (-.13, y, z + .09), 'X', 28, 8) if i % 2 else lathe('cangkir', lambda S, T, y=y, z=z: np.stack([-.02 + (.030 + .014 * S) * np.cos(T), y + (.030 + .014 * S) * np.sin(T), z + .07 * S], -1).reshape(-1, 3), 24, 5, m['pr'], e, .003)
        s.jam(m); balok([(-1.99, 4.2, 1.65, .02, .70, .50)], m['kt'], None, 'bingkai'); balok([(-1.977, 4.2, 1.65, .01, .62, .42)], m['kr'], None, 'gambar')
    def jam(s, m, j=2, mn=0):
        e = empty('jam', (-.75, 5.985, 2.0)); e.scale = (1.25,) * 3; torus(.165, .020, m['kt'], e, (0, 0, 0), 'Y', 48, 10); o = lathe('muka', lambda S, T: np.stack([.16 * S * np.cos(T), 0 * S - .004, .16 * S * np.sin(T)], -1).reshape(-1, 3), 48, 4, m['kp'], e, 0)
        for i in range(12): a = pi / 2 - i * pi / 6; batang([((.128 * cos(a), -.010, .128 * sin(a)), (.148 * cos(a), -.010, .148 * sin(a)), .010 if i % 3 == 0 else .006)], m['ht'], e, 'angka')
        for a, l, w in ((pi / 2 - (j + mn / 60) * pi / 6, .085, .012), (pi / 2 - mn * pi / 30, .125, .008)): batang([((-.02 * cos(a), -.014, -.02 * sin(a)), (l * cos(a), -.014, l * sin(a)), w)], m['ht'], e, 'jarum')
        ball((0, -.016, 0), .010, m['kc'], e, 2)
    def rak(s, m):
        e = s.rk = empty('rak', (-1.40, -.30, 0)); Z = (.17, .40, .63); [tube([(a * .50, b * .15, 0), (a * .50, b * .15, .80)], .019, m['bb'], e) for a in (-1, 1) for b in (-1, 1)]; [tube([(-.53, b, z), (.53, b, z)], .013, m['bb'], e) for z in Z for b in (-.13, -.078, -.026, .026, .078, .13)]; [tube([(a * .50, -.17, z - .018), (a * .50, .17, z - .018)], .015, m['bb'], e) for z in Z for a in (-1, 1)]; [torus(.024, .006, m['rt'], e, (a * .5, b * .15, z), 'Z', 20, 6) for a in (-1, 1) for b in (-1, 1) for z in Z]
    def isi_rak(s, rz=pi): s.sr = [Sandal(-1.40 + x, -.30, rz, w, l, z + .014) for x, z, w, l in ((-.28, .17, CK, .25), (.22, .17, HJ, .25), (-.10, .40, (.21, .16, .09), .25), (.27, .40, (.10, .10, .11), .27), (-.22, .63, (.24, .08, .06), .23))]; return s.sr
    def kursi_r(s, x, m): e = empty('kursi_r', (x, -.55, 0)); K = [tube(p, .017, m['rt'], e, 10) for a in (-1, 1) for p in ([(a * .27, -.25, 0), (a * .29, -.27, .40), (a * .30, -.20, .62), (a * .30, .10, .64), (a * .27, .30, .88)], [(a * .27, .24, 0), (a * .27, .24, .42), (a * .26, .30, .90)])]; tube([(-.26, .30, .90), (-.12, .33, .97), (.12, .33, .97), (.26, .30, .90)], .017, m['rt'], e, 10); balok([(0, -.01, .40, .54, .52, .03)], m['ay'], e, 'duduk_r'); mesh('sandar_r', [(a * .25, .245 + .075 * j / 6, .43 + .50 * j / 6) for j in range(7) for a in (-1, 1)], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(6)], m['ay'], e).modifiers.new('t', 'SOLIDIFY').thickness = .015
    def luar(s, m):
        mesh('lantai_halaman', [(-22, -24, -.26), (22, -24, -.26), (22, 1, -.26), (-22, 1, -.26)], [(0, 1, 2, 3)], m['tn'], None, False); balok([(x, -6.6, .30, .09, .03, 1.1) for x in np.arange(-9, 9.1, .19) if abs(x) > .62] + [(q * 4.9, -6.56, z, 8.5, .04, .07) for q in (-1, 1) for z in (.05, .58)] + [(q * .64, -6.6, .42, .13, .13, 1.36) for q in (-1, 1)], m['kt'], None, 'pagar'); s.gp = empty('gerbang', (-.56, -6.6, 0)); balok([(.10 + i * .185, 0, .30, .09, .03, 1.05) for i in range(6)] + [(.56, .03, z, 1.1, .035, .07) for z in (.0, .62)], m['kt'], s.gp, 'gerbang_k')
        for i, (x, y, h, r) in enumerate(((-4.6, -4.6, 1.0, .8), (4.7, -4.2, 1.2, .9), (-5.6, -9.5, 3.4, 1.9), (3.4, -10.5, 3.8, 2.2), (-1.4, -13, 4.2, 2.4), (7.5, -8.5, 3.2, 1.8))):
            q = np.random.default_rng(i + 3); n = 1500; c = q.normal(0, 1, (7, 3)) * [r * .5, r * .5, r * .32] + [x, y, h - .2]; p = c[q.integers(0, 7, n)] + q.normal(0, 1, (n, 3)) * r * .24; a = q.uniform(0, 6.28, n); d = np.stack([np.cos(a), np.sin(a), q.uniform(-.8, .2, n)], 1); w = np.stack([-np.sin(a), np.cos(a), q.uniform(-.4, .4, n)], 1); l = q.uniform(.10, .22, n)[:, None]; mesh('daun.helai', np.stack([p, p + d * l * .5 + w * l * .35, p + d * l, p + d * l * .5 - w * l * .35], 1).reshape(-1, 3), [(4 * k, 4 * k + 1, 4 * k + 2, 4 * k + 3) for k in range(n)], m['dn'], None, False); h > 2 and tube([(x, y, -.3), (x + .1, y, h * .5), (x, y, h)], .13, m['kt'], None, 8, [1.2, .8, .4])
    def buka(s, a): s.p.rotation_euler.z = a
    def nyala(s, k): s.l.data.energy = 46 * s.kt * k; terang(s.b, 24 * s.kt * k)
def senja(k=1): light('AREA', (-9, -14, 8), 1500 * k, (.62, .58, .92), 5, target=(0, -1, 1)); light('AREA', (10, -12, 5), 700 * k, (1, .55, .32), 3, target=(0, -1, 1), gl=False)
def bulan_(k=1): light('AREA', (-7, -12, 11), 900 * k, BL, 3, target=(0, -1, .5)); light('AREA', (8, -9, 9), 320 * k, BL, 3, target=(0, -2, 0), gl=False)
def biru_jendela(k=1): light('AREA', (1.46, .24, 1.6), 9 * k, BL, .9, target=(.2, 3.2, .3), gl=False)
def lampu_muka(p, k=6, w=BL, d=(-.9, -1.3, .7), sz=.5): return light('AREA', tuple(Vector(p) + Vector(d)), k, w, sz, target=p, gl=False)
class Ibu:
    def __init__(s, loc, rz=0):
        n = s.n = Manusia(TB, 'ibu', loc, rz, warna={'baju': (.120, .060, .030), 'sepatu': (.400, .330, .230), 'sol': (.30, .24, .17)}, pola={k: ('titik', (.235, .145, .066), .024) for k in ('baju', 'bawahan')}); H = n.m; e = s.sg = empty('sanggul'); e['tempel'] = 1; c = np.array([0, H['cy'] + H['b'] * 1.02, H['ez'] - .010]); rb = n.hr[0]['ob'].data.materials[0]; r = .043 * H['hS']; organic([('s', tuple(c), (r * 1.25, r * .85, r)), ('s', tuple(c + [r * .55, .006, r * .25]), (r * .7, r * .62, r * .7)), ('s', tuple(c + [-r * .55, .006, -r * .15]), (r * .7, r * .62, r * .7))], .004, rb, e, 3); mt = np.random.default_rng(2)
        for i in range(26): a = i * pi / 13; tube([tuple(c + [r * 1.18 * cos(a) * u, r * .30 + r * .62 * math.sqrt(max(0, 1 - u * u)), r * .95 * sin(a) * u]) for u in (1.0, .72, .38)], .0021, rb, e, 6)
        tube([tuple(c + [-r * .9, r * .55, r * .72]), tuple(c + [0, r * .85, r * .62]), tuple(c + [r * .9, r * .55, r * .72])], .0045, bahan()['ht'], e, 8)
    def akhir(s, t, a=.05): s.n.rambut(t, a); bpy.context.view_layer.update(); tempel(s.n, 'head', s.sg)
class Ransel:
    def __init__(s, m):
        s.m = m; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); r = m.r; o = m.o['baju'].evaluated_get(dg); me = o.to_mesh(); iv = np.array(r.matrix_world.inverted() @ m.o['baju'].matrix_world); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3) @ iv[:3, :3].T + iv[:3, 3]; T = BVHTree.FromPolygons([tuple(x) for x in v], [tuple(p.vertices) for p in me.polygons]); o.to_mesh_clear(); b = r.data.bones; S_ = m.S; n, p = b['neck_01'].head_local, b['pelvis'].head_local; zc = p.z + (n.z - p.z) * .62; hit = T.ray_cast(Vector((0, n.y, zc)), Vector((0, 1, 0)), .5)[0]; yb = hit.y if hit else n.y + .14; k = mat('ransel', (.016, .016, .019), .75, color2=(.030, .030, .034), nscale=7, bump=.4, bscale=140); s.g = empty('ransel'); s.g['tempel'] = 1; box((0, yb + .095, zc - .02), (.30, .17, .44), k, s.g, .055, seg=5); box((0, yb + .185, zc - .09), (.23, .05, .22), k, s.g, .022, seg=4); tube([(-.04, yb + .06, zc + .20), (-.03, yb + .07, zc + .25), (.03, yb + .07, zc + .25), (.04, yb + .06, zc + .20)], .008, k, s.g)
        for q in (-1, 1):
            V = []; x0 = q * .098 * S_; A = np.linspace(-.62, pi + .25, 40)
            for dx in (-.024, .024):
                L = []
                for a in A:
                    d = Vector((0, -cos(a), sin(a))); u = Vector((x0 + dx, n.y + .01, zc + .04)); f = None
                    for _ in range(6):
                        h = T.ray_cast(u, d, .5)
                        if h[0] is None: break
                        if h[1].dot(d) > 0: f = h[0]; break
                        u = h[0] + d * .001
                    L.append((f - Vector((x0 + dx, n.y + .01, zc + .04))).length if f else np.nan)
                L = np.array(L); ok = ~np.isnan(L); L = np.interp(range(40), np.arange(40)[ok], L[ok]); L = np.maximum(L, np.convolve(np.r_[[L[0]] * 2, L, [L[-1]] * 2], np.ones(5) / 5, 'valid')); V += [(x0 + dx, n.y + .01 - cos(a) * (l + .010), zc + .04 + sin(a) * (l + .010)) for a, l in zip(A, L)]
            mesh('tali_r', V, [(i, i + 1, 41 + i, 40 + i) for i in range(39)], k, s.g).modifiers.new('t', 'SOLIDIFY').thickness = .008
    def ikut(s): bpy.context.view_layer.update(); tempel(s.m, 'spine_03', s.g)
def bima(loc, rz=0): return Manusia(TB, 'bima2', loc, rz, warna={'baju': (.060, .063, .070), 'celana': (.016, .016, .019)})
def kd(t, s=0): return 1 if int(t * 24 + s * 31) % 83 < 3 else 0
def kain_lutut(x, y, rz): e = empty('kain', (x, y, 0)); e['tempel'] = 1; e.rotation_euler.z = rz; ball((0, .30, .085), (.25, .40, .13), mat('daster_k', (.120, .060, .030), .86, pola=('titik', (.235, .145, .066), .085), bump=.3, bscale=40), e, 4)
def mulut(t): return max(0, .6 * sin(t * 15) + .5 * sin(t * 24 + 1)) ** .7
def tutup_kunci(n, A, x=.54, y0=1.12, y1=.66, rz=.35):
    """Pose tangan kanan mendorong tepi pintu pada beberapa sudut bukaan."""
    H = []
    for a in A: q = 1 - a / A[0]; n.r.location.x, n.r.location.y = x, y0 + (y1 - y0) * q; n.diam(); bpy.context.view_layer.update(); H.append(raih2(n, 'r', (-.45 + .80 * cos(a) - .05 * sin(a), .05 + .80 * sin(a) + .075 * cos(a), 1.10), 'middle_01'))
    return lambda a: next((campur(H[i], H[i + 1], (A[i] - a) / (A[i] - A[i + 1])) for i in range(len(A) - 1) if A[i] >= a >= A[i + 1]), H[-1] if a < A[-1] else H[0])
def jejak(x, y, rz, L=.185, ki=1):
    e = empty('jejak', (x, y, .0022)); e['tempel'] = 1; e.rotation_euler.z = rz; m = mat('air_j', (.050, .056, .064), .02, coat=1, alpha=.80); n = 30; P = []
    for i in range(n): a = 2 * pi * i / n; yy = sin(a); w = L * (.200 + .060 * yy - .065 * max(0, 1 - abs(yy + .1) * 1.8)); P.append((w * cos(a) + ki * .02 * L * (1 - yy * yy) * 2, L * .40 * yy, 0))
    mesh('telapak', P, [tuple(range(n))], m, e, False); g = random.Random(int(y * 100))
    for i in range(5): r = L * (.062 - .008 * i); mesh('jari', [(ki * (-.13 + i * .068) * L + r * cos(a), L * (.50 - .018 * i * i * .5) + r * 1.15 * sin(a), 0) for a in np.linspace(0, 2 * pi, 12)[:-1]], [tuple(range(11))], m, e, False)
    for _ in range(4): a, b, r = g.uniform(-.09, .09), g.uniform(-.10, .10), g.uniform(.004, .010); mesh('tetes', [(a + r * cos(q), b + r * sin(q), .0002) for q in np.linspace(0, 2 * pi, 12)[:-1]], [tuple(range(11))], m, e, False)
    return e
def genang(x, y, R, sd=1, z=.0020):
    g = np.random.default_rng(sd); f = g.uniform(0, 6.28, 4); n = 60; m = mat('air_g', (.040, .046, .055), .02, coat=1, alpha=.72); k = lambda a: 1 + .13 * sin(2 * a + f[0]) + .08 * sin(3 * a + f[1]) + .03 * sin(5 * a + f[2]); P = [(x + R * k(a) * cos(a), y + R * .80 * k(a) * sin(a), z) for a in np.linspace(0, 2 * pi, n, endpoint=False)]; o = mesh('genangan', P, [tuple(range(n))], m, None, False); o['tempel'] = 1; return o
# ---------- shot
BP = (.12, -1.05)   # sandal Bima di depan pintu
def s01a():
    suasana(.016, (.030, .030, .050), (.062, .058, .098)); R = Rumah(1, .8); senja(.9); [Sandal(x, y, a, w) for x, y, a, w in ((-.34, -1.08, .05, CK), (.02, -1.02, -.03, (.21, .16, .09)), (.38, -1.10, .08, HJ))]; R.isi_rak(0); c = Cam(31); tl = J('magrib') or 1
    def u(t, d): q = t - tl; R.nyala(0 if q < 0 else .35 if q < .10 else .08 if q < .2 else 1); a, b = shake(t, .006); e = ease(t / d); c.at((.62 - .20 * e + a, -3.55 + .65 * e, .92 - .16 * e + b), (-.04, -.55, .86 - .24 * e))
    return u
def s02a():
    suasana(.014, (.026, .027, .046), (.055, .052, .090)); R = Rumah(1, .8); senja(.8); n = bima((.08, -1.15, .020), pi - .10); Z = Ransel(n); lampu_muka(titik(n, 'head', False), 3.5, WR, (-.6, 1.0, .3), .5); c = Cam(36)
    def u(t, d): n.diam(t * .5); n.kepala(z=-6 + 10 * ease((t - .5) / .8), x=2 - 3 * ease(t / 1)); n.ekspresi(senyum=.15 + .35 * ease((t - .4) / .8), kedip=kd(t)); Z.ikut(); n.rambut(t, .15); a, b = shake(t, .006); e = ease(t / d); c.at((-1.35 + .12 * e + a, -.30 - .05 * e, 1.50 + b), (.08, -1.18, 1.32))
    return u
def s02b():
    suasana(.014, (.026, .027, .046), (.055, .052, .090)); R = Rumah(1, 1); senja(.8); n = bima((-.16, -1.35, .020), pi); Z = Ransel(n); Sandal(-.16, -1.40, 0, GR); R.isi_rak(0); i = Ibu((.10, .98, 0), 0); m = i.n; m.diam(); V = raih2(m, 'l', (.38, .55, 1.16), 'middle_01'); VR = raih2(m, 'r', (-.20, .55, 1.10), 'middle_01'); light('AREA', (.6, .35, 2.0), 5, WR, .4, target=(.1, .95, 1.3), gl=False); c = Cam(38)
    def u(t, d): R.buka(1.62 * ease((t + .25) / .9)); m.diam(t * .4); q = ease((t - .5) / .7); D0 = [4, m.ln, 14, 6]; pasang(m, 'l', campur(D0, V, q)); pasang(m, 'r', campur([4, -m.ln, 14, -6], VR, q)); [m.jari(k, 12) for k in 'lr']; m.kepala(x=-4, z=4 * sin(t)); m.ekspresi(senyum=.7 * ease((t - .2) / .5), kedip=kd(t)); i.akhir(t); n.diam(t * .4); n.kepala(x=2); Z.ikut(); n.rambut(t, .15); a, b = shake(t, .006); e = ease(t / d); c.at((1.05 - .15 * e + a, -4.9 + .35 * e, 1.55 + b), (.03, 0, 1.22))
    return u
def s03a():
    suasana(.012, (.022, .024, .042), (.050, .048, .085)); R = Rumah(1, .8); senja(.6); R.buka(1.6); i = Ibu((.12, -.52, 0), 0); m = i.n; berlutut(m, .12, -.80, 0, 84); kain_lutut(.12, -.80, 0); s = Sandal(*BP, 0, GR); m.kepala(x=14); bpy.context.view_layer.update(); P = lambda z: ((.12 + .085, BP[1] - .01, z), (.12 - .085, BP[1] - .01, z)); V0 = [raih2(m, k, p, 'index_02') for k, p in zip('lr', P(.055))]; V1 = [raih2(m, k, p, 'index_02') for k, p in zip('lr', P(.165))]; light('AREA', (.9, -1.9, 1.1), 3.0, WR, .4, target=(.12, -1.0, .1), gl=False); c = Cam(43); tb = J('membalik') or 1.2
    def u(t, d): q = ease((t - tb + .35) / .45) * (1 - ease((t - tb - .95) / .40)); r = ease((t - tb) / .95); berlutut(m, .12, -.80, 0, 84); m.kepala(x=14); [pasang(m, k, campur(V0[j], V1[j], q)) for j, k in enumerate('lr')]; [m.jari(k, 34) for k in 'lr']; s.p.location.z = .110 * q; s.putar(pi * r); s.p.rotation_euler.x = .10 * q * sin(r * pi); i.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((.86 + a, -2.02 + .08 * e, .62 + b), (.10, -.98, .17))
    return u
def s03b():
    suasana(.012, (.022, .024, .042), (.050, .048, .085)); R = Rumah(1, 1); senja(.6); R.buka(1.62); n = bima((.12, .42, 0), .62); lampu_muka(titik(n, 'head', False), 10, WR, (.7, -1.1, .3), .5); c = Cam(37)
    def u(t, d): n.diam(t * .4); q = ease((t - .1) / .5); n.kepala(z=40 - 46 * q, x=4 + 12 * q, y=5 * q); n.ekspresi(marah=.28 * q, kaget=.22 * q, kedip=kd(t)); n.rambut(t, .1); a, b = shake(t, .005); e = ease(t / d); c.at((.86 + a, -1.85 + .12 * e, 1.42 + b), (.08, .3, 1.33))
    return u
def s04a():
    suasana(.004); R = Rumah(1, 1); i = Ibu((.54, 1.12, 0), .75); m = i.n; A = (1.05, .70, .35, 0.0); V = tutup_kunci(m, A); lampu_muka((.6, 1.0, 1.4), 7, WR, (.5, 1.3, .3), .6); c = Cam(35)
    def u(t, d): q = ease((t - .1) / (d - .5)); an = 1.05 * (1 - q); R.buka(an); m.r.location.y = 1.12 - .46 * q; m.diam(t * .3); pasang(m, 'r', V(an)); m.jari('r', 14); w = ease((t - .15) / .6); m.putar('spine_03', 0, 0, 16 * w); m.kepala(z=72 * w, x=4); m.ekspresi(senyum=.42, bicara=.75 * mulut(t) * (.15 < t < 9), kedip=kd(t)); i.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((1.42 - .1 * e + a, 2.95 - .1 * e, 1.42 + b), (.25, .7, 1.18))
    return u
def s04b():
    suasana(.004); R = Rumah(1, 1); n = bima((.55, 2.55, 0), .05); lampu_muka(titik(n, 'head', False), 5, WR, (-.8, -1.2, .3), .5); c = Cam(56, fstop=2.8)
    def u(t, d): h = titik(n, 'head', False); n.diam(t * .4); q = ease(t / .4); n.kepala(z=-6, x=3 + 9 * max(0, sin((t - .45) * 6.0)) * (.45 < t < 1.5), y=3 * q); n.ekspresi(tertawa=.42 * q * (1 - .5 * ease((t - 1.1) / .6)), senyum=.35, kedip=.35 * q); n.rambut(t, .08); a, b = shake(t, .004); e = ease(t / d); c.at((.30 + a, .95 + .08 * e, 1.53 + b), (.55, 2.5, 1.49), 1.55)
    return u
def s05a():
    suasana(.010, (.012, .015, .028), (.022, .026, .050)); R = Rumah(1, .8, atap=False); [o.__setattr__('hide_render', True) for o in bpy.data.objects if o.name.split('.')[0] in ('tiang', 'plafon')]; bulan_(.5); Q = R.isi_rak(pi); X = [Sandal(x, -.90, a, w) for x, a, w in ((-1.80, pi, CK), (-1.42, .35, (.21, .16, .09)), (-1.04, pi - .04, GR))]; i = Ibu((-1.40, -1.36, 0), pi); m = i.n; berlutut(m, -1.40, -1.36, pi, 66); kain_lutut(-1.40, -1.36, pi); bpy.context.view_layer.update(); V0 = raih2(m, 'r', (-1.35, -.91, .06), 'index_02'); V1 = raih2(m, 'r', (-1.12, -.92, .08), 'index_02'); VL = raih2(m, 'l', (-1.66, -.97, .06), 'index_02'); light('AREA', (-.6, -1.6, 2.4), 9, WR, .6, target=(-1.4, -.9, .1), gl=False); c = Cam(32); tm = J('memeriksa') or 2
    def u(t, d): q = ease((t - tm + .3) / .9); r = ease((t - tm - 1.0) / .7); berlutut(m, -1.40, -1.36, pi, 66 + 2 * sin(t * 1.5)); m.kepala(x=18, z=10 * sin(t * .9)); X[1].putar(.35 + (pi - .35) * q); pasang(m, 'r', campur(V0, V1, r)); pasang(m, 'l', VL); [m.jari(k, 30) for k in 'lr']; i.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((-.98 + a, -1.95 + .15 * e, 3.15 - .15 * e + b), (-1.34, -.88, .2))
    return u
BK = (-1.52, -.32)   # sandal kecil di kolong
def s06a():
    suasana(.010, (.012, .015, .028), (.022, .026, .050)); R = Rumah(1, 1); bulan_(.6); R.buka(1.62); R.isi_rak(pi); [Sandal(x, -.78, pi, w) for x, w in ((-1.80, CK), (-1.42, (.21, .16, .09)), (-1.04, GR))]; i = Ibu((-.62, -1.18, 0), 2.2); m = i.n; c = Cam(32); A_, B_ = Vector((-.62, -1.25, 0)), Vector((.05, .95, 0))
    def u(t, d): j = min(.62 * max(0, t - .15), 2.2); f = min(1, j / .75); x = A_.x + (B_.x - A_.x) * ease(f); y = A_.y + (B_.y - A_.y) * j / 2.2; m.r.rotation_euler.z = pi - .55 * (1 - f) if f < 1 else pi; m.r.location.x, m.r.location.y = x, y; m.langkah(j, 0, .6) if j > 0 else m.diam(); m.kepala(x=4, z=8 * (1 - f)); i.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((-1.9 + a, -4.2 + .15 * e, 1.05 + b), (-.45, 0, .98))
    return u
def s06b():
    suasana(.008, (.010, .013, .024), (.018, .022, .044)); R = Rumah(1, .8); bulan_(.8); R.isi_rak(pi); [Sandal(x, -.85, pi, w) for x, w in ((-1.95, CK), (-.98, GR))]; s = Sandal(*BK, 1.9, BR, .155, debu=True); light('AREA', (-1.05, -1.15, .26), 2.0, (.62, .72, 1), .2, target=(*BK, .03), gl=False); c = Cam(84, fstop=5)
    def u(t, d): a, b = shake(t, .003); e = ease(t / d); c.at((-1.27 - .03 * e + a, -1.55 + .30 * e, .15 + b), (-1.51, -.34, .060), 1.22 - .28 * e)
    return u
def s07a():
    suasana(.004); R = Rumah(1, .55, 1); n = bima((0, 0, 0)); S = (.85, 4.02, .475); D_ = lambda t=0: duduk(n, *S, 0, 6 + sin(t * 1.2), 9, 84); D_(); n.kepala(x=6, z=-8); bpy.context.view_layer.update(); h = titik(n, 'head', False); V0 = raih2(n, 'r', h + Vector((-.055, .105, -.015)), 'middle_02'); V1 = raih2(n, 'r', h + Vector((-.040, .100, -.060)), 'middle_02'); VL = raih2(n, 'l', (S[0] + .16, S[1] - .33, .66), 'middle_01'); lampu_muka(h, 6, WR, (-1.0, -1.2, .4), .6); c = Cam(36)
    def u(t, d): D_(t); n.kepala(x=6 + 3 * sin(t * 1.4), z=-8 + 6 * sin(t * .8), y=-4); pasang(n, 'l', VL); pasang(n, 'r', campur(V0, V1, .5 + .5 * sin(t * 5.2))); n.jari('l', 18); n.jari('r', 26); n.ekspresi(marah=.22, takut=.12, kedip=kd(t)); n.rambut(t, .05); a, b = shake(t, .005); e = ease(t / d); c.at((-.38 + .12 * e + a, 1.45 + .15 * e, 1.28 + b), (.72, 3.95, .98))
    return u
def s08a():
    suasana(.006, (.008, .011, .022), (.014, .019, .038)); R = Rumah(1, .22, .8); bulan_(.9); n = bima((.42, 1.30, 0), 0); n.diam(); V0 = raih2(n, 'r', (.40, .80, 1.03), 'middle_01'); c = Cam(33); tb = .35; ty = (J('bima') or 2.3) - .2; A_, C_ = Vector((.42, 1.30, 0)), Vector((.05, -1.15, 0)); L = (C_ - A_).length
    def u(t, d):
        q = ease((t - tb) / 1.5); R.buka(1.55 * q); j = min(.80 * max(0, t - ty), L); f = j / L; x = A_.x + (C_.x - A_.x) * ease(min(1, f * 1.9)); y = A_.y + (C_.y - A_.y) * f; n.r.location.x, n.r.location.y = x, y; n.r.rotation_euler.z = -.35 * sin(pi * min(1, f * 1.9))
        if 0 < j < L: n.langkah(j, 0, .6)
        else: n.diam(t * .3); n.r.location.z = n.z; j == 0 and pasang(n, 'r', campur(V0, [4, -n.ln, 14, -6], ease((t - 1.1) / .6)))
        n.kepala(z=12 * sin(t * .8) * (f > .7), x=2); n.rambut(t, .15); a, b = shake(t, .008); e = ease(t / d); c.at((.78 - .35 * e + a, 3.15 - .75 * e, 1.68 + b), (.02, 0, 1.24))
    return u
SB = (.02, -.72)
def s09a():
    suasana(.008, (.008, .011, .022), (.014, .019, .038)); R = Rumah(1, .15); bulan_(.7); s = Sandal(*SB, -2.3, BR, .155, debu=True); light('AREA', (.9, -1.5, .7), 5, (.62, .74, 1), .3, target=(*SB, .02), gl=False); c = Cam(66, fstop=5.6); tb = (J('berputar') or 1.4) - .25
    def u(t, d):
        q = ease((t - tb) / 2.0); s.putar(-2.3 * (1 - q)); g = sin(pi * min(1, q)) * .010; s.k[0].location.z = max(0, g * sin(t * 17)); s.k[1].location.z = max(0, g * sin(t * 17 + pi)); a, b = shake(t, .003); e = ease(t / d); c.at((.52 - .22 * e + a, -1.78 + .10 * e, .40 + b), (.02, -.66, .075), 1.12)
    return u
def s09b():
    suasana(.008, (.008, .011, .022), (.014, .019, .038)); R = Rumah(1, .15); bulan_(.9); s = Sandal(*SB, 0, BR, .155, debu=True); n = bima((.02, -1.35, 0), pi); berlutut(n, .02, -1.32, pi, 46); n.kepala(x=10); bpy.context.view_layer.update(); V0 = raih2(n, 'r', (.20, -1.02, .40), 'middle_02'); V1 = raih2(n, 'r', (.07, -.80, .15), 'middle_02'); VL = raih2(n, 'l', (-.16, -1.12, .44), 'middle_01'); lampu_muka(titik(n, 'head', False), 26, WR, (.5, .95, -.05), .4); c = Cam(31)
    def u(t, d): berlutut(n, .02, -1.32, pi, 46 + 2 * ease(t / 1.2)); n.kepala(x=-16, y=4, z=-8); q = .72 * ease((t - .1) / .9) - .22 * ease((t - 1.15) / .35); pasang(n, 'r', campur(V0, V1, q)); pasang(n, 'l', VL); n.jari('r', 14 + 14 * ease((t - 1.15) / .3)); n.jari('l', 22); n.ekspresi(marah=.45, takut=.30, kedip=kd(t)); n.rambut(t, .1); a, b = shake(t, .005); e = ease(t / d); c.at((1.02 - .06 * e + a, -.15 - .04 * e, .80 + b), (.02, -1.10, .68))
    return u
def s10a():
    suasana(.006, (.008, .011, .022), (.014, .019, .038)); R = Rumah(1, .30, 1); bulan_(.6); R.buka(1.62); i = Ibu((.10, 1.00, 0), 0); m = i.n; h = titik(m, 'head', False); lampu_muka(h, 6.5, (1, .88, .74), (.2, -1.25, .25), .5); s = Sandal(*SB, 0, BR, .155, debu=True); c = Cam(38)
    def u(t, d): m.diam(t * .15); q = ease((t - .5) / .5); m.kepala(x=6 + 10 * q); m.ekspresi(takut=.45 + .4 * q, kaget=.40 * q, sedih=.2, kedip=0); i.akhir(t); [m.jari(k, 20 + 30 * q) for k in 'lr']; a, b = shake(t, .005); e = ease(t / d); c.at((.30 + a, -1.62 + .30 * e, 1.18 + b), (.07, .9, 1.22))
    return u
def s10b():
    suasana(.004); R = Rumah(1, .30, 1.2); biru_jendela(.6); i = Ibu((.54, 1.12, 0), .35); m = i.n; A = (1.05, .70, .35, 0.0); V = tutup_kunci(m, A); n = bima((-.72, 1.75, 0), .55); lampu_muka((.5, .9, 1.3), 8, WR, (.6, 1.6, .5), .6); c = Cam(29); tt = .62
    def u(t, d): q = min(1, max(0, (t - .08) / (tt - .08))) ** 1.7; an = 1.05 * (1 - q); R.buka(an + .010 * math.exp(-max(0, t - tt) * 9) * abs(sin(t * 60)) * (t > tt)); m.r.location.y = 1.12 - .46 * q; m.r.rotation_euler.z = .35; m.diam(); pasang(m, 'r', V(an)); m.jari('r', 14); m.kepala(x=10 * ease((t - .9) / .6)); m.putar('spine_03', 8 * q); m.ekspresi(takut=.8); i.akhir(t); n.diam(t * .2); w = ease((t - .2) / .4); n.putar('spine_03', -6 * w * (1 - .5 * ease((t - 1) / .6))); n.kepala(z=8); n.ekspresi(kaget=.6 * w); n.rambut(t, .15); a, b = shake(t, .006 + .02 * math.exp(-abs(t - tt) * 7)); e = ease(t / d); c.at((1.25 - .1 * e + a, 4.75 - .15 * e, 1.50 + b), (-.05, .4, 1.10))
    return u
def malam(dapur=.9, teras=.6): suasana(.006, (.007, .010, .020), (.012, .016, .034)); R = Rumah(teras, 0, dapur, celah=1); biru_jendela(1.6); return R
def s11a():
    R = malam(1.0); light('AREA', (-1.7, 4.6, 2.5), 2.6, BL, .5, target=(-.75, 6, 2.0), gl=False); c = Cam(33)
    def u(t, d): R.dp.data.energy = 26 * (1 + .05 * sin(t * 7)); a, b = shake(t, .006); e = ease(t / d); c.at((-1.05 + .15 * e + a, .75 + .55 * e, 1.42 + b), (-.05 - .15 * e, 6, 1.52))
    return u
def s11b():
    R = malam(.8); n = bima((.93, 7.05, 0), 0); h = titik(n, 'head', False); lampu_muka(h, 1.7, BL, (-.35, -1.2, .25), .35); light('AREA', (1.5, 6.4, 1.9), .8, DP, .2, target=tuple(h), gl=False); c = Cam(64, fstop=2.8); tb = .25
    def u(t, d): n.diam(t * .2); w = ease((t - tb) / .16); q = ease((t - tb - .5) / .9); n.kepala(z=16 * q, y=-15 * q, x=2); n.ekspresi(kedip=1 - w, kaget=.30 * w, takut=.40 * q); n.rambut(t, .05); a, b = shake(t, .003); e = ease(t / d); c.at((.72 + a, 5.52 + .14 * e, h.z + .03 + b), (h.x, h.y, h.z + .055), 1.5 - .14 * e)
    return u
def s12a():
    R = malam(.25, .8); G = mat('celah', (1, .7, .3), .5, emit=WR, power=5, fog=False); mesh('celah', [(-.445, -.03, .0015), (.445, -.03, .0015), (.445, -.03, .036), (-.445, -.03, .036)], [(0, 1, 2, 3)], G, None, False); l = light('AREA', (0, .075, .020), 2.4, WR, .84, sy=.022, target=(0, 1.4, 0), gl=True); K = bahan()['gl']; F = [empty('kaki', (0, 0, 0)) for _ in range(2)]; [balok([(0, -.012, .018, .088, .012, .034), (0, .092, .020, .088, .006, .040)], K, f, 'bayang') for f in F]; [f.__setitem__('tempel', 1) for f in F]; c = Cam(34, fstop=8)
    def u(t, d): q = ease((t - .15) / 1.0); r = ease((t - .75) / .85); F[0].location.x = .75 - .62 * q; F[1].location.x = .85 - .96 * r; [f.__setattr__('location', (f.location.x, 0, .012 * abs(sin(t * 4 + i)) * (1 - r))) for i, f in enumerate(F)]; [o.__setattr__('hide_render', bool(f.location.x > .44)) for f in F for o in f.children]; l.data.energy = 2.4 * (1 + .04 * sin(t * 9)); a, b = shake(t, .002); e = ease(t / d); c.at((.16 + a, 1.55 - .22 * e, .115 + b), (0, .05, .22), 1.4)
    return u
def s12b():
    R = malam(.7, .8); n = bima((.18, 1.05, 0), 0); h = titik(n, 'head', False); lampu_muka(h, 3.4, BL, (1.2, -.5, .5), .5); light('AREA', (0, .12, .05), 1.6, WR, .7, sy=.05, target=(.1, 1.4, .3), gl=False); c = Cam(31)
    def u(t, d): n.diam(0); g = ease((t - .5) / .4); n.putar('spine_03', -4 * g); n.kepala(x=6 + 16 * ease((t - 1.2) / .7), z=10); n.putar('foot_r', -7 * g); n.putar('calf_r', 9 * g); n.putar('thigh_r', -9 * g, -4); [n.jari(k, 20 + 40 * g) for k in 'lr']; n.ekspresi(takut=.65, kaget=.30 * g, kedip=0); n.rambut(t, .05); a, b = shake(t, .004 + .003 * g); e = ease(t / d); c.at((1.72 - .10 * e + a, .42 + .05 * e, 1.02 + b), (.14, 1.08, .92))
    return u
def s13a():
    R = malam(1.1, .8); P = [jejak(-.02 + (.062 if i % 2 else -.062) + .22 * ease((i - 5) / 6), .34 + i * .245, -.06 - .10 * ease((i - 5) / 5), ki=1 if i % 2 else -1) for i in range(12)]; genang(0, .14, .15, 3); light('AREA', (1.2, .5, 1.6), 7, BL, .6, target=(0, 1.7, 0)); light('AREA', (-1.3, 3.6, 1.8), 3, BL, .6, target=(0, 1.7, 0), gl=False); c = Cam(27); t0 = .30
    def u(t, d):
        for i, e in enumerate(P): q = t - t0 - i * .36; [o.__setattr__('hide_render', bool(q < 0)) for o in e.children]; k = min(1, .75 + max(0, q) * 2.2); e.scale = (k, k, 1)
        a, b = shake(t, .005); f = ease(t / d); c.at((.10 + a, .70 + .95 * f, 2.10 + b), (.02, 1.10 + 1.05 * f, 0))
    return u
def s13b():
    R = malam(.8, .8); n = bima((.35, 1.15, 0), 0); h = titik(n, 'head', False); l = lampu_muka(h, 2.6, BL, (.75, -.9, .2), .35); light('AREA', (-.3, .15, .10), 1.4, WR, .6, sy=.06, target=tuple(h), gl=False); c = Cam(60, fstop=2.8)
    def u(t, d): n.diam(t * .2); q = ease(t / .8); n.kepala(x=20 - 14 * ease((t - 1.2) / .9), z=-8 + 18 * ease((t - 1.3) / 1.0)); n.ekspresi(takut=.60, marah=.35 * q, kaget=.15, jijik=.15 * q, kedip=1 if abs(t - .9) < .05 else 0); n.rambut(t, .05); a, b = shake(t, .003); e = ease(t / d); c.at((.02 + a, .10 + .06 * e, 1.50 + b), (h.x, h.y, h.z + .045), 1.08)
    return u
SM = (-.80, 2.88)   # sandal di bawah meja, ujung ke lorong
AR = -.84
def basah_meja(): s = Sandal(*SM, AR, BR, .155, z=.0015, basah=True); genang(SM[0] + .02, SM[1] - .03, .24, 5); [genang(SM[0] + x, SM[1] + y, r, i + 8, .0024) for i, (x, y, r) in enumerate(((-.30, -.16, .035), (.32, -.20, .028), (.20, .22, .03), (-.16, -.30, .022)))]; [jejak(x, y, AR + .25, ki=k) for x, y, k in ((-.10, 2.02, 1), (-.32, 2.10, -1), (-.34, 2.36, 1), (-.56, 2.40, -1))]; return s
def s14a():
    R = malam(1.2, .8); basah_meja(); n = bima((.42, 1.20, 0), 0); light('AREA', (-.1, 2.0, 1.3), 1.6, BL, .3, target=(*SM, .0), gl=False); lampu_muka(titik(n, 'head', False), 2.2, BL, (-.6, .9, .5), .4); c = Cam(28); rz = -2.52
    def u(t, d): q = ease((t - .35) / 1.5); n.diam(0); n.r.rotation_euler.z = (rz + .62) * ease((t - .6) / 1.5); g = sin(pi * ease((t - .6) / 1.5)); n.putar('thigh_l', -12 * g, 4); n.putar('calf_l', 22 * g); n.putar('spine_03', 0, 0, -16 * q); n.kepala(z=-34 * q, x=4 + 18 * ease((t - 1.5) / .7)); n.ekspresi(takut=.7); n.rambut(t, .1); a, b = shake(t, .006); e = ease(t / d); c.at((.46 + a, .22 + .06 * e, 1.62 + b), (-.16, 2.7, .74))
    return u
def s14b():
    R = malam(.9, .8); s = basah_meja(); light('AREA', (-.15, 1.75, .62), 7, (.62, .76, 1), .25, target=(*SM, .02)); light('AREA', (-1.7, 3.6, .35), 1.3, DP, .25, target=(*SM, .05), gl=False); D_ = [ball((0, 0, -9), (.0042, .0042, .0062), mat('air_t', (.10, .13, .17), .03, coat=1), None, 2) for _ in range(3)]; [o.__setitem__('tempel', 1) for o in D_]; c = Cam(66, fstop=6.3)
    def u(t, d):
        for i, o in enumerate(D_): q = (t * .9 + i * .37) % 1.0; o.location = (SM[0] + (.13, -.20, .02)[i], SM[1] + (-.17, -.12, -.24)[i], .395 - 4.9 * (q * .30) ** 2 if q < .95 else -9)
        a, b = shake(t, .003); e = ease(t / d); c.at((-.38 - .16 * e + a, 1.62 + .30 * e, .34 - .04 * e + b), (SM[0] + .02, SM[1], .055), 1.25 - .28 * e)
    return u
def s15a():
    R = malam(.9, .8); basah_meja(); light('AREA', (-.4, 1.8, .60), 7, (.62, .76, 1), .25, target=(*SM, .02)); light('AREA', (-1.7, 3.6, .35), 1.3, DP, .25, target=(*SM, .05), gl=False); c = Cam(62, fstop=6.3)
    def u(t, d): a, b = shake(t, .003); e = ease(t / d); c.at((SM[0] + .03 + a, 1.60 + .16 * e, .36 + b), (SM[0], SM[1], .07), 1.25 - .15 * e)
    return u
def s15b():
    R = malam(1.0, .8); light('AREA', (1.45, 7.1, 2.3), 13, DP, .5, target=(.95, 9.5, 1.0), gl=False); light('AREA', (.95, 6.4, 2.4), 4, BL, .5, target=(.95, 9.0, .3), gl=False); c = Cam(33)
    def u(t, d): a, b = shake(t, .005); e = ease(t / d); c.at((.95 + a, 6.15 + .45 * e, 1.42 + b), (.95, 9.5, 1.12))
    return u
try: KATA = json.load(open(os.path.join(B, 'sandal', 'kata.json')))
except Exception: KATA = {}
def J(k):
    f = sys._getframe(1).f_code; s = [n for n, g in SHOTS.items() if g.__code__ is f]; return KATA.get(s[0] if s else '', {}).get(k, 0)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f)}
