"""Satu Menit Part 1. Kamar jaga A (x -1.5..1.5, y 0..4; meja + 4 layar di dinding kiri), pintu di y=4, lalu ruang tengah B (x -3..3, y 4.1..12; pintu depan di y=12, tangga kanan, jendela kiri)."""
import os, sys, math, random, json
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B)
import kit, bpy, numpy as np
from kit import *; from alat import *; from manusia import Manusia
from mathutils import Vector, Matrix
SD = os.path.join(B, 'menit'); TB = SD + '/tokoh.blend'; sin, cos, pi = math.sin, math.cos, math.pi
HJ = (.50, 1, .62); KN = (1, .70, .36); BL = (.40, .56, 1); GC = (.16, 1, .34)
KB = ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))
def suasana(k=.006, c=(.006, .010, .016), langit=(.010, .016, .034)): kit.FOG.update(color=c, k=k); bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (*langit, 1)
def balok(L, m, e=None, nm='balok', bv=0):
    V, F = [], []
    for cx, cy, cz, sx, sy, sz in L: i = len(V); V += [(cx + a * sx / 2, cy + b * sy / 2, cz + c * sz / 2) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]; F += [tuple(i + q for q in f) for f in KB]
    o = mesh(nm, V, F, m, e, False)
    if bv: b = o.modifiers.new('b', 'BEVEL'); b.width = bv; b.segments = 3; o.data.shade_smooth(); o.modifiers.new('w', 'WEIGHTED_NORMAL')
    return o
def raih2(m, k, T, tulang='middle_01'):
    H = []
    for aw in ((-40, 0, -40, 0), (-20, 0, -100, 0), (-70, 0, -30, 0), (-45, (25 if k == 'l' else -25), -80, (-25 if k == 'l' else 25))): v = raih(m, k, T, tulang, awal=aw); H.append((m.sisa, v))
    q = min(H, key=lambda h: h[0]); m.sisa = q[0]; print('sisa', k, round(q[0], 3)); pasang(m, k, q[1]); return q[1]
def gambar(nm, f, kuat=1.6):
    """Bahan layar menyala dari gambar rekaman CCTV."""
    m = bpy.data.materials.new(nm); nt = m.node_tree; N, L = nt.nodes, nt.links; out = next(n for n in N if n.type == 'OUTPUT_MATERIAL'); [N.remove(n) for n in list(N) if n.type == 'BSDF_PRINCIPLED']; e = N.new('ShaderNodeEmission'); e.name = 'em'; e.inputs[1].default_value = kuat; L.new(e.outputs[0], out.inputs[0]); m.cycles.emission_sampling = 'NONE'
    p = f if os.path.isabs(f) else f'{SD}/cctv/{f}.jpg'
    if os.path.exists(p): t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(p); L.new(t.outputs[0], e.inputs[0])
    else: e.inputs[0].default_value = (.02, .09, .035, 1)
    return m
def kuat_layar(o, k): o.data.materials[0].node_tree.nodes['em'].inputs[1].default_value = k
def bidang(P, m, e=None, nm='bidang'):
    """Segi empat ber-UV: P = kiri bawah, kanan bawah, kanan atas, kiri atas."""
    o = mesh(nm, P, [(0, 1, 2, 3)], m, e, False); uv = o.data.uv_layers.new(name='uv'); [uv.data[i].__setattr__('uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; return o
def bahan(): return dict(
    cat=mat('cat_kusam', (.300, .310, .275), .88, color2=(.215, .225, .195), nscale=1.6, bump=.25, bscale=26), sem=mat('semen', (.150, .148, .140), .6, color2=(.095, .094, .090), nscale=1.7, bump=.3, bscale=20, coat=.15),
    plaf=mat('plafon', (.33, .32, .29), .9), kp=mat('kayu_pinus', (.250, .150, .072), .55, color2=(.155, .088, .042), nscale=4, stretch=(5, .6, 5), bump=.3, bscale=26, coat=.2), kg=mat('kayu_gelap', (.105, .052, .026), .5, color2=(.058, .030, .017), nscale=4, stretch=(5, 5, .6), bump=.35, bscale=26, coat=.3),
    lt=mat('parket', (.190, .105, .052), .42, color2=(.105, .058, .030), nscale=4, stretch=(5, .5, 5), bump=.25, bscale=22, coat=.35), pl=mat('plastik_h', (.016, .017, .018), .45, coat=.2), pa=mat('plastik_abu', (.075, .078, .078), .5), kc=mat('kaca_mati', (.0025, .0028, .003), .025, coat=1),
    bt=mat('bata_tembok', (.340, .290, .210), .85, color2=(.250, .205, .145), nscale=1.4, bump=.25, bscale=24), sf=mat('sofa_cokelat', (.150, .072, .036), .75, color2=(.095, .046, .024), nscale=5, bump=.35, bscale=70), bk=mat('bantal_sofa', (.33, .24, .12), .9, color2=(.24, .17, .085), nscale=8, bump=.3, bscale=90),
    ks=mat('kasur', (.085, .115, .190), .92, pola=('garis', (.30, .31, .32), .085), bump=.3, bscale=60), sl=mat('selimut', (.24, .235, .215), .95, color2=(.17, .165, .15), nscale=5, bump=.4, bscale=40), kn=mat('kuningan', (.46, .32, .12), .28, metal=.9), bs=mat('besi', (.10, .10, .105), .4, metal=.8), ht=mat('hitam', (.010, .010, .011), .5), gl=mat('gelap', (.0015, .0015, .0018), 1, fog=False),
    kr=mat('karpet', (.170, .060, .040), .95, pola=('kotak', (.30, .22, .12), .22), bump=.4, bscale=70), cr=mat('kaca_gelas', (.55, .60, .58), .05, coat=1, alpha=.28), jh=mat('jahe', (.42, .20, .045), .15, coat=1), pu=mat('putih', (.55, .54, .50), .5))
# posisi 4 layar: 1 teras (kiri atas), 2 ruang tengah (kanan atas), 3 kamar (kiri bawah), 4 mati (kanan bawah); dilihat dari +X, kanan = +Y
LY = ((1.60, 1.50), (2.16, 1.50), (1.60, 1.03), (2.16, 1.03)); XL = -1.17
class Kamar:
    def __init__(s, layar=('teras', 'ruang', 'kamar', None), nyala=1, kanan=True, depan=True, pintu=0, jam='20:12', kursi=(-.05, 1.0, .5), lampu=0, kaki=True):
        m = s.m = bahan(); balok([(0, 2, -.03, 3.1, 4.1, .06)], m['sem'], None, 'lantai_a'); balok([(0, 2, 2.73, 3.1, 4.1, .06)], m['plaf'], None, 'plafon_a')
        W = [(-1.53, 2, 1.35, .06, 4.1, 2.7), (-.605, 4.04, 1.35, 1.79, .08, 2.7), (1.355, 4.04, 1.35, .29, .08, 2.7), (.75, 4.04, 2.395, .92, .08, .61)]
        if kanan: W.append((1.53, 2, 1.35, .06, 4.1, 2.7))
        if depan: W.append((0, -.03, 1.35, 3.1, .06, 2.7))
        balok(W, m['cat'], None, 'dinding_a'); balok([(q, 4.03, 1.05, .07, .16, 2.10) for q in (.325, 1.175)] + [(.75, 4.03, 2.115, .92, .16, .07)], m['kg'], None, 'kusen_a'); balok([(-1.49, 2, .06, .02, 4, .12), (-.60, 3.99, .06, 1.75, .02, .12)], m['kg'], None, 'lis_a')
        s.p = empty('engsel_a', (1.135, 4.0, 0)); balok([(-.385, 0, 1.045, .765, .04, 2.06)], m['kp'], s.p, 'daun_a'); balok([(-.385, q * .024, z, .52, .012, h) for q in (-1, 1) for z, h in ((.55, .72), (1.50, .80))], m['kg'], s.p, 'panel_a'); [ball((-.70, q * .055, 1.0), .025, m['kn'], s.p, 3) for q in (-1, 1)]; s.buka(pintu)
        balok([(-1.16, 1.88, .735, .66, 2.0, .035), (-1.16, 1.88, 1.262, .26, 1.20, .022)], m['kp'], None, 'meja_a', .004); balok([(-1.16 + a * .29, 1.88 + b * .95, .36, .05, .05, .72) for a in (-1, 1) for b in (-1, 1) if kaki or (a, b) != (1, -1)] + [(-1.43, 1.88, .60, .025, 1.9, .16)] + [(-1.16, 1.88 + q * .59, 1.0, .24, .02, .52) for q in (-1, 1)], m['kg'], None, 'kaki_a')
        s.ly = []
        for i, (y, z) in enumerate(LY):
            balok([(XL - .10, y, z, .16, .50, .405)], m['pl'], None, 'monitor', .012); balok([(XL - .012, y, z + q * .186, .03, .51, .032) for q in (-1, 1)] + [(XL - .012, y + q * .240, z, .03, .032, .40) for q in (-1, 1)], m['pa'], None, 'bingkai', .005); f = layar[i]; hw, hh = .224, .168; P = [(XL - .008, y - hw, z - hh), (XL - .008, y + hw, z - hh), (XL - .008, y + hw, z + hh), (XL - .008, y - hw, z + hh)]; o = bidang(P, gambar(f'ly{i}', f, 1.5 * nyala) if f else m['kc'], None, 'kaca_layar'); s.ly.append(o); f and ball((XL + .005, y + .20, z - .186), .004, mat('led_h', (0, 0, 0), .4, emit=(.1, 1, .3), power=6), None, 2)
        balok([(-.98, 1.72, .762, .15, .42, .02)], m['pl'], None, 'papan_ketik', .005); balok([(-1.045 + j * .032, 1.545 + i * .032, .775, .024, .024, .008) for i in range(12) for j in range(5)], m['pa'], None, 'tombol'); tube([(-1.40, 1.3, .75), (-1.44, 1.2, .4), (-1.42, 1.1, .02), (-1.44, .4, .02)], .008, m['ht']); lathe('cangkir', lambda S, T: np.stack([-.98 + (.034 + .006 * S) * np.cos(T), 2.62 + (.034 + .006 * S) * np.sin(T), .754 + .095 * S], -1).reshape(-1, 3), 28, 5, m['pu'], None, .003)
        if kursi: s.kursi(*kursi)
        balok([(1.08, 1.12, .08, .78, 1.85, .15)], m['ks'], None, 'kasur_l', .035); balok([(1.08, .38, .20, .56, .34, .11)], m['pu'], None, 'bantal_a', .045); balok([(1.12, 1.72, .185, .74, .55, .07)], m['sl'], None, 'selimut_a', .03)
        balok([(-.55, 3.965, 2.10, .52, .05, .21)], m['pl'], None, 'jam_k', .012); s.jam = teks(jam, .15, mat('led_m', (.02, 0, 0), .4, emit=(1, .10, .04), power=5, fog=False), None, (-.55, 3.934, 2.10)); balok([(.02, 3.985, 1.55, .30, .012, .42)], m['pu'], None, 'kalender'); balok([(.02, 3.975, 1.68, .26, .006, .12)], m['kr'], None, 'kalender_g')
        s.l = light('AREA', (XL + .03, 1.88, 1.27), 9 * nyala, HJ, 1.0, sy=.85, target=(1.5, 1.88, 1.15), gl=False); light('AREA', (.2, 1.9, 2.66), 2.2 + 14 * lampu, BL if not lampu else KN, 1.6, target=(.2, 2, 0), gl=False)
    def kursi(s, x, y, rz):
        e = empty('kursi_a', (x, y, 0)); e.rotation_euler.z = rz; m = s.m; balok([(0, 0, .44, .44, .44, .05), (0, .21, .78, .42, .045, .42)], m['pl'], e, 'kursi_k', .02); balok([(0, 0, .22, .05, .05, .40), (0, .22, .53, .06, .02, .22)], m['bs'], e, 'kursi_t'); [tube([(0, 0, .09), (.26 * cos(a), .26 * sin(a), .05)], .017, m['bs'], e) for a in np.arange(5) * 1.2566]; [ball((.26 * cos(a), .26 * sin(a), .027), .026, m['ht'], e, 2) for a in np.arange(5) * 1.2566]; return e
    def buka(s, a): s.p.rotation_euler.z = a      # + = membuka ke dalam kamar
class Ruang:
    """Ruang tengah vila."""
    def __init__(s, lampu=1, dinding_a=True, belakang=True):
        m = s.m = bahan(); balok([(-2.93 + i * .15, 8.05, -.02, .145, 7.94, .04) for i in range(40)], m['lt'], None, 'lantai_b'); balok([(0, 8.05, 2.98, 6.1, 8.0, .06)], m['plaf'], None, 'plafon_b'); balok([(0, 5.0 + i * 1.5, 2.88, 6.0, .13, .16) for i in range(5)], m['kg'], None, 'balok_b')
        W = [(3.03, 8.05, 1.5, .06, 8, 3), (-3.03, 4.62, 1.5, .06, 1.1, 3), (-3.03, 9.95, 1.5, .06, 4.2, 3), (-3.03, 6.5, .22, .06, 2.7, .44), (-3.03, 6.5, 2.72, .06, 2.7, .56), (-.98, 12.04, 1.5, 4.1, .08, 3), (2.52, 12.04, 1.5, 1.0, .08, 3), (1.55, 12.04, 2.58, 1.0, .08, .84)]
        if dinding_a: W += [(-1.355, 4.12, 1.5, 3.29, .08, 3), (2.105, 4.12, 1.5, 1.79, .08, 3), (.75, 4.12, 2.58, .92, .08, .84)]
        balok(W, m['bt'], None, 'dinding_b'); balok([(-3.0, 6.5 + q * 1.33, 1.44, .10, .07, 2.02) for q in (-1, 0, 1)] + [(-3.0, 6.5, z, .10, 2.7, .07) for z in (.46, 2.44)], m['kg'], None, 'kusen_j'); balok([(-3.01, 6.5, 1.45, .006, 2.6, 1.95)], mat('kaca_jendela', (.05, .07, .10), .04, coat=1, alpha=.12), None, 'kaca_j')
        balok([(q, 12.0, 1.07, .09, .18, 2.14) for q in (1.04, 2.06)] + [(1.55, 12.0, 2.16, 1.11, .18, .09)], m['kg'], None, 'kusen_b'); balok([(-1, 11.985, .07, 4.0, .02, .14), (2.99, 8, .07, .02, 7.9, .14)], m['kg'], None, 'lis_b')
        s.p = empty('engsel_b', (2.01, 11.96, 0)); balok([(-.46, 0, 1.06, .915, .06, 2.09)], m['kp'], s.p, 'daun_b', .004); balok([(-.46 + a * .21, q * .034, z, .33, .014, h) for q in (-1, 1) for a in (-1, 1) for z, h in ((.50, .62), (1.50, .82))], m['kg'], s.p, 'panel_b', .004); balok([(-.84, -.036, 1.04, .075, .012, .26)], m['kn'], s.p, 'plat', .004); tube([(-.84, -.04, 1.11), (-.84, -.085, 1.11), (-.80, -.092, 1.11), (-.72, -.092, 1.105)], .011, m['kn'], s.p); s.kc = empty('kunci', (-.84, -.045, .985), s.p); tube([(0, .01, 0), (0, -.035, 0)], .0045, m['bs'], s.kc); o = torus(.018, .0045, m['bs'], s.kc, (0, -.052, 0), 'Y', 28, 8); o.scale = (1.55, 1, .72); torus(.009, .0016, m['kn'], s.kc, (0, -.052, -.026), 'X', 20, 6); s.buka(0)
        # tangga kanan: naik menjauh
        balok([(2.62, 6.6 + i * .27, .10 + i * .195, .76, .30, .045) for i in range(14)], m['lt'], None, 'anak_tangga'); balok([(2.62, 6.72 + i * .27, .0 + i * .195, .74, .02, .19) for i in range(14)], m['kg'], None, 'tegak_t'); [tube([(2.25, 6.6, .95), (2.25, 10.1, 3.48 - .05)], .028, m['kg'])]; [tube([(2.25, 6.6 + i * .54, .1 + i * .39), (2.25, 6.6 + i * .54, .95 + i * .39)], .016, m['kg']) for i in range(6)]
        # sofa menghadap -Y
        balok([(-.15, 8.62, .20, 1.86, .80, .24)], m['sf'], None, 'sofa_d', .05); balok([(-.15, 8.96, .60, 1.86, .24, .66)], m['sf'], None, 'sofa_s', .08); balok([(-.15 + q * .98, 8.60, .33, .22, .86, .58) for q in (-1, 1)], m['sf'], None, 'sofa_l', .07); balok([(-.15 + q * .445, 8.50, .385, .87, .60, .15) for q in (-1, 1)], m['sf'], None, 'sofa_b', .05); balok([(-.15 + a, 8.55 + b, .04, .06, .06, .08) for a in (-.9, .9) for b in (-.3, .35)], m['kg'], None, 'sofa_k'); balok([(-.78, 8.74, .60, .38, .13, .34)], m['bk'], None, 'bantal_b', .055)
        balok([(-.15, 7.45, .37, 1.10, .55, .04), (-.15, 7.45, .16, .98, .45, .02)] + [(-.15 + a * .49, 7.45 + b * .22, .18, .05, .05, .35) for a in (-1, 1) for b in (-1, 1)], m['kg'], None, 'meja_b', .005); balok([(-.15, 7.65, .004, 2.5, 1.9, .008)], m['kr'], None, 'karpet_b')
        balok([(-2.5, 11.2, .45, .75, .45, .9)], m['kg'], None, 'bufet', .01); balok([(-1.2, 11.985, 1.75, .9, .03, .62)], m['kg'], None, 'pigura'); balok([(-1.2, 11.965, 1.75, .8, .01, .52)], mat('lukis', (.05, .09, .08), .6, color2=(.15, .14, .09), nscale=3), None, 'lukisan')
        bh = mat('bohlam_b', (1, .8, .5), .3, emit=KN, power=14 * lampu); tube([(.2, 6.9, 2.95), (.2, 6.9, 2.40)], .006, m['ht']); lathe('kap_b', lambda S, T: np.stack([.2 + (.05 + .17 * S) * np.cos(T), 6.9 + (.05 + .17 * S) * np.sin(T), 2.42 - .15 * S], -1).reshape(-1, 3), 36, 6, m['ht'], None, .004); ball((.2, 6.9, 2.30), .05, bh, None, 3); s.l = light('POINT', (.2, 6.9, 2.20), 95 * lampu, KN, .07); tube([(-1.75, 9.1, 0), (-1.75, 9.1, 1.45)], .013, m['bs']); lathe('kap_l', lambda S, T: np.stack([-1.75 + (.12 + .08 * S) * np.cos(T), 9.1 + (.12 + .08 * S) * np.sin(T), 1.66 - .24 * S], -1).reshape(-1, 3), 32, 5, mat('kap_kain', (.5, .33, .15), .9, emit=KN, power=.9 * lampu), None, .003); s.l2 = light('POINT', (-1.75, 9.1, 1.36), 26 * lampu, KN, .08); balok([(-1.75, 9.1, .012, .26, .26, .024)], m['bs'], None, 'alas_l')
        s.luar()
    def buka(s, a): s.p.rotation_euler.z = a      # + = membuka ke dalam ruangan
    def luar(s):
        t = mat('bukit', (.012, .020, .022), .95, color2=(.020, .032, .030), nscale=.25); g = np.random.default_rng(5)
        for d, h, f in ((26, 1.5, .3), (48, 7.5, 1.7), (80, 15, 2.9)):
            Y = np.linspace(-70, 90, 90); Z = h * (.55 + .30 * np.sin(Y * .050 + f) + .15 * np.sin(Y * .13 + f * 3)) + g.normal(0, .035 * h ** .5, 90); V = [(-d, y, z_) for y, z_ in zip(Y, Z)] + [(-d + 12, y, -9) for y in Y]; mesh('bukit', V, [(i, i + 1, 91 + i, 90 + i) for i in range(89)], t, None, False)
        balok([(1.55, 13.0, -.08, 2.6, 1.9, .08)], s.m['sem'], None, 'teras_l')
def hijau(p, tg, k=60, sz=.4): return light('AREA', p, k, GC, sz, target=tg, gl=False)
class Rekam:
    """Lapisan tampilan CCTV yang ikut kamera: garis pindai, tulisan, dan (bezel=True) bingkai monitor."""
    def __init__(s, c, no, tempat, jam, bezel=False, besar=1):
        d = .20; h = d * 18 / c.d.lens; w = h * 9 / 16; s.h, s.w = h, w; Z = -d; o0 = len(bpy.data.objects); em = mat('osd', (0, 0, 0), .5, emit=(.62, 1, .70), power=1.5, fog=False); a, b = (.52, -.46) if bezel else (1, -1); L = []; n = 74 if bezel else 130
        for i in range(n): y = h * (b + (a - b) * (i + .5) / n); q = h * (a - b) / n * .22; k = len(L); L += [(-w, y - q, Z), (w, y - q, Z), (w, y + q, Z), (-w, y + q, Z)]
        gr = mat('pindai', (0, 0, 0), 1, alpha=.30, fog=False); O = [mesh('pindai', L, [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], gr, c.o, False)]; z = Z + .0015; X = -w * (.86 if bezel else .90); ya = h * (.43 if bezel else .66); sz = h * .062
        def tl(t, x, y, u, al='LEFT'): q = teks(t, u, em, c.o, (x, y, z), (0, 0, 0)); q.data.align_x = al; q.data.extrude = 0; O.append(q); return q
        tl(f'CAM 0{no}  {tempat}', X, ya, sz); s.jam = tl(jam, -X if bezel or besar == 1 else -X, h * ((-.41 if bezel else -.36) + .05 * (besar - 1)), sz * 1.25 * besar, 'RIGHT'); s.dot = ball((-X - sz * .4, ya, z), sz * .28, mat('rec', (0, 0, 0), .5, emit=(1, .12, .08), power=2.5, fog=False), c.o, 2); O.append(s.dot)
        if bezel:
            z2 = Z + .003; pb = mat('bezel', (.02, .02, .02), .5, emit=(.020, .026, .023), power=1, fog=False); pg = mat('bezel_t', (.01, .01, .01), .5, emit=(.045, .070, .054), power=1, fog=False); bg = mat('luar_layar', (0, 0, 0), 1, emit=(.0022, .0042, .0034), power=1, fog=False); T = h * .075; q = w * .955
            O += [balok([(0, h * a + T / 2, z2, 2 * w, T, .0004), (0, h * b - T / 2, z2, 2 * w, T, .0004)] + [(k * (q + w * .05), h * (a + b) / 2, z2, w * .1, h * (a - b), .0004) for k in (-1, 1)], pb, c.o, 'bezel'), balok([(0, h * a, z2 + .0004, 2 * q, h * .007, .0004), (0, h * b, z2 + .0004, 2 * q, h * .007, .0004)] + [(k * q, h * (a + b) / 2, z2 + .0004, h * .007, h * (a - b), .0004) for k in (-1, 1)], pg, c.o, 'bezel_t'), balok([(0, (h * a + T + h) / 2, z2, 2 * w, h - h * a - T, .0004), (0, (h * b - T - h) / 2, z2, 2 * w, h + h * b - T, .0004)], bg, c.o, 'luar_l')]
        for o in O: o['tempel'] = 1; o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
        c.o['tempel'] = 1
    def update(s, t): s.dot.hide_render = bool(t % 1.0 > .6)
class Rani:
    def __init__(s, loc, rz=0, cctv=False):
        n = s.n = Manusia(TB, 'rani', loc, rz, warna={'baju': (.285, .040, .024), 'celana': (.125, .130, .140)}, pola={'baju': ('garis', (.150, .018, .012), .026)}); H = n.m; k = n.o['kulit']; me = k.data; nv = len(me.vertices); P = np.empty(nv * 3, np.float32); me.vertices.foreach_get('co', P); P = P.reshape(-1, 3); ca = me.color_attributes['col']; C = np.empty(len(ca.data) * 4, np.float32); ca.data.foreach_get('color', C); C = C.reshape(-1, 4)
        if len(C) == nv: C[P[:, 2] < P[:, 2].min() + .19, :3] = np.array([.50, .49, .46]) / np.array(H['kulit'])      # kaus kaki putih
        ca.data.foreach_set('color', C.ravel()); hS = H['hS']
        for o_ in [n.o['baju'], n.o['celana']] + [q for q in getattr(n, 'tabrak', []) if len(q.data.vertices) == len(n.o['baju'].data.vertices)]:   # baju longgar: haluskan lekuk badan lalu kembangkan
            q = o_.modifiers.new('halus', 'SMOOTH'); q.factor = .5; q.iterations = 10; q = o_.modifiers.new('longgar', 'DISPLACE'); q.strength = .016 if o_ is not n.o['celana'] else .009; q.mid_level = 0
        c = np.array([0, H['cy'], H['ez'] + .008 * hS]); E = np.array([H['a'], H['b'], H['top'] - c[2] + .004]); g = np.random.default_rng(8); N = 1500; K = 12; f = g.uniform(-1, 1, N) * .92; t1 = math.acos(max(-1, min(1, .020 * hS / E[2]))); th = np.linspace(0, 1, K)[None] * (t1 - .30 + g.normal(0, .045, N)[:, None]) + .30; f = f[:, None] * (1 - .25 * np.linspace(0, 1, K)[None] ** 2) + g.normal(0, .02, N)[:, None]; rr = 1.075 + .055 * np.sin(np.linspace(0, 1, K) * 2.6)[None] + g.uniform(0, .035, N)[:, None]; Q = c + E * np.stack([np.sin(th) * np.sin(f), -np.sin(th) * np.cos(f), np.cos(th)], -1) * rr[..., None]
        hc = bpy.data.hair_curves.new('poni'); hc.add_curves([K] * N); o = s.poni = link(bpy.data.objects.new('rani.helai_poni', hc)); hc.materials.append(n.hr[0]['ob'].data.materials[0]); a = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); a.data.foreach_set('value', (np.tile(np.linspace(1, .4, K), N) * .0006).astype(np.float32)); hc.attributes['position'].data.foreach_set('vector', Q.astype(np.float32).ravel()); o['tempel'] = 1; s.hp = None
        s.kaus_kaki()
    def kaus_kaki(s, tinggi=.17):
        """Kaus kaki putih sebagai kain sungguhan: jari kaki tidak lagi terlihat satu-satu."""
        import bmesh
        k = s.n.o['kulit']; o = k.copy(); o.data = k.data.copy(); bpy.context.scene.collection.objects.link(o); o.name = s.n.n + '.kauskaki'; o.shape_key_clear() if o.data.shape_keys else None; b = bmesh.new(); b.from_mesh(o.data); z0 = min(v.co.z for v in b.verts); bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.z > z0 + tinggi], context='VERTS'); bmesh.ops.remove_doubles(b, verts=b.verts, dist=.0004); bmesh.ops.holes_fill(b, edges=[e for e in b.edges if e.is_boundary], sides=0); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); o.data.materials.clear(); o.data.materials.append(mat('kaus_kaki', (.60, .59, .56), .95, color2=(.50, .49, .46), nscale=9, bump=.35, bscale=160))
        for q in [m for m in o.modifiers if m.type in ('SUBSURF', 'SOLIDIFY')]: o.modifiers.remove(q)
        q = o.modifiers.new('tebal', 'DISPLACE'); q.strength = .0105; q.mid_level = 0; q = o.modifiers.new('tutup', 'REMESH'); q.mode = 'VOXEL'; q.voxel_size = .0085; q.use_smooth_shade = True; q = o.modifiers.new('halus', 'SMOOTH'); q.factor = .5; q.iterations = 9; o['tempel'] = 1; s.kk = o; g = k.vertex_groups.new(name='dalam_kk'); g.add([v.index for v in k.data.vertices if v.co.z < z0 + tinggi - .035], 1, 'REPLACE'); q = k.modifiers.new('sembunyi_kk', 'MASK'); q.vertex_group = 'dalam_kk'; q.invert_vertex_group = True      # kulit di dalam kaus kaki tidak dirender
    def hpt(s, sisi='r'):
        """HP di telinga: benda ditempel ke tulang TANGAN, lengan diarahkan supaya HP menempel di telinga (mesin tangan.py)."""
        n = s.n; H = n.m; q = 1 if sisi == 'l' else -1; e = s.hp = empty('hp_t'); e['tempel'] = 1; box((0, 0, 0), (.070, .146, .009), mat('hp_t', (.030, .034, .045), .25, coat=.6), e, .005, seg=3); box((0, 0, .0048), (.064, .136, .0006), mat('hp_tl', (.01, .012, .016), .1, coat=1), e, .0002); box((.018, .052, -.0052), (.020, .026, .002), mat('hp_tk', (.008, .008, .010), .3, coat=1), e, .001)
        z = Vector((-q, -.10, 0)).normalized(); y = Vector((q * .16, .46, .87)); y = (y - z * z.dot(y)).normalized(); m = Matrix((y.cross(z), y, z)).transposed().to_4x4(); m.translation = (q * (H['a'] + .026), H['cy'] - .034, H['ez'] - .050); s.mt = m; s.sisi = sisi; s.vt = [-40, -20, -100, 0]; s.angkat = 1; s.akhir(0); return s
    def di_telinga(s): bpy.context.view_layer.update(); p = s.n.r.pose.bones['head']; return s.n.r.matrix_world @ p.matrix @ p.bone.matrix_local.inverted() @ s.mt
    def telepon(s): pass      # tangan dan HP diatur di akhir(), sesudah kepala dan badan berpose
    def akhir(s, t, a=.05, dunia=None):
        """dunia = matriks HP yang lain dari telinga (mis. waktu diangkat)."""
        n = s.n
        if s.hp: M_ = dunia or s.di_telinga(); q = 1 if s.sisi == 'l' else -1; R3 = n.r.matrix_world.to_3x3(); n.pegang(s.sisi, s.hp, M_, 'hp', siku=R3 @ Vector((.75 * q, -.25, -1)))
        n.rambut(t, a); bpy.context.view_layer.update(); tempel(n, 'head', s.poni)
class Jas:
    """Orang jas hujan: sangat tinggi, jubah mengilap sampai betis, tudung dengan lubang wajah hitam pekat."""
    def __init__(s, loc, rz=0, rok=True):
        k = (.008, .009, .010); n = s.n = Manusia(TB, 'jas', loc, rz, warna={'baju': k, 'celana': k, 'sepatu': (.012, .012, .013), 'sol': (.02, .02, .02)}); [h['ob'].__setattr__('hide_render', True) for h in n.hr]; M = s.M = mat('karet', (.010, .011, .012), .30, color2=(.018, .019, .020), nscale=5, bump=.35, bscale=16, coat=.7)
        for q in ('baju', 'celana'): n.o[q].data.materials.clear(); n.o[q].data.materials.append(M)
        H = n.m; S = n.S; c = np.array([0, H['cy'], H['ez'] + .012]); R = np.array([H['a'] * 1.42, H['b'] * 1.36, (H['top'] - H['ez']) * 1.30]); s.hd = empty('tudung'); s.hd['tempel'] = 1; U, W = 144, 88; hz = H['ez'] - H['leh']
        def fn(A, T):
            z = np.where(A < .5, np.cos(A * pi), -(A - .5) * 2); r = np.where(A < .5, np.sin(A * pi), 1 - .10 * (A - .5) * 2); X = R[0] * r * np.cos(T); Y = R[1] * r * np.sin(T); Z = np.where(A < .5, R[2] * z, (hz + .035) * z); d = np.clip(-np.sin(T), 0, 1); Y = Y - .045 * d ** 2 * np.clip(np.sin(np.clip(A, 0, 1) * pi) * 1.2, 0, 1); q = 1 + .025 * np.sin(5 * T + A * 9); return np.stack([c[0] + X * q, c[1] + Y * q, c[2] + Z], -1).reshape(-1, 3)
        keep = lambda a, b: not (sin(b) < 0 and (cos(b) / .62) ** 2 + ((a - .50) / .235) ** 2 < 1)
        s.fn_hd = fn; o = lathe('tudung', fn, U, W, M, s.hd, .006, keep); F_ = np.linspace(0, 2 * pi, 97); tube([tuple(fn(np.array([[.50 + .243 * sin(f)]]), np.array([[-math.acos(.64 * cos(f))]]))[0]) for f in F_], .0125, M, s.hd, 16)['tempel'] = 1; ball((0, c[1] - .004, c[2] - .035), (H['a'] * 1.22, H['b'] * 1.16, (H['top'] - H['ez']) * 1.12), mat('kosong', (0, 0, 0), 1, fog=False), s.hd, 4)
        s.kp = empty('jubah_bahu'); s.kp['tempel'] = 1; zb = H['leh']; ny = H['leher'][2]; lathe('bahu', lambda A, T: np.stack([np.interp(A, [0, .35, 1], [.105, .165, .262]) * S * np.cos(T), ny + np.interp(A, [0, .35, 1], [.115, .150, .172]) * S * np.sin(T) + .01, zb + .055 - np.interp(A, [0, .35, 1], [0, .065, .235]) * S - .03 * S * A * np.cos(T) ** 2], -1).reshape(-1, 3), 60, 14, M, s.kp, .006)
        s.S = S; s.zp = n.r.data.bones['thigh_l'].head_local.z; s.yp = n.r.data.bones['pelvis'].head_local.y; s.sk = lathe('rok_jas', lambda A, T: s._rok(A, T, 0, 0), 90, 26, M, n.r, .005) if rok else None
        if s.sk: s.sk['tempel'] = 1
    def _rok(s, A, T, f, t):
        S = s.S; zt, zb = s.zp + .17 * S, .34 * S; ay = .11 * abs(sin(f)); rx = np.interp(A, [0, .25, 1], [.175, .222, .300]) * S; ry = np.interp(A, [0, .25, 1], [.140, .180, .255 + ay]) * S; k = 1 + (.05 * np.sin(6 * T + 1) + .035 * np.sin(11 * T + 2 + f)) * A; return np.stack([rx * k * np.cos(T) + .012 * A * np.sin(f + T), s.yp + ry * k * np.sin(T), zt + (zb - zt) * A + .012 * A * np.sin(7 * T + f)], -1).reshape(-1, 3)
    def ayun(s, j, t=0): lathe_update(s.sk.data, lambda A, T: s._rok(A, T, j / (1.15 * s.S) * 2 * pi, t), 90, 26)
    def akhir(s): bpy.context.view_layer.update(); tempel(s.n, 'head', s.hd); tempel(s.n, 'spine_03', s.kp)
    def jongkok(s, x, y, rz, maju=30, kepala=20):
        n = s.n; n.diam(); n.r.rotation_euler.z = rz; n.r.location.x, n.r.location.y = x, y
        for k, q in (('l', 1), ('r', -1)): n.putar('thigh_' + k, -112, 0, 13 * q); n.putar('calf_' + k, 128); n.putar('foot_' + k, -20)
        n.putar('spine_01', maju * .4); n.putar('spine_02', maju * .3); n.putar('spine_03', maju * .3); n.kepala(x=kepala); n.napak()
        if not hasattr(s, 'gb'):   # jubah menumpuk di pinggul dan lutut
            bpy.context.view_layer.update(); T = lambda b, u=False: tuple(titik(n, b, u)); L = []; pv = Vector(T('pelvis')); L.append(('s', tuple(pv + Vector((0, 0, .01))), (.23, .23, .20))); L.append(('c', T('spine_01'), T('spine_03'), .175, .185))
            for q in 'lr': a, b, c_ = Vector(T('thigh_' + q)), Vector(T('calf_' + q)), Vector(T('foot_' + q)); L += [('c', tuple(a), tuple(b), .150, .118), ('c', tuple(b), tuple(b.lerp(c_, .62)), .118, .125)]
            s.gb = organic(L, .016, s.M, None, 6, 'gembung'); s.gb['tempel'] = 1; s.gb['tokoh'] = 1
class Kucing:
    """Kucing oranye gemuk. Pose = daftar sendi; bisa dicampur."""
    #        pinggul           dada             kepala           kaki depan l/r, belakang l/r                                                   ekor(3)
    P = dict(tidur=((.10, .02, .085), (-.07, -.01, .080), (-.155, -.085, .075), (-.15, -.10, .03), (-.05, -.13, .03), (.06, -.12, .03), (.16, -.08, .03), (.20, -.04, .05), (.12, -.17, .035), (-.02, -.19, .035)),
             duduk=((.11, 0, .11), (-.07, 0, .20), (-.13, -.02, .325), (-.11, -.05, .02), (-.11, .05, .02), (.06, -.10, .02), (.06, .10, .02), (.22, .02, .05), (.30, .07, .05), (.33, .14, .06)),
             ancang=((.13, 0, .20), (-.08, 0, .13), (-.20, 0, .20), (-.17, -.05, .02), (-.17, .05, .02), (.13, -.07, .02), (.13, .07, .02), (.27, 0, .27), (.35, .02, .36), (.36, .03, .46)),
             terbang=((.17, 0, .17), (-.10, 0, .19), (-.25, 0, .22), (-.30, -.045, .09), (-.31, .045, .08), (.33, -.06, .10), (.34, .06, .11), (.32, 0, .22), (.42, .01, .28), (.50, .01, .36)))
    def __init__(s, loc, rz=0, sk=1.12):
        s.e = empty('kucing', loc); s.e.rotation_euler.z = rz; s.e.scale = (sk,) * 3; s.e['tempel'] = 1; bu = mat('bulu_oranye', (.56, .20, .045), .8, pola=('loreng', (.30, .085, .018), .055), bump=.5, bscale=150); s.o = organic(s.bagian(s.P['tidur']), .0085, bu, s.e, 4, 'kucing_b'); em = mat('mata_kucing', (.35, .42, .06), .08, coat=1, emit=(.5, .8, .1), power=.25); s.h = empty('kepala_k', (0, 0, 0), s.e); s.m = [ball((-.052, q * .024, .012), (.007, .0095, .0095), em, s.h, 3) for q in (-1, 1)] + [ball((-.0575, q * .0235, .012), (.003, .0025, .0075), bahan()['ht'], s.h, 2) for q in (-1, 1)]; ball((-.070, 0, -.008), (.006, .006, .004), mat('hidung_k', (.45, .16, .13), .4), s.h, 2); s.pose('tidur')
    def bagian(s, J):
        J = [np.array(j, float) for j in J]; p, d, k, a, b, c_, e, t1, t2, t3 = J; L = [('c', p, d, .098, .088), ('c', d, k, .070, .050), ('s', k, (.060, .062, .055)), ('s', k + [-.045, 0, -.014], (.024, .030, .020)), ('c', p, t1, .030, .022), ('c', t1, t2, .021, .020), ('c', t2, t3, .020, .015)]
        for q in (-1, 1): L += [('c', k + [.004, q * .036, .036], k + [.006, q * .046, .080], .020, .004)]; 
        for f, o, r in ((a, d + [0, -.045, -.03], .030), (b, d + [0, .045, -.03], .030), (c_, p + [0, -.05, -.02], .042), (e, p + [0, .05, -.02], .042)): L += [('c', o, f, r, .021), ('s', f + [-.012, 0, -.002], (.028, .021, .018))]
        return L
    def pose(s, a, b=None, q=0):
        A = np.array(s.P[a], float); A = A if b is None else A + (np.array(s.P[b], float) - A) * q; o = organic(s.bagian(A), .0085, None, None, 0, 'tmp'); n = len(o.data.vertices); V = np.empty(n * 3, np.float32); o.data.vertices.foreach_get('co', V); me = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me); s.o.data.vertices.foreach_set('co', V); s.o.data.update(); s.h.location = A[2]; mj = 0 if a == 'tidur' and (b is None or q < .45) else 1; s.h.rotation_euler.z = 0
        for i, m in enumerate(s.m): m.scale = ((.007, .0095, .0095) if i < 2 else (.003, .0025, .0075)) if mj else (.0001,) * 3
    def lompat(s, t, t0, a=Vector((.38, 8.42, .455)), b=Vector((.62, 7.42, .012))):
        """Dipakai s08a (layar) dan s09a (nyata) supaya gerakannya sama persis. Mulai ancang di t0."""
        u = t - t0; s.e.rotation_euler = (0, 0, math.atan2(-(b.y - a.y), -(b.x - a.x)))
        if u < 0: s.e.location = a; return False
        if u < .35: s.pose('duduk', 'ancang', ease(u / .35)); s.e.location = a
        elif u < .85: q = (u - .35) / .50; s.pose('ancang', 'terbang', ease(min(1, q * 3))) if q < .75 else s.pose('terbang', 'ancang', ease((q - .75) / .25)); p = a.lerp(b, q); p.z += .30 * 4 * q * (1 - q) * .6; s.e.location = p; s.e.rotation_euler.y = -.55 * (q - .30) * (1 if q > .3 else .8)
        else: s.pose('ancang', 'duduk', ease((u - .95) / .5)); s.e.location = b
        return True
def kd(t, s=0): return 1 if int(t * 24 + s * 31) % 83 < 3 else 0
def lampu_muka(p, k=6, w=BL, d=(-.9, -1.3, .7), sz=.5): return light('AREA', tuple(Vector(p) + Vector(d)), k, w, sz, target=p, gl=False)
def chat():
    """Gambar layar HP: percakapan panjang dari Sari."""
    from PIL import Image, ImageDraw, ImageFont
    f = '/dev/shm/chat.png'; W, H = 540, 1110; im = Image.new('RGB', (W, H), (14, 20, 24)); d = ImageDraw.Draw(im); F = lambda n, s: ImageFont.truetype(f'{B}/cepat/fonts/Poppins-{n}.ttf', s); d.rectangle((0, 0, W, 128), fill=(28, 40, 46)); d.ellipse((28, 26, 108, 106), fill=(214, 170, 60)); d.ellipse((46, 34, 90, 84), fill=(24, 18, 16)); d.ellipse((51, 44, 85, 86), fill=(196, 142, 106)); d.rectangle((50, 40, 86, 54), fill=(24, 18, 16)); d.pieslice((40, 80, 96, 130), 180, 360, fill=(226, 184, 40)); d.text((128, 30), 'Sari', font=F('Bold', 36), fill=(240, 240, 236)); d.text((128, 76), 'sedang mengetik...', font=F('Bold', 20), fill=(120, 200, 150)); y = 160
    for L in (('Ran, ada kerjaan nih.', 'Jaga vila di atas bukit.', 'Gampang kok, cuma jagain', 'aja. Makan ditanggung,', 'gajinya juga lumayan.'), ('Yang punya Pak Surya.', 'Orangnya baik banget.'), ('Syaratnya cuma satu.', 'CCTV jangan pernah', 'dimatiin ya, Ran.'), ('Kapan bisa ke sini?',)): h = 38 * len(L) + 34; d.rounded_rectangle((24, y, 478, y + h), 22, fill=(40, 56, 62)); [d.text((46, y + 14 + i * 38), l, font=F('Bold', 28), fill=(232, 236, 232)) for i, l in enumerate(L)]; y += h + 20
    im.save(f); return f
# ---------- shot
MK = -pi / 2   # menghadap layar (-X)
def s01a():
    suasana(.004); K = Kamar(kursi=None); c = Cam(40)
    def u(t, d): kuat_layar(K.ly[1], 1.5 * (.94 + .06 * sin(t * 23))); K.l.data.energy = 9 * (.96 + .04 * sin(t * 19)); a, b = shake(t, .004); e = ease(t / d); c.at((1.30 - .55 * e, 1.88 + .20 * (1 - e) + a, 1.42 - .06 * e + b), (-1.2, 1.88, 1.22))
    return u
def s02a():
    suasana(.004); R = Ruang(1.15); r = Rani((1.52, 12.55, 0), -.12); n = r.n; m = R.m; k = empty('koper'); k['tempel'] = 1; kp = mat('koper', (.030, .125, .150), .4, color2=(.022, .095, .115), nscale=4, coat=.4); balok([(0, 0, .36, .38, .23, .56)], kp, k, 'koper_b', .035); balok([(q * .11, -.119, .36, .025, .01, .50) for q in (-1, 0, 1)], m['pl'], k, 'koper_g'); [ball((a * .14, b * .07, .035), .034, m['ht'], k, 2) for a in (-1, 1) for b in (-1, 1)]; balok([(q * .09, .07, .77, .016, .016, .28) for q in (-1, 1)] + [(0, .07, .91, .21, .028, .028)], m['bs'], k, 'koper_h'); n.diam(); lampu_muka((1.3, 11, 1.4), 9, KN, (-1.2, -1.6, .6), .6); c = Cam(30); V = 1.05
    def u(t, d):
        R.buka(1.65 * ease((t + .55) / .8)); j = min(V * t, 1.95); y = 12.55 - j; q = ease((t - 1.95 / V + .1) / .5); n.r.location.x, n.r.location.y = 1.52 - .10 * j, y
        if j < 1.95: n.langkah(j, 0, .55)
        else: n.diam(t * .4); n.r.location.z = n.z
        pasang(n, 'l', (22, 30, 4, 0)); n.jari('l', 60); w = ease((t - 2.1) / .8); n.kepala(z=36 * w * sin((t - 2.1) * 1.0), x=-8 * w); n.ekspresi(senyum=.35, kaget=.15 * w, kedip=kd(t)); r.akhir(t, .15); h = titik(n, 'middle_01_l'); a_ = math.radians(-24); k.rotation_euler = (a_, 0, 0); k.location = (h.x, h.y - (.07 * cos(a_) - .91 * sin(a_)), h.z - (.07 * sin(a_) + .91 * cos(a_))); k.location.z = max(k.location.z, .02); a, b = shake(t, .006); e = ease(t / d); c.at((.35 + .15 * e + a, 6.3 + .55 * e, 1.50 + b), (1.0, 11.2, 1.18))
    return u
def s03a():
    suasana(.004); R = Ruang(1.0); r = Rani((1.10, 9.8, 0), 0); n = r.n; n.kepala(x=20); bpy.context.view_layer.update(); P = Vector((1.06, 9.47, 1.235)); ms = Vector((-.42, .80, .62)).normalized(); e = empty('hp_c'); e['tempel'] = 1; x = Vector((0, 0, 1)).cross(ms).normalized(); y_ = ms.cross(x); e.matrix_world = Matrix((x, y_, ms)).transposed().to_4x4(); e.matrix_world.translation = P; box((0, 0, 0), (.080, .162, .009), mat('hp_c', (.05, .055, .07), .25, coat=.6), e, .006, seg=3); bidang([(-.0365, -.0755, .0052), (.0365, -.0755, .0052), (.0365, .0755, .0052), (-.0365, .0755, .0052)], gambar('chat', chat(), 1.15), e); V = raih2(n, 'r', P - ms * .026 - y_ * .045 + x * .01, 'middle_01'); light('AREA', tuple(P + ms * .25), .5, (.7, .85, 1), .1, target=tuple(P + ms), gl=False); light('AREA', (.1, 9.9, 2.0), 7, KN, .4, target=tuple(P), gl=False); c = Cam(72, fstop=8)
    def u(t, d): n.diam(t * .3); n.kepala(x=20); pasang(n, 'r', V); n.jari('r', 30); [n.putar(f'thumb_{k}_r', 0, 0, -16) for k in ('02', '03')]; r.akhir(t); a, b = shake(t, .0025); f = ease(t / d); p = P + ms * (.56 - .06 * f) + Vector((a, 0, .01 + b)); c.at(tuple(p), tuple(P + Vector((0, 0, -.006))))
    return u
def s04a():
    suasana(.0035, (.010, .018, .034), (.030, .048, .095)); R = Ruang(.42); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith('kaca_j')]; r = Rani((-1.75, 6.15, 0), MK); n = r.n; light('AREA', (-14, 16, 14), 900, BL, 6, target=(-2, 6, 1)); light('AREA', (-3.4, 6.5, 2.2), 9, BL, 1.6, target=(-.8, 6.3, .6), gl=False); c = Cam(30)
    def u(t, d): n.diam(t * .3); n.kepala(z=-10 + 22 * ease((t - 1.5) / 2.5), x=-3); r.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((.95 - .85 * e + a, 6.75 - .15 * e, 1.52 + b), (-2.9, 6.48, 1.42))
    return u
class Uap:
    def __init__(s, x, y, z): s.p = (x, y, z); s.o = [ball((x, y, -9), 1, mat('uap', (.9, .9, .9), 1, emit=(1, .9, .75), power=.35, alpha=.020, fog=False), None, 3) for _ in range(18)]; [(o.__setitem__('tempel', 1), o.__setattr__('visible_shadow', False)) for o in s.o]
    def update(s, t):
        for i, o in enumerate(s.o): q = (t * .33 + i / 18) % 1; x, y, z = s.p; k = sin(pi * q); o.location = (x + .022 * sin(q * 6 + i), y + .015 * cos(q * 5 + i), z + .26 * q); o.scale = ((.012 + .030 * q) * k + .001, (.012 + .030 * q) * k + .001, (.030 + .030 * q) * k + .001)
def s05a():
    suasana(.004); R = Ruang(1.0); r = Rani((0, 8.4, 0)); n = r.n; m = R.m; duduk(n, .02, 8.52, .468, 0, 4, 6, 86); r.hpt('r'); G = (.20, 7.33, .392); lathe('gelas', lambda S, T: np.stack([G[0] + (.031 + .007 * S) * np.cos(T), G[1] + (.031 + .007 * S) * np.sin(T), G[2] + .115 * S], -1).reshape(-1, 3), 40, 6, m['cr'], None, .003); lathe('jahe', lambda S, T: np.stack([(np.where(S > .97, 0, G[0] * 0 + .030 + .005 * S)) * np.cos(T) + G[0], (np.where(S > .97, 0, .030 + .005 * S)) * np.sin(T) + G[1], G[2] + .004 + .088 * np.minimum(S, .97)], -1).reshape(-1, 3), 32, 20, m['jh'], None, 0); lathe('tatakan', lambda S, T: np.stack([G[0] + .065 * S * np.cos(T), G[1] + .065 * S * np.sin(T), G[2] - .001 + .008 * S ** 2], -1).reshape(-1, 3), 36, 5, m['pu'], None, .002); U = Uap(G[0], G[1], G[2] + .11); light('AREA', (-.9, 6.6, 1.7), 10, KN, .5, target=(0, 8.4, .9), gl=False); balok([(.02, 8.20, .690, .40, .30, .13)], m['bk'], None, 'bantal_p', .055)['tempel'] = 1; vl = raih2(n, 'l', (.14, 8.10, .775), 'middle_01'); c = Cam(37)
    def u(t, d): duduk(n, .02, 8.52, .468, 0, 4, 6, 86); n.putar('spine_03', -1.2 * sin(t * 1.5)); r.telepon(); pasang(n, 'l', vl); n.jari('l', 22); n.kepala(z=0, x=3); n.ekspresi(senyum=.40 + .2 * sin(t), kedip=kd(t)); r.akhir(t); U.update(t + 3); a, b = shake(t, .005); e = ease(t / d); c.at((.42 - .10 * e + a, 6.05 + .28 * e, 1.05 + b), (.08, 8.1, .80))
    return u
def s06a():
    suasana(.004); K = Kamar(kanan=False, kursi=(-.10, .95, .9)); r = Rani((-.28, 1.95, 0), MK); n = r.n; light('AREA', (1.9, 3.4, 2.3), 5, BL, .8, target=(-.3, 1.9, .9), gl=False); c = Cam(29)
    def u(t, d): n.diam(t * .3); q = t / d; n.kepala(z=10 * sin(q * 6), x=2 + 8 * ease(q * 2 - .8)); r.akhir(t); kuat_layar(K.ly[1], 1.5 * (.95 + .05 * sin(t * 21))); a, b = shake(t, .006); e = ease(q); c.at((2.55 - .30 * e + a, .75 + .30 * e, 1.62 + b), (-.75, 1.98, 1.15))
    return u
def s06b():
    suasana(.002); K = Kamar(kursi=None); r = Rani((-.42, 1.80, 0), MK); n = r.n; h = titik(n, 'head', False); light('AREA', (-1.02, 1.72, 1.60), 3.2, HJ, .30, target=(-.5, 1.8, 1.36), gl=False); c = Cam(52)
    def u(t, d): n.diam(t * .2); n.putar('spine_01', 8); n.putar('spine_02', 8); n.kepala(x=-4, z=3 * sin(t)); n.ekspresi(kaget=.15, kedip=kd(t)); r.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((-.30 - .05 * e + a, 2.56, .82 + b), (XL, 2.12, 1.045))
    return u
def s07a():
    suasana(.004); K = Kamar(depan=False, kursi=(.75, 2.55, 2.2)); K.l.data.energy = 3.5; r = Rani((-.655, 2.0, 0), MK + .38); n = r.n; n.kepala(x=8, z=-14); r.hpt('l'); T = Vector((XL + .010, 2.10, 1.05)); v0 = raih2(n, 'r', T + Vector((.07, -.02, .01)), 'index_03'); v1 = raih2(n, 'r', T + Vector((.004, 0, 0)), 'index_03'); lampu_muka(titik(n, 'head', False), .55, HJ, (-.55, -.55, .1), .3); light('AREA', (.9, .2, 2.2), 4, BL, .6, target=(-.5, 1.9, 1.2), gl=False); c = Cam(37)
    def u(t, d):
        n.diam(t * .2); n.putar('spine_01', 5); n.kepala(x=8, z=-14); r.telepon(); q = max(0, sin((t - .5) * 7.5)) if .5 < t < 2.2 or 3.4 < t < 4.2 else 0; pasang(n, 'r', campur(v0, v1, q)); [n.putar(f'{f}_{i}_r', 52) for f in ('middle', 'ring', 'pinky') for i in ('01', '02', '03')]; [n.putar(f'index_{i}_r', 4) for i in ('01', '02', '03')]; n.ekspresi(marah=.18, kedip=kd(t)); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((-.02 - .10 * e + a, -.15 + .25 * e, 1.50 + b), (-.78, 1.98, 1.20))
    return u
CB = ((-2.60, 4.55, 2.62), (.62, 9.6, .75))   # kamera CCTV ruang tengah
def s08a():
    suasana(.004, (.002, .010, .004), (0, .002, .001)); R = Ruang(0); hijau((-1.4, 5.6, 2.7), (.3, 8.2, .3), 120, .5); hijau((1.6, 6.5, 2.7), (.3, 8.6, .2), 45, .5); k = Kucing((.38, 8.42, .455)); c = Cam(45); L = Rekam(c, 2, 'RUANG TENGAH', '21:01', True); tb = (J('lompat') or 2.2) - .40; k.pose('duduk')
    def u(t, d): k.lompat(t, tb); L.update(t); e = ease(t / d); c.at((-1.35, 5.3, 2.30), (.44 + .06 * e, 8.02, .50))
    return u
def s08b():
    suasana(.004); K = Kamar(pintu=1.60, kursi=None); R = Ruang(1.0); r = Rani((.80, 3.66, 0), pi); n = r.n; k = Kucing((.38, 8.42, .455), .5); light('AREA', (.1, 2.2, 2.2), 7, (.8, 1, .85), .5, target=(.8, 3.7, 1.0), gl=False); light('AREA', (.4, 6.9, 1.9), 7, KN, .4, target=(.38, 8.4, .5), gl=False); c = Cam(38); v = raih2(n, 'l', (.40, 3.90, 1.18), 'middle_01')
    def u(t, d): n.diam(t * .3); n.kepala(z=10, x=6); pasang(n, 'l', v); n.jari('l', 12); r.akhir(t); k.e.scale = (1.12, 1.12, 1.12 * (1 + .025 * sin(t * 2.2))); a, b = shake(t, .005); e = ease(t / d); c.at((.44 + a, 2.25 + .35 * e, 1.52 + b), (.47, 8.4, .80))
    return u
def s09a():
    suasana(.004); R = Ruang(1.0); k = Kucing((.38, 8.42, .455), .5); light('AREA', (-.7, 6.4, 1.8), 9, KN, .5, target=(.4, 8.2, .3), gl=False); c = Cam(36); tb = (J('bangun') or .9) - .25; tl = (J('lompat') or 2.0) - .40
    def u(t, d):
        if t < tl: q = ease((t - tb) / .6); k.pose('tidur', 'duduk', q); k.e.rotation_euler = (0, 0, .5 + (math.atan2(1.0, -.24) - .5) * q); k.e.location = (.38, 8.42, .455)
        else: k.lompat(t, tl)
        a, b = shake(t, .005); e = ease(t / d); c.at((1.45 - .15 * e + a, 5.95 + .10 * e, .92 + b), (.38, 8.05, .48))
    return u
def s10a():
    suasana(.004); K = Kamar(kursi=None); K.kursi(-.36, 1.82, -pi / 2); r = Rani((0, 0, 0)); n = r.n; duduk(n, -.38, 1.82, .465, MK, 4, 5, 84); c = Cam(27); tm = (J('mati') or 1.6); V = [raih2(n, q, (-.88, y, .815), 'middle_01') for q, y in (('l', 1.62), ('r', 1.80))]; light('AREA', (.9, 1.2, 2.6), 3.5, BL, .6, target=(-.4, 1.8, .9), gl=False)
    def u(t, d):
        duduk(n, -.38, 1.82, .465, MK, 4, 5, 84); [pasang(n, q, v) for q, v in zip('lr', V)]; [n.jari(q, 24) for q in 'lr']; n.kepala(z=-6 + 4 * ease((t - tm) / .4), x=-8 * ease((t - tm) / .4)); r.akhir(t); q = t - tm; kuat_layar(K.ly[0], 1.5 if q < 0 else .4 if q < .06 else 1.2 if q < .12 else .035); K.l.data.energy = 9 if q < 0 else 7; a, b = shake(t, .004); e = ease(t / d); c.at((.62 - .12 * e + a, 1.10 + .10 * e, 2.52 - .10 * e + b), (-.92, 1.84, 1.10))
    return u
def s11a():
    suasana(.004); K = Kamar(kursi=None); K.kursi(-.22, 1.90, -pi / 2); r = Rani((0, 0, 0)); n = r.n; duduk(n, -.24, 1.90, .465, MK, -2, 5, 84); c = Cam(38); lampu_muka((-.3, 1.9, 1.1), 2.5, HJ, (-.75, -.35, .25), .5); V = [raih2(n, q, (-.52, 1.90 + y, .66), 'middle_01') for q, y in (('l', -.10), ('r', .10))]
    def u(t, d): duduk(n, -.24, 1.90, .465, MK, -2 + 3 * sin(t * .8), 5, 84); [pasang(n, q, v) for q, v in zip('lr', V)]; g = ease((t - .2) / 1.3) * (1 - ease((t - 1.55) / .18)); n.kepala(x=6 + 24 * g, y=8 * g); n.ekspresi(kedip=min(1, .55 + .5 * g) if t < 1.7 else .15, kaget=.25 * ease((t - 1.6) / .2)); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((-1.02 + .06 * e + a, 1.12, 1.34 + b), (-.26, 1.88, 1.04))
    return u
def s11b():
    suasana(.004, (.002, .010, .004), (0, .002, .001)); R = Ruang(0); hijau((-1.0, 6.8, 2.7), (1.3, 11.5, .8), 120, .5); hijau((2.0, 9.6, 2.7), (1.4, 12, 1), 30, .4); c = Cam(56); L = Rekam(c, 2, 'RUANG TENGAH', '00:05', True)
    def u(t, d): R.buka(1.55 * ease((t - .35) / 1.9)); L.update(t); e = ease(t / d); c.at((-1.05, 6.4, 2.35), (1.36, 12, 1.02 + .02 * e))
    return u
def s12a():
    suasana(.004, (.002, .010, .004), (0, .002, .001)); R = Ruang(0); hijau((-1.0, 6.8, 2.75), (1.3, 11.2, .8), 130, .5); hijau((2.0, 9.4, 2.75), (1.5, 11.6, .9), 45, .4); R.buka(1.62); j_ = Jas((1.52, 13.35, 0), 0); n = j_.n; c = Cam(31); L = Rekam(c, 2, 'RUANG TENGAH', '00:05'); V = .62
    def u(t, d):
        j = min(V * t, 2.95); y = 13.35 - j; w = ease((11.7 - y) / 1.2); n.r.location.x, n.r.location.y = 1.50 - .38 * w, y; n.r.rotation_euler.z = -.42 * sin(pi * w); g = tunduk(y - 12.02)
        if j < 2.95: n.langkah(j, 0, .35)
        else: n.diam(t * .2); n.r.location.z = n.z
        n.putar('spine_02', 26 * g); n.kepala(x=6 + 26 * g, z=-26 * ease((t - 5.0) / 1.0)); j_.ayun(j, t); j_.akhir(); L.update(t); c.at((-.75, 6.7, 2.50), (1.05, 11.2, 1.05))
    return u
def tunduk(dy): return ease((.95 - dy) / .45) if dy > 0 else ease((dy + .85) / .45)   # menunduk selama melewati kusen
def s13a():
    suasana(.004); K = Kamar(pintu=1.60, kursi=None); R = Ruang(.62); r = Rani((.80, 3.66, 0), pi); n = r.n; v = raih2(n, 'l', (.40, 3.90, 1.22), 'middle_01'); light('AREA', (.1, 2.2, 2.2), 7, (.8, 1, .85), .5, target=(.8, 3.7, 1.0), gl=False); light('AREA', (1.2, 10.2, 2.4), 9, KN, .5, target=(1.55, 12, 1), gl=False); c = Cam(33)
    def u(t, d): n.diam(t * .3); q = ease((t - .2) / .8); n.putar('spine_02', 0, 6 * q, 0); n.kepala(z=14 * sin(t * .9), x=2); pasang(n, 'l', v); n.jari('l', 14); r.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((.44 + a, 2.15 + .40 * e, 1.58 + b), (.88, 10, 1.22))
    return u
def s13b():
    suasana(.004); K = Kamar(pintu=1.60, kursi=None, nyala=1.3); R = Ruang(.55); r = Rani((.74, 4.22, 0), pi - .12); n = r.n; r.hpt('r'); lampu_muka(titik(n, 'head', False), 5, KN, (-.7, 1.2, .5), .5); c = Cam(43)
    def u(t, d): n.diam(t * .3); r.telepon(); n.jari('l', 45); n.kepala(z=-10, x=2); n.ekspresi(takut=.45 + .2 * ease(t / d), kedip=kd(t)); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((.22 + a, 6.15 - .28 * e, 1.40 + b), (.72, 4.2, 1.27))
    return u
def s14a():
    suasana(.004, (.002, .010, .004), (0, .002, .001)); R = Ruang(0); hijau((-1.0, 6.8, 2.75), (1.3, 11.2, .8), 120, .5); R.buka(1.62); c = Cam(56); L = Rekam(c, 2, 'RUANG TENGAH', '00:05', True, 2.6)
    def u(t, d): L.update(t); e = ease(t / d); c.at((-1.05, 6.4, 2.35), (1.36, 12, 1.0)); q = 1 + .05 * e; L.jam.scale = (q, q, q)
    return u
def s14b():
    suasana(.003); K = Kamar(jam='00:04', kursi=None); light('AREA', (-.55, 3.70, 1.95), .5, (1, .12, .05), .3, target=(-.55, 4, 2.2), gl=False); light('AREA', (.3, 2.6, 1.2), 3, HJ, .5, target=(-.5, 4, 2.2), gl=False); c = Cam(44)
    def u(t, d): a, b = shake(t, .004); e = ease(t / d); c.at((-.40 + a, 2.35 + .38 * e, 1.05 + b), (-.53, 3.95, 2.02))
    return u
def s15a():
    suasana(.004); K = Kamar(kursi=None, layar=('teras_mati', 'ruang_jas', 'kamar', None), jam='00:04'); K.l.data.energy = 5; r = Rani((-.55, 1.85, 0), MK); n = r.n; c = Cam(37); g = lampu_muka((-.2, 1.85, 1.35), 1.3, HJ, (-.9, -.25, .1), .5); light('AREA', (1.2, 3.4, 2.2), 3, BL, .5, target=(0, 1.9, 1.2), gl=False)
    def u(t, d):
        j = .72 * ease(t / 3.4); n.r.location.x = -.55 + j; n.langkah(-j * 1.0, 0, .3) if .01 < j < .71 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); n.kepala(x=3, z=-4); n.ekspresi(takut=.45 + .35 * ease(t / 3), kaget=.25, kedip=kd(t)); r.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((-1.06 + a, 1.08 + .08 * e, 1.42 + b), (-.40 + .55 * ease(t / 3.4), 1.84, 1.24))
    return u
def s16a():
    suasana(.003); R = Ruang(.7); light('AREA', (.75, 11.1, 1.5), 5, KN, .25, target=(1.17, 11.95, 1.0)); light('AREA', (1.6, 11.3, .7), 1.2, BL, .3, target=(1.17, 11.95, 1.0), gl=False); c = Cam(70, fstop=5.6); tk = J('klek') or .15; t2 = (J('muter') or 2.4)
    def u(t, d): q = ease((t - tk) / .16); w = ease((t - t2) / .9); R.kc.rotation_euler.y = 1.45 * q + 1.65 * w; R.kc.location.x = -.84 + .0012 * sin(t * 40) * (0 < t - tk < .5); a, b = shake(t, .002); e = ease(t / d); c.at((.92 + .05 * e + a, 11.08 + .12 * e, 1.13 + b), (1.185, 11.92, 1.02))
    return u
def s17a():
    suasana(.004); K = Kamar(depan=False, kursi=None, layar=('teras_mati', 'ruang_dekat', 'kamar', None), jam='00:05'); K.l.data.energy = 6; r = Rani((-.38, 1.95, 0), MK); n = r.n; light('AREA', (.9, .1, 2.4), 9, BL, .7, target=(0, 3, 1), gl=False); c = Cam(28)
    def u(t, d): n.diam(t * .15); n.kepala(x=2, z=-34 * ease((t - (J('satu') or 4.5) + 1) / 1.0)); n.ekspresi(takut=.7, kaget=.2); r.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((.62 - .10 * e + a, -1.15 + .35 * e, 1.52 + b), (-.28, 3, 1.16))
    return u
def s18a():
    suasana(.004, (.002, .010, .004), (0, .002, .001)); K = Kamar(kursi=(.75, 2.0, 2.2), nyala=.0, jam='00:06'); balok([(.75, 5.4, 1.4, 2.4, .05, 2.8)], mat('lorong', (.05, .05, .05), .9), None, 'lorong'); hijau((.9, .5, 2.6), (-.1, 3, .5), 75, .5); hijau((-.9, 3.3, 2.6), (.4, 3.4, .6), 20, .4); j_ = Jas((.75, 4.95, 0), 0); n = j_.n; c = Cam(24); L = Rekam(c, 3, 'KAMAR JAGA', '00:06'); V = .52; t0 = .55
    def u(t, d):
        K.buka(1.60 * ease(t / .9)); j = V * max(0, t - t0); jm = 2.35; j = min(j, jm); f = j / jm; w = ease((f - .42) / .45); x = .75 - .95 * w; n.r.location.x, n.r.location.y = x, 4.95 - 2.35 * f; n.r.rotation_euler.z = -.75 * sin(pi * ease((f - .30) / .7)) - .8 * ease((f - .75) / .25)
        if 0 < j < jm: n.langkah(j, 0, .35)
        else: n.diam(t * .2); n.r.location.z = n.z
        g = tunduk(n.r.location.y - 4.03); n.putar('spine_02', 28 * g); n.kepala(x=10 + 24 * g); j_.ayun(j, t); j_.akhir(); L.update(t); c.at((1.32, .16, 2.52), (-.05, 3.05, .82))
    return u
def s18b():
    suasana(.004, (.002, .010, .004), (0, .002, .001)); K = Kamar(depan=False, kursi=None, nyala=0, jam='00:06'); hijau((.9, .3, 2.5), (-.5, 1.9, .5), 60, .5); hijau((-.6, -.3, 1.0), (-1.0, 1.9, .4), 9, .3); j_ = Jas((0, 0, 0), 0, rok=False); j_.jongkok(-.20, 1.86, MK); c = Cam(33); L = Rekam(c, 3, 'KAMAR JAGA', '00:06')
    def u(t, d): q = ease((t - .7) / 1.4); n = j_.n; n.putar('spine_03', 9 + 12 * q); n.kepala(x=2 + 26 * q, y=10 * q, z=8 * q); j_.akhir(); L.update(t); c.at((.62, -.05, 1.62), (-.55, 1.86, .66))
    return u
def s19a():
    suasana(.004, (.002, .010, .004), (0, .002, .001)); K = Kamar(depan=False, kursi=None, nyala=0, jam='00:06', kaki=False); hijau((-.75, .1, .62), (-1.0, 1.9, .42), 15, .25); hijau((.7, .4, 2.3), (-.4, 1.9, .6), 95, .4); r = Rani((0, 0, 0)); n = r.n
    def ringkuk(t): duduk(n, -1.20, 1.93, .036, pi / 2 - .62, 10, 5, 122); [(n.putar('thigh_' + k, -122, 0, 3 * q), n.putar('calf_' + k, 134), n.putar('foot_' + k, -12)) for k, q in (('l', 1), ('r', -1))]; n.putar('spine_01', 16); n.putar('spine_02', 14 + .8 * sin(t * 5)); n.putar('spine_03', 8 + 1.0 * sin(t * 5)); n.kepala(x=-20, z=10)
    ringkuk(0); r.akhir(0); bpy.context.view_layer.update(); H = n.m; e = empty('mulut'); tempel(n, 'head', e); bpy.context.view_layer.update(); p = e.matrix_world @ Vector((-.012, H['cy'] - H['b'] - .030, H['mz'] - .004)); v = raih2(n, 'r', p, 'middle_02'); vl = raih2(n, 'l', titik(n, 'calf_l', False) + Vector((.05, -.05, -.06)), 'middle_01'); j_ = Jas((0, 0, 0), 0, rok=False); j_.jongkok(-.08, 1.92, MK, 44, 26); c = Cam(33); L = Rekam(c, 3, 'KAMAR JAGA', '00:06', True)
    def u(t, d): ringkuk(t); pasang(n, 'r', v); n.jari('r', 12); pasang(n, 'l', vl); n.jari('l', 30); n.ekspresi(takut=1, kaget=.35); r.akhir(t); q = ease(t / 2.5); j_.n.putar('spine_03', 13 + 5 * q); j_.n.kepala(x=14 + 8 * q, z=0); j_.akhir(); L.update(t); c.at((-.56, -.32, .66), (-.68, 1.90, .59))
    return u
def s19b():
    suasana(.004); K = Kamar(kursi=(.35, .60, 2.6), layar=('teras_mati', 'ruang', 'kolong', None), jam='00:05'); r = Rani((-.30, 1.75, 0), MK - .15); n = r.n; light('AREA', (.3, 2.9, .42), 5, HJ, .5, target=(-1.2, 1.8, .2), gl=False); light('AREA', (1.2, 2.6, 2.4), 4.5, BL, .6, target=(-.3, 1.7, 1), gl=False); c = Cam(26)
    def u(t, d): n.diam(t * .15); g = ease((t - 2.2) / 1.6); n.kepala(x=4 + 24 * g, z=8 * g); n.ekspresi(takut=.85, kaget=.35); r.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((1.16 - .22 * e + a, 3.72 - .20 * e, .92 - .04 * e + b), (-.72, 1.65, .90))
    return u
try: KATA = json.load(open(SD + '/kata.json'))
except Exception: KATA = {}
def J(k):
    f = sys._getframe(1).f_code; s = [n for n, g in SHOTS.items() if g.__code__ is f]; return KATA.get(s[0] if s else '', {}).get(k, 0)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f)}
