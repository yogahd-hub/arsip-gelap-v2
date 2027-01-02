"""Satu Menit Part 5, tamat (tulis ulang). Tempat, lampu, tokoh, tangan dari menit4v2; gerakan badan dari pose.py; grendel dan kantong HP dari menit5."""
import os, sys, math, json, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B)
def _muat(nama, set_):
    if nama not in sys.modules: sp = importlib.util.spec_from_file_location(nama, f'{B}/{set_}/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules[nama] = m_; sp.loader.exec_module(m_)
    return sys.modules[nama]
V4 = _muat('menit_v4', 'menit4v2'); from menit_v4 import *; V3, V2, V1, M, P5, P4, P3 = V4.V3, V4.V2, V4.V1, V4.M, V4.P5, V4.P4, V4.P3; muat(os.path.join(B, 'menit5v2'))
from pose import gerak, jalan, duduk_di, lepas
import bpy, numpy as np; from mathutils import Vector, Matrix
pi, sin, cos = math.pi, math.sin, math.cos; MK = -pi / 2; BR = (.62, .80, .95); BD = (.50, .70, 1.0); PT = (.80, .91, 1); nyala = P5.nyala
CC = lambda f, jam='00.14': gbr_cctv('berdua_bawah', f, jam, 'CAM 4')
def kontak(f, bawah, tombol):
    """Layar kontak Sari: hijau = tombol panggil, merah = sedang memanggil."""
    from PIL import Image, ImageDraw
    A, H = 540, 1110; im = Image.new('RGB', (A, H), (20, 34, 48)); d = ImageDraw.Draw(im); p = V1.DV + '/foto.jpg'; k = Image.new('L', (230, 260), 0); ImageDraw.Draw(k).ellipse((0, 12, 230, 248), fill=255); im.paste(Image.open(p).crop((330, 385, 520, 605)).resize((230, 260)), (155, 120), k); d.text((190, 450), 'Sari', font=F_('Bold', 96), fill=(255, 255, 255), anchor='mm'); d.text((190, 548), bawah, font=F_('Bold', 34), fill=(170, 205, 225), anchor='mm'); d.ellipse((330, 640, 500, 810), fill=tombol); im.save('/dev/shm/' + f); return '/dev/shm/' + f
def layar_hitam(f):
    from PIL import Image
    Image.new('RGB', (540, 1110), (3, 4, 5)).save('/dev/shm/' + f); return '/dev/shm/' + f
def layar_jam(f, jam):
    """CCTV di HP dengan jam besar."""
    from PIL import Image, ImageDraw
    im = Image.open(gbr_cctv('bawah_kosong', f, jam, 'CAM 4')).convert('RGB'); d = ImageDraw.Draw(im); d.rectangle((0, 0, 540, 330), fill=(10, 18, 14)); d.text((270, 105), jam, font=F_('Bold', 176), fill=(225, 255, 230), anchor='mm'); d.text((270, 255), '1 MENIT LAGI', font=F_('Bold', 60), fill=(150, 255, 180), anchor='mm'); im.save('/dev/shm/' + f); return '/dev/shm/' + f
def ambang(G, k=1.5):
    """Pintu di ujung tangga terbuka: bidang cahaya kebiruan."""
    [o.__setattr__('hide_render', True) for o in G.p.children]; balok([(0, 7.698, 3.23, .72, .006, 1.66)], mat('ambang_b', (.3, .4, .5), .9, emit=(.52, .74, 1), power=k, fog=False), None, 'terang_b')
def gelap(kuat=1.0, pintu=1.5, isi=1.0, naik=2.4):
    """Ruang bawah tanah setelah bohlam mati: cahaya hanya dari pintu di atas tangga, isian biru supaya wajah dan tangan terbaca."""
    kuat *= naik; suasana(.0035, (.008, .015, .021), (.010, .017, .028)); G = P3.Bawah(0); P5.kusam(); G.lg.data.energy = 0; nyala('led_s', 0); nyala('led_c', 0); nyala('bohlam_c', 0); G.sk.rotation_euler.y = -1.25; ambang(G, pintu)
    G.L = [light('AREA', (0, 7.1, 4.9), 60 * kuat, BD, .5, target=(0, 4.2, .9), gl=False), light('AREA', (0, 4.9, 3.0), 26 * kuat, BD, .4, target=(-.3, 2.0, .7), gl=False), light('AREA', (1.1, .5, 2.2), 17 * kuat * isi, BD, 1.0, target=(-.5, 2.0, .9), gl=False), light('AREA', (-.2, .35, 2.2), 9 * kuat * isi, BR, 1.2, target=(-.5, 2.2, 1.0), gl=False)]; return G
def surya(z=2.4, y=6.66, muka_=1.0, terang=1.0, malam=False):
    """Pak Surya di atas tangga, tudung sudah terbuka."""
    if not malam: V4.lampu_atas(.45); light('AREA', (0, 7.15, 4.85), 16, KN, .5, target=(0, 7.75, 3.5), gl=False)
    [light('AREA', (s_ * .46, y + .29, z + 2.05), (9 if malam else 5) * terang, BR, .25, target=(s_ * .16, y, z + 1.2), gl=False) for s_ in (-1, 1)]; j_, n, tegak = surya_di('buka', y, z); j_.q = 1; tegak(); bpy.context.view_layer.update(); h = titik(n, 'head', False); w = BD if malam else KN
    light('AREA', tuple(h + Vector((.38, -1.0, .10))), 1.7 * muka_, w, .3, target=tuple(h), gl=False); light('AREA', tuple(h + Vector((-.7, -.6, .2))), 1.0 * muka_, BR, .3, target=tuple(h), gl=False); return j_, n, tegak, h
def cengkeram(m, k, n, kn, luar, q=.30, maju=.0, tl=('lowerarm_', 'hand_'), tebal=.058):
    """Tangan k milik m mencengkeram lengan bawah kn milik n dari sisi luar (vektor dunia)."""
    bpy.context.view_layer.update(); a, b = titik(n, tl[0] + kn, False), titik(n, tl[1] + kn, False); ax = (b - a).normalized(); L = Vector(luar); L = (L - ax * L.dot(ax)).normalized(); F = ax.cross(L); f = arah(n, (0, -1, 0)); F = F if F.dot(f) > 0 else -F; p = a.lerp(b, q) + L * tebal - F * .020 + ax * maju; m.letak(k, p, F, -L, siku=arah(m, (.6 * (1 if k == 'l' else -1), .3, -1))); m.jari(k, 40, 30); return p
def bungkuk(n, k=1):
    n.putar('spine_01', 13 * k); n.putar('spine_02', 13 * k); n.putar('spine_03', 7 * k); [(n.putar('thigh_' + q, -13 * k, 4 * s_), n.putar('calf_' + q, 26 * k), n.putar('foot_' + q, -13 * k, -3 * s_)) for q, s_ in (('l', 1), ('r', -1))]; n.r.location.z = n.z - .050 * k
# ---------- shot: ruang bawah tanah
def s01a():
    G = gudang(1.0); r = Rani((.92, 2.12, 0), pi / 2 - .10); n = r.n; light('AREA', (.6, 1.2, 1.9), 7, KN, .3, target=(1.45, 2.0, 1.35), gl=False); c = Cam(37); tk = W('s01a', 'kumatiin', .1) + .55
    def u(t, d):
        q = ease((t - tk + .12) / .26); G.sk.rotation_euler.y = -1.25 * q; bpy.context.view_layer.update(); T = G.sk.matrix_world @ Vector((-.060, 0, .044)); w = ease(t / max(.3, tk - .12)); on = t < tk + .08; nyala('led_s', 1 if on else 0); G.lg.data.energy = .35 * on
        n.diam(t * .2); n.kepala(x=6); tunjuk_ke(n, 'r', T + Vector((-.012 - .07 * (1 - w), 0, .016)), (1, .10, -.16 - .25 * q), (0, -.25, -1), (-.3, -.8, -.9)); n.rileks('l'); r.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((.88 + .05 * e + a, 1.27 + .03 * e, 1.52 + b), (1.37, 2.0, 1.36))
    return u
def s01b():
    G = gudang(1.05); r = Rani((.66, 2.30, 0), .75); n = r.n; muka(n, 5, (-.25, -.95, .2), KN); G.lg.data.energy = 0; nyala('led_s', 0); G.sk.rotation_euler.y = -1.25; c = Cam(52)
    def u(t, d): q = ease((t - .9) / .7); n.diam(t * .3); n.kepala(x=4 - 6 * q, z=30 - 44 * q); ucap(n, 's01b', t, takut=.35, marah=.30 * (1 - q), kaget=.15 * q); r.akhir(t, .05); G.A.update(t); a, b = shake(t, .004); e = ease(t / d); c.at((.62 + .05 * e + a, .62 + .12 * e, 1.44 + b), (.66, 2.28, 1.24))
    return u
def lindungi(kuat=1.05):
    """Rani berdiri di depan Sari, menghadap tangga; Sari memegang lengannya."""
    G = gudang(kuat); r = Rani((-.10, 2.15, 0), pi - .12); s_ = Sari((.20, 1.66, 0), pi + .10); n, m = r.n, s_.n; light('AREA', (.5, 3.7, 2.1), 12, KN, .4, target=(0, 2.0, 1.2), gl=False); light('AREA', (-.9, 3.4, 1.9), 6, BR, .4, target=(0, 2.0, 1.2), gl=False)
    def f(t, kz=0):
        n.diam(t * .3); n.kepala(x=-9, z=kz); n.letak('r', (.30, 2.10, 1.04 + .008 * sin(t * 2.2)), (.80, .10, -.35), (.15, -1, .1), siku=(.7, -.3, -1)); n.rileks('r', .4); n.rileks('l'); m.diam(t * .3 + 1); m.putar('spine_03', 3 + 1.4 * sin(t * 15)); m.kepala(x=-7, z=5 * sin(t * 1.4)); m.rileks('l'); return cengkeram(m, 'r', n, 'r', (1, -.10, .35), .72, tl=('upperarm_', 'lowerarm_'), tebal=.079)
    return G, r, s_, n, m, f
def s02a():
    G, r, s_, n, m, f = lindungi(); c = Cam(38)
    def u(t, d): f(t, 6 * sin(t * 1.3)); ucap(n, 's02a', t, takut=.45, marah=.2); m.ekspresi(takut=.9, sedih=.3, kedip=kd(t, 4)); r.akhir(t); s_.akhir(t, .06); G.A.update(t); a, b = shake(t, .005); e = ease(t / d); c.at((.12 + a, 3.90 - .10 * e, 1.62 + b), (.07, 1.95, 1.17))
    return u
def s02b():
    G, r, s_, n, m, f = lindungi(); c = Cam(60)
    def u(t, d): f(t, -14); ucap(n, 's02b', t, takut=.5); m.ekspresi(takut=1, sedih=.4, kedip=kd(t, 4)); r.akhir(t); s_.akhir(t, .06); a, b = shake(t, .004); e = ease(t / d); c.at((.52 - .05 * e + a, 3.62 - .08 * e, 1.50 + b), (.14, 1.80, 1.27))
    return u
def surya_hp(lens, cam, tgt, x=20, senyum=1.0, gx=1.3):
    G = gudang(1.0); j_, n, tegak, h = surya(muka_=.6); H = Ponsel(CC('a1.png'), .9); n.kepala(x=x); P = hp_dada(n, .34, .33); g = light('AREA', tuple(P.translation + P.to_3x3() @ Vector((0, 0, .05))), gx, GC, .12, target=tuple(h), gl=False); c = Cam(lens)
    def u(t, d): tegak(t); q = ease((t - .7) / .7); n.kepala(x=x - (x - 6) * q, z=3 * sin(t * 1.1)); pegang_hp(n, H, P); n.rileks('l'); n.ekspresi(senyum=senyum, tertawa=.15, kedip=kd(t)); j_.ayun(0, t * .5); j_.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((h.x + cam[0] + a, h.y - cam[1] + .18 * e, h.z + cam[2] + b), (h.x, h.y, h.z + tgt))
    return u
def s02c(): return surya_hp(40, (.10, 2.75, -1.20), -.36)
def s03a():
    G, r, s_, n, m, f = lindungi(1.15); c = Cam(62); f(0); bpy.context.view_layer.update(); p0 = titik(m, 'hand_r', False).copy()
    def u(t, d): f(t); g = ease((t - .25) / .25); m.jari('r', 26 + 18 * g + 2 * sin(t * 16), 22 + 10 * g); n.ekspresi(takut=.5); m.ekspresi(takut=1); r.akhir(t); s_.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((p0.x + .55 + a, p0.y + .80 - .08 * e, p0.z + .16 + b), (p0.x, p0.y + .05, p0.z + .02))
    return u
def s03b(): return surya_hp(66, (-.16, 1.70, -.12), -.05, 24, .7, .75)
def pov_surya(img, k=.95, malam=False):
    """Dari mata Pak Surya: HP di genggamannya, di bawah sana tangga dan ruangan."""
    G = gudang(.9); j_, n, tegak, h = surya(); H = Ponsel(img, k); n.kepala(x=24); P = hp_dada(n, .42, .30, condong=.62); [o.__setattr__('hide_render', True) for o in list(j_.hd.children)]; sembunyi_muka(n); light('AREA', tuple(P.translation + Vector((-.35, -.10, .45))), 4.5, KN, .3, target=tuple(P.translation), gl=False); light('AREA', (0, 5.6, 4.8), 14, BR, .5, target=(0, 4.8, 1.4), gl=False); c = Cam(44)
    def f(t, d): tegak(t); n.kepala(x=24); pegang_hp(n, H, P); n.rileks('l'); di_layar(n, t, d, c, P, (.345, .31))
    return n, H, P, c, f
def s03c():
    n, H, P, c, f = pov_surya(CC('a2.png'))
    def u(t, d): f(t, d); n.ketik_hp('r', .35 + .22 * sin(t * 2.4)); kuat_layar(H.o, .95 * (.97 + .03 * sin(t * 21)))
    return u
def s04a():
    G = gudang(1.0); j_, n, tegak, h = surya(muka_=.6); H = Ponsel(CC('a1.png'), .9); n.kepala(x=20); P = hp_dada(n, .34, .33); g = light('AREA', tuple(P.translation + P.to_3x3() @ Vector((0, 0, .05))), 1.6, GC, .12, target=tuple(h), gl=False); th = max(.5, W('s04a', 'mati', 1.1)); c = Cam(56)
    def u(t, d): tegak(t); q = ease((t - th) / .5); on = t < th or .10 < t - th < .18; n.kepala(x=16 + 6 * q, z=3 * sin(t)); pegang_hp(n, H, P); n.rileks('l'); g.data.energy = .85 if on else .02; kuat_layar(H.o, .9 if on else .02); n.ekspresi(senyum=1 - .75 * q, kaget=.30 * q, kedip=kd(t)); j_.ayun(0, t * .5); j_.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((h.x + .20 + a, h.y - 1.95 + .16 * e, h.z - .22 + b), (h.x, h.y, h.z - .14))
    return u
def s04b():
    n, H, P, c, f = pov_surya(gbr_dua(CC('a2.png'), layar_hitam('a3.png'), 'a4.png')); th = max(.35, W('s04b', 'hitam', 1.1) - .15)
    def u(t, d): f(t, d); g = t - th; off = g > .34 or (g > 0 and int(g * 16) % 2 == 0); uv(H.o, .5 if off else 0, 1 if off else .5); kuat_layar(H.o, .02 if off else .95); n.ketik_hp('r', .30 + (.35 * max(0, sin((t - th - .8) * 7)) if t > th + .8 else 0))
    return u
def s04c():
    G = gelap(1.0); L2 = [(o, o.data.energy) for o in G.L]; nyala('bohlam_c', 1); em = [light('POINT', (0, 1.9, 1.95), 46, KN, .05), light('AREA', (1.15, .45, 2.2), 10, BR, 1.0, target=(-.2, 2.1, .9), gl=False), light('AREA', (0, 5.0, 4.6), 16, KN, .5, target=(0, 5.6, 2.2), gl=False)]; em[0].visible_glossy = False; L1 = [(o, o.data.energy) for o in em]; G.bh.data.materials.clear(); G.bh.data.materials.append(mat('bohlam_x', (1, .8, .5), .3, emit=KN, power=20, fog=False)); r = Rani((.02, 2.35, 0), pi - .05); s_ = Sari((.42, 1.98, 0), pi + .10); n, m = r.n, s_.n; j_, v, tegak = surya_di('buka'); j_.q = 1; tm = max(.45, W('s04c', 'mati', .9)); c = Cam(25)
    def u(t, d):
        g = t - tm; k = 1 if g < 0 else .15 if g < .08 else .75 if g < .17 else 0; [o.data.__setattr__('energy', q * k) for o, q in L1]; nyala('bohlam_x', k); [o.data.__setattr__('energy', q * (.20 + .80 * (1 - k))) for o, q in L2]; tegak(t); v.kepala(x=6); j_.ayun(0, t * .5); j_.akhir(t); h = ease((g - .05) / .3); n.diam(t * .3); m.diam(t * .3 + 1); n.r.location.y = 2.35 - .10 * h; n.putar('spine_02', -5 * h); n.kepala(x=-8 - 6 * h, z=18 * h); m.kepala(x=-6 + 14 * h, z=-10 * h); n.rileks('l'); n.rileks('r'); dada(m, t); r.akhir(t, .05); s_.akhir(t, .05); a, b = shake(t, .005); e = ease(t / d); c.at((-.95 + .08 * e + a, .30 + .08 * e, .62 + b), (.13, 3.6, 1.52))
    return u
def surya_gelap(s, lens, cam, tz, dingin):
    G = gelap(.8, 1.7); j_, n, tegak, h = surya(muka_=2.7, terang=.8, malam=True); c = Cam(lens)
    def u(t, d): tegak(t); q = 1 if dingin else ease((t - 1.0) / 1.0); n.kepala(x=12 - 3 * q, y=(4 if not dingin else -5) * ease((t - .4) / .9), z=8 * sin(t * 1.2) * (1 if not dingin else .3)); [n.rileks(k) for k in 'lr']; ucap_tokoh(n, 'PAK SURYA', s, t, senyum=.55 * (1 - q), marah=.42 * q); j_.ayun(0, t * .5); j_.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((h.x + cam[0] + a, h.y - cam[1] + .16 * e, h.z + cam[2] + b), (h.x, h.y, h.z + tz))
    return u
def s05a(): return surya_gelap('s05a', 52, (.10, 1.95, -.22), -.10, False)
def s05b(): return surya_gelap('s05b', 78, (-.12, 1.55, -.05), .02, True)
def s06a():
    G = gelap(1.1); r = Rani((.02, 2.00, 0), .10); n = r.n; muka(n, 5, (-.4, -.9, .2), BD); c = Cam(60)
    def u(t, d): q = ease((t - .35) / .5); n.diam(t * .3); n.kepala(x=16 - 14 * q, z=-10 + 6 * q); [n.rileks(k) for k in 'lr']; ucap(n, 's06a', t, takut=.45, kaget=.40 * q); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.10 + a, .74 + .10 * e, 1.42 + b), (.02, 2.0, 1.31))
    return u
def s06b():
    G = gelap(1.1); r = Rani((-.05, 2.00, 0), -.75); n = r.n; muka(n, 9, (.35, -.9, .25), BD); muka(n, 7, (-.8, .3, .3), BR); c = Cam(66); tp = .45
    def u(t, d): q = ease((t - tp + .1) / .6); n.diam(t * .3); n.kepala(x=6 - 15 * q, z=16 - 14 * q); lirik(n, -.0022 * q, .0022 * q); ucap(n, 's06b', t, takut=.30, marah=.22 * q, kaget=.15 * q); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); h = titik(n, 'head', False); c.at((.62 + a, .86 + .10 * e, 1.40 + b), (-.08, 1.97, 1.325))
    return u
def s06c():
    G = gelap(1.0); light('AREA', (-.75, .75, 1.75), 13, BD, .3, target=(-1.4, .15, 2.15), gl=False); c = Cam(46)
    def u(t, d): a, b = shake(t, .003); e = ease(t / d); c.at((-.66 - .16 * e + a, 1.02 - .20 * e, 1.40 + .10 * e + b), (-1.38, .17, 2.13))
    return u
def turun(j_, n, t, y0, v=.40):
    """Menuruni tangga menghadap ruangan, tangan kiri meraba tembok."""
    y = y0 - v * t; n.r.location.x = .02 + .015 * sin(t * 2); n.r.location.y = y; n.langkah(v * t * 1.1, 0, .25); z = tinggi_anak(y + .02); n.r.location.z += z; n.kepala(x=10, z=12 * sin(t * 1.1)); S = n.S; g = .10 * sin(t * 3.2); n.letak('l', (.480, y - .34 + g * .5, z + 1.18 * S + .05 * sin(t * 2.6)), (-.05, -1, .30), (1, 0, 0), siku=(.4, .4, -1)); n.rileks('l', .35); n.rileks('r'); j_.ayun(v * t, t); j_.akhir(t); return y, z
def s07a():
    G = gelap(1.05, 2.2); j_, n, _ = surya_di('buka'); j_.q = 1; [light('AREA', (q * .40, 6.9, 4.6), 14, BD, .3, target=(q * .1, 5.4, 2.8), gl=False) for q in (-1, 1)]; light('AREA', (.1, 3.0, 1.2), 34, BD, .4, target=(0, 5.6, 2.9), gl=False); c = Cam(25)
    def u(t, d): turun(j_, n, t, 6.35, .30); G.A.update(t); a, b = shake(t, .005); e = ease(t / d); c.at((-.26 + a, 3.30 + .06 * e, .82 + b), (.03, 5.6, 2.98))
    return u
RN, SN = (-1.20, 1.80), (-1.22, 1.32)      # Rani dan Sari menempel di dinding seberang, menghadap +X
def dinding_berdua(kuat=1.1, muka_=5):
    G = gelap(kuat); r = Rani((*RN, 0), pi / 2); s_ = Sari((*SN, 0), pi / 2); n, m = r.n, s_.n; light('AREA', (.10, .75, 1.75), muka_ * 1.8, BD, .5, target=(-1.15, 1.6, 1.15), gl=False); return G, r, s_, n, m
def s07b():
    G, r, s_, n, m = dinding_berdua(); c = Cam(36)
    def u(t, d):
        j = .30 * ease(t / 1.1)
        for x, p in ((n, RN), (m, SN)): x.r.location.x = p[0] + .30 - j; x.langkah(-j, 0, .2) if j < .295 else (x.diam(t * .3), x.r.location.__setattr__('z', x.z))
        w = ease((t - .9) / .4); n.putar('spine_02', -3 * w); n.kepala(x=0, z=24 + 6 * sin(t * 1.4)); m.kepala(x=6, z=20); n.rileks('l'); m.rileks('r'); cengkeram(m, 'l', n, 'r', (.5, -.75, 0), .35); ucap(n, 's07b', t, takut=.6); m.ekspresi(takut=1, sedih=.3, kedip=kd(t, 4)); r.akhir(t); s_.akhir(t, .06); G.A.update(t); a, b = shake(t, .005); e = ease(t / d); c.at((.72 - .08 * e + a, .92 + .08 * e, 1.40 + b), (-1.12, 1.62, 1.13))
    return u
def s08a():
    G, r, s_, n, m = dinding_berdua(1.05, 4); c = Cam(98); muka(n, 2.5, (.7, -.35, .15), BD, .3)
    def u(t, d): n.diam(t * .2); q = sin(t * 2.5); n.kepala(x=0, z=9 * q); lirik(n, -.0026 * sin(t * 2.5 + .35)); n.ekspresi(takut=.75, kaget=.25, kedip=1 if 1.25 < t < 1.36 else 0); m.diam(t * .3); s_.akhir(t); r.akhir(t); h = titik(n, 'head', False); a, b = shake(t, .0025); e = ease(t / d); c.at((.14 - .08 * e + a, 1.50, h.z + .08 + b), (h.x + .03, h.y - .01, h.z + .055))
    return u
def s08b():
    G, r, s_, n, m = dinding_berdua(1.05, 4.5); H = Ponsel(kontak('b0.png', 'HP', (52, 180, 84)), .8); g = light('AREA', (0, 0, 0), .5, PT, .10, gl=False); c = Cam(45)
    def u(t, d):
        q = ease((t - .15) / .7); n.diam(t * .2); n.kepala(x=6 + 14 * q, z=0); A = hp_dada(n, .16, .62, condong=.2); D = hp_dada(n, .30, .30); P = antara_m(A, D, q); pegang_hp(n, H, P); w = ease((t - 1.05) / .5); R3 = P.to_3x3(); Z, Y, X = R3 @ Vector((0, 0, 1)), R3 @ Vector((0, 1, 0)), R3 @ Vector((1, 0, 0)); n.rileks('l'); b0 = n.ambil('l'); l = arah(n, (1, 0, 0)); n.letak('l', P.translation + Z * .058 + Y * .035 + l * .012, -l + Y * .25, -Z, siku=arah(n, (.8, .1, -.9))); n.jari('l', 16, 10); n.pasang_pose('l', b0, n.ambil('l'), w)
        g.location = P.translation + Z * .03; g.rotation_euler = (titik(n, 'head', False) - g.location).to_track_quat('-Z', 'Y').to_euler(); g.data.energy = (1.5 - 1.15 * w) * q; kuat_layar(H.o, .8 * q); ucap(n, 's08b', t, takut=.5, kaget=.2 * (1 - w)); r.akhir(t); m.diam(t * .3); m.kepala(x=14, z=36); m.rileks('l'); m.rileks('r'); m.ekspresi(takut=.9, kedip=kd(t, 4)); s_.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.06 - .06 * e + a, 1.02 + .06 * e, 1.62 + b), (-1.02, 1.72, 1.14))
    return u
def s09a():
    G = gelap(.9); r = Rani((*RN, 0), pi / 2); n = r.n; H = Ponsel(gbr_dua(kontak('b1.png', 'telepon', (52, 180, 84)), kontak('b2.png', 'memanggil...', (214, 48, 44)), 'b3.png'), .8); n.kepala(x=20); P = hp_dada(n, .40, .22, condong=.62); sembunyi_muka(n); light('AREA', tuple(P.translation + Vector((.1, -.5, .5))), 3.2, BD, .3, target=tuple(P.translation), gl=False); c = Cam(44); tk = max(.55, W('s09a', 'kutelepon', .1) + .55)
    def u(t, d): n.diam(t * .2); n.kepala(x=20); pegang_hp(n, H, P); n.rileks('l'); q = ease((t - tk + .35) / .3) * (1 - ease((t - tk - .25) / .4)); n.ketik_hp('r', .55 - .50 * q); on = t > tk; uv(H.o, .5 if on else 0, 1 if on else .5); r.akhir(t); di_layar(n, t, d, c, P, (.36, .315))
    return u
def kantong_surya(x, y, rz, face=1.0):
    j_ = P3.Surya((x, y, 0), rz, mode='buka'); n = j_.n; n.r.location.z = n.z; j_.q = 1; l, atur, e = P5.kantong(j_); return j_, n, l, atur, e
def s09b():
    G = gelap(.8); j_, n, l, atur, e = kantong_surya(.28, 1.95, MK + .35); [o.__setattr__('visible_glossy', False) for o in n.o.values()]; light('AREA', (-.6, .6, 1.7), 7, BD, .5, target=(.2, 1.9, 1.0), gl=False); bpy.context.view_layer.update(); P = e.matrix_world.translation.copy(); f = (e.matrix_world.to_3x3() @ Vector((0, -1, 0))).normalized(); s_ = f.cross(Vector((0, 0, 1))); tn = max(.12, W('s09b', 'nyala', .5) - .05); c = Cam(40); atur(0)
    def u(t, d): n.diam(t * .1); n.r.location.z = n.z; n.rileks('l'); n.rileks('r'); j_.ayun(0, t * .4); j_.akhir(t); g = 0 if t < tn else 1 if (t - tn) % 1.3 < .85 else .45; atur(g); a, b = shake(t, .003); k = ease(t / d); q = P + f * (1.02 - .16 * k) + s_ * (.22 + a) + Vector((0, 0, .14 + b)); c.at(tuple(q), tuple(P + Vector((0, 0, .03))))
    return u
def s10a():
    G = gelap(1.0); j_, n, l, atur, e = kantong_surya(.56, 1.42, MK - .06); f = arah(n, (0, -1, 0)); lh = arah(n, (1, 0, 0)); g = light('AREA', (0, 0, 0), 4.2, PT, .15, gl=False); light('AREA', (-.7, .7, 1.9), 9, BD, .5, target=(.5, 1.9, 1.2), gl=False); light('AREA', (1.2, 2.6, 2.1), 9, BD, .4, target=(.6, 1.9, 1.5), gl=False); c = Cam(27)
    def u(t, d):
        j = .05 * t; n.r.location.x = .56 - j; n.diam(t * .1); bungkuk(n); n.kepala(x=-20, z=9 * sin(t * 1.3)); bpy.context.view_layer.update(); q = ease((t - .1) / .9)
        for k, s in (('l', 1), ('r', -1)): b0 = n.ambil(k); p = titik(n, 'upperarm_' + k, False); w = sin(t * 2.1 + s); n.letak(k, p + f * (.50 + .05 * w) + lh * s * (.02 + .05 * w) + Vector((0, 0, -.13 + .04 * sin(t * 1.7 + 2 * s))), f + Vector((0, 0, .30)), Vector((0, 0, -1)) + f * .35, siku=lh * s * .8 + Vector((0, 0, -.8))); n.jari(k, 13 + 7 * sin(t * 3 + s), 12); n.pasang_pose(k, b0, n.ambil(k), .35 + .65 * q)
        n.ekspresi(senyum=1, tertawa=.32, kedip=0); j_.ayun(j, t); j_.akhir(t); k_ = 1 if t % 1.3 < .85 else .62; atur(k_); h = titik(n, 'head', False); g.location = h + f * .50 + Vector((0, 0, -.42)); g.rotation_euler = (h - g.location).to_track_quat('-Z', 'Y').to_euler(); g.data.energy = 2.5 * k_; a, b = shake(t, .006); e_ = ease(t / d); c.at((-1.30 + a, 1.62, 1.44 + b), (.40, 1.46, 1.46 + .03 * e_))
    return u
def s11a():
    G, r, s_, n, m = dinding_berdua(1.0, 3.5); m.r.rotation_euler.z = pi / 2; n.r.location.y = 1.74; n.r.rotation_euler.z = .22; m.r.location.y = 1.30; light('AREA', (-.35, 1.0, 1.75), 2.2, PT, .3, target=(-1.18, 1.45, 1.35), gl=False); c = Cam(62)
    def u(t, d): n.diam(t * .2); q = ease((t + .15) / .4); n.putar('spine_01', 5 * q); n.putar('spine_02', 6 * q); n.kepala(x=5, z=0, y=0); m.diam(t * .3); m.kepala(x=4, z=-6 * ease((t - .9) / .4)); lh = arah(n, (1, 0, 0)); bpy.context.view_layer.update(); p = titik(m, 'upperarm_l', False); n.letak('l', p + Vector((.055, .01, .045)), (-.2, -1, -.1), (-.8, 0, -.6), siku=(.8, .4, -.8)); n.jari('l', 22, 14); n.rileks('r'); [m.rileks(k) for k in 'lr']; ucap(n, 's11a', t, takut=.45, marah=.1); m.ekspresi(takut=1, kaget=.3 * ease((t - .5) / .3), kedip=kd(t, 4)); r.akhir(t); s_.akhir(t); h, g = titik(n, 'head', False), titik(m, 'head', False); a, b = shake(t, .003); e = ease(t / d); c.at((-.02 - .06 * e + a, 1.42, 1.44 + b), (-1.18, (h.y + g.y) / 2, (h.z + g.z) / 2 + .055))
    return u
def s11b():
    G = gelap(1.35, 2.4); V4.bibir_tangga(); r = Rani((0, 4.3, 0), pi); s_ = Sari((0, 3.6, 0), pi); n, m = r.n, s_.n; light('AREA', (.2, 3.4, 3.0), 16, BD, .5, target=(0, 5.2, 2.0), gl=False); c = Cam(27); yR = lambda t: 5.05 + .50 * t
    def u(t, d):
        y = yR(t); ys = y - .62
        for x, yy, ph, k in ((n, y, 0, 1), (m, ys, .35, 1.05)): gerak(x, 'run-stealth', t * 1.0, mulai=ph, cepat=.80 * k); x.r.rotation_euler.z = pi; x.r.location.x = -.06 if x is n else .02; x.r.location.y = yy; x.r.location.z += tinggi_anak(yy + .05)
        bpy.context.view_layer.update(); z = tinggi_anak(ys); p = Vector((.17, y - .24, z + 1.285 + .015 * sin(t * 9))); n.letak('r', p + Vector((0, .012, .013)), (.1, -1, -.25), (0, -.1, -1), siku=(.8, -.1, -.5)); n.jari('r', 36, 26); m.letak('r', p + Vector((0, -.012, -.015)), (-.1, 1, .25), (0, 0, 1), siku=(.8, -.2, -.8)); m.jari('r', 34, 26); n.kepala(x=-4, z=-20 * ease((t - 1.0) / .4) * (1 - ease((t - 1.9) / .4))); m.kepala(x=-8); n.ekspresi(takut=.8); m.ekspresi(takut=.9); r.akhir(t, .35); s_.akhir(t, .35); G.A.update(t); a, b = shake(t, .010); cy = ys - 1.42; c.at((-.24 + a, cy, min(z + 1.72, 1.62 + max(0, cy - 2.85)) + b), (.02, y - .2, tinggi_anak(y) + .72))
    return u
# ---------- shot: ruang tengah
GR = lambda R: R.gr.matrix_world @ Vector((-.050, .06, .013))
def tangan_daun(n, k, rr, a_, z, jauh=.016):
    """Telapak menempel di muka luar daun pintu kecil, rr meter dari engsel, saat terbuka a_ radian."""
    p = Vector((2.972 - rr * sin(a_), 9.545 - rr * cos(a_), z)); N = Vector((-cos(a_), sin(a_), 0)); s = 1 if k == 'l' else -1; n.letak(k, p + N * jauh, (0, 0, 1), -N, siku=(-.5, s * .8, -.9)); n.rileks(k, .3)
def s12a():
    R = ruang_g(1.25); R.kunci(0); r = Rani((2.30, 9.42, 0), pi / 2); s_ = Sari((2.26, 8.96, 0), pi / 2); n, m = r.n, s_.n; light('AREA', (1.0, 7.9, 2.0), 15, KN, .6, target=(2.7, 9.2, .8), gl=False); light('AREA', (1.6, 10.6, 1.6), 5, BR, .5, target=(2.5, 9.2, .9), gl=False); tb = max(.75, W('s12a', 'kubanting', 1.2)); c = Cam(33)
    def u(t, d):
        q = ease((t - tb + .50) / .50); a_ = .92 * (1 - q); R.kecil(a_); h = max(0, 1 - (t - tb) * 5) * (t > tb)
        for x, y, rr, ph in ((n, 9.40, (.10, .30), 0), (m, 8.90, (.44, .56), .4)): gerak(x, 'push', t * .8, mulai=ph); x.r.rotation_euler.z = pi / 2; x.r.location.x, x.r.location.y = 2.42 - (.30 if x is n else .52) * sin(a_) - .03 * (x is m), y; bpy.context.view_layer.update(); [tangan_daun(x, k, w, a_, .98 if x is n else .90) for k, w in zip('lr', rr)]; x.kepala(x=12)
        n.ekspresi(takut=.6, marah=.4); m.ekspresi(takut=.9); r.akhir(t, .25); s_.akhir(t, .25); a, b = shake(t, .006 + .018 * h); e = ease(t / d); c.at((.62 + .10 * e + a, 7.75 + .08 * e, 1.34 + b), (2.52, 9.15, .92))
    return u
def rani_grendel(lens, cam, tgt, aksi, kuat=1.1):
    R = ruang_g(kuat); r = Rani((0, 0, 0)); n = r.n; berlutut(n, 2.36, 9.12, pi / 2 + .1, 10); light('AREA', (2.2, 8.4, 1.5), 8, KN, .3, target=(2.95, 9.1, .93), gl=False); light('AREA', (2.0, 9.6, 1.3), 3, BR, .3, target=(2.95, 9.1, .93), gl=False); tl = TL('r'); c = Cam(lens)
    def u(t, d): berlutut(n, 2.36, 9.12, pi / 2 + .1, 10); n.kepala(x=16, z=-8); aksi(R, n, tl, t, d); n.rileks('l'); r.akhir(t, .05); a, b = shake(t, .003); e = ease(t / d); c.at((cam[0] + .05 * e + a, cam[1] + .04 * e, cam[2] + b), tgt)
    return u
def s12b():
    tg = max(.35, W('s12b', 'kugerendel', .1) + .30)
    def aksi(R, n, tl, t, d): q = ease((t - tg) / .45); R.kunci(q); bpy.context.view_layer.update(); n.pegang('r', tl, bk(0, (-1, 0, .25), (0, 0, 1), GR(R)), 'kunci', siku=(-.3, -.9, -.8)); n.ekspresi(takut=.5, marah=.2)
    return rani_grendel(41, (2.32, 8.50, 1.24), (2.95, 9.12, .93), aksi)
def s12c():
    R = ruang_g(1.2); r = Rani((2.30, 9.12, 0), pi / 2 + .1); n = r.n; muka(n, 7, (-.5, -.75, .25), KN); light('AREA', (1.0, 7.8, 2.1), 9, KN, .6, target=(2.3, 9.1, 1.0), gl=False); c = Cam(43)
    def u(t, d): j = min(.34 * max(0, t - .1), .42); w = ease((t - 1.0) / .7); n.r.location.x = 2.30 - j; n.r.rotation_euler.z = pi / 2 + .1 - .75 * w; n.langkah(-j, 0, .2) if 0 < j < .42 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); n.putar('spine_03', -3 * max(0, sin(t * 5))); n.kepala(x=8 - 6 * w, z=0); [n.rileks(k) for k in 'lr']; ucap(n, 's12c', t, takut=.3, marah=.25, senyum=.12 * w); r.akhir(t, .05); a, b = shake(t, .005); e = ease(t / d); c.at((1.55 + .05 * e + a, 7.55 + .10 * e, 1.40 + b), (2.02, 9.1, 1.20))
    return u
def paha(n, k):
    """Tangan bebas rileks di atas paha (duduk pose.py: pahanya lebih tebal daripada duduk lama)."""
    bpy.context.view_layer.update(); q = 1 if k == 'l' else -1; p = titik(n, 'calf_' + k, False).lerp(titik(n, 'thigh_' + k, False), .40) + Vector((0, 0, .128)); n.letak(k, p, arah(n, (-.25 * q, -1, -.10)), (0, 0, -1), siku=arah(n, (.9 * q, .3, -.4))); n.rileks(k, .6)
XR, XS = -.50, -.02      # Rani, Sari di sofa; kucing di sebelah Sari
KC = (.52, 8.42, .455)
def sofa(kuat=1.1, rani=True, pegang_=False):
    R = ruang_g(kuat); k = Kucing(KC, .5); k.e['tempel'] = 1; s_ = Sari((0, 0, 0)); r = Rani((0, 0, 0)) if rani else None; light('AREA', (-.9, 6.5, 1.9), 13, KN, .6, target=(-.2, 8.4, .8), gl=False)
    def f(t, lemas=0):
        k.e.scale = (1.12, 1.12, 1.12 * (1 + .028 * sin(t * 2.2)))
        for x, X, ph in ((r and r.n, XR, 0), (s_.n, XS, 1.3)):
            if x: duduk_di(x, 'sitting-idle', t, X, 8.44, .468, 0, mulai=ph); bpy.context.view_layer.update(); [paha(x, h) for h in 'lr']
    return R, k, r, s_, f
def s13a():
    R, k, _, s_, f = sofa(1.2, False); m = s_.n; r = Rani((1.22, 7.55, 0), -.45); n = r.n; r.hpt('r'); muka(n, 3.5, (-.6, -.75, .2), KN); light('AREA', (1.9, 5.4, 2.2), 14, KN, .8, target=(1.0, 7.8, 1.0), gl=False); c = Cam(31)
    def u(t, d): f(t); m.kepala(x=16 + 3 * sin(t * 1.3), y=12, z=8); m.ekspresi(sedih=.5, takut=.3, kedip=kd(t, 4)); s_.akhir(t); n.diam(t * .3); n.r.rotation_euler.z = -.45 + .10 * sin(t * .9); n.kepala(x=4, z=-8 + 8 * sin(t * 1.2)); n.rileks('l'); ucap(n, 's13a', t, takut=.45); r.akhir(t, .03); a, b = shake(t, .005); e = ease(t / d); c.at((.25 + .08 * e + a, 4.70 + .12 * e, 1.50 + b), (.58, 8.0, 1.02))
    return u
def s13b():
    R, k, _, s_, f = sofa(1.1, False); m = s_.n; f(0); m.kepala(x=8); muka(m, 5, (-.35, -.85, .25), KN); c = Cam(62)
    def u(t, d): f(t); q = ease((t - .5) / .5); m.kepala(x=12 - 10 * q, y=8 - 4 * q, z=26 * q); ucap_tokoh(m, 'SARI', 's13b', t, sedih=.60, takut=.25); s_.akhir(t); h = titik(m, 'head', False); a, b = shake(t, .004); e = ease(t / d); c.at((h.x + .30 + a, h.y - 1.42 + .10 * e, h.z + .10 + b), (h.x, h.y, h.z + .02))
    return u
def s14a():
    R, k, r, s_, f = sofa(1.25); n, m = r.n, s_.n; light('AREA', (-1.2, 10.4, 2.3), 13, KN, .6, target=(-.2, 8.7, 1.1), gl=False); light('AREA', (1.5, 8.2, 2.0), 9, KN, .5, target=(2.9, 9.2, .7), gl=False); c = Cam(27)
    def u(t, d): f(t); q = ease((t - .3) / .7); n.kepala(x=4, z=30 + 34 * q); m.kepala(x=4, z=46 + 14 * q + 4 * sin(t * 1.4)); n.ekspresi(takut=.4); m.ekspresi(takut=.5); r.akhir(t); s_.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((-2.45 + .18 * e + a, 10.55 - .08 * e, 1.92 + b), (.50, 8.92, .82))
    return u
def s14b():
    R, k, r, s_, f = sofa(1.15); light('AREA', (.0, 7.2, 1.8), 6, KN, .4, target=(.5, 8.4, .5), gl=False); c = Cam(42)
    def u(t, d): f(t); r.n.kepala(x=6, z=30); s_.n.kepala(x=8, z=24); r.akhir(t); s_.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.66 + a, 7.34 + .12 * e, 1.32 - .05 * e + b), (.42, 8.42, .56))
    return u
def pov_sofa(img, jauh, k=.95):
    R, kc, r, s_, f = sofa(1.0); n = r.n; f(0); n.kepala(x=22); H = Ponsel(img, k); P = hp_dada(n, .40, .22, condong=.62); sembunyi_muka(n); light('AREA', tuple(P.translation + Vector((-.3, -.3, .5))), 4, KN, .3, target=tuple(P.translation), gl=False); c = Cam(44)
    def g(t, d): f(t); n.kepala(x=22); pegang_hp(n, H, P); s_.n.kepala(x=10); s_.akhir(t); r.akhir(t); di_layar(n, t, d, c, P, jauh)
    return n, H, P, c, g
def s15a():
    n, H, P, c, g = pov_sofa(gbr_dua(layar_hitam('c0.png'), gbr_cctv('bawah_kosong', 'c1.png', '00.20', 'CAM 4'), 'c2.png'), (.335, .30)); tn = max(.4, W('s15a', 'nyala', .7) - .02)
    def u(t, d): g(t, d); w = t - tn; on = w > 0 and not (.10 < w < .18); uv(H.o, .5 if on else 0, 1 if on else .5); kuat_layar(H.o, .95 * (1.4 if 0 < w < .1 else 1) if on else .02)
    return u
def s15b():
    n, H, P, c, g = pov_sofa(gbr_cctv('bawah_kosong', 'c1.png', '00.20', 'CAM 4'), (.29, .245))
    def u(t, d): g(t, d); n.ketik_hp('r', .30 + .30 * max(0, sin(t * 3.4))); kuat_layar(H.o, .95 * (.96 + .04 * sin(t * 23)))
    return u
def s15c():
    R, k, r, s_, f = sofa(.95); n, m = r.n, s_.n; f(0); n.kepala(x=18); H = Ponsel(gbr_cctv('bawah_kosong', 'c1.png', '00.20', 'CAM 4'), .8); P = hp_dada(n, .30, .30); g = light('AREA', tuple(P.translation + Vector((.10, .02, .06))), 1.5, GC, .14, target=(-.27, 8.45, 1.22), gl=False); c = Cam(43)
    def u(t, d): f(t); q = ease((t - .25) / .6); n.kepala(x=18 - 14 * q, z=48 * q); m.kepala(x=16 - 12 * q, z=-48 * q); pegang_hp(n, H, P); g.data.energy = 1.4 * (.95 + .05 * sin(t * 21)); ucap(n, 's15c', t, takut=.55, kaget=.25 * q); m.ekspresi(takut=.8, kaget=.3 * q, kedip=kd(t, 4)); r.akhir(t); s_.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((-.24 + a, 6.62 + .12 * e, 1.28 + b), (-.26, 8.45, 1.06))
    return u
def s16a():
    G = cctv_bawah(); c = Cam(24); G.sk.rotation_euler.y = 0
    def u(t, d): G.A.update(t); G.bh.location.x = .03 * sin(t * 1.8); e = ease(t / d); c.at((-1.12 + .18 * e, .34, 2.08 - .04 * e), (.10 + .10 * e, 3.6, .88))
    return u
def s16b():
    G = cctv_bawah(); light('AREA', (0, 5.2, 4.6), 45, (1, 1, 1), .5, target=(0, 7.6, 3.2), gl=False); balok([(0, 7.698, 3.23, .70, .006, 1.62)], mat('ambang_t', (.9, .9, .9), .9, emit=(1, 1, 1), power=1.5, fog=False), None, 'terang_p'); c = Cam(36)
    def u(t, d): G.p.rotation_euler.z = 1.25 + .48 * ease(t / 1.6) + .03 * sin(t * 1.7); G.A.update(t); e = ease(t / d); c.at((.30 - .06 * e, .55 + .35 * e, .95), (-.04, 5.8, 2.12))
    return u
def s17a():
    K = kamar(.8, pintu=0, jam='00.19'); R = ruang_g(1.25); a0, a1 = (1.02, 7.62), (2.02, 9.00); dr = Vector(a1) - Vector(a0); r = Rani((*a0, 0), 0); n = r.n; light('AREA', (1.2, 10.2, 2.1), 27, KN, .6, target=(1.8, 8.6, 1.0), gl=False); light('AREA', (2.2, 7.4, 1.8), 6, BR, .5, target=(1.6, 8.4, 1.1), gl=False); c = Cam(36)
    def u(t, d): q = jalan(n, 'walk-cautious', a0, a1, t, detik=max(1.6, d - .15)); n.kepala(x=8, z=8 * sin(t * 1.3)); ucap(n, 's17a', t, takut=.6); r.akhir(t, .05); a, b = shake(t, .006); e = ease(t / d); p = n.r.location; c.at((1.30 + .10 * e + a, 11.05, 1.36 + b), (p.x + .22, p.y, 1.06))
    return u
def s17b():
    def aksi(R, n, tl, t, d): R.kunci(1); bpy.context.view_layer.update(); K_ = GR(R); q = ease((t + .30) / .6); n.rileks('r'); b0 = n.ambil('r'); tunjuk_ke(n, 'r', K_ + Vector((-.020 - .05 * (1 - q), -.002, .004 + .003 * max(0, sin(t * 7)) * q)), (1, .25, -.10), (0, -.2, -1), (-.3, -.9, -.8)); n.ekspresi(takut=.5)
    return rani_grendel(50, (2.30, 8.46, 1.20), (2.94, 9.05, .93), aksi)
def s17c():
    R = ruang_g(1.15); r = Rani((0, 0, 0)); n = r.n; berlutut(n, 2.36, 9.12, pi / 2 + .1, 6); muka(n, 5.5, (.30, -.75, .12), KN); light('AREA', (2.0, 9.9, 1.4), 4, BR, .3, target=(2.4, 9.1, .9), gl=False); c = Cam(48); ts = W('s17c', 'saya', .2)
    def u(t, d): q = ease((t - ts - .1) / .25); berlutut(n, 2.36 - .05 * q, 9.12, pi / 2 + .1, 8 - 10 * q); n.kepala(x=2 - 5 * q, z=-6); [n.rileks(k) for k in 'lr']; n.ekspresi(takut=.45 + .5 * q, kaget=.55 * q, kedip=0 if q > 0 else kd(t)); r.akhir(t, .02); h = titik(n, 'head', False); a, b = shake(t, .003); e = ease(t / d); c.at((h.x + .40 + a, h.y - .90 + .06 * e, h.z - .02 + b), (h.x + .03, h.y, h.z + .02))
    return u
def s18a():
    R = ruang_g(1.2); r = Rani((1.95, 9.00, 0), .55); n = r.n; muka(n, 6, (.1, -.95, -.05), KN); light('AREA', (.9, 7.5, 2.0), 10, KN, .6, target=(1.9, 9.0, 1.1), gl=False); c = Cam(37); ti = W('s18a', 'ingat', 2.4)
    def u(t, d): q = ease((t - ti + .15) / .22); f_ = ease((t - .25) / .9) * (1 - q); n.diam(t * .3 * (1 - q)); n.putar('spine_03', -5 * sin(min(pi, max(0, t - .1) * 2.6)) + 3 * f_ - 2 * q); n.putar('spine_02', 4 * f_); n.kepala(x=-4 + 16 * f_ - 2 * q, z=6 * (1 - q)); [n.rileks(k, 1 - .4 * q) for k in 'lr']; ucap(n, 's18a', t, takut=.15 + .65 * q, kaget=.5 * q, senyum=.12 * f_); r.akhir(t, .03 * (1 - q)); a, b = shake(t, .004); e = ease(t / d); c.at((2.05 + .05 * e + a, 7.10 + .12 * e, .62 + b), (1.93, 9.0, 1.14))
    return u
def jam_dinding(jam):
    """Jam digital merah di dinding kanan ruang tengah."""
    e = empty('jam_d', (2.985, 11.05, 1.62)); balok([(0, 0, 0, .030, .46, .19)], mat('jam_b', (.012, .012, .014), .4, coat=.4), e, 'jam_k', .006); m = mat('jam_m', (0, 0, 0), .5, emit=(1, .10, .05), power=5, fog=False); return teks(jam, .155, m, e, (-.019, 0, -.002), (pi / 2, 0, -pi / 2)), e
def s18b():
    R = ruang_g(1.1); o, e_ = jam_dinding('00.20'); r = Rani((1.62, 11.05, 0), pi / 2); n = r.n; H = Ponsel(layar_jam('d0.png', '00.21'), .95); n.kepala(x=12); P = hp_dada(n, .42, .16, condong=.18); sembunyi_muka(n); light('AREA', tuple(P.translation + Vector((-.3, -.5, .5))), 4, KN, .3, target=tuple(P.translation), gl=False); light('AREA', (2.2, 10.4, 2.2), 6, KN, .4, target=(3.0, 11.05, 1.6), gl=False); c = Cam(37); p = P.translation; e_.location.z = p.z + .19; e_.scale = (1, .80, .80)
    def u(t, d): n.diam(t * .3); n.kepala(x=12); Q = P.copy(); Q.translation = p + Vector((0, .0016 * sin(t * 31), .0014 * sin(t * 27))); pegang_hp(n, H, Q); n.rileks('l'); r.akhir(t); a, b = shake(t, .0025); e = ease(t / d); c.at((p.x - .40 + .04 * e, p.y + a, p.z + .075 + b), (p.x, p.y, p.z + .040))
    return u
def s19a():
    K = kamar(.8, pintu=0, jam='00.20'); R = ruang_g(1.25); r = Rani((1.95, 9.52, 0), pi / 2); s_ = Sari((2.3, 9.05, 0), pi / 2); n, m = r.n, s_.n; light('AREA', (1.0, 7.4, 2.2), 17, KN, .7, target=(2.0, 9.2, 1.0), gl=False); light('AREA', (1.6, 11.3, 2.0), 24, KN, .6, target=(1.9, 9.3, 1.1), gl=False); c = Cam(25)
    def u(t, d):
        for x, x0, y in ((n, 1.86, 9.50), (m, 2.34, 9.02)): jalan(x, 'walk-backwards', (x0, y), (x0 - .75, y), t, mundur=1, cepat=.75, mulai=0 if x is n else .4)
        bpy.context.view_layer.update(); n.kepala(x=8, z=6); m.kepala(x=6, z=10); dada(m, t); ucap(n, 's19a', t, takut=.75, kaget=.2); m.ekspresi(takut=1, sedih=.3, kedip=kd(t, 4)); r.akhir(t, .05); s_.akhir(t, .05); a, b = shake(t, .006); e = ease(t / d); c.at((2.14 - .06 * e + a, 11.72 - .06 * e, 1.50 + b), (2.12 - .10 * e, 9.25, 1.00))
    return u
def s19b():
    R = ruang_g(1.05); light('AREA', (2.1, 8.3, 1.5), 8, KN, .25, target=(2.95, 9.05, .93), gl=False); light('AREA', (2.2, 8.6, .5), 4, KN, .3, target=(2.8, 9.05, .05), gl=False); besi = mat('sekrup_m', (.55, .52, .46), .3, metal=.9); ht = mat('sekrup_a', (.02, .02, .02), .6); S = []
    for y, z in ((-.445, .960), (-.555, .960), (-.445, .900), (-.555, .900)): e = empty('sekrup', (2.972 - .0235, 9.545 + y, z)); e['tempel'] = 1; ball((0, 0, 0), 1, besi, e, 3).scale = (.0042, .0100, .0100); balok([(-.0040, 0, 0, .0016, .0165, .0026)], ht, e, 'alur'); tube([(0, 0, 0), (.026, 0, 0)], .0034, besi, e); S.append(e)
    [o.__setitem__('tempel', 1) for e in S for o in e.children]; w = S[1]; p0 = w.location.copy(); c = Cam(56)
    def u(t, d):
        t1 = max(1.2, d - 1.55); q = min(1, max(0, (t - .15) / (t1 - .15))); x = .0265 * q; a_ = -q * 2 * pi * 2.6; g = max(0, t - t1); T = math.sqrt(2 * (p0.z - .011) / 9.8); h = 0
        if g > 0: z = p0.z - 4.9 * g * g if g < T else .011 + max(0, .055 * sin(min(pi, (g - T) / .20 * pi))) * (g < T + .20); vx = .26 * min(g, T + .45); w.location = (p0.x - x - vx, p0.y - .10 * min(g, T + .45), z); w.rotation_euler = (a_, -min(g, T + .3) * 9, .6 * g)
        else: w.location = p0 - Vector((x, 0, 0)); w.rotation_euler = (a_, .10 * q, 0)
        k = ease((t - t1 - .05) / .45); a, b = shake(t, .002); e = ease(t / max(.1, t1)); c.d.lens = 56 + 40 * k; c.at((2.42 + .10 * e * (1 - k) - .10 * k + a, 8.66 - .06 * k, .98 - .10 * k + b), (2.945 - .16 * k, 9.03 - .03 * k, .932 - .90 * k))
    return u
def s90c():
    """Sampul: gelap, wajah Pak Surya tersenyum, diterangi HP dari kantongnya."""
    G = gelap(.75); j_, n, l, atur, e = kantong_surya(.62, 2.55, .06); light('AREA', (-.3, 3.3, 2.1), 9, BD, .4, target=(.6, 2.5, 1.5), gl=False); light('AREA', (1.35, 3.4, 2.1), 9, BD, .4, target=(.6, 2.5, 1.5), gl=False); g = light('AREA', (0, 0, 0), 4.0, PT, .14, gl=False); c = Cam(40)
    def u(t, d): n.diam(0); bungkuk(n); n.kepala(x=-18); [n.rileks(k) for k in 'lr']; n.ekspresi(senyum=1, tertawa=.32); j_.ayun(0, 0); j_.akhir(0); atur(1); h = titik(n, 'head', False); g.location = h + Vector((.10, -.50, -.46)); g.rotation_euler = (h - g.location).to_track_quat('-Z', 'Y').to_euler(); c.at((h.x - .10, h.y - 1.62, h.z - .22), (h.x, h.y, h.z - .16))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
