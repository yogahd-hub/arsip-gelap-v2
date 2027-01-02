"""Jangan Lihat Punggungnya Part 2. Set dan tokoh dari jlp1. Mulai s16 punggung Nisa tidak pernah terlihat."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'jlp1'))
from dasar import *; from dasar import _muat
P1 = _muat('jlp1_sc', 'jlp1'); from jlp1_sc import siap, mata, cermin_, pantulan, tidur, bangun, intip, SC, RC
DS = os.path.dirname(os.path.abspath(__file__)); muat(DS); DUR = rencana(os.path.basename(DS))
GX, GZ = -1.09, 1.04      # gagang pintu kamar
def tuas(K, y=.0):
    """Gagang tuas dan lubang kunci buatan sendiri supaya bisa turun. Kembalikan fungsi putar(derajat)."""
    e = K.p.daun[0][0]; [o.__setattr__('hide_render', True) for o in e.children_recursive if o.name.startswith('gagang')]; g = K.p.gagang('depan'); y0 = g.y - .045; lg = mat('tuas_l', (.42, .30, .12), .32, metal=.8); hm = mat('tuas_h', (.002, .002, .002), .9); gx = g.x
    q = [balok([(gx, y0 + .003, 1.07, .046, .007, .215)], lg, None, 'pelat', .002), ball((gx, y0 + .0072, 1.128), (.0075, .0018, .0075), hm, None, 3), balok([(gx, y0 + .0072, 1.114, .0070, .0022, .022)], hm, None, 'lubang_k', .0005)]; t = empty('tuas', (gx, y0, GZ)); tube([(0, 0, 0), (0, .050, 0)], .0085, lg, t, 10); tube([(-.004, .050, 0), (.060, .052, .002), (.118, .050, -.003)], .0088, lg, t, 10); t['tempel'] = 1
    for o in q: o['tempel'] = 1
    K.gx, K.gy = gx, y0; return lambda a: t.rotation_euler.__setitem__(1, math.radians(a))
def ganjal(K, q=1, dy=0, dx=0):
    """Kursi miring dengan sandaran di bawah gagang. q 0 = tegak agak jauh, 1 = terganjal."""
    a = math.radians(15) * q; e = K.kr.e; s = 1.0; e.scale = (s,) * 3; e.rotation_euler = (-a, 0, pi + dx * .6); yk = .325 + .30 * (1 - q) + dy; e.location = (GX + dx, yk + .215 * s * cos(a), .215 * s * sin(a))
def celah(K, kuat=1.0, g=.070):
    """Celah selebar jari di bawah pintu, lorong bercahaya di luarnya."""
    for e, s in K.p.daun: e.location.z = g; e.scale.z = 1 - g * .51
    balok([(-.75, -.95, -.03, 3.4, 1.7, .06)], tegel(), None, 'lantai_l'); balok([(-.75, -1.95, 1.2, 3.4, .06, 2.4)], K.m['hj'], None, 'dinding_l'); [light('AREA', (x, -1.2, 1.5), 15 * kuat, BR, .5, target=(-.75, 0, .02), gl=False) for x in (-1.3, .1)]
def badan_kibar(n, k=.016):
    t = bpy.data.textures.get('kibar') or bpy.data.textures.new('kibar', 'CLOUDS'); t.noise_scale = .10; e = empty('kibar_e'); o = n.o['baju']; m = o.modifiers.new('kibar', 'DISPLACE'); m.texture = t; m.texture_coords = 'OBJECT'; m.texture_coords_object = e; m.mid_level = .35; m.vertex_group = 'pelvis'; return e, m, k
def layar_hp(baris=('Sini ke kamarku.', 'Cepat.'), nama='Dewi'):
    from PIL import Image, ImageDraw, ImageFont
    f = '/dev/shm/jlp2_hp.png'; W_, H_ = 540, 1128; im = Image.new('RGB', (W_, H_), (12, 18, 24)); d = ImageDraw.Draw(im); F = lambda n, s: ImageFont.truetype(f'{B}/cepat/fonts/Poppins-{n}.ttf', s); d.rectangle((0, 0, W_, 190), fill=(26, 44, 52)); d.ellipse((34, 62, 134, 162), fill=(120, 132, 140)); d.text((84, 112), nama[0], font=F('Bold', 56), fill=(20, 26, 30), anchor='mm'); d.text((160, 112), nama, font=F('Bold', 60), fill=(235, 240, 240), anchor='lm'); y = 270
    for b in baris: w = d.textlength(b, font=F('Bold', 50)); d.rounded_rectangle((30, y, 30 + w + 56, y + 108), 30, fill=(52, 74, 84)); d.text((58, y + 54), b, font=F('Bold', 50), fill=(240, 244, 244), anchor='lm'); y += 134
    im.save(f); return f
class Ponsel:
    def __init__(s, kuat=1.6):
        s.e = empty('ponsel'); s.e['tempel'] = 1; balok([(0, 0, 0, .076, .158, .009)], mat('hp_h', (.012, .012, .014), .25, coat=.5), s.e, 'hp_b', .004); s.m = mat('layar_p', (0, 0, 0), .25, emit=(.3, .5, .6), power=kuat, fog=False); nt = s.m.node_tree; s.p = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(layar_hp()); o = mesh('layar_p', [(x, y, .0051) for x, y in ((-.035, -.074), (.035, -.074), (.035, .074), (-.035, .074))], [(0, 1, 2, 3)], s.m, s.e, False); uv = o.data.uv_layers.new(name='uv')
        for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c
        nt.links.new(t.outputs[0], s.p.inputs['Emission Color']); o['tempel'] = 1; s.k0 = kuat
    def nyala(s, q): s.p.inputs['Emission Strength'].default_value = s.k0 * q + .004
def gemetar(t, a=1.0): return a * (.6 * sin(t * 47) + .4 * sin(t * 71 + 1))
# ---------- s01-s02
def s01a():
    K = Kamar('nisa', True, buka=22, lampu=.5); n = nisa((-.95, .80, 0), 0); muka(n, 5, (.8, -.4, .3), KN); isi((.9, 1.3, 1.9), (-.8, .5, 1.2), 9, BR, .5); c = Cam(46)
    def u(t, d):
        q = ease((t - .25) / 1.1); K.p.buka(24 * (1 - q)); w = ease((t - 2.0) / .18); siap(n, t * .3, -.80, .74 - .20 * q, .06); n.putar('spine_02', 5 * (1 - w)); n.kepala(x=12 * (1 - w) + 2, z=8 - 14 * w, y=9 * (1 - w)); upd()
        for k, x, z in (('l', .16, 1.20), ('r', -.17, 1.13)): p = K.p.ketuk('depan', z); f = K.p.ketuk('belakang', z) - p; f.normalize(); r = Vector((-f.y, f.x, 0)); p = p - r * (x) * (1 if r.x < 0 else -1); n.letak(k, p - f * .024, (0, .1, 1), f, siku=(1 if k == 'l' else -1, .4, -.8)); n.jari(k, 5, 3)
        n.ekspresi(kedip=.62 * (1 - w), kaget=.55 * w, takut=.6 * w); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(n, 'head', False); c.at((.52 - .10 * e + a, .36 + .02 * e, 1.44 + b), (h.x + .02, h.y - .10, h.z - .10))
    return u
def s02a():
    K = Kamar('nisa', True, lampu=.45); g = tuas(K); n = nisa((-1.20, .60, 0), 0); isi((-.2, 1.1, 1.7), (-1.0, .1, 1.05), 5, KN, .4); isi((-1.42, .9, 1.7), (-1.0, .1, 1.05), 8, BR, .3); c = Cam(50)
    def u(t, d): siap(n, 0, -.70, .50, .0); n.kepala(x=16, z=-14); upd(); r = gemetar(t); n.letak('r', (-1.020 + .0022 * r, .090, GZ + .034 + .0026 * gemetar(t + 3)), (-.45, -.88, -.10), (.0, .10, -1), siku=(-.3, .6, -.9)); n.genggam_gagang('r'); g(1.2 * r); n.ekspresi(takut=.7, kaget=.3); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-1.40 + a, .56 - .03 * e, 1.36 + b), (-1.075, .06, 1.05))
    return u
def s02b(): return pantulan(58, (.70, 6.70, 1.32), (-.10, 9.72, 1.10), 1.1)
# ---------- s03-s05 pagi
def pagi(L): isi((1.0, -3.1, 2.2), (2.2, -1.7, 1.0), 26, PGJ, .8)
def s03a():
    L = Lorong(False); pagi(L); n, m = nisa((.4, 0, 0), 0), sekar(lubang=0); P.gelas(2.44, -1.60, L.mj.atas); P.gelas(1.62, -1.92, L.mj.atas); c = Cam(36)
    def u(t, d): duduk_k(m, t * .4, L.k1); pangkuan(m); mata(m, (.45, .0, 1.35), .8, x=2); m.ekspresi(senyum=.25, kedip=kd(t, 3)); m.rambut(t, 0); jalan(n, 'walk-female', (.36, .75), (.42, -.02), min(t, 1.05), detik=1.05); t > .85 and gerak(n, 'walk-female', 0, _f=20, ke=('idle-subtle', t, ease((t - .85) / .35))); n.r.rotation_euler.z = .30; upd(); n.kepala(x=2, z=22); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((-.55 + .05 * e + a, .62, 1.56 + b), (1.95, -1.45, .98))
    return u
def s03b():
    L = Lorong(False); pagi(L); n, m = nisa(), sekar(lubang=0); muka(m, 4, (-.7, -.5, .3), PGJ); c = Cam(58)
    def u(t, d): duduk_k(m, t * .4, L.k1); pangkuan(m); q = ease((t - .2) / .7); w = ease((t - .9) / 1.0); m.kepala(x=3, z=-24 + 10 * w, y=5 * w); lirik(m, -.0026 + .0050 * w, 0); m.ekspresi(senyum=.3 + .6 * q, kedip=0); m.rambut(t, 0); siap(n, 0, .8, -3.0, pi); n.rambut(0, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, m, -pi / 2, 44, 1.32 - .10 * e, .0 + b, .02, (a, 0))
    return u
def s04a():
    L = Lorong(False); pagi(L); n, m = nisa(), sekar(lubang=0); g = P.gelas(1.66, -1.96, L.mj.atas); P.gelas(2.46, -1.58, L.mj.atas); muka(m, 3, (-.7, -.5, .3), PGJ); c = Cam(47)
    def u(t, d): duduk_k(m, t * .4, L.k1); pangkuan(m); mata(m, (1.2, -1.75, 1.2), .9, x=1); m.kepala(x=-4 + 2 * sin(t * 2.4), z=-2, y=7 * sin(t * 1.4)); ucap_tokoh(m, 'SEKAR', 's04a', t, senyum=.5); m.rambut(t, 0); duduk_k(n, t * .4, L.k2); pangkuan(n); n.kepala(x=2); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((.22 + .05 * e + a, -1.30, 1.44 + b), (2.40, -1.80, 1.04))
    return u
GLS = ((.047, -.050, .060), (1, 0, 0), (0, 1, 0))
def s04b():
    L = Lorong(False); pagi(L); n, m = nisa(), sekar(lubang=0); g = P.gelas(1.62, -1.92, L.mj.atas); muka(n, 4, (.7, -.5, .3), PGJ); c = Cam(47)
    def u(t, d): duduk_k(m, t * .4, L.k1); m.rambut(t, 0); duduk_k(n, t * .4, L.k2, maju=5); q = min(1, t / .3) * math.exp(-max(0, t - 1.5) * 2); n.kepala(x=2, z=13 * sin(t * 7.5) * q); lirik(n, -.0012 * ease((t - 1.5) / .3), -.0008); n.ekspresi(senyum=.20, takut=.35, kedip=kd(t)); M_ = Matrix.Translation((1.62, -1.92, L.mj.atas + .001)) @ Matrix.Rotation(-pi / 2, 4, 'Z'); of = n._off('r', GLS); n.letak('r', M=M_ @ of.inverted(), siku=(-.4, -.7, -.7)); n.pegang_gelas('r'); s_ = 5 * ease((t - .8) / .5); [n.tekuk('r', j, 20 + s_, 36 + s_, 28) for j in ('index', 'middle', 'ring', 'pinky')]; n.letak('l', (1.60, -1.52, L.mj.atas + .034), (.85, -.35, 0), (0, 0, -1), siku=(-.3, .9, -.6)); n.rileks('l', .6); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((2.42 - .06 * e + a, -2.86, 1.42 + b), (1.32, -1.80, .98))
    return u
def s05a():
    L = Lorong(False, paku=True); n = nisa((-.3, 7, 0), pi); isi((.5, 6.5, 2.3), (0, 8.8, 1.2), 14, PGJ, .6); c = Cam(36); T = 1.5
    def u(t, d): jalan(n, 'walk-female', (-.30, 6.35), (-.28, 7.55), min(t, T), detik=T); t > T - .25 and gerak(n, 'walk-female', 0, _f=20, ke=('idle-subtle', t, ease((t - T + .25) / .3))); mata(n, (0, 8.9, 1.5), .9, x=-4); n.rambut(t, .1); L.kain(0); a, b = shake(t, .005); e = ease(t / d); c.at((.60 + a, 4.55 + .25 * e, 1.52 + b), (-.02, 8.4, 1.12))
    return u
def s05b():
    L = Lorong(False, paku=True, rt=False); isi((-.8, 8.2, 2.35), (-.1, 8.9, 2.0), 3, PGJ, .3); isi((.7, 8.3, 1.8), (0, 8.9, 2.0), 1.6, KN, .3); c = Cam(50)
    def u(t, d): L.kain(0); a, b = shake(t, .002); e = min(1, t / d); c.at((-.52 + .48 * e + a, 8.36, 1.84 + b), (-.36 + .46 * e, 8.90, 2.055))
    return u
# ---------- s06-s09 Dewi pulang, sudut dapur
def senja(**a): L = Lorong(True, lampu=1.15, **a); isi((1.4, -.6, 2.4), (.2, -1.8, 1.0), 14, BR, .8); return L
def s06a():
    L = senja(); n = nisa(); isi((1.0, -3.2, 1.8), (1.2, -1.75, 1.1), 7, KN, .5); c = Cam(43)
    def u(t, d): duduk_k(n, t * .7, L.k2, maju=4); q = ease((t - .9) / .7); mata(n, (.58, -3.6, 1.2), .55 + .4 * q, 74, x=4 - 2 * q); lutut_tangan(n, 'l'); lutut_tangan(n, 'r'); n.ekspresi(takut=.3, kedip=kd(t, 2)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((2.34 - .08 * e + a, -3.42, 1.44 + b), (1.26, -1.78, .88))
    return u
DW, ND = (-.80, -.62, 0), (-.06, -.68, 0)
def sandar_dw(m, t, x=DW[0]): siap(m, t * .3, x, DW[1], pi / 2)
def s06b():
    L = senja(); m = dewi((0, -2.5, 0), pi); n = nisa(); isi((.5, .8, 2.0), (-.3, -1.4, 1.1), 14, KN, .6); c = Cam(36); T = 1.55
    def u(t, d):
        duduk_k(n, t * .5, L.k2); pangkuan(n); n.kepala(z=58); n.rambut(t, 0)
        if t < T: jalan(m, 'walk-female', (.42, -2.75), (-.52, -.72), t, detik=T); m.kepala(x=6, z=12 * sin(t * 3))
        else: q = ease((t - T) / .75); gerak(m, 'walk-female', 0, _f=16, ke=('idle-subtle', t, q)); m.r.location.x, m.r.location.y = -.52 - .28 * q, -.72 + .10 * q; r0 = math.atan2(-.94, -2.03) % (2 * pi); m.r.rotation_euler.z = r0 + (pi / 2 - r0) * q; m.kepala(x=6 * q, z=16 * q)
        m.ekspresi(takut=.3, kedip=kd(t, 5)); m.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); w = ease((t - .6) / 1.3); c.at((.62 - .05 * e + a, 1.75, 1.52 + b), (-.02 - .66 * w, -1.6 + .7 * w, 1.02))
    return u
def dapur(kuat=1.0): L = senja(); m = dewi(DW, pi / 2); n = nisa(ND, -pi / 2); isi((.6, -1.9, 2.0), (-.6, -.65, 1.2), 11 * kuat, KN, .5); return L, m, n
def s07a():
    L, m, n = dapur(.8); isi((-.2, -1.6, 1.5), (-.4, -.65, 1.0), 2.4, BR, .3); c = Cam(56)
    def u(t, d): q = ease((t - .55) / 1.3); sandar_dw(m, t, -.36 - .44 * q); m.kepala(x=6); siap(n, t * .3, .40 - .46 * q, ND[1], -pi / 2); n.kepala(x=6); upd(); X = n.r.location.x; n.letak('l', (X - .40, -.74, 1.03), (-.95, .05, .12), (.1, .3, -1), siku=(.4, -.5, -1)); n.rileks('l', .8); g = ease(t / .35); b0 = m.ambil('r'); cengkeram(m, 'r', n, 'l', (0, -.75, .75), q=.86); m.pasang_pose('r', b0, m.ambil('r'), .55 + .45 * g); m.rambut(t, 0); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); w = titik(n, 'hand_l', False); c.at((w.x + .20 + a, -1.62 + .05 * e, 1.34 + b), (w.x + .03, -.72, 1.03))
    return u
def s07b():
    L, m, n = dapur(); muka(m, 3, (.7, -.5, .3), KN); c = Cam(50)
    def u(t, d): sandar_dw(m, t); m.kepala(x=2, z=-4 + 3 * sin(t * 2)); ucap_tokoh(m, 'DEWI', 's07b', t, takut=.35); m.rambut(t, 0); siap(n, t * .3, *ND[:2], -pi / 2); n.kepala(x=2); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); muka_k(c, m, pi / 2, -52, 1.75 - .12 * e, .06 + b, -.10, (a, 0))
    return u
def s08a():
    L, m, n = dapur(); muka(m, 3, (.7, -.5, .3), KN); c = Cam(58)
    def u(t, d): sandar_dw(m, t); q = ease((t - .5) / .3) * (1 - .8 * ease((t - 1.8) / .3)); m.kepala(x=4, z=-6 + 10 * q); lirik(m, .0032 * q, 0); ucap_tokoh(m, 'DEWI', 's08a', t, takut=.45); m.rambut(t, 0); siap(n, t * .3, .2, ND[1], -pi / 2); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, m, pi / 2, -40, 1.16 - .10 * e, .02 + b, .02, (a, 0))
    return u
def s08b():
    L, m, n = dapur(.6); muka(n, 3, (-.7, -.6, .2), KN); c = Cam(44)
    def u(t, d): sandar_dw(m, t); m.rambut(t, 0); siap(n, t * .3, *ND[:2], -pi / 2); q = ease((t - .3) / .4); n.kepala(x=3 - 5 * q, z=-6); n.ekspresi(takut=.3 + .5 * q, kaget=.5 * q, kedip=0); lirik(n, 0, 0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, n, -pi / 2, 42, 1.02 - .08 * e, .03 + b, .0, (a, 0))
    return u
def s08c():
    L, m, n = dapur(); muka(m, 3, (.7, -.5, .3), KN); c = Cam(64)
    def u(t, d): sandar_dw(m, t); m.kepala(x=5, z=-2, y=-5 * ease(t / 1.2)); ucap_tokoh(m, 'DEWI', 's08c', t, takut=.5); m.rambut(t, 0); siap(n, t * .3, .2, ND[1], -pi / 2); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, m, pi / 2, -58, 1.14 - .12 * e, .0 + b, .02, (a, 0))
    return u
def s09a():
    L, m, n = dapur(); c = Cam(43)
    def u(t, d): sandar_dw(m, t); m.kepala(x=8 + 8 * ease((t - 1.2) / .6), z=-6); m.ekspresi(takut=.3, kedip=kd(t, 5)); m.rambut(t, 0); T = 1.1; jalan(n, 'walk-female', (.52, ND[1]), (ND[0], ND[1]), min(t, T), detik=T); t > T - .25 and gerak(n, 'walk-female', 0, _f=20, ke=('idle-subtle', t, ease((t - T + .25) / .3))); n.kepala(x=3, z=5, y=7 * ease((t - 1) / .4)); n.ekspresi(kaget=.25, takut=.2, kedip=kd(t)); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((-.22 + .04 * e + a, -3.10, 1.48 + b), (-.36, -.66, 1.06))
    return u
def s09b():
    L, m, n = dapur(); isi((.2, -1.4, 1.6), (-.7, -.62, 1.15), 2.6, BR, .3); c = Cam(56)
    def u(t, d):
        sandar_dw(m, t); q = ease((t - .5) / .8); m.kepala(x=16, z=-4); lirik(m, 0, -.0012); m.ekspresi(takut=.45, kedip=kd(t, 5)); upd(); p = titik(m, 'spine_03', True); 
        for k, s_ in (('l', 1), ('r', -1)): m.letak(k, (p.x + .165 + .01 * (k == 'l'), p.y + s_ * (.115 - .070 * q), p.z - .115 - .050 * (k == 'l')), (-.18, -s_ * .95, .25), (-1, 0, 0), siku=(.1, s_, -1)); m.jari(k, 58, 34)
        m.rambut(t, 0); siap(n, 0, .5, ND[1], -pi / 2); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((.28 - .06 * e + a, -1.30, 1.34 + b), (p.x + .06, p.y, p.z - .02))
    return u
# ---------- s10-s12 malam
def kunci_():
    e = empty('kunci_', (0, 0, 0)); e['tempel'] = 1; m = mat('kuningan_k', (.55, .38, .12), .3, metal=.8); tube([(0, -.028, 0), (0, .026, 0)], .0030, m, e, 8); torus(.0125, .0032, m, e, (0, .038, 0), 'X', 24, 8); return e
def s10a():
    K = Kamar('nisa', True, lampu=.6, tanpa=('plafon',)); g = tuas(K); n = nisa((-1.05, .62, 0), 0); k = kunci_(); isi((-.4, .9, 2.0), (-1.05, .1, 1.1), 5, BR, .3); c = Cam(56); KP = Vector((K.gx, K.gy + .010, 1.128)); tc = max(1.35, DUR('s10a') - .75)
    def u(t, d): siap(n, 0, -.94, .66, .05); n.putar('spine_02', 6); n.kepala(x=26, z=-6); upd(); a_ = 180 * (ease((t - .15) / .35) + ease((t - .75) / .35)); q = ease((t - tc) / .35); k.location = KP + Vector((0, .024 + .11 * q, .02 * q)); k.rotation_euler = (0, math.radians(a_), 0); w = 38 * sin(math.radians(a_)); n.letak('r', KP + Vector((-.012, .090 + .11 * q, -.026 + .02 * q)), (.10, -.94, .20), (.85, .1, -.35 + .5 * sin(math.radians(a_))), siku=(-.9, .4, -.8)); n.pegang_kunci('r'); n.rambut(0, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-.52 + a, .50 - .03 * e, 1.62 + b), (K.gx + .02, .12, 1.11))
    return u
def s10b():
    K = Kamar('nisa', True, lampu=.6); tuas(K); n = nisa((-1.0, 1.0, 0), 0); isi((.8, 1.4, 1.9), (-1.0, .5, .9), 9, KN, .5); c = Cam(40)
    def u(t, d):
        q = ease((t - .25) / 1.1); ganjal(K, q, .10 * (1 - q)); siap(n, t * .3, GX + .04, 1.24 - .26 * q, 0); [n.putar(s_, 15) for s_ in ('spine_01', 'spine_02', 'spine_03')]; n.kepala(x=-22, z=0); upd(); M_ = K.kr.e.matrix_world
        for k, s_ in (('l', -1), ('r', 1)): p = M_ @ Vector((s_ * .20, .175, .80)); n.letak(k, p + Vector((-s_ * .035, .03, 0)), (0, -.85, -.35), (s_ * .9, -.1, -.3), siku=(-s_ * .8, .5, -.8)); n.jari(k, 44, 26)
        w = ease((t - 1.6) / .4); n.kepala(x=-22 - 6 * w, z=14 * w); n.ekspresi(takut=.45, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((.92 - .05 * e + a, 1.42, 1.32 + b), (-.98, .62, .82))
    return u
def di_kasur(n, K, t, y=2.05, rz=-.62):
    gerak(n, 'sit-ground-idle', t * .4); n.r.rotation_euler = (0, 0, rz); n.r.location = (K.XK - .05, y, K.ZK + .068); upd(); [lutut_tangan(n, z) for z in 'lr']
def s11a():
    K = Kamar('nisa', True, lampu=.35); tuas(K); ganjal(K); n = nisa(); isi((-.5, 1.0, 1.8), (.9, 2.0, 1.0), 9, KN, .5); c = Cam(50)
    def u(t, d): K.update(t); q = ease((t - 1.35) / .25); di_kasur(n, K, t); n.kepala(x=12 - 10 * q, z=4 - 12 * q); lirik(n, -.0014 * q, 0); n.ekspresi(takut=.35 + .4 * q, kaget=.35 * q, kedip=kd(t) if t < 1.2 else 0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, n, -.62, 46, 1.62 - .16 * e, .06 + b, -.12, (a, 0))
    return u
def s11b():
    L = Lorong(True, paku=True, lampu=.62); c = Cam(33); E = [(o, o.data.energy) for o in L.lx]
    def u(t, d): f = .35 + .65 * (noise1(t * 7, 3) > -.15) * (.7 + .3 * sin(t * 23)); E[0][0].data.energy = E[0][1] * 1.5 * f; L.kain(0, tarik=(.1, 1.0, .5 * sin(t * 2.2))); a, b = shake(t, .005); e = ease(t / d); c.at((.12 + a, 1.0 + .55 * e, 1.45 + b), (0, 8.4, 1.18))
    return u
def s12a():
    L = Lorong(True, lampu=.22, rt=False); m = sekar((0, 4, 0), pi, 0); [o.__setattr__('visible_camera', False) for o in m.r.children_recursive]; s_ = light('POINT', (.90, 2.6, .80), 150, BR, .030, gl=False); isi((.6, 6.4, 1.8), (-1, 5.5, 1.4), 2, BU, .6); c = Cam(29); T = max(2.2, DUR('s12a') + .2)
    def u(t, d): jalan(m, 'walk-cautious', (-.22, 3.80), (-.24, 4.45), t, detik=T); m.kepala(x=16, z=0); [m.putar('upperarm_' + k, -14, 0, q * 6) for k, q in (('l', 1), ('r', -1))]; m.rambut(t, .7); a, b = shake(t, .004); e = ease(t / d); c.at((.84 + a, 4.00 + .15 * e, .62 + b), (-.98, 5.30 + .25 * e, 1.30))
    return u
def s12b():
    K = Kamar('nisa', True, lampu=.35); tuas(K); ganjal(K); celah(K, .7); n = nisa(); isi((-1.0, .5, 1.5), (0, 1.6, 1.2), 8, KN, .4); isi((-.6, .5, .3), (-.2, 1.5, 1.2), 4, BR, .3); c = Cam(39); T = max(2.2, DUR('s12b') - .3)
    def u(t, d): K.update(t); jalan(n, 'walk-cautious', (.16, 2.35), (-.06, 1.86), t, detik=T); mata(n, (-.75, 0, .1), .8, x=16); lirik(n, 0, -.0014); n.ekspresi(takut=.7, kaget=.25, kedip=0); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-1.02 + a, .92 - .04 * e, 1.18 + b), (.02, 1.72, .98))
    return u
# ---------- s13-s15 celah
def sujud(n, x, y, rz, q, z=20, t=0):
    """Merangkak lalu kepala turun ke lantai."""
    gerak(n, 'crawl', 0, _f=4); n.r.rotation_euler = (math.radians(14 * q), 0, rz); n.r.location.x, n.r.location.y = x, y; n.r.location.z += .012 + .0 * q; [n.putar(s_, 9 * q) for s_ in ('spine_01', 'spine_02', 'spine_03')]; n.kepala(x=-26 - 8 * q, z=z * q, y=26 * q); upd(); f, l = arah(n, (0, -1, 0)), arah(n, (1, 0, 0)); f.z = l.z = 0; H = titik(n, 'spine_03', False); [n.letak(k, Vector((H.x, H.y, .030)) + f * (.10 + .12 * q) + l * s_ * (.24 + .06 * q), f * .9 + l * s_ * -.2, (0, 0, -1), siku=l * s_ * 1.0 - f * .4 + UP * .3) or n.jari(k, 6, 4) for k, s_ in (('l', 1), ('r', -1))]
def s13a():
    K = Kamar('nisa', True, lampu=.5, tanpa=('plafon',)); tuas(K); ganjal(K); celah(K, .8); n = nisa(); isi((.2, .8, 2.2), (-.5, .9, .2), 9, KN, .5); c = Cam(35)
    def u(t, d): q = ease((t - .35) / 1.0); sujud(n, -.46, 1.62, .18, q, -16); n.ekspresi(takut=.6); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-.12 + a, 1.38 + .04 * e, 2.85 - .10 * e + b), (-.52, 1.02, 0))
    return u
def kaki_luar(y0=-.62, y1=-.235, T=1.0):
    m = sekar((-.75, y0, 0), 0, 0); [o.__setattr__('visible_camera', True) for o in m.r.children_recursive]
    def f(t):
        if t < T and y0 != y1: jalan(m, 'walk-backwards', (-.75, y0), (-.75, y1), t, detik=T, mundur=1); m.r.rotation_euler.z = 0
        else: siap(m, t * .5, -.75, y1, 0)
        m.rambut(t, 0)
    return m, f
def s13b():
    K = Kamar('nisa', True, lampu=.22, luar_=.5, kosong=True); celah(K, 1.25); m, f = kaki_luar(-.62, -.215, 1.15); isi((-.75, .7, .35), (-.75, 0, .03), .8, KN, .2); c = Cam(47)
    def u(t, d): f(t); a, b = shake(t, .002); e = ease(t / d); c.at((-.60 + a, .92 - .14 * e, .100 + b), (-.75, -.12, .085))
    return u
def s14a():
    K = Kamar('nisa', True, lampu=.22, luar_=.5, kosong=True); celah(K, 1.35); m, f = kaki_luar(-.215, -.215); isi((-.75, .7, .35), (-.75, 0, .03), .8, KN, .2); c = Cam(60)
    def u(t, d): siap(m, 0, -.75, -.215, 0); q = ease((t - .7) / .3) - ease((t - 1.3) / .4); m.putar('calf_l', 7 * q); m.putar('foot_l', 10 * q); m.rambut(t, 0); a, b = shake(t, .002); e = ease(t / d); c.at((-.52 + .03 * e + a, .62 - .16 * e, .075 + b), (-.76, -.15, .062))
    return u
SL = (-.835, 6.9, 0)
def di_pintu5(lampu=.8): L = Lorong(True, paku=True, lampu=lampu); m = sekar(SL, pi / 2, 0); isi((.75, 5.9, 2.0), (-.8, 6.9, 1.2), 6, BR, .4); isi((.8, 7.9, 1.6), (-.8, 6.9, 1.2), 4, KN, .4); return L, m
def s14b():
    L, m = di_pintu5(); c = Cam(38)
    def u(t, d): siap(m, t * .3, *SL[:2], pi / 2); q = ease((t - .6) / 1.4); m.kepala(x=8 - 6 * q, z=-6 + 20 * q); m.ekspresi(senyum=.25 + .3 * q, kedip=0); m.rambut(t, .1); L.kain(0); a, b = shake(t, .004); e = ease(t / d); c.at((.62 + a, 4.25 + .22 * e, 1.50 + b), (-.55, 6.9, 1.04))
    return u
def s15a():
    K = Kamar('nisa', True, lampu=.45); g = tuas(K); ganjal(K); isi((-.4, .9, 1.7), (-1.05, .1, 1.0), 4.5, KN, .4); isi((-.7, .7, 1.5), (-1.05, .1, 1.05), 2, BR, .3); c = Cam(50); ta = max(.2, W('s15a', 'gerak', .5) - .1)
    def u(t, d): q = ease((t - ta) / .7); g(30 * q + 2.0 * sin(t * 31) * (q > .3)); w = ease((t - ta - .55) / .35); ganjal(K, 1, .012 * w + .003 * sin(t * 40) * w, .035 * w); a, b = shake(t, .003); e = ease(t / d); c.at((-.62 + a, .92 - .04 * e, 1.30 + b), (-1.06, .10, .985))
    return u
def tahan(n, t, x=-.52, q=1, dorong=0):
    """Punggung menempel ke pintu, kaki menahan lantai. Selalu menghadap kamar."""
    siap(n, t * .3, x, 0, pi); n.r.rotation_euler = (math.radians(-8 * q), 0, pi); n.r.location.y = .372 + .010 * dorong; n.r.location.z = n.z + .004; [n.putar('thigh_' + k, -5 * q - 5 * (k == 'l') * q) for k in 'lr']; [n.putar('calf_' + k, 7 * q) for k in 'lr']; upd(); [n.letak(k, (x + s_ * -.27, .064, .83 + .05 * (k == 'l')), (-s_ * .25, .05, -1), (0, -1, 0), siku=(-s_ * .55, .85, -.2)) or n.jari(k, 6, 5) for k, s_ in (('l', 1), ('r', -1))]
def s15b():
    K = Kamar('nisa', True, lampu=.45); tuas(K); ganjal(K); n = nisa(); isi((.9, 2.3, 1.9), (-.5, .3, 1.0), 12, KN, .5); isi((-.9, 2.4, 1.7), (-.5, .3, 1.1), 5, BR, .5); c = Cam(40); T = .62
    def u(t, d):
        if t < T: jalan(n, 'walk-backwards', (-.50, 1.10), (-.52, .40), t, detik=T, mundur=1); n.r.rotation_euler.z = pi
        else: k = max(0, t - T); tahan(n, t, -.52, ease(k / .2), 2.2 * max(0, sin(k * 9)) * math.exp(-k * .8)); n.kepala(x=6, z=-10 + 6 * sin(t * 5))
        n.ekspresi(takut=.8, kaget=.4, kedip=kd(t)); n.rambut(t, .1); a, b = shake(t, .008); e = ease(t / d); c.at((.70 - .05 * e + a, 2.62, 1.22 + b), (-.55, .25, .86))
    return u
# ---------- s16-s18
def s16a():
    K = Kamar('nisa', True, lampu=.3, tanpa=()); n = nisa(); tuas(K); isi((.4, 1.4, .8), (-.5, .2, 1.3), 5, KN, .4); isi((-1.1, .9, 1.9), (-.5, .2, 1.3), 3, BR, .3); c = Cam(48)
    def u(t, d): tahan(n, t); q = ease((t - 1.1) / .35); n.kepala(x=2 - 5 * q, z=-6 * q); lirik(n, -.0022 * q, 0); n.ekspresi(takut=.5 + .3 * q, kaget=.65 * q, kedip=0); n.rambut(t, .1 + 1.3 * ease((t - .9) / .5)); a, b = shake(t, .003); e = ease(t / d); muka_k(c, n, pi, 34, 1.15 - .08 * e, -.36 + b, .0, (a, 0))
    return u
def s16b():
    K = Kamar('nisa', True, lampu=.3); n = nisa(); tuas(K); e_, md, kk = badan_kibar(n, .030); isi((-.1, 1.3, 1.6), (-.85, .1, 1.05), 5.5, KN, .4); isi((-1.35, .8, 1.5), (-.85, .1, 1.0), 2, BR, .3); c = Cam(47); r = random.Random(4); D = [ball((0, 0, 0), .0014, mat('debu', (.5, .5, .45), .9, emit=(.5, .55, .5), power=.5), None, 2) for _ in range(26)]; S = [(r.random(), r.uniform(-.5, 1), r.uniform(-.35, .35)) for _ in D]; [o.__setitem__('tempel', 1) for o in D]; K.kr.e.location.x = 9
    def u(t, d):
        tahan(n, t); n.kepala(x=2); e_.location = (-t * .55, t * .2, t * .1); md.strength = kk * (.75 + .25 * sin(t * 11)); n.ekspresi(takut=.8); n.rambut(t, 1.0)
        for o, (p, q, w) in zip(D, S): v = (p + t * .9) % 1; o.location = (K.gx + q * .42 * v, K.gy + .02 + .42 * v, 1.12 + w * .35 * v - .04 * v)
        a, b = shake(t, .003); e = ease(t / d); c.at((-.52 + a, 1.12 - .06 * e, 1.22 + b), (-.84, .12, 1.00))
    return u
def s17a():
    K = Kamar('nisa', True, lampu=.3); n = nisa(); tuas(K); ganjal(K); isi((.5, 1.7, 1.6), (-.5, .2, 1.3), 7, KN, .4); isi((-1.1, 1.4, 1.9), (-.5, .2, 1.3), 3, BR, .3); c = Cam(47)
    def u(t, d): tahan(n, t); q = ease((t - .5) / .4); n.kepala(x=4 + 5 * q, z=10 * q, y=-3 * q); n.ekspresi(takut=.8, kedip=q); n.rambut(t, .15); n.putar('spine_03', -1.5 * sin(t * 8)); a, b = shake(t, .003); e = ease(t / d); muka_k(c, n, pi, -36, 1.72 - .14 * e, .02 + b, -.14, (a, 0))
    return u
def s17b():
    L, m = di_pintu5(.9); muka(m, 3, (.7, -.6, .2), KN); c = Cam(47)
    def u(t, d): siap(m, t * .3, *SL[:2], pi / 2); q = ease((t - .1) / .8); m.kepala(x=3, z=22 * q, y=-9 * q); lirik(m, .0014 * q, 0); ucap_tokoh(m, 'SEKAR BISIK', 's17b', t, senyum=.62); m.rambut(t, .1); L.kain(0); a, b = shake(t, .003); e = ease(t / d); c.at((.42 - .06 * e + a, 5.10 + .22 * e, 1.48 + b), (-.72, 6.9, 1.18))
    return u
def s18a():
    K = Kamar('nisa', True, lampu=.22, tanpa=('plafon',)); h = Ponsel(1.7); PH = Vector((-.10, 1.18, .0052)); l_ = light('AREA', (-.10, 1.18, .05), 0, KN, .10, target=(-.10, 1.18, 1), gl=False); isi((-.4, .8, 1.6), (-.1, 1.2, 0), 3, BU, .4); c = Cam(44); tn = max(.5, W('s18a', 'nyala', 2.1) - .12)
    def u(t, d): q = ease((t - tn) / .10); h.nyala(q); l_.data.energy = 2.4 * q; g = .004 * sin(t * 90) * (q > 0) * (t < tn + .7); h.e.location = PH + Vector((g, 0, 0)); h.e.rotation_euler.z = .32 + g * 3; a, b = shake(t, .003); e = ease(t / d); c.at((-.02 + a, .98 + .02 * e, .84 - .34 * e + b), (-.10, 1.19, 0))
    return u
def s18b():
    K = Kamar('nisa', True, lampu=.3); n = nisa(); tuas(K); ganjal(K); h = Ponsel(1.2); l_ = light('AREA', (0, 0, 0), .75, KN, .09, gl=False); isi((.6, 1.7, 1.7), (-.5, .3, 1.2), 3, KN, .4); c = Cam(45)
    def u(t, d):
        tahan(n, t); H = titik(n, 'head', False); p = Vector((H.x - .02, H.y + .29, H.z - .15 + .03 * ease(t / .5))); ny = (H + Vector((0, 0, .06)) - p).normalized(); n.pegang('l', h.e, bk(0, (0, .35, 1), ny, p), 'hp', siku=(-.7, .3, -1)); h.nyala(1); l_.location = p + ny * .02; d_ = ny; l_.rotation_euler = d_.to_track_quat('-Z', 'Y').to_euler(); q = ease((t - 1.6) / .4); n.kepala(x=16 - 4 * q, z=8 - 16 * q); lirik(n, .0004, -.0010 * (1 - q)); n.ekspresi(takut=.45, kaget=.35 * q, kedip=kd(t)); n.rambut(t, .05); a, b = shake(t, .003); e = ease(t / d); muka_k(c, n, pi, -52, 1.42 - .12 * e, .06 + b, -.10, (a, 0))
    return u
# ---------- s19 pilihan
def s19a():
    L = Lorong(True, buka={3: 72}, bilik={3: .9}, paku=True); m = dewi((-1.02, 4.28, 0)); psi = pi / 2 - .62; isi((-.2, 2.9, 1.8), (-1.0, 4.3, 1.25), 7, KN, .5); c = Cam(43)
    def u(t, d): siap(m, t * .3, -1.00, 4.27, psi); m.kepala(x=3, z=-2 + 5 * sin(t * 1.5)); upd(); w = .5 + .5 * sin(t * 6.5); m.letak('r', (-.72, 4.02, 1.22 + .03 * w), (.35 * (1 - w) + .05, -.45 + .3 * w, .95), (-.75, .55, .1), siku=(.1, -.8, -1)); [m.tekuk('r', j, 6 + 50 * w, 8 + 46 * w, 5 + 24 * w) for j in ('index', 'middle', 'ring', 'pinky')]; m.ekspresi(takut=.45, kedip=kd(t, 5)); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((.30 - .03 * e + a, 2.32 + .12 * e, 1.44 + b), (-.98, 4.27, 1.20))
    return u
def s19b():
    D = Depan(True, 0); isi((0, -4.2, 2.6), (0, -7, 1.0), 40, BU, 1.0); c = Cam(43)
    def u(t, d): D.update(t); D.pg.buka(5 + 4 * sin(t * 1.7)); a, b = shake(t, .006); e = ease(t / d); c.at((.05 + a, -1.85 - .45 * e, 1.52 + b), (0, -7.0, .92))
    return u
# ---------- sampul
def s90c():
    """Dari lorong: kaki depan pintu (tumit ke kamar), mata Nisa di lantai lewat celah yang sama."""
    K = Kamar('nisa', True, lampu=.35, luar_=.7, kosong=True); celah(K, .55, .128); m, f = kaki_luar(-.215, -.215); n = nisa(); isi((-.30, -.55, .30), (-.52, .34, .08), 7, KN, .18); isi((-1.3, -.9, .7), (-.85, -.25, .05), 1.3, BR, .3); c = Cam(47)
    def u(t, d): f(9); m.r.location.x = -.80; siap(n, 0, -.550, .30, -.12); n.r.location.z = .018 - n.m['mz']; n.kepala(x=-2, z=-6, y=13); lirik(n, -.0024, .0004); n.ekspresi(kaget=.55, takut=.9, kedip=0); n.rambut(0, 0); c.at((-.735, -1.52, .115), (-.735, 0, .205))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
