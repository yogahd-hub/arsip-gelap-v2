"""Satu Menit Part 4 (tulis ulang). Alat bantu dari menit2v2/menit3v2; ruang bawah tanah terang dari menit4."""
import os, sys, math, json, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _muat(nama, set_):
    if nama not in sys.modules: sp = importlib.util.spec_from_file_location(nama, f'{B}/{set_}/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules[nama] = m_; sp.loader.exec_module(m_)
    return sys.modules[nama]
V3 = _muat('menit_v3', 'menit3v2'); from menit_v3 import *; V2, V1 = V3.V2, V3.V1; M, P5, P3, P2 = V3.M, V3.P5, V3.P3, V3.P2; P4 = _muat('menit_p4', 'menit4'); muat(os.path.join(B, 'menit4v2'))
import bpy, numpy as np; from mathutils import Vector, Matrix
pi, sin, cos = math.pi, math.sin, math.cos; MK = -pi / 2; BR = (.62, .80, .95); ATAS = (0, 6.66, 2.4); SK = Vector((1.365, 2.0, 1.378))      # SK = ujung tuas saklar CCTV
def gudang(kuat=1.0, **a):
    """Ruang bawah tanah, bohlam kuning + isian kebiruan supaya wajah dan tangan terbaca."""
    G = P4.Suram(1.25 * kuat, **a); light('AREA', (1.15, .45, 2.2), 12 * kuat, BR, 1.0, target=(-.2, 2.1, .9), gl=False); light('AREA', (-1.1, .4, 2.0), 6 * kuat, KN, .8, target=(.2, 2.1, 1.0), gl=False); return G
def hadapkan(a, b): d = Vector(b) - Vector(a); return math.atan2(d.x, -d.y)
def tunjuk_ke(n, k, T, f, N, siku):
    """Telunjuk k menyentuh titik T dari arah f."""
    T = Vector(T); f = Vector(f).normalized(); p = T - f * .113
    for _ in range(2): n.letak(k, p, f, N, siku=siku); n.tunjuk(k); bpy.context.view_layer.update(); p = p + (T - titik(n, f'index_03_{k}'))
    n.letak(k, p, f, N, siku=siku); n.tunjuk(k)
def surya_di(mode='gelap', y=ATAS[1], z=ATAS[2]):
    j_ = P3.Surya((0, y, 0), 0, mode=mode); n = j_.n
    def tegak(t=0): n.diam(t * .1); n.r.location.z = n.z + z
    [o.__setattr__('visible_glossy', False) for o in list(n.o.values()) + list(j_.hd.children) + list(j_.kp.children)]; tegak(); return j_, n, tegak
def telinga_surya(j_, H, k='r', q=1):
    """HP digenggam dan menempel di sisi tudung."""
    n = j_.n; h = n.m; s = 1 if k == 'l' else -1; z = Vector((-s, -.12, 0)).normalized(); y = Vector((s * .10, .40, .90)); y = (y - z * z.dot(y)).normalized(); m = Matrix((y.cross(z), y, z)).transposed().to_4x4(); m.translation = (s * (h['a'] * 1.42 + .030), h['cy'] - .050, h['ez'] - .070); bpy.context.view_layer.update(); p = n.r.pose.bones['head']; D = n.r.matrix_world @ p.matrix @ p.bone.matrix_local.inverted() @ m; n.pegang(k, H.e, D, 'hp', siku=arah(n, (.9 * s, -.2, -1)))
def lampu_atas(k=1): light('AREA', (-.36, 5.9, 4.9), 12 * k, BR, .3, target=(0, 6.66, 4.2), gl=False); light('AREA', (.34, 5.0, 3.2), 12 * k, KN, .3, target=(0, 6.66, 3.9), gl=False)
def bibir_tangga():
    """Garis terang di tepi tiap anak tangga supaya tangganya terbaca dari atas."""
    balok([(0, 3.735 + i * .25, .203 + i * .2, .98, .028, .008) for i in range(12)] + [(0, 6.72, 2.403, .98, .028, .008)], mat('bibir_t', (.42, .40, .34), .7), None, 'bibir')
# ---------- shot
def rani_licik(s, lens, cam, tgt, awal):
    R, r, n, H, P, c = V3.rani_bt_hp(gbr_cctv('rani_tangga', 'u1.png', '00.09'), 1.0, lens); muka(n, 6, (-.7, -.6, .2), KN); g = light('AREA', tuple(P.translation + P.to_3x3() @ Vector((0, 0, .04))), .7, GC, .10, target=tuple(titik(n, 'head', False)), gl=False)
    def u(t, d): q = ease((t - .75) / .6) if awal else 1; n.diam(t * .3); n.kepala(x=15 - 13 * q, z=24 * q - (0 if awal else 6 * ease((t - .9) / .5))); lirik(n, .0012 * (1 - q) - (.0018 * ease((t - 1.2) / .3) if awal else .0018), -.0012 * (1 - q)); pegang_hp(n, H, hp_dada(n, .28, .25)); n.rileks('l'); ucap(n, s, t, takut=.30 * (1 - q) + .08, marah=.25 * q, senyum=.20 * q); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((cam[0] + .08 * e + a, cam[1] + .04 * e, cam[2] + b), tgt)
    return u
def s01a(): return rani_licik('s01a', 50, (1.22, 8.45, 1.42), (2.62, 9.22, 1.22), True)
def s01b(): return rani_licik('s01b', 80, (1.42, 8.70, 1.42), (2.62, 9.22, 1.33), False)
def jas_jalan_hp(lens, cam, tgt, y0, v=.42, x=.80):
    K = kamar(.8, pintu=1.45, jam='00.05'); R = ruang_t(1.2); light('AREA', (-.9, 7.2, 2.4), 22, KN, .9, target=(.8, 6.2, 1.1), gl=False); light('AREA', (2.0, 5.2, 2.2), 10, BR, .7, target=(.8, 6.2, 1.2), gl=False); j_, n = jas_diri(x, y0, pi); H = Ponsel(gbr_cctv('rani_tangga', 'u1.png', '00.09'), .9); g = light('AREA', (0, 0, 0), 1.6, GC, .12, gl=False); c = Cam(lens)
    def u(t, d): j = v * t; n.r.location.x, n.r.location.y = x + .10 * j, y0 + j; n.langkah(j, 0, .25); n.kepala(x=20 + 2 * sin(t * 2), z=-4); P = hp_dada(n, .33, .30); pegang_hp(n, H, P); n.rileks('l'); g.location = P.translation + P.to_3x3() @ Vector((0, 0, .04)); g.rotation_euler = (titik(n, 'head', False) - g.location).to_track_quat('-Z', 'Y').to_euler(); j_.ayun(j, t); j_.akhir(); a, b = shake(t, .005); e = ease(t / d); c.at((cam[0] + .08 * e + a, cam[1], cam[2] + b), (tgt[0], tgt[1] + .5 * j, tgt[2]))
    return u
def s02a(): return jas_jalan_hp(30, (-1.35, 9.75, 1.55), (.75, 5.8, 1.02), 5.0)
def s02b(): return jas_jalan_hp(52, (1.55, 9.1, 1.30), (.95, 6.1, 1.58), 5.7, .34)
def s02c(): return V3.s12b()
def s03a():
    K = kamar(.9, pintu=1.45, jam='00.05'); R = ruang_t(1.15); a0, a1 = Vector((1.35, 7.4)), Vector((.86, 5.3)); dr = a1 - a0; L = dr.length; rz = math.atan2(dr.x, -dr.y); r = Rani((*a0, 0), rz); n = r.n; light('AREA', (-.5, 5.0, 2.1), 14, KN, .6, target=(1.1, 6.6, 1.2), gl=False); c = Cam(37)
    def u(t, d): j = min(L, L * t / (d + .1)); p = a0 + dr * (j / L); n.r.location.x, n.r.location.y = p; n.langkah(j, 0, .6); n.kepala(z=16 * sin(t * 1.5), x=3); [n.rileks(k) for k in 'lr']; ucap(n, 's03a', t, takut=.35, marah=.12); r.akhir(t, .1); a, b = shake(t, .006); c.at((.15 + a, 4.40, 1.42 + b), (p.x - .04, p.y, 1.14))
    return u
def s03b():
    K, R, c = pintu_jaga_cctv(); c.d.lens = 32; r = Rani((.95, 5.5, 0), .10); n = r.n
    def u(t, d): j = min(.85 * t, 2.0); n.r.location.x, n.r.location.y = .95 - .12 * j, 5.45 - j; n.langkah(j, 0, .6); n.kepala(x=4, z=10 * sin(t * 2)); [n.rileks(k) for k in 'lr']; r.akhir(t, .1); e = ease(t / d); c.at((-.75 + .08 * e, 7.35 - .20 * e, 2.30), (.70, 4.6, 1.28))
    return u
def s04a():
    K = kamar(1.0, pintu=1.45, jam='00.06'); R = ruang_t(1.2); j_, m = jas_diri(.74, 5.4, 0); r = Rani((1.56, 7.05, 0), .45); n = r.n; light('AREA', (-.8, 6.4, 2.3), 22, KN, .8, target=(.9, 5.0, 1), gl=False); light('AREA', (2.6, 8.8, 2.0), 8, BR, .6, target=(1.6, 7.5, 1.3), gl=False); c = Cam(33)
    def u(t, d): j = 1.0 * t; y = 5.15 - j; m.r.location.x, m.r.location.y = .72, y; m.langkah(j, 0, .35); g = M.tunduk(y - 4.03); m.putar('spine_01', 12 * g); m.putar('spine_02', 26 * g); m.kepala(x=8 + 22 * g); j_.ayun(j, t); j_.akhir(); n.diam(t * .3); n.putar('spine_02', 5); n.kepala(x=2, z=-14); r.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((1.02 - .05 * e + a, 9.0 - .20 * e, 1.60 + b), (.98, 5.0, 1.10))
    return u
def raih_gagang(n, K, a_, w, k='r'):
    b0 = n.ambil(k); kb = pintu_luar(K, a_); nr = Vector((-sin(a_), cos(a_), 0)); n.letak(k, kb + nr * .035, -nr + Vector((0, 0, -.15)), (0, 0, -1), siku=(-.7, .3, -1)); n.genggam_gagang(k); n.pasang_pose(k, b0, n.ambil(k), w)
def s04b():
    K = kamar(1.0, pintu=1.42, jam='00.06'); R = ruang_t(1.2); r = Rani((1.05, 5.75, 0), .35); n = r.n; muka(n, 3, (-.7, -.2, .3), KN); light('AREA', (-.7, 6.0, 2.2), 14, KN, .7, target=(.8, 4.8, 1.1), gl=False); c = Cam(38); a0, a1 = Vector((1.15, 5.75)), Vector((.66, 4.62))
    def u(t, d): q = ease(t / .9); p = a0.lerp(a1, q); n.r.location.x, n.r.location.y = p; n.r.rotation_euler.z = -.40 + .40 * ease(t / .5) - .10; n.langkah(1.23 * q, .25, .8) if q < .98 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); n.putar('spine_01', 10 * q); K.buka(1.42 - .10 * ease((t - 1.1) / .4)); n.rileks('l'); raih_gagang(n, K, K.p.rotation_euler.z if hasattr(K.p, 'rotation_euler') else 1.42, ease((t - .55) / .4)); n.kepala(x=4, z=-6); ucap(n, 's04b', t, takut=.5, marah=.2); r.akhir(t, .5 * (1 - q) + .05); a, b = shake(t, .007); e = ease(t / d); c.at((-1.05 + .08 * e + a, 6.75 - .08 * e, 1.42 + b), (1.12 - .42 * ease(t / 1.0), 5.65 - 1.0 * ease(t / 1.0), 1.06))
    return u
def s05a():
    K = kamar(1.1, pintu=1.32, jam='00.06'); R = ruang_t(1.3); r = Rani((.66, 4.62, 0), 0); n = r.n; light('AREA', (-.6, 6.6, 2.3), 28, KN, .9, target=(.75, 4.4, 1.0), gl=False); light('AREA', (1.9, 6.2, 1.5), 9, BR, .7, target=(.7, 4.6, 1.0), gl=False); c = Cam(27); tb = max(.55, W('s05a', 'kubanting', .9))
    def u(t, d):
        q = ease((t - tb + .42) / .42); a_ = 1.32 * (1 - q); K.buka(a_); n.diam(t * .3); n.r.location.y = 4.62 + .22 * q; n.r.location.z = n.z; n.putar('spine_01', 12 * (1 - q) - 8 * q * (1 - ease((t - tb) / .4))); raih_gagang(n, K, a_, 1); n.rileks('l'); n.kepala(x=4); n.ekspresi(takut=.6, marah=.35, bicara=.2, kedip=kd(t)); r.akhir(t, .3); h = max(0, 1 - (t - tb) * 5) * (t > tb); a, b = shake(t, .006 + .022 * h); e = ease(t / d); c.at((-.38 + .06 * e + a, 6.15 - .12 * e, .38 + b), (.66, 4.35, 1.14))
    return u
def s05b(): return V2.s12b()
def s05c():
    K = kamar(1.0, pintu=0, jam='00.06'); R = ruang_t(1.2); r = Rani((.72, 4.80, 0), 0); n = r.n; muka(n, 12, (-.6, -.6, .25), KN); light('AREA', (-1.0, 7.0, 2.4), 14, KN, .8, target=(.8, 6.2, 1), gl=False); c = Cam(31)
    def u(t, d): j = min(.34 * max(0, t - .15), .8); w = ease((t - 1.5) / .7); n.r.location.x, n.r.location.y = .72 + .15 * w, 5.00 + j; n.r.rotation_euler.z = .7 * w; n.langkah(-j, 0, .3) if 0 < j < .8 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); n.kepala(x=2, z=20 * w); [n.rileks(k) for k in 'lr']; ucap(n, 's05c', t, takut=.45, marah=.1); r.akhir(t, .1); a, b = shake(t, .006); e = ease(t / d); c.at((.20 + a, 4.16 + .02 * e, 1.40 + b), (.80 + .12 * w, 5.1 + j, 1.14))
    return u
def jongkok_w(n, w, maju=14):
    """Dari berdiri (w 0) ke berlutut (w 1)."""
    z0 = n.z; B_ = n.r.data.bones; z1 = .080 * n.S - B_['calf_l'].head_local.z; n.r.location.z = z0 + (z1 - z0) * w; [(n.putar('calf_' + k, 88 * w), n.putar('foot_' + k, 55 * w), n.putar('thigh_' + k, 0, 4 * w * q)) for k, q in (('l', 1), ('r', -1))]; n.putar('spine_01', maju * w); n.putar('spine_02', maju * .6 * w)
def ruang_g(kuat=1): sg(); R = P5.RuangG(1.2 * kuat); light('AREA', (1.6, 5.2, 2.75), 21 * kuat, BR, 1.6, target=(-.4, 8.6, .6), gl=False); return R
def s06a():
    R = ruang_g(1.15); a0, a1 = Vector((1.05, 8.05)), Vector((2.36, 9.16)); dr = a1 - a0; L = dr.length; rz = math.atan2(dr.x, -dr.y); r = Rani((*a0, 0), rz); n = r.n; light('AREA', (.9, 9.9, 2.0), 16, KN, .6, target=(2.6, 9.2, .8), gl=False); light('AREA', (1.4, 7.6, 1.8), 7, BR, .5, target=(2.5, 9.1, .8), gl=False); c = Cam(28)
    def u(t, d): q = min(1, t / .95); w = ease((t - .95) / .55); p = a0 + dr * q; n.r.location.x, n.r.location.y = p; n.r.rotation_euler.z = rz + (pi / 2 - .1 - rz) * ease((t - .7) / .5); n.langkah(L * q, .7, 1) if q < 1 else n.diam(); jongkok_w(n, w) if q >= 1 else None; n.kepala(x=4 + 6 * w, z=8 * sin(t * 2) * w); b0 = n.ambil('r'); n.letak('r', (2.93, 9.02, .66), (.75, 0, .6), (1, 0, -.1), siku=(-.2, -.9, -.8)); n.rileks('r', .5); n.pasang_pose('r', b0, n.ambil('r'), ease((t - 1.5) / .5)); n.rileks('l'); n.ekspresi(takut=.5, kaget=.2, kedip=kd(t)); r.akhir(t, .5 * (1 - w)); a, b = shake(t, .007); e = ease(t / d); c.at((.35 + .20 * e + a, 10.05, 1.42 + b), (1.40 + .95 * ease(t / 1.2), 8.45 + .55 * ease(t / 1.2), .90))
    return u
def s06b():
    R = ruang_g(1.1); r = Rani((0, 0, 0)); n = r.n; berlutut(n, 2.36, 9.12, pi / 2 + .1, 10); light('AREA', (2.2, 8.4, 1.5), 8, KN, .3, target=(2.95, 9.1, .93), gl=False); light('AREA', (2.0, 9.6, 1.3), 3, BR, .3, target=(2.95, 9.1, .93), gl=False); tl = TL('r'); c = Cam(52)
    def u(t, d): q = ease((t - .55) / .8) * .9; R.kunci(1 - q); berlutut(n, 2.36, 9.12, pi / 2 + .1, 10); n.kepala(x=16, z=-8); bpy.context.view_layer.update(); K_ = R.gr.matrix_world @ Vector((-.050, .06, .013)); n.pegang('r', tl, bk(0, (-1, 0, .25), (0, 0, 1), K_), 'kunci', siku=(-.3, -.9, -.8)); n.rileks('l'); n.ekspresi(takut=.5, kedip=kd(t)); r.akhir(t, .1); a, b = shake(t, .003); e = ease(t / d); c.at((2.36 + .05 * e + a, 8.52 + .04 * e, 1.24 + b), (2.95, 9.08 + .13 * q, .93))
    return u
def s07a():
    G = gudang(1.25); bibir_tangga(); y0 = 6.74; G.p.location.y = y0; [o.__setattr__('hide_render', False) for o in G.p.children]; m = G.m; balok([(q * .45, y0, 3.3, .16, .07, 1.8) for q in (-1, 1)] + [(0, y0, 4.62, 1.06, .07, 1.2)], m['kg'], None, 'kusen_k2'); r = Rani((-.27, 7.22, 0), 0); n = r.n; light('AREA', (0, 7.5, 4.9), 9, BR, .4, target=(0, 6.9, 3.4), gl=False); light('AREA', (.3, 5.2, 3.6), 30, KN, .4, target=(0, 5.6, 1.6), gl=False); light('AREA', (.35, 7.5, 3.9), 7, KN, .3, target=(-.1, 7.0, 3.5), gl=False); c = Cam(23); tb = max(.3, W('s07a', 'kubuka', .5) - .1)
    def u(t, d): q = ease((t - tb) / 1.3); a_ = 1.48 * q; G.p.rotation_euler.z = a_; n.diam(t * .3); n.r.location.z = n.z + 2.4; n.putar('spine_01', 16); n.putar('spine_02', 14); n.kepala(x=10, z=6); ar = Vector((-cos(a_), -sin(a_), 0)); nr = Vector((sin(a_), -cos(a_), 0)); w = 1 - ease((t - tb - .75) / .5); b0 = n.ambil('r'); n.letak('r', Vector((.36, y0, 2.4)) + ar * .58 - nr * .040 + Vector((0, 0, 1.02)), (0, -.15, 1), nr, siku=(-.8, .3, -.8)); n.rileks('r', .35); n.pasang_pose('r', b0, n.ambil('r'), w); n.rileks('l'); r.akhir(t, .05); a, b = shake(t, .005); e = ease(t / d); c.at((.24 + a, 7.66, 4.12 + b), (.06, 5.6, 1.95 - .25 * e))
    return u
def s07b():
    G = gudang(1.25); bibir_tangga(); r = Rani((0, 6.3, 0), 0); n = r.n; light('AREA', (0, 7.3, 5.0), 45, BR, .4, target=(0, 5.2, 1.8), gl=False); light('AREA', (.3, 4.6, 3.6), 26, KN, .3, target=(0, 5.2, 1.4), gl=False); c = Cam(28)
    def u(t, d): y = 6.35 - .42 * t; n.r.location.x = .10 + .02 * sin(t * 2); n.r.location.y = y; n.langkah(.42 * t * 1.15, 0, .35); z = P4.tinggi_anak(y + .02); n.r.location.z += z; n.kepala(x=16, z=6 * sin(t * 1.3)); n.letak('l', (.480, y - .26, z + 1.12 + .02 * sin(t * 4)), (-.05, -1, .25), (1, 0, 0), siku=(.4, .5, -1)); n.rileks('l', .4); n.rileks('r'); n.ekspresi(takut=.6); r.akhir(t, .1); G.A.update(t); a, b = shake(t, .006); e = ease(t / d); c.at((-.16 + a, 7.45 - .25 * e, 4.55 - .15 * e + b), (.04, 4.9 - .3 * e, 2.0 - .25 * e))
    return u
AR, AS = Vector((.12, 2.40)), Vector((-.62, 1.52))
def peluk_berdua():
    r = Rani((*AR, 0), 0); s_ = Sari((0, 0, 0)); n, m = r.n, s_.n; dr = (AS - AR).normalized(); rz = math.atan2(dr.x, -dr.y); n.r.rotation_euler.z = rz; m.r.rotation_euler.z = rz + pi; l = Vector((cos(rz), sin(rz), 0)); D = Vector((dr.x, dr.y, 0)); E_ = AR + dr * .30 - Vector((l.x, l.y)) * .165
    def u(t, tk, bicara=None):
        q = min(1, max(0, t / tk)); f = 1 - (1 - q) ** 1.6; p = AS.lerp(E_, f); w = ease((t - tk + .30) / .35); m.r.location.x, m.r.location.y = p; jl = (E_ - AS).length * f; m.langkah(jl, .5, 1) if q < 1 else (m.diam(t * .3), None); q >= 1 and m.r.location.__setattr__('z', m.z); m.putar('spine_01', 26 * (1 - f) + 5); m.putar('spine_02', 14 * (1 - f)); m.putar('spine_03', 2 * sin(t * 7) * (q >= 1)); n.diam(t * .3); h = max(0, 1 - abs(t - tk - .1) * 6); n.putar('spine_02', 3 - 5 * h); n.kepala(x=4 * w, z=0); m.kepala(x=-4 * w, z=0); bpy.context.view_layer.update(); pn, pm = titik(n, 'spine_03', False), titik(m, 'spine_03', False)
        for k, s in (('l', 1), ('r', -1)):
            b0 = n.ambil(k); n.letak(k, pm + D * .135 - l * .02 + l * s * .05 + Vector((0, 0, .06 * s - .02)), -l * s + Vector((0, 0, .30)), -D, siku=l * s * 1.2 + Vector((0, 0, -.8))); n.rileks(k, .8); n.pasang_pose(k, b0, n.ambil(k), w)
            b0 = m.ambil(k); m.letak(k, pn - D * .150 + l * .02 - l * s * .05 + Vector((0, 0, .06 * s)), l * s + Vector((0, 0, .30)), D, siku=-l * s * 1.2 + Vector((0, 0, -.8))); m.rileks(k, .8); m.pasang_pose(k, b0, m.ambil(k), w)
    return r, s_, u, l, D
def s08a():
    G = gudang(1.85); G.l.data.energy *= .30; r, s_, u0, l, D = peluk_berdua(); c = Cam(28); tk = max(.9, W('s08a', 'langsung', 1.2))
    def u(t, d): u0(max(0, t - .1), tk); s_.n.ekspresi(sedih=.8, takut=.2, kedip=kd(t)); r.n.ekspresi(kaget=.4, sedih=.25, kedip=kd(t)); r.akhir(t, .1); s_.akhir(t, .3 * (t < tk) + .03); G.A.update(t); a, b = shake(t, .005); e = ease(t / d); c.at((1.05 - .08 * e + a, .28 + .10 * e, 1.50 + b), (-.16, 2.05, .98))
    return u
def s08b():
    G = gudang(1.1); r, s_, u0, l, D = peluk_berdua(); u0(5, 1); bpy.context.view_layer.update(); h = titik(s_.n, 'head', False); light('AREA', tuple(h + l * -.7 - D * .5 + Vector((0, 0, .25))), 4, KN, .3, target=tuple(h), gl=False); c = Cam(56)
    def u(t, d): u0(5 + t, 1); ucap_tokoh(s_.n, 'SARI', 's08b', t, sedih=.65, senyum=.10); r.n.ekspresi(sedih=.3, kedip=kd(t)); r.akhir(t); s_.akhir(t); a, b = shake(t, .004); e = ease(t / d); q = h + (-D * .80 - l * .62) * (1.12 - .08 * e); c.at((q.x + a, q.y, h.z + .16 + b), (h.x, h.y, h.z + .04))
    return u
PR, PS = Vector((.34, 1.95)), Vector((-.32, 1.95))      # berhadapan, Rani kanan layar
def berhadapan(jarak=0):
    r = Rani((PR.x + jarak, PR.y, 0), hadapkan(PR, PS)); s_ = Sari((PS.x, PS.y, 0), hadapkan(PS, PR)); return r, s_, r.n, s_.n
def pegangan(n, m, t):
    """Sari menggenggam kedua tangan Rani: telapak bertemu, jari saling melingkar."""
    c_ = Vector((.02, 1.95, .98 + .012 * sin(t * 3)))
    for k, km, y in (('l', 'r', -.095), ('r', 'l', .095)): p = c_ + Vector((0, y, 0)); n.letak(k, p + Vector((.022, 0, -.024)), (-1, 0, .10), (0, 0, 1), siku=(.5, y * 6, -1)); n.jari(k, 14, 6); m.letak(km, p + Vector((-.012, 0, .024)), (1, 0, -.10), (0, 0, -1), siku=(-.5, y * 6, -1)); m.jari(km, 40, 30)
def sari_bicara(s, lens, cam, tgt):
    G = gudang(1.1); r, s_, n, m = berhadapan(); muka(m, 2.5, (.45, -.85, .2), KN); c = Cam(lens)
    def u(t, d): n.diam(t * .3); m.diam(t * .3 + 1); m.putar('spine_03', 4 + 2 * sin(t * 3)); m.kepala(x=-4 + 3 * sin(t * 2), z=5 * sin(t * 1.3)); n.kepala(x=6); pegangan(n, m, t); ucap_tokoh(m, 'SARI', s, t, sedih=.70, takut=.2); n.ekspresi(takut=.4, sedih=.3, kedip=kd(t)); r.akhir(t); s_.akhir(t); G.A.update(t); a, b = shake(t, .004); e = ease(t / d); c.at((cam[0] + a, cam[1] + .10 * e, cam[2] + b), tgt)
    return u
def s09a(): return sari_bicara('s09a', 38, (.42, .30, 1.42), (-.06, 1.95, 1.12))
def s09b(): return sari_bicara('s09b', 58, (.62, .62, 1.42), (-.27, 1.95, 1.27))
def s10a():
    G = gudang(1.1); r, s_, n, m = berhadapan(); muka(n, 3.5, (-.5, -.8, .2), KN); c = Cam(60)
    def u(t, d): n.diam(t * .3); m.diam(t * .3 + 1); m.kepala(x=4); q = ease((t - 1.3) / 1.0); n.kepala(x=4 - 2 * q, z=-6 + 14 * q); ucap(n, 's10a', t, sedih=.25 * (1 - q), senyum=.12 * (1 - q), takut=.15 + .65 * q, kaget=.35 * q); pegangan(n, m, t); r.akhir(t); s_.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((-.42 + .04 * e + a, .72 + .08 * e, 1.46 + b), (.32, 1.95, 1.30))
    return u
def pov_bawah(img, k=.9, jauh=(.36, .31), maju=.40, turun=.22, x=.30, y=1.75, rz=0):
    G = gudang(.95); r = Rani((x, y, 0), rz); n = r.n; H = Ponsel(img, k); n.kepala(x=20); P = hp_dada(n, maju, turun, condong=.62); sembunyi_muka(n); light('AREA', tuple(P.translation + Vector((-.3, -.4, .5))), 4, KN, .3, target=tuple(P.translation), gl=False); c = Cam(44)
    def f(t, d, gt=0): n.diam(t * .3); n.kepala(x=20); Q = P.copy(); Q.translation = P.translation + Vector((.0022 * sin(t * 95), 0, .0016 * sin(t * 80))) * gt; pegang_hp(n, H, Q); n.rileks('l'); r.akhir(t); di_layar(n, t, d, c, P, jauh)
    return n, H, P, c, f
def s10b():
    n, H, P, c, f = pov_bawah(gbr_chat('Sari', [['Ran, mau kerja', 'nggak?'], ['Jaga vila, gampang.'], ['Cuma semalam kok.']], 'c1.png'), .8)
    def u(t, d): f(t, d); n.ketik_hp('r', .25 + .6 * ease((t - .3) / .9)); return None
    return u
def s11a():
    G = gudang(1.1); r, s_, n, m = berhadapan(-.03); muka(m, 2.5, (.5, -.8, .2), KN); c = Cam(40)
    def u(t, d):
        n.diam(t * .3); m.diam(t * .3 + 1); n.kepala(x=5, z=3); n.putar('spine_03', 3 * max(0, sin(t * 4))); m.kepala(x=-3 + 5 * ease((t - 1.6) / .4)); bpy.context.view_layer.update()
        for k, km in (('l', 'r'), ('r', 'l')): p = titik(m, 'upperarm_' + km, False); w = ease((t - .05) / .45); b0 = n.ambil(k); n.letak(k, p + Vector((.030, 0, .062)), (-1, (.25 if k == 'l' else -.25), -.05), (-.15, 0, -1), siku=(.4, (-.8 if k == 'l' else .8), -.8)); n.jari(k, 26, 14); n.pasang_pose(k, b0, n.ambil(k), .55 + .45 * w)
        [m.rileks(k) for k in 'lr']; ucap(n, 's11a', t, takut=.6, marah=.1); m.ekspresi(takut=.7, sedih=.4, bicara=.45 * ease((t - d + .75) / .3), kedip=kd(t, 4)); r.akhir(t); s_.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.12 + a, .30 + .12 * e, 1.45 + b), (.02, 1.95, 1.17))
    return u
def s11b():
    n, H, P, c, f = pov_bawah(gbr_telepon(), .62); tm = max(.15, W('s11b', 'bunyi', 1.4) - 1.0)
    def u(t, d): on = t > tm; g = on and (t - tm) % 1.1 < .72; f(t, d, 1 if g else 0); kuat_layar(H.o, (.68 if g else .50) if on else .004)
    return u
def berdampingan(hp=True):
    r = Rani((.24, 1.95, 0), .10); s_ = Sari((-.34, 2.02, 0), .35); hp and r.hpt('r'); return r, s_, r.n, s_.n
def dada(m, t):
    """Sari mengepalkan kedua tangan rapat di dada."""
    bpy.context.view_layer.update(); f, l = arah(m, (0, -1, 0)), arah(m, (1, 0, 0)); p = titik(m, 'neck_01', False) + f * .155 + Vector((0, 0, -.13)); [(m.letak(k, p + l * s * .030 + Vector((0, 0, -.012 if s > 0 else .012)), -l * s * .7 + Vector((0, 0, .8)), -f, siku=l * s * .7 + Vector((0, 0, -1))), m.jari(k, 58, 30)) for k, s in (('l', 1), ('r', -1))]
def rani_sari_telp(s, lens, cam, tgt):
    G = gudang(1.1); r, s_, n, m = berdampingan(); muka(n, 3.5, (-.5, -.9, .2), KN); muka(m, 2.2, (.3, -.9, .2), KN); c = Cam(lens)
    def u(t, d): n.diam(t * .3); n.kepala(x=3, z=-12 * ease((t - .8) / .6)); n.rileks('l'); n.ekspresi(takut=.55, kaget=.25 * ease((t - 1.0) / .4), kedip=kd(t)); r.akhir(t); m.diam(t * .3 + 1); m.kepala(x=3, z=6 + 17 * sin(t * 6.4) * ease((t - .35) / .4)); dada(m, t); m.ekspresi(takut=1, sedih=.4, kedip=kd(t, 4)); s_.akhir(t, .12); G.A.update(t); a, b = shake(t, .005); e = ease(t / d); c.at((cam[0] + a, cam[1] + .10 * e, cam[2] + b), tgt)
    return u
def s12a(): return rani_sari_telp('s12a', 37, (-.02, .22, 1.42), (-.04, 1.98, 1.14))
def s12b(): return rani_sari_telp('s12b', 45, (.02, .30, 1.45), (-.06, 1.98, 1.25))
def s13a():
    G = gudang(1.05); r, s_, n, m = berdampingan(); muka(n, 3.5, (-.55, -.85, .2), KN); c = Cam(56); tk = W('s13a', 'satu', 1.9)
    def u(t, d): n.diam(t * .3); q = ease((t - tk + .1) / 1.2); n.kepala(x=3 + 3 * q, z=-14 * q); n.rileks('l'); A = r.di_telinga(); D = A.copy(); D.translation = A.translation + arah(n, (-.13, -.15, -.10)); D = antara_m(D, hp_dada(n, .30, .16), .45); ucap(n, 's13a', t, takut=.6 + .2 * q, kaget=.3 * q); r.akhir(t, dunia=antara_m(A, D, q)); m.diam(t * .3 + 1); dada(m, t); m.kepala(x=2, z=20); m.ekspresi(takut=1, kedip=kd(t, 4)); s_.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((-.02 + a, .55 + .08 * e, 1.45 + b), (.18, 1.95, 1.27))
    return u
def s13b():
    G = gudang(1.0); j_, n, tegak = surya_di('gelap', 7.22); [o.__setattr__('visible_camera', False) for o in bpy.context.scene.objects if o.type in ('MESH', 'CURVE', 'CURVES') and (o.name.startswith('jas') or o.name.split('.')[0] in ('tudung', 'bahu', 'rok_jas', 'ball', 'tube') and o.parent in (j_.hd, j_.kp, n.r))]; [o.__setattr__('visible_camera', False) for e in (j_.hd, j_.kp, n.r) for o in e.children]; light('POINT', (.22, 4.3, 2.05), 130, KN, .04, gl=False); balok([(0, 7.60, 3.75, 1.02, .02, 2.7)], mat('dinding_t', (.42, .38, .30), .9, color2=(.34, .31, .25), nscale=2), None, 'dinding_bayang'); c = Cam(33)
    def u(t, d): tegak(t); n.r.location.x = -.70 + .52 * ease((t - .1) / 1.5); n.kepala(x=6); j_.ayun(.3 * t, t); j_.akhir(); G.A.update(t); a, b = shake(t, .005); e = ease(t / d); c.at((.10 + a, 2.75 + .25 * e, .62 + b), (0, 6.6, 3.05))
    return u
def s14a():
    G = gudang(1.05); r = Rani((-.22, 1.95, 0), .1); s_ = Sari((.32, 1.90, 0), -.2); n, m = r.n, s_.n; light('AREA', (.4, 3.6, 2.1), 13, KN, .4, target=(0, 1.95, 1.3), gl=False); H = Ponsel(gbr_telepon(), .5); c = Cam(37)
    def u(t, d):
        q = ease((t - .25) / .75); n.r.rotation_euler.z = .1 + (pi - .15) * q; m.r.rotation_euler.z = -.2 - (pi - .35) * ease((t - .35) / .75)
        for x, w in ((n, q), (m, q)): x.langkah(.22 * w, 0, .1) if .02 < w < .98 else (x.diam(t * .3), x.r.location.__setattr__('z', x.z))
        n.kepala(x=-14 * q, z=18 * sin(pi * q)); m.kepala(x=-14 * q, z=-18 * sin(pi * q)); pegang_hp(n, H, hp_dada(n, .26, .34)); n.rileks('l'); dada(m, t); n.ekspresi(takut=.7, kaget=.6 * q, kedip=kd(t)); m.ekspresi(takut=1, kaget=.4 * q, kedip=kd(t, 4)); r.akhir(t, .2 * (1 - q) + .03); s_.akhir(t, .2 * (1 - q) + .03); a, b = shake(t, .005); e = ease(t / d); c.at((.06 + a, 3.85 - .08 * e, 1.78 + b), (.04, 1.95, 1.22))
    return u
def s14b():
    G = gudang(.95); lampu_atas(3.6); light('AREA', (.25, 5.2, 4.3), 14, KN, .3, target=(0, 6.66, 3.6), gl=False); j_, n, tegak = surya_di('gelap'); H = Ponsel(gbr_telepon(), .8); c = Cam(42)
    def u(t, d): tegak(t); n.kepala(x=12 + 3 * ease((t - .8) / .8), z=0, y=5 * ease((t - 1.0) / .8)); telinga_surya(j_, H); n.rileks('l'); j_.ayun(0, t * .5); j_.akhir(); a, b = shake(t, .005); e = ease(t / d); c.at((.08 + a, 2.75 + .60 * e, .92 + .22 * e + b), (0, 6.66, 3.40 + .10 * e))
    return u
def buka_tudung(lens, cam, tb, lama=1.7, terang=1.0, beku=None):
    """Dua tangan memegang tepi tudung lalu menurunkannya ke belakang."""
    G = gudang(.9); j_, n, tegak = surya_di('buka'); n.kepala(x=8); j_.akhir(0); bpy.context.view_layer.update(); h = titik(n, 'head', False); m_ = n.m; ku = light('AREA', tuple(h + Vector((.42, -.75, .12))), 5, KN, .25, target=tuple(h + Vector((0, 0, .06))), gl=False); light('AREA', tuple(h + Vector((-.40, -.05, .55))), 13, BR, .25, target=tuple(h), gl=False); lk = light('AREA', tuple(h + Vector((-.38, -1.1, -.1))), 0, KN, .3, target=tuple(h), gl=False); light('AREA', (0, 7.15, 4.85), 12, KN, .5, target=(0, 7.75, 3.5), gl=False); o0, V0 = j_.V0[0]; ix = {k: int(np.argmin(np.linalg.norm(V0 - np.array([s * m_['a'] * 1.36, m_['cy'] - m_['b'] * .55, m_['ez'] + .05]), axis=1))) for k, s in (('l', 1), ('r', -1))}; c = Cam(lens)
    def u(t, d):
        q = beku if beku is not None else ease((t - tb) / lama); tegak(t); n.kepala(x=8 - 4 * q); j_.q = q; j_.akhir(t); bpy.context.view_layer.update(); naik = 1 if beku is not None else ease((t - tb + .75) / .55); lep = 0 if beku is not None else ease((t - tb - .85) / .7)
        for k, s in (('l', 1), ('r', -1)): p = j_.hd.matrix_world @ o0.data.vertices[ix[k]].co; q3 = min(q, .42) / .42; n.rileks(k); b0 = n.ambil(k); n.letak(k, p + Vector((s * .020, -.030 + .02 * q3, -.030)), (-s * .15, .75, .65 - .5 * q3), (-s, .1, 0), siku=(s * 1, -.25, -.9)); n.jari(k, 44, 30); n.pasang_pose(k, b0, n.ambil(k), naik * (1 - lep))
        n.ekspresi(senyum=1, tertawa=.25, kedip=0); ku.data.energy = ((.35 if beku is None else 1.6) + (2.1 if beku is None else .5) * ease((q - .10) / .6)) * terang; lk.data.energy = 1.0 * ease((q - .55) / .4) * terang; j_.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((h.x + cam[0] + a, h.y - cam[1] + .16 * e, h.z + cam[2] + b), (h.x, h.y, h.z + cam[3]))
    return u
def s15a(): return buka_tudung(46, (.16, 1.62, -.10, .02), max(.55, W('s15a', 'tudungnya', .8) - .25), 1.0)
def surya_muka(s, lens, dx, jarak, dz, tz, bicara=False, miring=0):
    G = gudang(1.0); lampu_atas(.45); light('AREA', (0, 7.15, 4.85), 16, KN, .5, target=(0, 7.75, 3.5), gl=False); [light('AREA', (s_ * .46, 6.95, 4.45), 5, BR, .25, target=(s_ * .16, 6.66, 3.6), gl=False) for s_ in (-1, 1)]; j_, n, tegak = surya_di('buka'); j_.q = 1; tegak(); bpy.context.view_layer.update(); h = titik(n, 'head', False); light('AREA', tuple(h + Vector((.38, -1.0, .10))), 1.7, KN, .3, target=tuple(h), gl=False); light('AREA', tuple(h + Vector((-.7, -.6, .2))), 1.0, BR, .3, target=tuple(h), gl=False); c = Cam(lens)
    def u(t, d):
        tegak(t); n.kepala(x=9 - 2 * sin(t * 1.6), y=miring * ease((t - .3) / .9), z=3 * sin(t * 1.1)); [n.rileks(k) for k in 'lr']; ucap_tokoh(n, 'PAK SURYA', s, t, senyum=.85, tertawa=.12) if bicara else n.ekspresi(senyum=.4 + .6 * ease((t - .05) / .6), tertawa=.28 * ease((t - .1) / .6), kedip=kd(t)); j_.ayun(0, t * .5); j_.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((h.x + dx + a, h.y - jarak + .14 * e, h.z + dz + b), (h.x, h.y, h.z + tz))
    return u
def s15b(): return surya_muka('s15b', 70, .10, 1.55, -.05, .03)
def s15c(): return surya_muka('s15c', 40, .06, 2.6, -.75, -.42, miring=6)
def s16a(): return surya_muka('s16a', 62, .12, 1.55, -.06, .0, True, 5)
def s16b(): return surya_muka('s16b', 84, -.12, 1.50, -.04, .035, True, -6)
def s17a():
    G = gudang(1.0); r = Rani((.24, 1.95, 0), .05); s_ = Sari((-.32, 2.05, 0), .45); n, m = r.n, s_.n; H = Ponsel(gbr_cctv('berdua_bawah', 'd1.png', '00.13', 'CAM 4'), .8); n.kepala(x=18); P = hp_dada(n, .30, .24); g = light('AREA', tuple(P.translation + P.to_3x3() @ Vector((0, 0, .04))), 1.6, GC, .12, target=tuple(titik(n, 'head', False)), gl=False); c = Cam(43)
    def u(t, d): q = ease((t - .15) / .5); n.diam(t * .3); n.kepala(x=6 + 12 * q); D = hp_dada(n, .30, .24 + .10 * (1 - q)); pegang_hp(n, H, D); n.rileks('l'); g.data.energy = .5 * q * (.95 + .05 * sin(t * 21)); ucap(n, 's17a', t, takut=.6); m.diam(t * .3 + 1); m.kepala(x=14 * q, z=20); dada(m, t); m.ekspresi(takut=.9, sedih=.4, kedip=kd(t, 4)); r.akhir(t); s_.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.05 + a, .52 + .10 * e, 2.12 + b), (.03, 1.90, 1.17))
    return u
def duduk_berdua(xs=((-.22, .12), (.30, -.10)), y=2.25):
    r = Rani((0, 0, 0)); s_ = Sari((0, 0, 0)); n, m = r.n, s_.n
    def f(t): P3.ringkuk(n, xs[0][0], y, xs[0][1], t, 10, (8 + 3 * sin(t * 1.7), 14, 0)); P3.ringkuk(m, xs[1][0], y + .03, xs[1][1], t + 1, 14, (16 + 3 * sin(t * 2.1), -10, 0)); peluk(n); peluk(m); n.ekspresi(takut=.8, kedip=kd(t)); m.ekspresi(sedih=.8, takut=.3, kedip=kd(t, 4)); r.akhir(t); s_.akhir(t)
    return f
def s17b():
    G = cctv_bawah(); light('AREA', (0, 5.2, 4.6), 45, (1, 1, 1), .5, target=(0, 7.6, 3.2), gl=False); em = mat('ambang_t', (.9, .9, .9), .9, emit=(1, 1, 1), power=1.4, fog=False); balok([(0, 7.698, 3.23, .70, .006, 1.62)], em, None, 'terang_p'); f = duduk_berdua(((-1.02, -.3), (-.55, -.45)), 2.75); c = Cam(33)
    def u(t, d): G.p.rotation_euler.z = 1.25 * (1 - ease((t - .15) / 1.3)); f(t); G.A.update(t); e = ease(t / d); c.at((.34, .40 + .15 * e, .82), (-.10, 5.6, 1.92))
    return u
def s17c():
    G = cctv_bawah(); f = duduk_berdua(); c = Cam(36)
    def u(t, d): f(t); G.A.update(t); e = ease(t / d); c.at((-1.10 + .10 * e, .36 + .10 * e, 2.05), (.04, 2.25, .58))
    return u
def s18a():
    G = gudang(1.05); r = Rani((.62, 2.40, 0), .35); n = r.n; muka(n, 6, (-.3, -.9, .2), KN); light('AREA', (.9, 1.3, 1.9), 5, KN, .3, target=(1.45, 2.0, 1.36), gl=False); H = Ponsel(gbr_cctv('berdua_bawah', 'd1.png', '00.13', 'CAM 4'), .6); c = Cam(30)
    def u(t, d): q = ease((t - .35) / .6); n.diam(t * .3); n.r.rotation_euler.z = .35 + .55 * q; n.kepala(x=4, z=44 * q); n.putar('spine_02', 0, 0, 8 * q); pegang_hp(n, H, hp_dada(n, .26, .32)); n.rileks('l'); G.lg.data.energy = .5; ucap(n, 's18a', t, takut=.45, kaget=.25 * q); r.akhir(t, .1); G.A.update(t); a, b = shake(t, .005); e = ease(t / d); c.at((.32 + .06 * e + a, .28 + .14 * e, 1.42 + b), (1.12, 2.2, 1.20))
    return u
def s18b():
    G = gudang(1.05); r = Rani((.30, 1.95, 0), .05); n = r.n; muka(n, 5.5, (-.5, -.75, .2), KN); c = Cam(66)
    def u(t, d): n.diam(t * .3); n.kepala(x=1 + 3 * max(0, sin(t * 3)), z=3 * sin(t * 1.4), y=4 * sin(t * .9)); ucap(n, 's18b', t, takut=.5, sedih=.2); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.22 + a, .42 + .16 * e, 1.42 + b), (.30, 1.95, 1.315))
    return u
def saklar_tunjuk(lens, cam, tgt):
    G = gudang(1.0); r = Rani((.92, 2.12, 0), pi / 2 - .10); n = r.n; light('AREA', (.6, 1.2, 1.9), 7, KN, .3, target=(1.45, 2.0, 1.35), gl=False); G.lg.data.energy = .35; c = Cam(lens)
    def u(t, d): q = ease((t - .2) / .8); n.diam(t * .2); n.kepala(x=6); T = SK + Vector((-.004 - .10 * (1 - q) + .002 * sin(t * 6), 0, .004)); tunjuk_ke(n, 'r', T, (1, .10, -.06), (0, -.25, -1), (-.3, -.8, -.9)); n.rileks('l'); n.ekspresi(takut=.5); r.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((cam[0] + a, cam[1], cam[2] + b), tgt)
    return u
def s19a(): return saklar_tunjuk(36, (.86, 1.26, 1.52), (1.36, 2.0, 1.37))
def s19b():
    n, H, P, c, f = pov_bawah(gbr_cctv('berdua_bawah', 'd1.png', '00.13', 'CAM 4'), .95, (.345, .315)); return f
def s90c(): return buka_tudung(40, (.20, 1.95, -.32, -.02), 0, terang=.8, beku=.22)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
