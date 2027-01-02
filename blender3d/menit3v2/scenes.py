"""Satu Menit Part 3 (tulis ulang). Alat bantu dari menit2v2; kucing, Sari, ruang bawah tanah, dan pintu kecil dari menit3/menit5."""
import os, sys, math, json, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if 'menit_v2' not in sys.modules: sp = importlib.util.spec_from_file_location('menit_v2', B + '/menit2v2/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules['menit_v2'] = m_; sp.loader.exec_module(m_)
V2 = sys.modules['menit_v2']; from menit_v2 import *; from menit_v2 import _ucap; V1 = V2.V1; M, P5, P3, P2 = V2.M, V2.P5, V2.P3, V2.P2; DV3 = os.path.join(B, 'menit3v2'); muat(DV3)
import bpy, numpy as np; from mathutils import Vector, Matrix
pi, sin, cos = math.pi, math.sin, math.cos; MK = -pi / 2; BR = (.62, .80, .95); UB = (2.70, 9.25); DS = (1.05, 5.70); RD = 2.70
def ruang_t(kuat=1):
    """Ruang tengah lengkap dengan pintu kecil di bawah tangga; lampu sama dengan ruang() Part 1."""
    sg(); R = P3.RuangT(1.2 * kuat); light('AREA', (1.6, 5.2, 2.75), 21 * kuat, BR, 1.6, target=(-.4, 8.6, .6), gl=False); return R
def arah(n, v): return n.r.matrix_world.to_3x3() @ Vector(v)
def siku_(n, k): q = 1 if k == 'l' else -1; return arah(n, (.75 * q, .25, -1))
def pegang_hp(n, H, P, k='r'): return n.pegang(k, H.e, P, 'hp', siku=siku_(n, k))
def peluk(n, L='lr'):
    """Kedua tangan melingkari tulang kering: telapak menempel ke kaki, jari menyilang ke sisi lain."""
    bpy.context.view_layer.update(); f, l = arah(n, (0, -1, 0)), arah(n, (1, 0, 0)); K = [titik(n, 'calf_' + k, False).lerp(titik(n, 'foot_' + k, False), .36) for k in 'lr']; m_ = (K[0] + K[1]) / 2
    for k in L: q = 1 if k == 'l' else -1; n.letak(k, m_ + f * (.082 + (.026 if k == 'r' else 0)) + l * .035 * q + Vector((0, 0, .02 if k == 'l' else -.02)), -l * q + Vector((0, 0, -.12)), -f + Vector((0, 0, .1)), siku=l * q * 1.0 - f * .1 + Vector((0, 0, -.35))); n.rileks(k, .9)
def telunjuk_bibir(n, k='r', jauh=0):
    """Telunjuk tegak menempel di bibir."""
    H = n.m; e = bpy.data.objects.get('bibir_t') or empty('bibir_t'); bpy.context.view_layer.update(); tempel(n, 'head', e); bpy.context.view_layer.update(); R3 = e.matrix_world.to_3x3(); q = 1 if k == 'r' else -1; m_ = e.matrix_world @ Vector((0, H['cy'] - H['b'] - .016 - jauh, H['mz'])); up, dp, sm = (R3 @ Vector(v) for v in ((0, 0, 1), (0, -1, 0), (q, 0, 0))); n.letak(k, m_ + dp * .026 - up * .074, up + dp * .06, sm - dp * .25, siku=arah(n, (-.6 * q, -.3, -1))); n.tunjuk(k); return m_
def pintu_pegang(R):
    """Pintu depan dengan pelat dan gagang kuningan tebal, lubang kuncinya kosong."""
    [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.parent == R.p and o.type == 'CURVE']; [o.__setattr__('hide_render', True) for o in R.kc.children]; KU = mat('kuningan_p', (.36, .25, .09), .35, metal=.4, coat=.3); tube([(-.88, -.088, 1.110), (-.65, -.088, 1.104)], .0125, KU, R.p); tube([(-.84, -.040, 1.11), (-.84, -.088, 1.11)], .0125, KU, R.p); balok([(-.84, -.040, 1.04, .066, .012, .30)], KU, R.p, 'plat_t', .004); g = mat('lubang_g', (.004, .004, .004), .9); ball((-.84, -.0462, .972), 1, g, R.p, 3).scale = (.0080, .0022, .0080); balok([(-.84, -.0462, .957, .0068, .0040, .026)], g, R.p, 'lubang_k'); return Vector((-.765, -.088, 1.107))
LB = Vector((1.17, 11.914, .966))      # lubang kunci pintu depan
def bawah_tangga(kuat=1.1, x=UB[0], y=UB[1], rz=MK):
    R = ruang_t(kuat); light('AREA', (1.1, 8.1, 1.9), 7, KN, .5, target=(2.7, 9.25, 1.1), gl=False); light('AREA', (1.8, 10.8, 1.5), 4, BR, .4, target=(2.7, 9.25, 1.1), gl=False); r = Rani((x, y, 0), rz); return R, r, r.n
def cctv_ruang(): terang_cctv([((-1.2, 5.2, 2.8), (.6, 8.4, .5), 230, 1.2), ((1.4, 6.0, 2.8), (2.2, 9.2, .6), 95, 1.0)]); return P3.RuangT(.35)
def cctv_bawah(): terang_cctv([((-.9, .5, 2.2), (.1, 2.2, .3), 40, .5), ((1.0, .6, 2.2), (-.1, 2.0, .5), 22, .4), ((0, 3.2, 2.2), (0, 4.6, 1.2), 12, .3)]); G = P3.Bawah(0); G.lg.data.energy = 0; return G
# ---------- shot
def s01a():
    R = ruang_t(1.05); g0 = pintu_pegang(R); light('AREA', (.5, 10.6, 2.0), 13, KN, .6, target=(1.35, 11.7, 1.1), gl=False); light('AREA', (.6, 11.2, 1.7), 4, KN, .3, target=(1.25, 11.85, 1.1), gl=False); r = Rani((1.56, 11.30, 0), pi); n = r.n; c = Cam(46); gg = empty('gagang_v')
    def u(t, d):
        s = max(0, sin(t * 12)) * (t % 1.3 < .95); R.buka(.024 * s); n.diam(t * .3); n.putar('spine_01', 6 - 8 * s); bpy.context.view_layer.update(); G = R.p.matrix_world @ g0; n.pegang('l', gg, bk(0, (0, 0, 1), (0, 1, -.12), G), 'gagang', siku=(-.25, -.45, -1)); n.jempol('l', 58, 10, 60); n.letak('r', (1.70, 11.905, 1.20), (.1, 0, 1), (0, 1, 0), siku=(.8, -.2, -1)); n.rileks('r', .35); n.kepala(x=16, z=8); n.ekspresi(takut=.7, kedip=kd(t)); r.akhir(t, .15); a, b = shake(t, .004 + .005 * s); e = ease(t / d); c.at((.64 + .05 * e + a, 11.10 - .03 * e, 1.40 + b), (1.25, 11.84, 1.05))
    return u
def s01b():
    R = ruang_t(1.05); g0 = pintu_pegang(R); light('AREA', (.75, 11.1, 1.5), 5, KN, .25, target=(1.17, 11.95, 1.0), gl=False); r = Rani((1.62, 11.26, 0), pi); n = r.n; gg = empty('gagang_v'); c = Cam(62)
    def u(t, d):
        q = ease((t - .30) / .6); w = ease((t - .35) / .75); n.diam(t * .3); n.putar('spine_01', 6); bpy.context.view_layer.update(); G = R.p.matrix_world @ g0; n.pegang('l', gg, bk(0, (0, 0, 1), (0, 1, -.12), G), 'gagang', siku=(-.25, -.45, -1)); b0 = n.ambil('l'); n.letak('l', (1.40, 11.70, .90), (-.2, .6, -.5), (-.3, .3, -1), siku=(-.2, -.6, -1)); n.rileks('l'); n.pasang_pose('l', b0, n.ambil('l'), q); n.rileks('r'); n.kepala(x=24); r.akhir(t, .1); a, b = shake(t, .002); e = ease(t / d); c.at((.92 + .04 * e + a, 11.13 + .08 * e, 1.12 + b), (1.235 - .05 * w, 11.90, 1.095 - .075 * w))
    return u
def s02a():
    R = ruang_t(1.1); pintu_pegang(R); light('AREA', (.2, 9.6, 2.3), 18, KN, .8, target=(1.5, 11.7, 1.0), gl=False); r = Rani((1.50, 11.36, 0), pi); n = r.n; c = Cam(38)
    def u(t, d):
        q = ease(t / .85); w = ease((t - .55) / .6); n.r.rotation_euler.z = pi * (1 - q); n.r.location.y = 11.36 + .38 * w; n.langkah(-.38 * w - .12 * q, 0, .15) if t < 1.15 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); n.putar('spine_02', -4 * w + 1.4 * sin(t * 6)); bpy.context.view_layer.update()
        for k, s in (('l', 1), ('r', -1)): b0 = n.ambil(k); n.letak(k, (1.50 + s * .27, 11.905, .92), (s * .35, 0, -1), (0, 1, 0), siku=(s * .9, -.3, -.6)); n.rileks(k, .4); n.pasang_pose(k, b0, n.ambil(k), w if q > .95 else 0)
        n.kepala(x=-2, z=14 * sin(t * 1.7) * w); ucap(n, 's02a', t, takut=.75, kaget=.15); r.akhir(t, .3 * (1 - w) + .05); a, b = shake(t, .006); e = ease(t / d); c.at((1.02 + .06 * e + a, 9.62 + .14 * e, 1.40 + b), (1.50, 11.7, 1.10))
    return u
def s02b():
    K, R, c = pintu_jaga_cctv(); c.d.lens = 34; j_, n = jas_diri(.72, 4.05, pi)
    def u(t, d): j = min(.50 * max(0, t - .2), .52); n.r.location.y = 3.72 + j; n.langkah(j, 0, .3) if 0 < j < .52 else (n.diam(t * .2), n.r.location.__setattr__('z', n.z)); g = M.tunduk(4.03 - n.r.location.y); n.putar('spine_02', 26 * g); n.kepala(x=10 + 14 * g, z=-30 * ease((t - 1.2) / .8) + 40 * ease((t - 2.2) / .9)); j_.ayun(j, t); j_.akhir(); e = ease(t / d); c.at((-.75 + .06 * e, 7.35 - .20 * e, 2.30), (.74, 4.3, 1.42))
    return u
def rani_pintu(kuat=1.1, muk=(9, (-.55, -.95, .2), KN)): R = ruang_t(kuat); pintu_pegang(R); r = Rani((1.50, 11.74, 0), 0); n = r.n; muka(n, *muk); return R, r, n
def s02c():
    R, r, n = rani_pintu(); c = Cam(58)
    def u(t, d): n.diam(t * .3); n.putar('spine_02', -3 - 2.5 * max(0, sin(t * 5))); n.kepala(x=2, z=-7 + 5 * sin(t * 1.5)); [(n.letak(k, (1.50 + s * .27, 11.905, .92), (s * .35, 0, -1), (0, 1, 0), siku=(s * .9, -.3, -.6)), n.rileks(k, .4)) for k, s in (('l', 1), ('r', -1))]; ucap(n, 's02c', t, takut=.65); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((1.10 + .05 * e + a, 10.32 + .10 * e, 1.44 + b), (1.50, 11.72, 1.33))
    return u
def s03a():
    R = ruang_t(1.05); pintu_pegang(R); light('AREA', (.5, 11.0, 1.8), 8, KN, .4, target=(1.2, 11.9, 1.0), gl=False); light('AREA', (2.4, 10.4, 1.9), 5, BR, .5, target=(1.5, 11.5, 1.2), gl=False); r = Rani((1.44, 11.37, 0), pi); n = r.n; c = Cam(44)
    def u(t, d): n.diam(t * .3); n.putar('spine_01', 10); n.putar('spine_02', 8); n.kepala(x=20, z=10); q = ease((t - .15) / .7); f = Vector((-.12, 1, -.10)).normalized(); T = LB + Vector((-.058, .008 - .10 * (1 - q) + .003 * sin(t * 5) * q, .034 + .006 * sin(t * 3.3) * q)); n.letak('l', T - f * .113, f, (.25, -.1, -1), siku=(-.5, -.4, -1)); n.tunjuk('l'); n.letak('r', (1.66, 11.905, 1.24), (.1, 0, 1), (0, 1, 0), siku=(.8, -.2, -1)); n.rileks('r', .35); r.akhir(t, .05); a, b = shake(t, .004); e = ease(t / d); c.at((.42 + .04 * e + a, 11.22 + .03 * e, 1.34 + b), (1.24, 11.78, 1.06))
    return u
def s03b():
    R = ruang_t(1.1); pintu_pegang(R); r = Rani((1.42, 11.35, 0), pi - .4); n = r.n; light('AREA', (.2, 9.7, 2.0), 22, KN, .6, target=(1.4, 11.4, 1.2), gl=False); c = Cam(46)
    def u(t, d): q = ease((t - .30) / .75); n.r.rotation_euler.z = pi - .4 - 1.9 * q; n.langkah(.16 * q, 0, .1) if .02 < q < .98 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); n.putar('spine_03', 0, 0, -14 * q); n.kepala(x=4, z=-34 * q); ucap(n, 's03b', t, takut=.45 + .3 * q, kaget=.35 * q); n.rileks('l'); n.rileks('r'); r.akhir(t, .1 + .3 * q * (t < 1.4)); a, b = shake(t, .005); e = ease(t / d); c.at((.50 + a, 9.75 + .10 * e, 1.42 + b), (1.36, 11.35, 1.20))
    return u
def pintu_jaga(lens, cam, tgt, y0, tbuka):
    K = kamar(.55, pintu=0, jam='00.03', lp=False); R = ruang_t(1.2); light('AREA', (-.8, 6.8, 2.4), 24, KN, .9, target=(.75, 4.3, .9), gl=False); light('AREA', (2.1, 6.2, 1.9), 8, BR, .7, target=(.7, 4.5, 1.1), gl=False); j_, n = jas_diri(.70, 2.6, pi); c = Cam(lens)
    def u(t, d): K.buka(1.45 * ease((t - tbuka) / 1.2)); j = max(0, min(.72 * (t - (tbuka + .85 if tbuka > 0 else 0)), 1.9)); y = y0 + j; n.r.location.x, n.r.location.y = .70, y; n.langkah(j, 0, .35) if 0 < j < 1.9 else (n.diam(t * .2), n.r.location.__setattr__('z', n.z)); g = M.tunduk(4.03 - y); n.putar('spine_01', 12 * g); n.putar('spine_02', 26 * g); n.kepala(x=6 + 22 * g); j_.ayun(j, t); j_.akhir(); a, b = shake(t, .004); e = ease(t / d); c.at((cam[0] + .10 * e + a, cam[1] - .25 * e, cam[2] + b), tgt)
    return u
def s04a(): return pintu_jaga(33, (-.55, 8.0, 1.40), (.62, 4.3, 1.08), 2.95, W('s04a', 'kebuka', 1.8) - .35)
def s04b(): return pintu_jaga(42, (1.75, 7.6, 1.30), (.70, 4.2, 1.10), 3.45, -9)
def s04c():
    K = kamar(.8, pintu=1.45, jam='00.03'); R = ruang_t(1.15); light('AREA', (.1, 6.6, 1.5), 34, KN, .8, target=(.95, 6.2, .15), gl=False); light('AREA', (2.2, 5.4, 1.2), 12, BR, .8, target=(1.0, 5.6, .3), gl=False); j_, n = jas_diri(.95, 4.9, pi); c = Cam(36)
    def u(t, d): j = .46 * t; n.r.location.x, n.r.location.y = .95, 5.0 + j; n.langkah(j + .3, 0, .3); n.kepala(x=8); j_.ayun(j + .3, t); j_.akhir(); a, b = shake(t, .003); e = ease(t / d); c.at((1.42 + a, 8.35, .24 + b), (.98, 5.9, .42))
    return u
SP = (.16, 9.36, 2.45)
def balik_sofa(kuat=1.1, kucing=True):
    R = ruang_t(kuat); k = Kucing((.44, 8.97, .925), -pi / 2 + .25) if kucing else None; k and k.pose('duduk'); r = Rani((0, 0, 0)); n = r.n; P3.ringkuk(n, *SP, 0, 6, (0, 0, 0)); light('AREA', (1.5, 10.5, 1.6), 10, KN, .5, target=(.2, 9.4, .6), gl=False); light('AREA', (-.9, 10.9, 1.9), 5, BR, .5, target=(.2, 9.4, .6), gl=False); return R, k, r, n
def s05a():
    R, k, r, n = balik_sofa(); c = Cam(35)
    def u(t, d): q = ease((t - .5) / .6); w = ease((t - 1.5) / .5); P3.ringkuk(n, *SP, t, 14 - 8 * q, (18 - 18 * q, 26 * q - 60 * w, 0)); peluk(n); k.pose('duduk', 'lihat', ease((t - 1.3) / .8)); ucap(n, 's05a', t, takut=.7); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((1.62 - .08 * e + a, 10.70 - .10 * e, .98 + b), (.20, 9.26, .70))
    return u
def s05b():
    R, k, r, n = balik_sofa(); light('AREA', (.9, 9.9, 1.6), 2.5, KN, .3, target=(.44, 8.97, 1.1), gl=False); c = Cam(52)
    def u(t, d): q = ease((t - .1) / .7); P3.ringkuk(n, *SP, t, 6, (-14, 20, 0)); peluk(n); k.e.rotation_euler = (0, -.10 * q, -pi / 2 - .30 - .12 * q); k.pose('duduk', 'lihat', q); k.h.rotation_euler.y = .10 * sin(t * 2.2); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.92 + a, 10.35 - .10 * e, .86 + b), (.38, 9.0, 1.05))
    return u
def s05c():
    R, k, r, n = balik_sofa(); P3.ringkuk(n, *SP, 0, 6, (-12, 0, 0)); muka(n, 5, (.45, .55, .20), KN, .3); c = Cam(50)
    def u(t, d): P3.ringkuk(n, *SP, t, 6, (-12, 12, 0)); k.pose('lihat'); peluk(n, 'l'); telunjuk_bibir(n, 'r', .06 * (1 - ease((t + .1) / .4))); ucap(n, 's05c', t, takut=.45, kaget=.1); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); h = titik(n, 'head', False); c.at((h.x + .78 + a, h.y + .92 - .06 * e, h.z + .02 + b), (h.x + .02, h.y - .02, h.z + .06))
    return u
def s06a():
    R, k, r, n = balik_sofa(1.0); H = Ponsel(gbr_dua(gbr_hitam('p0.png'), gbr_cctv('depan_sofa', 'p1.png', '00.06'), 'p2.png'), .9); P3.ringkuk(n, *SP, 0, 4, (14, 0, 0)); P = hp_dada(n, .40, .17, condong=.62); sembunyi_muka(n); light('AREA', tuple(P.translation + Vector((.1, .5, .35))), 2.2, KN, .3, target=tuple(P.translation), gl=False); c = Cam(44)
    def u(t, d): P3.ringkuk(n, *SP, t, 4, (14, 0, 0)); pegang_hp(n, H, P); n.rileks('l'); n.ketik_hp('r', .2 + .6 * ease((t - .1) / .35)); on = t > .75; uv(H.o, .5 if on else 0, 1 if on else .5); kuat_layar(H.o, .9 * (1.4 if .75 < t < .9 else 1)); r.akhir(t); di_layar(n, t, d, c, P, (.335, .30))
    return u
def gbr_hitam(f):
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (540, 1110), (10, 14, 13)); d = ImageDraw.Draw(im); d.text((270, 540), 'CCTV VILA', font=F_('Bold', 62), fill=(120, 220, 150), anchor='mm'); d.text((270, 620), 'membuka...', font=F_('Bold', 38), fill=(150, 170, 160), anchor='mm'); im.save('/dev/shm/' + f); return '/dev/shm/' + f
def s06b():
    R = cctv_ruang(); j_, n = jas_diri(.70, 7.92, pi); c = Cam(28)
    def u(t, d): j = min(.5 * t, .45); n.r.location.y = 7.32 + j; n.langkah(j, 0, .3) if 0 < j < .45 else (n.diam(t * .2), n.r.location.__setattr__('z', n.z)); q = ease((t - 1.0) / 1.1); n.putar('spine_02', 18 * q); n.putar('spine_03', 10 * q); n.kepala(x=8 + 20 * q, z=14 * sin(t * 1.3) * q); j_.ayun(j, t); j_.akhir(); e = ease(t / d); c.at((-1.75 + .06 * e, 5.15 + .15 * e, 2.45), (.42, 8.25, .98))
    return u
def s07a():
    K = kamar(.8, pintu=1.45, jam='00.04'); R = ruang_t(1.15); light('AREA', (1.2, 11.2, 2.1), 14, KN, .7, target=(1.7, 9.4, .9), gl=False); a0, a1 = Vector((.85, 9.62)), Vector((2.38, 9.32)); dr = a1 - a0; L = dr.length; rz = math.atan2(dr.x, -dr.y); r = Rani((*a0, 0), rz); n = r.n; c = Cam(33)
    def u(t, d): q = min(1, t / max(1.2, d - .45)); j = L * q; p = a0 + dr * q; n.r.location.x, n.r.location.y = p; n.langkah(j, 0, .45) if q < 1 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); n.putar('spine_01', 22); n.putar('spine_02', 22); n.kepala(x=-24, z=20 * sin(t * 2.6)); [n.rileks(k, 1.2) for k in 'lr']; ucap(n, 's07a', t, takut=.7); r.akhir(t, .2); a, b = shake(t, .006); e = ease(t / d); c.at((1.30 + .55 * e + a, 11.80, 1.10 + b), (1.25 + 1.05 * e, 9.4, .80))
    return u
def s08a():
    R, r, n = bawah_tangga(.95); H = Ponsel(gbr_cctv('jongkok_tangga', 'q1.png', '00.07'), .8); n.kepala(x=16); P = hp_dada(n, .28, .24); g = light('AREA', tuple(P.translation + P.to_3x3() @ Vector((0, 0, .04))), 1.6, GC, .10, target=tuple(titik(n, 'head', False)), gl=False); muka(n, 4, (-.7, -.6, .25), KN); c = Cam(56); tk = W('s08a', 'berubah', 1.9) - .1
    def u(t, d): q = t > tk; f = .4 if q and int((t - tk) * 14) % 2 and t < tk + .45 else 1; n.diam(t * .3); n.kepala(x=16 + 4 * q); pegang_hp(n, H, P); n.rileks('l'); g.data.energy = .85 * f * (.95 + .05 * sin(t * 23)); ucap(n, 's08a', t, takut=.55, kaget=.55 * ease((t - tk - .1) / .25)); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((1.42 + .06 * e + a, 8.62 + .04 * e, 1.40 + b), (2.62, 9.23, 1.27))
    return u
def jas_jongkok_tangga(): R = cctv_ruang(); j_ = Jas((0, 0, 0), 0, rok=False); j_.jongkok(2.28, 9.10, pi / 2, 24, 10); return R, j_
def s08b():
    R, j_ = jas_jongkok_tangga(); c = Cam(36); n = j_.n
    def u(t, d): q = ease((t - .3) / 1.0); w = sin(max(0, t - 1.3) * 2.2); n.putar('spine_03', 6 + 14 * q); n.kepala(x=2 + 18 * q, z=24 * w); j_.akhir(); e = ease(t / d); c.at((-.10 + .06 * e, 6.55 + .12 * e, 2.05), (2.18, 9.08, .82))
    return u
def rani_bt_hp(img, kuat=1.0, lens=48, k=.8): R, r, n = bawah_tangga(kuat); H = Ponsel(img, k); n.kepala(x=16); P = hp_dada(n, .28, .25); return R, r, n, H, P, Cam(lens)
def s09a():
    R, r, n, H, P, c = rani_bt_hp(gbr_cctv('jongkok_tangga', 'q1.png', '00.07')); muka(n, 7, (-.7, -.6, .25), KN); g = light('AREA', tuple(P.translation + P.to_3x3() @ Vector((0, 0, .04))), .8, GC, .10, target=tuple(titik(n, 'head', False)), gl=False)
    def u(t, d): q = ease((t - .75) / .5); n.diam(t * .3); n.kepala(x=16 - 13 * q, z=36 * q); n.putar('spine_03', 0, 0, 8 * q); pegang_hp(n, H, hp_dada(n, .28, .26) if q > 0 else P); n.rileks('l'); ucap(n, 's09a', t, takut=.40, marah=.28 * q); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((1.05 + .06 * e + a, 8.35 + .05 * e, 1.40 + b), (2.62, 9.22, 1.16))
    return u
def s09b():
    K = kamar(.8, pintu=1.45, jam='00.04'); R = ruang_t(1.2); light('AREA', (-.8, 7.4, 2.5), 22, KN, .9, target=(.7, 6.3, 1), gl=False); light('AREA', (1.9, 5.0, 2.2), 12, BR, .8, target=(.8, 6.2, 1.2), gl=False); j_, n = jas_diri(.7, 5.4, 2.9); c = Cam(36)
    def u(t, d): j = .60 * t; p = Vector((.62, 5.3)) + Vector((.20, .98)) * j; n.r.location.x, n.r.location.y = p; n.r.rotation_euler.z = pi - .20; n.langkah(j, 0, .35); n.kepala(x=8, z=-12 * ease((t - .5) / 1.0)); j_.ayun(j, t); j_.akhir(); a, b = shake(t, .006); e = ease(t / d); c.at((2.02 + a, 9.75, 1.36 + b), (.86, 6.3, 1.12))
    return u
def s10a():
    R, r, n = bawah_tangga(1.1); muka(n, 6, (-.75, -.6, .2), KN); c = Cam(60)
    def u(t, d): q = ease((t - .15) / .55); n.diam(t * .3); n.putar('spine_03', 1.5 * sin(t * 6)); n.kepala(x=2, z=10 * sin(t * 1.3)); b0 = n.ambil('r'); tutup_mulut_t(n, 'r'); n.pasang_pose('r', b0, n.ambil('r'), q); n.rileks('l'); n.ekspresi(takut=1, kaget=.45, kedip=kd(t)); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((1.25 + .06 * e + a, 8.55 + .05 * e, 1.42 + b), (2.62, 9.22, 1.28))
    return u
RT = (2.58, 9.28, MK + .15)
def rani_ringkuk_bt(r): n = r.n; P3.ringkuk(n, *RT, 0, 10, (4, 0, 0))
def s10b():
    R, r, n = bawah_tangga(1.05); rani_ringkuk_bt(r); c = Cam(46); bl = [o for o in bpy.context.scene.objects if o.type == 'LIGHT' and o.location.z > 2.2]
    def u(t, d): P3.ringkuk(n, *RT, t, 10 + 8 * ease((t - .4) / .7), (4 + 6 * sin(t * .9), 22 * sin(t * 1.6), 0)); peluk(n); R.l.data.energy = 114 * 1.05 * (.55 if int(t * 11) % 5 == 0 and t < .7 else .8); ucap(n, 's10b', t, takut=.7); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.55 + .10 * e + a, 7.10 + .15 * e, 2.62 + b), (2.42, 9.12, .52))
    return u
def s11a():
    R = ruang_t(1.0); r = Rani((2.60, 8.98, 0), 0); n = r.n; light('AREA', (1.9, 7.3, 1.75), 15, KN, .3, target=(2.6, 8.9, 1.37), gl=False); light('AREA', (2.42, 8.16, 1.375), .7, (1, .86, .62), .08, target=(2.6, 8.9, 1.385), gl=False); c = Cam(74)
    def u(t, d): P3.sela(r); n.kepala(x=0, z=0); q = ease((t - .5) / .4) - ease((t - 1.8) / .4); lirik(n, -.0034 * q); n.ekspresi(takut=.8, kaget=.3, kedip=kd(t + .4)); r.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((2.46 + .05 * e + a, 7.18 + .16 * e, 1.405 + b), (2.60, 8.88, 1.372))
    return u
def jas_hp(mode='gelap', img=None, k=.9, maju=.32, turun=.30, x=20):
    """Orang jas hujan berdiri di tengah ruangan, menunduk ke HP di genggaman kanan."""
    j_ = P3.Surya((*DS, 0), RD, mode=mode); n = j_.n; H = Ponsel(img or gbr_cctv('rani_tangga', 'r1.png', '00.08'), k); n.kepala(x=x); n.putar('spine_03', 5); P = hp_dada(n, maju, turun); g = light('AREA', (0, 0, 0), 1.0, GC, .12, gl=False); 
    if mode == 'dagu': m_ = n.m; a_, b_ = m_['top'] + .03, m_['mz'] + .046; j_.kos.location = (0, m_['cy'] - .012, (a_ + b_) / 2); j_.kos.scale = (m_['a'] * 1.37, m_['b'] * 1.33, (a_ - b_) / 2)
    bpy.context.view_layer.update(); h = titik(n, 'head', False); g.location = P.translation + P.to_3x3() @ Vector((0, 0, .04)); g.rotation_euler = (h - g.location).to_track_quat('-Z', 'Y').to_euler()
    def f(t, ang=0): n.diam(t * .1); n.r.location.z = n.z; n.putar('spine_03', 5); n.kepala(x=x - ang + .8 * sin(t * 2)); pegang_hp(n, H, P); n.rileks('l'); j_.ayun(0, t * .3); j_.akhir()
    return j_, n, H, P, g, f
def s11b():
    K = kamar(.8, pintu=1.45, jam='00.04'); R = ruang_t(1.15); j_, n, H, P, g, f = jas_hp(); g.data.energy = 1.6; light('AREA', (-.9, 6.6, 2.4), 16, KN, .8, target=(1.0, 5.7, 1.2), gl=False); light('AREA', (2.3, 5.0, 2.0), 8, BR, .6, target=(1.0, 5.7, 1.3), gl=False); c = Cam(37)
    def u(t, d): f(t); n.ketik_hp('r', .5 + .45 * sin(t * 3.2)); a, b = shake(t, .006); e = ease(t / d); c.at((1.94 + a, 9.35 - .25 * e, 1.36 + b), (1.02, 5.8, 1.12))
    return u
def dagu(lens, jarak, samping, naik, tuju, eg=1.0):
    R = ruang_t(.8); j_, n, H, P, g, f = jas_hp('dagu', maju=.27, turun=.27, x=18); g.data.energy = eg; f(0); bpy.context.view_layer.update(); h = titik(n, 'head', False); fd = Vector((sin(RD), -cos(RD), 0)); s_ = Vector((cos(RD), sin(RD), 0)); light('AREA', tuple(h - fd * .3 + s_ * .8 + Vector((0, 0, .5))), 11, BR, .3, target=tuple(h), gl=False); light('AREA', tuple(h + fd * 1.0 - s_ * .9 + Vector((0, 0, .3))), 1.6, KN, .3, target=tuple(h), gl=False); c = Cam(lens)
    def u(t, d): f(t, -4 * ease(t / d)); n.ketik_hp('r', .5 + .4 * sin(t * 3)); g.data.energy = eg * (.94 + .06 * sin(t * 19)); a, b = shake(t, .003); e = ease(t / d); c.at(tuple(h + fd * (jarak - .14 * e) + s_ * (samping + a) + Vector((0, 0, naik + b))), tuple(h + fd * .10 + Vector((0, 0, tuju))))
    return u
def s12a(): return dagu(54, 1.25, .26, -.20, .0, 2.2)
def s12b():
    R = ruang_t(.9); j_, n, H, P, g, f = jas_hp('gelap', maju=.42, turun=.30, k=.95); [o.__setattr__('hide_render', True) for o in list(j_.hd.children) + [j_.hd]]; sembunyi_muka(n); g.data.energy = 0; light('AREA', tuple(P.translation + Vector((-.5, .3, .5))), 5, KN, .3, target=tuple(P.translation), gl=False); c = Cam(44)
    def u(t, d): f(t); n.ketik_hp('r', .72 + .2 * sin(t * 2.4)); kuat_layar(H.o, .92 * (.97 + .03 * sin(t * 21))); di_layar(n, t, d, c, P, (.345, .31))
    return u
def s13a():
    R, r, n = bawah_tangga(1.15, 2.40); muka(n, 9, (-.8, -.6, .25), KN); c = Cam(40); tk = W('s13a', 'nonton', .9)
    def u(t, d):
        j = .36 * ease((t - tk - .05) / .9); n.r.location.x = 2.40 + j; n.langkah(-j, 0, .2) if .01 < j < .35 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); w = ease((t - tk - .6) / .4); h = max(0, 1 - abs(t - tk - .95) * 6); n.putar('spine_02', -5 * w); n.kepala(x=2 - 4 * w, z=20)
        for k, s in (('l', -1), ('r', 1)): b0 = n.ambil(k); n.letak(k, (2.955, 9.25 + s * .27, .92), (0, s * .35, -1), (1, 0, 0), siku=(-.3, s * .9, -.6)); n.rileks(k, .4); n.pasang_pose(k, b0, n.ambil(k), w)
        ucap(n, 's13a', t, takut=.7, kaget=.4 * ease((t - tk) / .2)); r.akhir(t, .1); a, b = shake(t, .005 + .012 * h); e = ease(t / d); c.at((.72 + .08 * e + a, 8.22 + .05 * e, 1.40 + b), (2.62, 9.22, 1.12))
    return u
def s13b():
    R, r, n = bawah_tangga(1.05, 2.76); muka(n, 5, (-.7, -.6, .15), KN, .3); c = Cam(105)
    def u(t, d): q = ease((t - .35) / .5); n.diam(t * .2); n.kepala(x=0, z=22, y=2 * sin(t * 1.1)); lirik(n, .0016 * sin(t * 2.1) * (1 - q)); n.ekspresi(takut=.75, kaget=.15 + .45 * q, kedip=1 if .15 < t < .27 else 0); r.akhir(t); a, b = shake(t, .0025); e = ease(t / d); h = titik(n, 'head', False); c.at((1.42 + .10 * e + a, 8.72 + .03 * e, h.z + .06 + b), (h.x - .06, h.y - .01, h.z + .055))
    return u
def pov_hp(img, k=.9, jauh=(.36, .31), kuat=1.0, maju=.40, turun=.22):
    R, r, n = bawah_tangga(kuat); H = Ponsel(img, k); n.kepala(x=20); P = hp_dada(n, maju, turun, condong=.62); sembunyi_muka(n); light('AREA', tuple(P.translation + Vector((-.2, -.5, .5))), 4, KN, .3, target=tuple(P.translation), gl=False); c = Cam(44)
    def f(t, d): n.diam(t * .3); n.kepala(x=20); pegang_hp(n, H, P); n.rileks('l'); r.akhir(t); di_layar(n, t, d, c, P, jauh)
    return n, H, P, c, f
def s14a():
    n, H, P, c, f = pov_hp(gbr_dua(gbr_cctv('jongkok_tangga', 'q1.png', '00.08'), gbr_cctv('bawah_kosong', 'q4.png', '00.09', 'CAM 4'), 'q5.png')); tk = W('s14a', 'gambar', 1.6) - .1
    def u(t, d): f(t, d); g = t - tk; on = g > .6 or (g > 0 and int(g * 10) % 2 == 0); uv(H.o, .5 if on else 0, 1 if on else .5); kuat_layar(H.o, .9 * (.12 if 0 < g < .6 and int(g * 20) % 4 == 1 else 1.35 if .6 < g < .75 else 1))
    return u
def s14b():
    G = cctv_bawah(); c = Cam(24)
    def u(t, d): G.A.update(t); e = ease(t / d); c.at((-1.12 + .16 * e, .34, 2.08 - .04 * e), (.10 + .10 * e, 3.6, .88))
    return u
def s14c():
    G = cctv_bawah(); light('AREA', (0, 5.2, 4.2), 30, (1, 1, 1), .5, target=(0, 6.2, 1.6), gl=False); G.p.rotation_euler.z = 0; c = Cam(30)
    def u(t, d): G.A.update(t); e = ease(t / d); c.at((-.62 + .10 * e, .75 + .25 * e, 1.62), (.02, 5.0, 1.38))
    return u
RS = -.35
def s15a():
    G = cctv_bawah(); y = Sari((0, 0, 0)); n = y.n; P3.ringkuk(n, .10, 2.35, RS, 0, 16, (30, 0, 0)); c = Cam(42)
    def u(t, d): P3.ringkuk(n, .10, 2.35, RS, t, 16 + 2.5 * sin(t * 2.4), (30 + 3 * sin(t * 2.4), 6 * sin(t * 1.3), 0)); peluk(n); n.ekspresi(sedih=.8, kedip=1); y.akhir(t); G.A.update(t); e = ease(t / d); c.at((-1.10 + .08 * e, .42 + .12 * e, 2.12), (.02, 2.38, .52))
    return u
def s15b():
    G = cctv_bawah(); y = Sari((0, 0, 0)); n = y.n; rz = -.42; P3.ringkuk(n, .10, 2.35, rz, 0, 14, (-20, 0, 0)); light('AREA', (-.7, 1.0, 1.4), 5, (1, 1, 1), .3, target=(.1, 2.3, .8), gl=False); c = Cam(50)
    def u(t, d): q = ease((t - .35) / 1.0); P3.ringkuk(n, .10, 2.35, rz, t, 14, (26 - 76 * q, -4 * q, 0)); peluk(n); n.ekspresi(sedih=.75, takut=.4, kedip=kd(t)); y.akhir(t); G.A.update(t); c.at((-.98, .42, 1.92), (.05, 2.28, .72))
    return u
def sari_kertas(lens, dekat, t0):
    G = cctv_bawah(); y = Sari((0, 0, 0)); n = y.n; rz = -.42; f = Vector((sin(rz), -cos(rz), 0)); P3.ringkuk(n, .10, 2.35, rz, 0, 6, (-34, 0, 0)); light('AREA', (-.7, .9, 1.6), 7, (1, 1, 1), .3, target=(.0, 2.1, .8), gl=False); C0 = Vector((-.95, .55, 1.72)); P = Vector((.10, 2.35, .60)) + f * .47; nn = (C0 - P).normalized(); sx = Vector((0, 0, 1)).cross(nn).normalized(); sy = nn.cross(sx); hw, hh = .175, .125; e_ = empty('kertas_e'); e_['tempel'] = 1; g = gambar('kertas_g', P3.kertas(), .55); o = bidang([(a * hw, b * hh, 0) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], g, e_); o['tempel'] = 1; M0 = Matrix((sx, sy, nn)).transposed().to_4x4(); c = Cam(lens)
    def u(t, d):
        q = ease((t - t0) / .8); P3.ringkuk(n, .10, 2.35, rz, t, 6, (-10 - 24 * q, 0, 0)); p = P + Vector((0, 0, -.22 * (1 - q))) + Vector((.0025 * sin(t * 13), 0, .002 * sin(t * 17))); Mx = Matrix.Translation(p) @ M0 @ Matrix.Rotation(-.5 * (1 - q), 4, 'X'); e_.matrix_world = Mx; R3 = Mx.to_3x3(); X, Y, Z = (R3 @ Vector(v) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))); bpy.context.view_layer.update(); kiri = arah(n, (1, 0, 0)).dot(X) > 0
        for k in 'lr': s = 1 if (k == 'l') == kiri else -1; n.letak(k, p + X * s * (hw + .024) - Y * .035 - Z * .044, Z * 1 + Y * .10, -X * s, siku=arah(n, (.8 * (1 if k == 'l' else -1), .1, -1))); [n.tekuk(k, j, 46, 62, 22) for j in ('index', 'middle', 'ring', 'pinky')]; n.jempol(k, 34, 4, 6)
        n.ekspresi(sedih=.7, takut=.4, kedip=kd(t)); y.akhir(t); G.A.update(t); k_ = ease(t / d); c.at(tuple(C0 + (P - C0) * (dekat[0] + (dekat[1] - dekat[0]) * k_)), tuple(P + Vector((0, 0, dekat[2]))))
    return u
def s16a(): return sari_kertas(44, (.0, .10, .10), .25)
def s16b(): return sari_kertas(60, (.10, .20, .045), -2)
def s17a():
    R, r, n, H, P, c = rani_bt_hp(gbr_cctv('sari_muka2', 's1.png', '00.09', 'CAM 4'), 1.1, 46); muka(n, 7, (-.75, -.6, .25), KN); g = light('AREA', tuple(P.translation + P.to_3x3() @ Vector((0, 0, .04))), .8, GC, .10, target=tuple(titik(n, 'head', False)), gl=False)
    def u(t, d): q = ease((t - .5) / 1.2); n.diam(t * .3); D = hp_dada(n, .28 - .02 * q, .25 + .17 * q); n.kepala(x=16 - 14 * q, z=34 * q); pegang_hp(n, H, D); n.rileks('l'); g.data.energy = .8 * (1 - q); ucap(n, 's17a', t, takut=.55 + .2 * q, kaget=.3 * q); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((1.15 + .06 * e + a, 8.35 + .05 * e, 1.42 + b), (2.62, 9.22, 1.14))
    return u
def s17b():
    K = kamar(.8, pintu=1.45, jam='00.04'); R = ruang_t(1.15); j_, n, H, P, g, f = jas_hp(); light('AREA', (-.9, 6.6, 2.4), 16, KN, .8, target=(1.0, 5.7, 1.2), gl=False); light('AREA', (2.3, 5.0, 2.0), 8, BR, .6, target=(1.0, 5.7, 1.3), gl=False); g.data.energy = 1.6; c = Cam(60)
    def u(t, d): f(t, 20 * ease((t - .5) / .9)); a, b = shake(t, .004); e = ease(t / d); c.at((1.94 + a, 9.35 - .20 * e, 1.40 + b), (1.02, 5.8, 1.60))
    return u
def s18a():
    K = kamar(.8, pintu=1.45, jam='00.04'); R = ruang_t(1.15); j_, n = jas_diri(*DS, RD - 1.2); light('AREA', (-.4, 7.2, .9), 14, KN, .5, target=(1.1, 5.8, .3), gl=False); light('AREA', (2.4, 6.2, 1.4), 12, BR, .6, target=(1.1, 5.8, .4), gl=False); dr = Vector((.42, .91)).normalized(); r1 = math.atan2(dr.x, -dr.y); t0 = 1.15; c = Cam(31)
    def u(t, d):
        q = ease((t - .15) / 1.0); j = .44 * max(0, t - t0); p = Vector(DS) + dr * j; n.r.location.x, n.r.location.y = p; n.r.rotation_euler.z = RD - 1.2 + (r1 - RD + 1.2) * q
        if j > 0: n.langkah(j, 0, .3)
        elif .15 < t: n.langkah(.30 * sin(pi * q), 0, .1)
        else: n.diam(0); n.r.location.z = n.z
        n.kepala(x=12); j_.ayun(j, t); j_.akhir(); a, b = shake(t, .004); e = ease(t / d); c.at((1.95 + a, 8.35 - .06 * e, .20 + b), (1.22, 6.0, .48))
    return u
def s18b():
    R, r, n = bawah_tangga(1.1); muka(n, 5.5, (-.75, -.5, .2), KN); c = Cam(66)
    def u(t, d): n.diam(t * .3); n.kepala(x=1 + 3 * max(0, sin(t * 3)), z=4 + 3 * sin(t * 1.4), y=4 * sin(t * .9)); ucap(n, 's18b', t, takut=.5, sedih=.2); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((1.22 + .14 * e + a, 9.00 + b, 1.42 + b), (2.66, 9.25, 1.315))
    return u
def s19a():
    n, H, P, c, f = pov_hp(gbr_cctv('sari_muka2', 's1.png', '00.09', 'CAM 4'), .95, (.345, .315), 1.2)
    return f
def s19b():
    R = ruang_t(1.0); bukit_halus(); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith('kaca_j')]; light('AREA', (-14, 16, 14), 5200, BL, 6, target=(-2, 6, 1)); light('AREA', (-.6, 6.5, 2.4), 16, KN, 1.0, target=(-3, 6.5, 1.2), gl=False); c = Cam(31)
    def u(t, d): a, b = shake(t, .004); e = ease(t / d); c.at((1.95 - .30 * e + a, 6.5, 1.42 + b), (-3, 6.5, 1.36))
    return u
def s90c(): return dagu(50, 1.12, .22, -.24, -.02, 2.6)
def x_rani():
    """Bahan layar: Rani meringkuk di bawah tangga lewat CCTV."""
    R = cctv_ruang(); r = Rani((0, 0, 0)); n = r.n; rani_ringkuk_bt(r); c = Cam(44)
    def u(t, d): P3.ringkuk(n, *RT, t, 10, (0, 0, 0)); peluk(n); n.ekspresi(takut=.8); r.akhir(t); c.at((-.05, 6.6, 2.05), (2.42, 9.15, .62))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
