"""Satu Menit Part 2. Tempat, tokoh, dan bahan memakai set Part 1 (menit/scenes.py); di sini hanya shot dan benda baru."""
import os, sys, math, json, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D2 = os.path.join(B, 'menit2')
if 'menit_p1' not in sys.modules: sp = importlib.util.spec_from_file_location('menit_p1', B + '/menit/scenes.py'); M = importlib.util.module_from_spec(sp); sys.modules['menit_p1'] = M; sp.loader.exec_module(M)
M = sys.modules['menit_p1']; from menit_p1 import *
import bpy; from mathutils import Vector, Matrix
SR_ = (1.345, 3.56); BK = 1.25; pi = math.pi     # tempat Rani di balik pintu; sudut pintu saat terbuka
class Ruang(M.Ruang):
    def __init__(s, *a, **k): super().__init__(*a, **k); s.l.visible_glossy = s.l2.visible_glossy = False
LY2 = ('teras_mati', 'ruang', 'kolong_kosong', None)
def lorong(k=26):
    m = bahan(); balok([(.75, 6.6, 1.4, 3.4, .05, 2.9), (-.9, 5.4, 1.4, .05, 2.5, 2.9), (2.4, 5.4, 1.4, .05, 2.5, 2.9)], m['bt'], None, 'lorong'); balok([(.75, 5.35, -.02, 3.4, 2.5, .04)], m['lt'], None, 'lantai_l'); light('POINT', (.75, 5.9, 2.5), k, KN, .08)
def gagang(K):
    """Gagang dan anak kunci pintu kamar jaga, di sisi ruang tengah."""
    for o in list(bpy.context.scene.objects):
        if o.parent == K.p and o.location.y > .05 and abs(o.location.x + .70) < .01: o.hide_render = True
    m = K.m; balok([(-.70, .027, 1.00, .066, .012, .25)], m['kn'], K.p, 'plat_a', .004); g = empty('gagang', (-.70, .034, 1.065), K.p); tube([(0, 0, 0), (0, .050, 0), (.03, .058, 0), (.125, .058, -.004)], .0105, m['kn'], g); k = empty('kunci_a', (-.70, .036, .945), K.p); tube([(0, -.01, 0), (0, .032, 0)], .0045, m['bs'], k); o = torus(.018, .0045, m['bs'], k, (0, .049, 0), 'Y', 28, 8); o.scale = (1.55, 1, .72); [setattr(q, 'visible_shadow', True) for q in (o,)]
    for o in bpy.context.scene.objects:
        if o.parent in (g, k): o['tempel'] = 1
    return g, k
def pegang(n, img=None, ms=(0, .74, .67), off=(-.04, -.33, 1.235), sisi='r', cahaya=.6, wr=(.7, .85, 1), bodi=(.05, .055, .07)):
    """HP di depan dada: ms = arah hadap layar, off = letak, dua-duanya dalam ruang badan."""
    Rz = Matrix.Rotation(n.r.rotation_euler.z, 3, 'Z'); bpy.context.view_layer.update(); L = n.r.location; P = Vector((L.x, L.y, 0)) + Rz @ Vector(off); ms = (Rz @ Vector(ms)).normalized(); x = Vector((0, 0, 1)).cross(ms).normalized(); y_ = ms.cross(x); e = empty('hp_c'); e['tempel'] = 1; e.matrix_world = Matrix((x, y_, ms)).transposed().to_4x4(); e.matrix_world.translation = P; box((0, 0, 0), (.080, .162, .009), mat('hp_b', bodi, .25, coat=.6), e, .006, seg=3); q = [(-.0365, -.0755, .0052), (.0365, -.0755, .0052), (.0365, .0755, .0052), (-.0365, .0755, .0052)]
    bidang(q, gambar('hp_i', img, 1.15), e) if img else bidang(q, mat('hp_n', (0, 0, 0), .3, emit=wr, power=1.4), e)
    for o in bpy.context.scene.objects:
        if o.parent == e: o['tempel'] = 1
    V = raih2(n, sisi, P - ms * .026 - y_ * .045 + x * .01, 'middle_01'); l = light('AREA', tuple(P + ms * (.26 if img else .03)), cahaya, wr, .08, target=tuple(P + ms), gl=False); return P, ms, V, l, e
def genggam_hp(n, V, sisi='r'): pasang(n, sisi, V); n.jari(sisi, 30); [n.putar(f'thumb_{k}_{sisi}', 0, 0, -16 if sisi == 'r' else 16) for k in ('02', '03')]
def tutup_mulut(r, sisi='r'):
    n = r.n; r.akhir(0); bpy.context.view_layer.update(); H = n.m; e = empty('mulut'); tempel(n, 'head', e); bpy.context.view_layer.update(); return raih2(n, sisi, e.matrix_world @ Vector((-.012 if sisi == 'r' else .012, H['cy'] - H['b'] - .030, H['mz'] - .004)), 'middle_02')
def milik(nama): return [o for o in bpy.context.scene.objects if o.name.split('.')[0] == nama]
def chat2(isi, jam, f, gambar_=None):
    """Layar HP Rani: chat (isi = daftar gelembung) atau siaran CCTV (gambar_)."""
    from PIL import Image, ImageDraw, ImageFont
    W, H = 540, 1110; im = Image.new('RGB', (W, H), (14, 20, 24)); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(f'{B}/cepat/fonts/Poppins-Bold.ttf', s); f = '/dev/shm/' + f
    if gambar_: g = Image.open(gambar_).convert('RGB').resize((540, 405)); im.paste(g, (0, 330)); d.text((W // 2, 120), jam, font=F(76), fill=(236, 240, 236), anchor='mm'); d.text((W // 2, 262), 'CCTV VILA', font=F(36), fill=(120, 220, 150), anchor='mm'); d.text((W // 2, 800), 'SIARAN LANGSUNG', font=F(32), fill=(236, 80, 66), anchor='mm')
    else:
        d.rectangle((0, 0, W, 150), fill=(28, 40, 46)); d.ellipse((28, 26, 128, 126), fill=(214, 170, 60)); d.ellipse((50, 36, 106, 98), fill=(24, 18, 16)); d.ellipse((57, 48, 99, 100), fill=(196, 142, 106)); d.rectangle((56, 44, 100, 60), fill=(24, 18, 16)); d.pieslice((44, 94, 112, 152), 180, 360, fill=(226, 184, 40)); d.text((150, 40), 'Sari', font=F(50), fill=(240, 240, 236)); y = 420
        for L in isi: h = 66 * len(L) + 44; d.rounded_rectangle((24, y, 516, y + h), 28, fill=(40, 56, 62)); [d.text((50, y + 18 + i * 66), l, font=F(52), fill=(240, 244, 240)) for i, l in enumerate(L)]; y += h + 24
    im.save(f); return f
class Tetes:
    """Air menetes dari ujung jas hujan."""
    def __init__(s, pos, z0=.48, n=9): s.pos = pos; s.z0 = z0; a = mat('air_t', (.045, .060, .060), .04, coat=1); s.o = [ball((0, 0, -9), .0075, a, None, 2) for _ in range(n)]; s.g = [ball((0, 0, -9), 1, a, None, 3) for _ in range(n)]; [o.__setitem__('tempel', 1) for o in s.o + s.g]
    def update(s, t):
        for i, (o, g) in enumerate(zip(s.o, s.g)):
            P = 1.1; u = t / P + i / len(s.o); k = math.floor(u); f = (u - k) * P; t0 = t - f; x, y = s.pos(max(0, t0)); a = i * 2.4 + k; x += .24 * cos(a); y += .22 * sin(a); z = s.z0 - 4.9 * f * f; T = (s.z0 / 4.9) ** .5; o.location = (x, y, max(z, -9) if z > .005 else -9); o.scale = (.0065, .0065, .0125); q = f - T; g.location = (x, y, .001 if q > 0 else -9); w = .012 + .035 * ease(q / .25) if q > 0 else .001; g.scale = (w, w, .0035)
def lubang_loteng():
    g = bahan()['gl']; balok([(2.62, 9.7, 2.935, .80, 2.9, .012), (2.62, 11.16, 2.45, .80, .02, 1.0)], g, None, 'lubang_l'); [o.__setattr__('hide_render', True) for o in milik('balok_b')]; balok([(-.45, 5.0 + i * 1.5, 2.88, 5.1, .13, .16) for i in range(5)], bahan()['kg'], None, 'balok_p')
# ---------- shot
def s01a(): return M.s19a()
def s02a():
    suasana(.004); K = Kamar(kursi=None, layar=('teras_mati', 'ruang', 'kolong', None), jam='00:05'); K.l.data.energy = 5; r = Rani((-.42, 1.92, 0), MK); n = r.n; lampu_muka((-.45, 1.92, 1.38), 1.1, HJ, (-.7, .35, .1), .5); light('AREA', (1.2, .6, 2.2), 3.5, BL, .5, target=(-.3, 1.9, 1.2), gl=False); c = Cam(40)
    def u(t, d): n.diam(t * .3); n.putar('spine_01', 3); n.kepala(x=4 + 3 * sin(t), z=5); n.ekspresi(takut=.45, kaget=.15, kedip=kd(t)); r.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((-1.05 + .05 * e + a, 2.95 - .12 * e, 1.44 + b), (-.44, 1.95, 1.22))
    return u
def s03a():
    suasana(.004); K = Kamar(kursi=(-.45, .75, .6), layar=('teras_mati', 'ruang', 'kolong', None), jam='00:05'); K.l.data.energy = 8; r = Rani((.05, 2.75, 0), 0); n = r.n; light('AREA', (-.6, 1.2, 2.5), 22, BL, .7, target=(1.2, 3.7, .9), gl=False); c = Cam(33); a0, a1 = Vector((.02, 2.62)), Vector(SR_); dr = a1 - a0; Lg = dr.length; rz = math.atan2(dr.x, -dr.y); t1 = max(1.8, (M_J('s03a', 'berdiri') or 2.6) - .2)
    def u(t, d):
        q = min(1, t / t1); q = q * q * (3 - 2 * q) * .5 + q * .5; j = Lg * q; w = ease((t - t1 + .25) / .6); p = a0 + dr * q; n.r.location.x, n.r.location.y = p; n.r.rotation_euler.z = rz + (MK + 2 * pi - rz) * w
        if q < 1: n.langkah(j, 0, .5)
        else: n.diam(t * .3); n.r.location.z = n.z
        n.kepala(x=6 * (1 - w), z=-18 * w * (1 - .4 * sin(t))); n.ekspresi(takut=.6, kedip=kd(t)); r.akhir(t, .1); a, b = shake(t, .006); e = ease(t / d); c.at((-.95 + .20 * e + a, .55 + .20 * e, 1.50 + b), (.90, 3.6, 1.05))
    return u
def s04a():
    u0 = M.s19a(); tk = M_J('s04a', 'kedip') or .7; tb = M_J('s04a', 'berubah') or 1.7; H = milik('rani') + milik('mulut'); L = [o for o in bpy.context.scene.objects if o.type == 'LIGHT']; E = [l.data.energy for l in L]; c = bpy.context.scene.camera
    def u(t, d):
        u0(1.5 + t * .3, d); g = tk <= t < tb + .15; k = (.12 if int(t * 7.5) % 2 else 1.5) if g else 1; [setattr(l.data, 'energy', q * k) for l, q in zip(L, E)]; h = t >= tb; [setattr(o, 'hide_render', bool(h)) for o in H if o.name not in ('rani', 'rani.tabrak', 'rani.tabrak.001')]
        if g: c.location.x += .05 * (1 if int(t * 7.5) % 3 else -1); c.location.z += .03 * (int(t * 7.5) % 2)
    return u
def s04b():
    suasana(.004); K = Kamar(kursi=None, layar=LY2, jam='00:05'); K.l.data.energy = 6; r = Rani((*SR_, 0), MK); n = r.n; lampu_muka((1.32, 3.62, 1.36), 1.6, HJ, (-1.2, -.7, .1), .5); light('AREA', (0, 1.4, 2.4), 4, BL, .6, target=(1.3, 3.6, 1.1), gl=False); c = Cam(43)
    def u(t, d): n.diam(t * .3); n.kepala(z=8, x=0); q = ease((t - .2) / .3); n.ekspresi(kaget=.38 * q, takut=.40, kedip=kd(t)); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((-.05 + .14 * e + a, 2.55 + .10 * e, 1.40 + b), (1.24, 3.60, 1.22))
    return u
def s05a():
    suasana(.004); K = Kamar(kursi=None, layar=LY2, jam='00:06'); K.l.data.energy = 7; lorong(); r = Rani((*SR_, 0), MK); n = r.n; v = tutup_mulut(r); light('AREA', (-.4, 1.5, 1.0), 4, HJ, .6, target=(.9, 3.7, .7), gl=False); lampu_muka((1.3, 3.6, 1.3), .7, HJ, (-.6, -1.1, 0), .4); j_ = Jas((.71, 5.05, 0), 0); jn = j_.n; c = Cam(24); tb = max(.05, (M_J('s05a', 'kebuka') or .7) - .15); t0 = (M_J('s05a', 'orang') or 1.8) - .5; V, jm = .50, 2.05
    def pos(t): j = min(jm, V * max(0, t - t0)); y = 5.05 - j; return .71 - .36 * ease((3.95 - y) / .85), y
    A = Tetes(pos)
    def u(t, d):
        K.buka(BK * ease((t - tb) / 1.3)); j = min(jm, V * max(0, t - t0)); x, y = pos(t); jn.r.location.x, jn.r.location.y = x, y; g = M.tunduk(y - 4.03)
        if 0 < j < jm: jn.langkah(j, 0, .3)
        else: jn.diam(t * .2); jn.r.location.z = jn.z
        jn.putar('spine_02', 28 * g); jn.kepala(x=8 + 24 * g); j_.ayun(j, t); j_.akhir(); A.update(t); n.diam(t * .2); n.kepala(z=0, x=4); pasang(n, 'r', v); n.jari('r', 12); n.ekspresi(takut=1, kaget=.4); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((-.18 + a, 2.05 + .10 * e, .16 + b), (.78, 3.75, .98))
    return u
def s06a():
    suasana(.004); K = Kamar(kanan=False, pintu=BK, kursi=None, layar=LY2, jam='00:06'); K.l.data.energy = 9; r = Rani((*SR_, 0), MK); n = r.n; v = tutup_mulut(r); light('AREA', (.6, .4, 2.4), 15, HJ, .6, target=(-.3, 1.9, .5), gl=False); lorong(14); light('AREA', (2.6, 3.3, 2.3), 9, BL, .5, target=(1.36, 3.6, 1.1), gl=False); j_ = Jas((0, 0, 0), 0, rok=False); j_.jongkok(-.20, 1.86, MK); A = Tetes(lambda t: (-.15, 1.9), .30, 5); c = Cam(27)
    def u(t, d): q = ease((t - 1.0) / 1.5); jn = j_.n; jn.putar('spine_03', 9 + 12 * q); jn.kepala(x=2 + 26 * q, y=10 * q, z=8 * q); j_.akhir(); A.update(t); n.diam(t * .2); n.kepala(z=16, x=4); pasang(n, 'r', v); n.jari('r', 12); r.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((2.30 - .12 * e + a, 3.98 - .05 * e, 1.62 + b), (.30, 2.62, .92))
    return u
def bohlam(x, y): m = bahan(); tube([(x, y, 2.7), (x, y, 2.52)], .006, m['ht']); ball((x, y, 2.47), .045, mat('bohlam_m', (.35, .34, .30), .12, coat=1), None, 3)
def s07a():
    suasana(.004); K = Kamar(kursi=None, layar=LY2, jam='00:07', pintu=BK); K.l.data.energy = 10; lorong(14); bohlam(-.02, 1.95); light('AREA', (1.2, .5, 2.4), 6, BL, .6, target=(-.1, 2.1, 1.3), gl=False); j_ = Jas((-.08, 2.15, 0), 0); n = j_.n; c = Cam(22); j_.akhir(); A = Tetes(lambda t: (-.08, 2.15), .48, 6)
    def u(t, d): n.diam(t * .15); n.r.location.z = n.z; q = ease((t - .5) / 1.6); n.putar('spine_03', 14 * (1 - q)); n.kepala(x=26 * (1 - q) + 6, z=-10 * q); j_.ayun(0, t); j_.akhir(); A.update(t); a, b = shake(t, .006); e = ease(t / d); c.at((.60 - .08 * e + a, 3.78 - .12 * e, 1.02 + b), (-.14, 1.95, 1.42))
    return u
def s07b():
    suasana(.003); K = Kamar(kursi=None, layar=LY2, jam='00:07', nyala=.7); K.l.data.energy = 3.5; j_ = Jas((-.08, 2.25, 0), 0); n = j_.n; n.kepala(x=24); P, ms, V, l, e_ = pegang(n, None, (.10, .62, .78), (-.10, -.44, 1.62), 'r', 4.0, (.62, .80, 1), (.02, .02, .022)); light('AREA', (-.9, 1.1, 2.2), 1.8, HJ, .5, target=tuple(P), gl=False); c = Cam(46)
    def u(t, d): n.diam(t * .1); n.kepala(x=24); genggam_hp(n, V); j_.ayun(0, t); j_.akhir(); l.data.energy = 4.0 * ease(t / .25); a, b = shake(t, .003); e = ease(t / d); c.at((P.x - .42 + a, P.y - .78 + .06 * e, P.z + .10 + b), (P.x + .01, P.y + .10, P.z + .05))
    return u
def s08a():
    suasana(.004); K = Kamar(kursi=None, layar=LY2, jam='00:07', pintu=BK); K.l.data.energy = 6; r = Rani((*SR_, 0), MK); n = r.n; v = tutup_mulut(r); h = titik(n, 'thigh_l', False); lorong(8); p = h + Vector((-.050, -.082, -.13)); k = empty('hp_s', tuple(p)); k.rotation_euler = (.06, 0, -.38); k['tempel'] = 1; box((0, 0, 0), (.062, .012, .125), mat('hp_kain', (.02, .03, .05), .8, emit=(.45, .66, 1), power=.75), k, .010, seg=3)['tempel'] = 1; l = light('POINT', tuple(p + Vector((-.03, -.09, .0))), .9, (.6, .8, 1), .05); vl = raih2(n, 'l', p + Vector((-.015, -.035, .035)), 'middle_01'); lampu_muka((1.3, 3.6, 1.35), .9, HJ, (-.8, -1.0, .1), .4); light('AREA', (.7, 2.2, 2.4), 2.2, BL, .5, target=(1.3, 3.6, 1), gl=False); c = Cam(37); tg = M_J('s08a', 'geter') or .9
    def u(t, d): g = 1 if t > tg - .15 and (t * 1.4) % 1 < .62 else 0; x = .0022 * sin(t * 95) * g; k.location = p + Vector((x, 0, x)); l.data.energy = .35 + .7 * g; n.diam(t * .2); n.kepala(x=4 + 16 * ease((t - tg - .2) / .4), z=12); pasang(n, 'r', v); n.jari('r', 12); pasang(n, 'l', vl); n.jari('l', 22); n.ekspresi(takut=1, kaget=.6 * ease((t - tg) / .2)); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((.72 + .05 * e + a, 2.10 + .16 * e, 1.18 + b), (1.29, 3.60, 1.03))
    return u
def s08b():
    suasana(.003); K = Kamar(kursi=None, layar=LY2, nyala=.8); K.l.data.energy = 3; r = Rani((.85, 3.05, 0), 0); n = r.n; n.kepala(x=20); P, ms, V, l, e_ = pegang(n, chat2([('Kamu sembunyi', 'di mana?')], '', 'chat_s.png'), (-.42, .80, .62)); light('AREA', tuple(P + Vector((-.7, .3, .7))), 1.6, HJ, .4, target=tuple(P), gl=False); c = Cam(72, fstop=8)
    def u(t, d): n.diam(t * .3); n.kepala(x=20); genggam_hp(n, V); r.akhir(t); a, b = shake(t, .004); f = ease(t / d); p = P + ms * (.55 - .09 * f) + Vector((a, 0, .01 + b)); c.at(tuple(p), tuple(P + Vector((0, 0, -.004))))
    return u
def menoleh(j_, t, q, w):
    n = j_.n; n.diam(t * .1); n.r.location.z = n.z; n.r.rotation_euler.z = .50 * w; n.putar('spine_02', 0, 0, 24 * q); n.kepala(z=84 * q, x=14 * (1 - q) + 10 * q); j_.ayun(0, t); j_.akhir()
def s09a():
    suasana(.004); K = Kamar(pintu=BK, kursi=None, layar=LY2, jam='00:07'); K.l.data.energy = 11; lorong(14); r = Rani((*SR_, 0), MK); n = r.n; v = tutup_mulut(r); light('AREA', (1.3, .5, 2.4), 24, HJ, .6, target=(-.1, 2.1, 1.7), gl=False); lampu_muka((1.3, 3.56, 1.35), 3.2, HJ, (-.45, -1.3, .1), .4); light('AREA', (.75, .9, 2.0), 9, BL, .4, target=(-.1, 2.1, 1.9), gl=False); j_ = Jas((-.08, 2.15, 0), 0); c = Cam(24); tn = (M_J('s09a', 'kepalanya') or 2.4) - .1; A = Tetes(lambda t: (-.08, 2.15), .48, 5)
    def u(t, d): menoleh(j_, t, ease((t - tn) / 1.9), ease((t - tn - .3) / 1.7)); A.update(t); n.diam(t * .2); n.putar('spine_03', -1.5 * sin(t * 4)); n.kepala(z=-4, x=0); pasang(n, 'r', v); n.jari('r', 12); n.ekspresi(takut=1, kaget=.5 + .4 * ease((t - tn) / 1.9)); r.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((1.04 - .04 * e + a, .16 + .16 * e, 1.46 + b), (.32, 2.9, 1.93))
    return u
def s09b():
    suasana(.004); K = Kamar(pintu=BK, kursi=None, layar=LY2, jam='00:07'); K.l.data.energy = 11; light('AREA', (1.2, 1.3, 2.5), 8, HJ, .5, target=(-.1, 2.1, 2.0), gl=False); light('AREA', (-1.2, 3.4, 2.5), 5, BL, .4, target=(-.1, 2.1, 2.1), gl=False); j_ = Jas((-.08, 2.15, 0), 0); c = Cam(42)
    def u(t, d): menoleh(j_, t + 6, 1, 1); a, b = shake(t, .006); e = ease(t / d); c.at((1.02 - .14 * e + a, 3.06 - .10 * e, 1.58 + b), (-.08, 2.15, 1.93))
    return u
def s10a():
    suasana(.004); K = Kamar(kursi=None, layar=LY2, nyala=1.2); R = Ruang(.8); g, k = gagang(K); r = Rani((.66, 4.42, 0), .0); n = r.n; light('AREA', (-1.0, 5.6, 2.0), 8, KN, .5, target=(.6, 4.3, 1.1), gl=False); tb = M_J('s10a', 'kubanting') or 2.4; tk = tb + .50; c = Cam(34); gp = Vector((.435, 4.10, 1.065)); v1 = raih2(n, 'r', gp + Vector((.05, .03, .0)), 'middle_01'); vk = raih2(n, 'r', Vector((.435, 4.13, .945)), 'middle_02'); vl = raih2(n, 'l', Vector((.92, 4.10, 1.18)), 'middle_01'); n.diam(); lari0 = 3.05
    def u(t, d):
        q = min(1, max(0, t / max(.6, tb - .55))); y = lari0 + (4.62 - lari0) * q; w = ease((t - tb + .60) / .35); s_ = ease((t - tb + .22) / .24)
        if q < 1: n.r.rotation_euler.z = pi; n.r.location.x, n.r.location.y = .60 + .10 * q, y; n.langkah(y - lari0, .45, 1); n.kepala(z=0)
        else: n.diam(t * .3); n.r.rotation_euler.z = pi + (0 - pi) * w; n.r.location.x, n.r.location.y = .70 - .04 * w, 4.62 - .20 * s_; n.r.location.z = n.z; n.putar('spine_01', 10 * s_); n.putar('spine_02', 6 * s_ + 1.5 * sin(t * 5)); z = ease((t - tb - .12) / .28); [pasang(n, 'r', campur((-10, -8, -20, 0), campur(v1, vk, z), w)), pasang(n, 'l', campur((-10, 8, -20, 0), vl, w))]; n.jari('r', 38); n.jari('l', 6); n.kepala(x=8, z=-14)
        K.buka(BK * (1 - s_) if t > tb - .22 else BK); k.rotation_euler.y = 1.5 * ease((t - tk) / .3); n.ekspresi(takut=.9, kaget=.4); r.akhir(t, .4); j = .03 * math.exp(-max(0, t - tb) * 7) * (t > tb); a, b = shake(t, .009); e = ease(t / d); c.at((-1.05 + a + j, 5.35 - .12 * e, 1.42 + b - j), (.55, 4.28, 1.14))
    return u
def s10b():
    suasana(.004); K = Kamar(kursi=None, nyala=0, lampu=0); R = Ruang(.6); gagang(K); light('AREA', (-.5, 5.6, 1.9), 5, KN, .4, target=(.7, 4.1, 1.1), gl=False); c = Cam(38)
    def u(t, d): a, b = shake(t, .004); e = ease(t / d); c.at((.62 + a, 7.0 - .55 * e, 1.25 + b), (.72, 4.05, 1.10))
    return u
def s11a():
    suasana(.004); R = Ruang(.9); k = Kucing((.38, 8.42, .455), .5); r = Rani((.02, 9.50, 0), 0); n = r.n; light('AREA', (-.6, 6.6, 1.8), 9, KN, .5, target=(.2, 8.6, .8), gl=False); vl = raih2(n, 'l', Vector((.20, 9.02, 1.005)), 'middle_01'); vr = raih2(n, 'r', Vector((-.18, 9.02, 1.005)), 'middle_01'); c = Cam(35)
    def u(t, d): n.diam(t * .3); h = sin(t * 5.2); n.putar('spine_01', 5); n.putar('spine_02', 5 - 1.6 * h); n.kepala(x=14 * ease((t - .6) / .8) + 1.5 * h, z=12); pasang(n, 'l', vl); pasang(n, 'r', vr); [n.jari(q, 18) for q in 'lr']; n.ekspresi(takut=.45 - .3 * ease((t - 2.4) / .8), kedip=kd(t), bicara=.22 + .12 * h); r.akhir(t); k.e.scale = (1.12, 1.12, 1.12 * (1 + .025 * sin(t * 2.2))); a, b = shake(t, .005); e = ease(t / d); c.at((.75 - .06 * e + a, 5.85 + .22 * e, 1.18 + b), (.14, 8.6, .82))
    return u
def samping_sofa(lensa, mata, tuju, maju=.2, cepat=True):
    R = Ruang(.9); r = Rani((1.32, 8.25, 0), 0); n = r.n; r.hpt('r'); return R, r, n, Cam(lensa)
def s12a():
    suasana(.004); R, r, n, c = samping_sofa(38, 0, 0); light('AREA', (.2, 6.8, 1.9), 8, KN, .5, target=(1.3, 8.2, 1.2), gl=False); tb = M_J('s12a', 'bunyi') or .6; hp = [o for o in bpy.context.scene.objects if o.parent == r.hp]; v0 = (-6, -8, -14, 0)
    def u(t, d): n.diam(t * .3); q = ease((t - tb - .1) / .7); pasang(n, 'r', campur(v0, r.vt, q)); n.jari('r', 34); [o.__setattr__('hide_render', bool(q < .86)) for o in hp]; n.putar('spine_02', 2); n.kepala(x=16 * (1 - q), z=-10 * q); n.ekspresi(takut=.45, kaget=.35 * (t < tb + .5), kedip=kd(t)); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((.62 + .05 * e + a, 5.95 + .25 * e, 1.38 + b), (1.24, 8.2, 1.14))
    return u
def s13a():
    suasana(.004); R, r, n, c = samping_sofa(74, 0, 0); light('AREA', (.5, 7.0, 1.8), 5, KN, .4, target=(1.3, 8.2, 1.35), gl=False); td = M_J('s13a', 'dia') or 1.8
    def u(t, d):
        n.diam(t * .3); n.putar('spine_02', 1.5 * sin(t * 4)); r.telepon(); n.kepala(z=-8, x=0)
        if t < td - .25: n.bicara(t, takut=.75, kaget=.45)
        else: n.ekspresi(takut=.55 - .15 * ease((t - td) / 1), marah=.25 * ease((t - td - .3) / .5), kedip=kd(t))
        r.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((.92 + a, 6.72 + .16 * e, 1.44 + b), (1.365, 8.2, 1.345))
    return u
def s14a():
    suasana(.004); K = Kamar(kursi=None, nyala=0); R = Ruang(.9); gagang(K); r = Rani((.10, 5.75, 0), pi - .15); n = r.n; r.hpt('r'); lampu_muka((.10, 5.8, 1.35), 1.8, KN, (-.5, 1.4, .5), .5); light('AREA', (1.4, 5.8, 2.1), 5, KN, .4, target=(.75, 4.1, 1.1), gl=False); c = Cam(27)
    def u(t, d): n.diam(t * .3); r.telepon(); n.kepala(z=16 * ease((t - 2.4) / 1.0), x=2); n.ekspresi(takut=.35, marah=.25, kedip=kd(t)); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((-.10 + a, 8.05 - .25 * e, 1.42 + b), (.38, 4.9, 1.16))
    return u
def s15a():
    suasana(.004); K = Kamar(kursi=None, nyala=0); gagang(K); R = Ruang(.55); r = Rani((.45, 5.75, 0), pi); n = r.n; P, ms, V, l, e_ = pegang(n, None, (0, .74, .67), (-.02, -.33, 1.20), 'r', .5, (.7, .85, 1)); lv = light('AREA', tuple(P + ms * .04), 0, GC, .10, target=tuple(P + ms), gl=False); light('AREA', (-.8, 6.8, 2.3), 5, KN, .5, target=(.45, 5.8, 1.1), gl=False); em = next(m for m in bpy.data.materials if m.name.startswith('hp_n')); ps = next(q for q in em.node_tree.nodes if q.type == 'BSDF_PRINCIPLED').inputs['Emission Color']; tk = M_J('s15a', 'bisa') or 2.4; c = Cam(38)
    def u(t, d): n.diam(t * .3); g = ease((t - tk) / .3); n.kepala(x=26, z=0); genggam_hp(n, V); l.data.energy = .5 * (1 - g); lv.data.energy = .9 * g; ps.default_value = (.7 - .55 * g, .85 + .15 * g, 1 - .65 * g, 1); n.ekspresi(takut=.2, senyum=.30 * ease((t - tk - 1) / .6), kedip=kd(t)); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((-.25 + .10 * e + a, 7.10 - .12 * e, 2.48 + b), (.42, 5.80, 1.14))
    return u
def s16a():
    suasana(.004); R = Ruang(.5); r = Rani((1.10, 9.8, 0), 0); n = r.n; n.kepala(x=20); P, ms, V, l, e_ = pegang(n, chat2(None, '00:08:10', 'hp_v.png', D2 + '/cctv/pintu_buka.jpg'), (-.42, .80, .62), cahaya=.5, wr=HJ); light('AREA', (.1, 9.9, 2.0), 3.5, KN, .4, target=tuple(P), gl=False); c = Cam(72, fstop=8)
    def u(t, d): n.diam(t * .3); n.kepala(x=20); genggam_hp(n, V); r.akhir(t); a, b = shake(t, .003); f = ease(t / d); p = P + ms * (.54 - .10 * f) + Vector((a, 0, .01 + b)); c.at(tuple(p), tuple(P + Vector((0, 0, .012 * f))))
    return u
def s16b():
    suasana(.004); K = Kamar(kursi=None, nyala=0); R = Ruang(.55); g, k = gagang(K); light('AREA', (-.4, 5.3, 1.7), 13, KN, .35, target=(.5, 4.1, 1.0), gl=False); c = Cam(48)
    def u(t, d): k.rotation_euler.y = -1.45 * ease((t - .55) / 1.9) + .012 * sin(t * 30) * (.5 < t < 2.5); a, b = shake(t, .004); e = ease(t / d); c.at((.12 + .06 * e + a, 5.62 - .38 * e, 1.22 + b), (.50, 4.08, 1.02))
    return u
def s17a():
    suasana(.004); K = Kamar(kursi=None, nyala=0); gagang(K); R = Ruang(.35); r = Rani((.45, 5.75, 0), pi); n = r.n; P, ms, V, l, e_ = pegang(n, None, (0, .70, .71), (-.10, -.31, 1.13), 'r', .42, HJ, (.10, .10, .11)); light('AREA', (-.6, 6.6, .7), 2.2, BL, .5, target=(.45, 5.8, 1.2), gl=False); c = Cam(33)
    def u(t, d): n.diam(t * .3); n.kepala(x=17, z=0); genggam_hp(n, V); n.ekspresi(takut=.6, bicara=.45 * max(0, sin(t * 6.3)) ** .8, kedip=kd(t)); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((.12 + a, 6.95 - .16 * e, .62 + b), (.47, 5.80, 1.27))
    return u
def s18a():
    suasana(.004); K = Kamar(kursi=None, nyala=0); R = Ruang(.5); g, k = gagang(K); k.rotation_euler.y = -1.45; light('AREA', (-.2, 5.0, 1.6), 2.4, KN, .3, target=(.47, 4.1, 1.05), gl=False); light('AREA', (1.2, 4.9, .7), .7, BL, .3, target=(.47, 4.1, 1.05), gl=False); c = Cam(62, fstop=8); tt = (M_J('s18a', 'turun') or .8) - .2
    def u(t, d): q = ease((t - tt) / 2.6); g.rotation_euler.y = .62 * q + .008 * sin(t * 26) * (0 < t - tt < 2.6); K.buka(.018 * ease((t - tt - 3.2) / 1.2)); a, b = shake(t, .003); e = ease(t / d); c.at((.20 + .05 * e + a, 5.02 - .16 * e, 1.20 + b), (.475, 4.08, 1.035))
    return u
def s19a():
    suasana(.004); R = Ruang(.75); R.buka(.42); light('AREA', (.6, 9.4, 2.2), 7, KN, .4, target=(1.5, 12, 1.1), gl=False); c = Cam(34)
    def u(t, d): c.at((1.52, 8.75, 1.32), (1.55, 12, 1.08))
    return u
def s19b():
    suasana(.004); R = Ruang(.8); lubang_loteng(); light('AREA', (1.7, 5.6, 1.7), 9, KN, .5, target=(2.6, 8, 1.0), gl=False); c = Cam(26)
    def u(t, d): c.at((2.30, 4.95, .72), (2.60, 9.0, 1.98))
    return u
try: KATA = json.load(open(D2 + '/kata.json'))
except Exception: KATA = {}
def M_J(s, k): return KATA.get(s, {}).get(k, 0)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
