"""Satu Menit Part 2 (tulis ulang). Set, lampu, tokoh, dan mesin tangan dari menit1v2; semua shot baru."""
import os, sys, math, json, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DV = os.path.join(B, 'menit2v2')
if 'menit_v1' not in sys.modules: sp = importlib.util.spec_from_file_location('menit_v1', B + '/menit1v2/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules['menit_v1'] = m_; sp.loader.exec_module(m_)
V1 = sys.modules['menit_v1']; from menit_v1 import *; DV = os.path.join(B, 'menit2v2'); M, P5 = V1.M, V1.P5; P2 = P5.P2; P3 = P5.P3
import bpy, numpy as np; from mathutils import Vector, Matrix
pi, sin, cos = math.pi, math.sin, math.cos; MK = -pi / 2; BR = (.62, .80, .95)
KATA, MULUT, MULUT_T = {}, {}, {}
def muat(D):
    """Waktu kata dan gerak mulut dari folder set D (dipakai W, ucap, ucap_tokoh)."""
    for d, f in ((KATA, 'kata'), (MULUT, 'mulut'), (MULUT_T, 'mulut_tokoh')): d.clear(); p = f'{D}/{f}.json'; os.path.exists(p) and d.update(json.load(open(p)))
muat(DV)
def W(s, k, d=1.0): return KATA.get(s, {}).get(k, d)
def _ucap(n, L, t, k): b, l = L[max(0, min(len(L) - 1, round(t * 30)))]; k = dict(k); k['senyum'] = min(1, k.get('senyum', 0) + .30 * l); n.ekspresi(bicara=min(1, b * 1.15), kedip=kd(t), **k)
def ucap(n, s, t, **k): _ucap(n, MULUT.get(s) or [[0, 0]], t, k)
def ucap_tokoh(n, tokoh, s, t, **k): _ucap(n, (MULUT_T.get(tokoh) or {}).get(s) or [[0, 0]], t, k)
F_ = lambda n, s: __import__('PIL.ImageFont', fromlist=['x']).truetype(f'{B}/cepat/fonts/Poppins-{n}.ttf', s)
def gbr_chat(nama, L, f, wrn=(214, 170, 60), kanan=()):
    """Layar chat: L = daftar gelembung (tiap gelembung daftar baris). kanan = nomor gelembung milik Rani."""
    from PIL import Image, ImageDraw
    A, H = 540, 1110; im = Image.new('RGB', (A, H), (14, 20, 24)); d = ImageDraw.Draw(im); d.rectangle((0, 0, A, 150), fill=(28, 40, 46)); p = V1.DV + '/foto.jpg'
    if nama == 'Sari' and os.path.exists(p): q = Image.open(p).crop((330, 385, 520, 605)).resize((104, 120)); k = Image.new('L', (104, 120), 0); ImageDraw.Draw(k).ellipse((0, 8, 104, 112), fill=255); im.paste(q, (24, 16), k)
    else: d.ellipse((24, 24, 128, 128), fill=wrn); d.ellipse((56, 44, 96, 84), fill=(230, 230, 226)); d.pieslice((40, 88, 112, 150), 180, 360, fill=(230, 230, 226))
    d.text((152, 36), nama, font=F_('Bold', 48), fill=(244, 244, 240)); d.text((152, 96), 'online', font=F_('Bold', 26), fill=(120, 210, 150)); y = 190
    for i, G in enumerate(L):
        F = F_('Bold', 46); w = int(max(F.getlength(t) for t in G)) + 52; h = 60 * len(G) + 34; x = A - w - 24 if i in kanan else 24; d.rounded_rectangle((x, y, x + w, y + h), 26, fill=(24, 84, 70) if i in kanan else (44, 62, 70)); [d.text((x + 26, y + 14 + j * 60), t, font=F, fill=(110, 190, 255) if t.startswith('cctv') else (240, 243, 240)) for j, t in enumerate(G)]; y += h + 24
    im.save('/dev/shm/' + f); return '/dev/shm/' + f
def gbr_cctv(nama, f, jam='00.04', judul='CCTV VILA'):
    """Layar HP yang memutar CCTV: gambar hijau besar dari folder cctv set ini atau set lama."""
    from PIL import Image, ImageDraw
    A, H = 540, 1110; p = next(q for q in (f'{x}/cctv/{nama}.jpg' for x in (DV, B + '/menit3v2', B + '/menit4v2', B + '/menit3', B + '/menit')) if os.path.exists(q)); g = Image.open(p).convert('RGB'); w, h = g.size; k = max(A / w, 860 / h); g = g.resize((round(w * k), round(h * k))); g = g.crop(((g.size[0] - A) // 2, (g.size[1] - 860) // 2, (g.size[0] + A) // 2, (g.size[1] + 860) // 2)); im = Image.new('RGB', (A, H), (10, 18, 14)); im.paste(g, (0, 150)); d = ImageDraw.Draw(im); d.text((28, 48), judul, font=F_('Bold', 50), fill=(150, 255, 180)); d.text((A - 28, 48), jam, font=F_('Bold', 50), fill=(220, 255, 225), anchor='ra'); d.ellipse((30, 1040, 58, 1068), fill=(235, 50, 40)); d.text((74, 1030), '1 MENIT LAGI', font=F_('Bold', 42), fill=(220, 255, 225)); im.save('/dev/shm/' + f); return '/dev/shm/' + f
def gbr_dua(a, b, f):
    """Dua layar bersebelahan; berpindah lewat uv(o, 0, .5) -> uv(o, .5, 1)."""
    from PIL import Image
    im = Image.new('RGB', (1080, 1110)); im.paste(Image.open(a).resize((540, 1110)), (0, 0)); im.paste(Image.open(b).resize((540, 1110)), (540, 0)); im.save('/dev/shm/' + f); return '/dev/shm/' + f
def sembunyi_muka(n):
    """Kamera berada di mata tokoh: rambut dan mata tidak ikut dirender."""
    nm = n.n; [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith(nm) and ('helai' in o.name or o.name.split('.')[-1] in ('mata', 'iris', 'pupil', 'gigi', 'bulumata'))]
def di_layar(n, t, d, c, P, jauh=(.38, .33), geser=(0, 0, -.006), g=.0025):
    """Kamera di mata tokoh, tegak lurus layar HP pada matriks P."""
    ms = P.to_3x3() @ Vector((0, 0, 1)); a, b = shake(t, g); f = ease(t / d); c.at(tuple(P.translation + ms * (jauh[0] + (jauh[1] - jauh[0]) * f) + Vector((a, 0, b))), tuple(P.translation + Vector(geser)))
def pintu_luar(K, a):
    """Titik kenop sisi luar (ruang tengah) saat pintu kamar jaga terbuka a radian."""
    return Vector((1.135 - .70 * cos(a), 4.0 - .70 * sin(a), 1.0)) + Vector((-sin(a), cos(a), 0)) * .058
BP = (1.35, 3.60)      # tempat Rani di balik pintu, punggung ke dinding kanan
def balik_pintu(kuat=1.1, pintu=1.42, jam='00.02', kanan=True, luar=.9, layar=('teras_mati', 'ruang', 'kolong_kosong', None), **a):
    K = kamar(kuat, pintu=pintu, jam=jam, kanan=kanan, layar=layar, **a); R = Ruang(luar); r = Rani((*BP, 0), MK); return K, R, r, r.n
def telapak_dinding(n, x=1.485, z=.92):
    for k, s in (('l', -1), ('r', 1)): n.letak(k, (x, BP[1] + s * .27, z), (0, s * .35, -1), (1, 0, 0), siku=(-.3, s * .9, -.6)); n.rileks(k, .4)
def tutup_mulut_t(n, k='r'):
    """Telapak menutup mulut memakai mesin tangan."""
    H = n.m; e = bpy.data.objects.get('mulut_t') or empty('mulut_t'); bpy.context.view_layer.update(); tempel(n, 'head', e); bpy.context.view_layer.update(); R3 = e.matrix_world.to_3x3(); q = 1 if k == 'r' else -1; hs = (R3 @ Vector((q, 0, .45))).normalized(); n.letak(k, e.matrix_world @ Vector((0, H['cy'] - H['b'] - .020, H['mz'] - .004)) - hs * .012, hs, (R3 @ Vector((0, 1, 0))).normalized(), siku=n.r.matrix_world.to_3x3() @ Vector((-.5 * q, -.6, -1))); n.jari(k, 14, 10)
def jas_diri(x, y, rz, **k): j_ = Jas((x, y, 0), rz, **k); return j_, j_.n
# ---------- shot
def s01a():
    K, r, n, ringkuk, v, vl, j_ = V1.kolong(40); c = Cam(38)
    def u(t, d): ringkuk(t); n.pasang_pose('r', v); pasang(n, 'l', vl); n.jari('l', 30); n.ekspresi(takut=1, kaget=.55, kedip=1 if 1.0 < t < 1.12 else 0); lirik(n, .0018 * ease((t - .6) / .2)); r.akhir(t); q = ease(t / 2.4); j_.n.putar('spine_03', 9 + 11 * q); j_.n.kepala(x=-22 + 16 * q, z=8); j_.akhir(); c.at((-.52 - .10 * q, -.16 + .10 * q, .64), (-.76, 1.90, .68))
    return u
def s02a():
    K = kamar(1.0, kursi=(-.10, 1.30, 2.2), layar=('teras_mati', 'ruang', 'kolong', None), jam='00.02'); r = Rani((-.42, 2.10, 0), MK - .10); n = r.n; muka(n, 9, (-.35, 1.0, .25), KN); light('AREA', (.3, 2.9, .5), 6, HG, .5, target=(-1.2, 1.8, .25), gl=False); c = Cam(37)
    def u(t, d): n.diam(t * .3); q = ease((t - 1.3) / .7); n.putar('spine_02', 10 * q); n.kepala(x=2 + 26 * q, z=-6 * q); ucap(n, 's02a', t, takut=.55, kaget=.2); r.akhir(t); kuat_layar(K.ly[2], 1.5 * (.94 + .06 * sin(t * 21))); a, b = shake(t, .004); e = ease(t / d); c.at((-.96 + a, 3.36 - .08 * e, 1.40 + b), (-.60, 2.0, 1.08))
    return u
def s02b():
    K = kamar(1.1, layar=('teras_mati', None, 'kolong', None), jam='00.02'); y, z = LY[1]; bidang([(XL - .006, y - .224, z - .168), (XL - .006, y + .224, z - .168), (XL - .006, y + .224, z + .168), (XL - .006, y - .224, z + .168)], gambar('ruang_j', 'ruang', 1.2)); o = teks('00.03', .17, mat('jam_layar', (0, 0, 0), .5, emit=(.80, 1, .84), power=3, fog=False), None, (XL + .004, y, z), (pi / 2, 0, pi / 2)); light('AREA', (-.55, 3.4, 1.9), 1.6, (1, .3, .2), .3, target=(-.55, 4, 2.2), gl=False); c = Cam(46)
    def u(t, d): q = ease((t - .7) / .8); o.hide_render = bool((t % 1) > .86); a, b = shake(t, .003); e = ease(t / d); c.at((-.22 + a, 1.05 + .15 * e, 1.42 + b), (-1.02 + .42 * q, 2.14 + 1.75 * q, 1.50 + .52 * q))
    return u
def s03a():
    K = kamar(1.1, jam='00.02', depan=True); r = Rani((-.30, 2.20, 0), MK + .15); n = r.n; muka(n, 18, (-.45, -.95, .1), KN, .5); light('AREA', (-.7, .9, 1.9), 9, BR, .7, target=(.2, 2.4, 1.0), gl=False); c = Cam(31)
    def u(t, d):
        j = min(.42 * max(0, t - .15), .95); n.r.location.x, n.r.location.y = -.30 + j * .85, 2.20 + j * .40; q = ease((t - 1.5) / .5); n.langkah(-j, 0, .3) if 0 < j < .95 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); n.kepala(x=2, z=-52 * q); n.putar('spine_03', 0, 0, -16 * q); ucap(n, 's03a', t, takut=.55); r.akhir(t, .1 + .2 * q); a, b = shake(t, .006); e = ease(t / d); c.at((-.72 + a, .72 + .08 * e, .46 + b), (.02 + .30 * e, 2.35, 1.10))
    return u
def s03b():
    R = ruang(1.15); R.buka(1.62); light('AREA', (.3, 9.2, 2.6), 34, KN, 1.0, target=(1.4, 11.4, 1.1), gl=False); light('AREA', (1.5, 14.6, 2.4), 22, BL, 1, target=(1.5, 12, 1.2), gl=False); j_, n = jas_diri(1.52, 13.0, 0); c = Cam(33); V = .66
    def u(t, d): j = V * t; y = 13.05 - j; w = ease((11.7 - y) / 1.2); n.r.location.x, n.r.location.y = 1.50 - .16 * w, y; n.langkah(j, 0, .35); g = M.tunduk(y - 12.02); n.putar('spine_01', 14 * g); n.putar('spine_02', 30 * g); n.putar('spine_03', 10 * g); n.kepala(x=6 + 24 * g, z=-14 * w); j_.ayun(j, t); j_.akhir(); a, b = shake(t, .005); e = ease(t / d); c.at((-.10 + .10 * e + a, 8.2 + .15 * e, 1.55 + b), (1.36, 11.7, 1.14))
    return u
def s03c():
    R = ruang(1.15); R.buka(1.62); light('AREA', (.5, 10.6, 1.6), 30, KN, .8, target=(1.45, 11.4, .2), gl=False); light('AREA', (1.6, 14.0, 1.6), 14, BL, 1, target=(1.5, 11.8, .2), gl=False); j_, n = jas_diri(1.48, 12.2, 0); c = Cam(36)
    def u(t, d): j = .66 * t; n.r.location.x, n.r.location.y = 1.44, 11.95 - j; n.langkah(j + .4, 0, .3); n.kepala(x=8); j_.ayun(j + .4, t); j_.akhir(); a, b = shake(t, .003); e = ease(t / d); c.at((.66 + .05 * e + a, 9.35, .24 + b), (1.42, 11.5, .40))
    return u
def s04a():
    K = kamar(1.15, jam='00.02'); ks = K.kursi(-.18, 1.86, MK); KA = mat('kursi_abu', (.120, .135, .130), .55, coat=.2); [(o.data.materials.clear(), o.data.materials.append(KA)) for o in ks.children if o.name.startswith('kursi_k')]; r = Rani((.62, 1.95, 0), MK); n = r.n; light('AREA', (-.2, 1.0, 1.7), 6, KN, .4, target=(.15, 1.9, .95), gl=False); light('AREA', (.5, 1.1, 1.2), 2, BR, .4, target=(.15, 1.9, .95), gl=False); c = Cam(40)
    def u(t, d):
        q = ease((t - .6) / 1.6); x = -.18 + .46 * q; ks.location.x = x; ks.rotation_euler.z = MK + .22 * q; j = .42 * q; n.r.location.x = .52 + j; n.langkah(-j, 0, .15) if .02 < q < .98 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); n.putar('spine_01', 12); n.putar('spine_02', 10); n.kepala(x=18); bpy.context.view_layer.update(); S = ks.matrix_world
        for k, s in (('l', -1), ('r', 1)): p = S @ Vector((-s * .13, .21, .985)); n.pegang(k, TL(k), bk(0, (0, 0, 1), (-1, 0, -.35), p), 'gagang', siku=(.3, s * .8, -.8))
        n.ekspresi(takut=.5, kedip=kd(t)); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((-.55 + .06 * e + a, .92, 1.42 + b), (.12 + .20 * e, 1.93, 1.0))
    return u
def TL(k): return bpy.data.objects.get('bantu_' + k) or empty('bantu_' + k)
def s04b():
    K, R, r, n = balik_pintu(1.25, 0); muka(n, 10, (-.8, -.7, .25), KN); c = Cam(40)
    def u(t, d):
        q = ease((t - .1) / .8); j = .40 * q; n.r.location.x = BP[0] - .40 + j; n.langkah(-j, 0, .2) if .02 < q < .98 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); b0 = {k: n.ambil(k) for k in 'lr'}; telapak_dinding(n); [n.pasang_pose(k, b0[k], n.ambil(k), ease((t - .45) / .5)) for k in 'lr']; g = ease((t - 1.3) / .4); n.kepala(x=-3, z=-40 * g * (1 - ease((t - 2.4) / .4))); n.putar('spine_03', -1.8 * sin(t * 5)); ucap(n, 's04b', t, takut=.6, kaget=.15); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((-.40 + .08 * e + a, 2.52 + .05 * e, 1.38 + b), (1.22, 3.56, 1.10))
    return u
def s05a():
    K, R, r, n = balik_pintu(1.1, 0, kanan=False, layar=('teras_mati', 'ruang', 'kolong', None)); o2 = bidang([(XL - .006, LY[2][0] - .224, LY[2][1] - .168), (XL - .006, LY[2][0] + .224, LY[2][1] - .168), (XL - .006, LY[2][0] + .224, LY[2][1] + .168), (XL - .006, LY[2][0] - .224, LY[2][1] + .168)], gambar('kol_k', 'kolong_kosong', 1.6)); light('AREA', (1.9, 2.6, 2.2), 4, BR, .5, target=(1.3, 3.5, 1.3), gl=False); c = Cam(62); tk = W('s05a', 'gambarnya', 2.2)
    def u(t, d): n.diam(t * .2); n.kepala(z=34, x=2); n.putar('spine_03', 0, 0, 10); r.akhir(t); g = t - tk; ked = int(g * 14) % 2 if 0 < g < .55 else 0; o2.hide_render = bool(g < 0 or ked); kuat_layar(K.ly[2], .15 if ked else 1.5); K.l.data.energy = 3 if ked else 9; a, b = shake(t, .004); e = ease(t / d); c.at((2.20 - .12 * e + a, 3.42, 1.60 + b), (-1.0, 1.72, 1.16))
    return u
def jongkok_meja(kepala0=2, kepala1=24, kamera=((-.30, -.62, .92), (-.55, 1.90, .62)), lens=27):
    """CCTV: orang jas hujan jongkok menengok kolong meja yang KOSONG."""
    terang_cctv([((-.75, .1, .75), (-1.0, 1.9, .42), 26, .4), ((.9, .3, 2.3), (-.4, 1.9, .6), 80, .8)]); K = Kamar(depan=False, kursi=None, nyala=.4, jam='00.03', kaki=False); j_ = Jas((0, 0, 0), 0, rok=False); j_.jongkok(-.08, 1.92, MK, 30, 26); c = Cam(lens); return K, j_, c
def s05b():
    K, j_, c = jongkok_meja()
    def u(t, d): q = ease((t - .5) / 1.3); w = sin(max(0, t - 1.6) * 2.4) * (t > 1.6); j_.n.putar('spine_03', 4 + 14 * q); j_.n.kepala(x=2 + 20 * q, z=22 * w); j_.akhir(); e = ease(t / d); c.at((-.30 - .04 * e, -.62 + .10 * e, .92), (-.55, 1.90, .60))
    return u
def rani_kepal(s, lens, cam, tgt, muk):
    K, R, r, n = balik_pintu(1.2, 0); muka(n, *muk); c = Cam(lens)
    def u(t, d):
        q = ease((t - .15) / .5); n.diam(t * .3); g = max(0, sin((t - .4) * 5.5)) * (t > .4) * (t < 2.0); n.kepala(x=1 + 9 * g, z=6); bpy.context.view_layer.update(); H = titik(n, 'neck_01', False); b0 = n.ambil('r'); n.letak('r', H + Vector((-.17, .03, -.13)), (-.25, -.85, .45), (1, -.1, .1), siku=(-.2, .7, -1)); n.jari('r', 78, 46); n.pasang_pose('r', b0, n.ambil('r'), q); ucap(n, s, t, takut=.25, marah=.10); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((cam[0] + a + .05 * e, cam[1] + .04 * e, cam[2] + b), tgt)
    return u
def s06a(): return rani_kepal('s06a', 42, (-.35, 2.62, 1.36), (1.22, 3.56, 1.12), (10, (-.8, -.7, .25), KN))
def s06b(): return rani_kepal('s06b', 56, (.02, 3.10, 1.34), (1.22, 3.58, 1.23), (8, (-.7, -.5, .2), KN))
def jas_masuk(t, n, j_, v=.75, y0=4.95, y1=3.25, x=.70, t0=.9):
    j = min(v * max(0, t - t0), y0 - y1); y = y0 - j; n.r.location.x, n.r.location.y = x, y; n.langkah(j, 0, .35) if 0 < j < y0 - y1 else (n.diam(t * .2), n.r.location.__setattr__('z', n.z)); g = M.tunduk(y - 4.03); n.putar('spine_01', 12 * g); n.putar('spine_02', 28 * g); n.kepala(x=8 + 22 * g); j_.ayun(j, t); j_.akhir(); return j
def s07a():
    K, R, r, n = balik_pintu(1.35, 0, luar=1.2); muka(n, 5, (-.8, -.7, .25), KN); light('AREA', (.2, 6.0, 2.5), 26, KN, .8, target=(.75, 4.0, .9), gl=False); light('AREA', (-.8, 1.6, 2.4), 8, BR, .7, target=(.8, 3.9, 1.1), gl=False); j_, m = jas_diri(.70, 4.95, 0); c = Cam(29); tb = W('s07a', 'kebuka', 1.6) - .45
    def u(t, d): K.buka(1.42 * ease((t - tb) / 1.3)); n.diam(t * .2); telapak_dinding(n); n.kepala(x=-4, z=-30 * (1 - ease((t - tb - .2) / .4))); n.ekspresi(takut=.9, kaget=.4 * ease((t - tb) / .3)); r.akhir(t); jas_masuk(t, m, j_, .70, t0=tb + 1.0); a, b = shake(t, .004); e = ease(t / d); c.at((-.95 + .08 * e + a, .95 + .12 * e, 1.42 + b), (.86, 3.75, 1.06))
    return u
def s07b():
    K, R, r, n = balik_pintu(1.45, 1.42, luar=1.2); light('AREA', (.1, 6.2, 1.2), 20, KN, .8, target=(.75, 3.9, .2), gl=False); light('AREA', (-.4, 1.9, 1.0), 6, BR, .5, target=(.9, 3.6, .2), gl=False); j_, m = jas_diri(.66, 4.7, 0); c = Cam(36)
    def u(t, d): n.diam(t * .2); n.r.location.z = n.z; r.akhir(t); jas_masuk(t, m, j_, .62, 4.75, 3.05, .62, -.2); a, b = shake(t, .003); e = ease(t / d); c.at((.10 + a, 2.05 + .06 * e, .20 + b), (.88, 3.75, .30))
    return u
class Rangkaian:
    """Rangkaian kunci: satu dijepit jari, tiga lagi menggantung dan berayun."""
    def __init__(s, m):
        s.k = AnakKunci(m); s.L = []; KU = mat('kuningan_t', (.72, .52, .18), .3, metal=.35, coat=.4); BS = mat('baja_t', (.42, .44, .46), .3, metal=.4, coat=.3); torus(.022, .0022, BS, s.k.g, (0, 0, -.018), 'Y', 28, 6)
        for i, (a, mt) in enumerate(((-.35, BS), (.05, KU), (.40, BS))):
            e = empty('gantung_k'); e['tempel'] = 1; torus(.011, .0034, mt, e, (0, 0, -.012), 'Y', 24, 8); tube([(0, 0, -.022), (0, 0, -.070)], .0034, mt, e); balok([(.007, 0, -.064, .013, .0035, .008), (.006, 0, -.052, .010, .0035, .006)], mt, e, 'gigi_g'); s.L.append((e, a))
    def ayun(s, t):
        s.k.gantung(t); P = s.k.g.matrix_world @ Vector((0, 0, -.038))
        for i, (e, a) in enumerate(s.L): e.matrix_world = Matrix.Translation(P) @ Matrix.Rotation(a + .34 * sin(t * 6.5 + i * .8) * math.exp(-t * .35), 4, 'Y') @ Matrix.Rotation(.5 * a, 4, 'Z')
def s07c():
    K = kamar(1.2, jam='00.02', pintu=1.42); R = Ruang(1.1); j_, n = jas_diri(.45, 3.15, .10); g = Rangkaian(K.m); tl = TL('r'); light('AREA', (-.4, 2.2, 1.6), 10, KN, .35, target=(.2, 2.8, 1.10), gl=False); light('AREA', (.9, 2.3, 1.1), 3, BR, .3, target=(.2, 2.8, 1.05), gl=False); c = Cam(60)
    def u(t, d): n.diam(t * .3); n.kepala(x=20); q = ease(t / .5); p = Vector((.12, 2.72, 1.02 + .10 * q)); n.pegang('r', tl, bk(0, (-.35, -.35, .85), (.35, 1, .2), p), 'kunci', siku=(-.9, .1, -.7)); n.rileks('l'); g.k.e.matrix_world = n.telapak('r') @ n._off('r', 'kunci'); g.ayun(t); j_.ayun(0, t); j_.akhir(); a, b = shake(t, .003); e = ease(t / d); c.at((-.02 + a, 1.72 + .10 * e, 1.16 + b), (.13, 2.74, 1.10))
    return u
def s08a():
    K, R, r, n = balik_pintu(1.25, 1.22, kanan=False); j_ = Jas((0, 0, 0), 0, rok=False); j_.jongkok(-.18, 1.88, MK, 24, 10); light('AREA', (.6, .6, 2.2), 16, BR, .7, target=(-.3, 1.9, .8), gl=False); light('AREA', (2.0, 2.7, 1.9), 6, KN, .4, target=(1.35, 3.5, 1.3), gl=False); c = Cam(34)
    def u(t, d): n.diam(t * .2); n.r.location.y = 3.66; telapak_dinding(n); n.kepala(z=38, x=3); r.akhir(t); q = ease((t - .5) / 1.0); w = ease((t - 2.4) / .5); j_.n.putar('spine_03', 6 + 14 * q - 8 * w); j_.n.kepala(x=2 + 26 * q - 20 * w, z=16 * sin(t * 1.4) * q); j_.akhir(); a, b = shake(t, .004); e = ease(t / d); c.at((2.12 - .10 * e + a, 3.30, 1.52 + b), (-.30, 2.06, .86))
    return u
def s08b():
    K = kamar(1.2, jam='00.02', depan=False, pintu=1.22); j_, n = jas_diri(-.10, 2.15, .12); H = Ponsel(gbr_chat('Rani', [['...']], 'jh.png', (150, 60, 50)), .7); light('AREA', (.9, .8, 2.0), 11, BR, .6, target=(0, 2.1, 1.3), gl=False); light('AREA', (-.9, .9, 1.4), 5, KN, .4, target=(0, 2.1, 1.2), gl=False); l = light('AREA', (0, 1.6, 1.4), 0, (.7, .88, 1), .10, gl=False); c = Cam(33); th = W('s08b', 'ngeluarin', 1.4) - .2
    def u(t, d):
        q = ease((t - .1) / .9); n.diam(t * .2); n.putar('spine_01', 34 * (1 - q)); n.putar('spine_02', 26 * (1 - q)); n.kepala(x=6 + 16 * ease((t - th) / .8)); w = ease((t - th) / .7); D = hp_dada(n, .30, .30, 'r'); S0 = D.copy(); S0.translation = D.translation + Vector((-.16, .16, -.42)); b0 = n.ambil('r'); n.pegang('r', H.e, antara_m(S0, D, w), 'hp', siku=(-.8, -.1, -1)); on = t > th + .55; kuat_layar(H.o, .75 if on else .002); l.data.energy = 5 * on; l.location = H.e.matrix_world.translation + H.e.matrix_world.to_3x3() @ Vector((0, 0, .03)); v_ = titik(n, 'head', False) - l.location; l.rotation_euler = v_.to_track_quat('-Z', 'Y').to_euler(); [o.__setattr__('hide_render', bool(t < th)) for o in H.e.children]; n.rileks('l'); j_.ayun(0, t); j_.akhir(); a, b = shake(t, .004); e = ease(t / d); c.at((.62 + a, .12 + .10 * e, 2.12 + b), (-.08, 2.08, 1.24))
    return u
def s09a():
    K, R, r, n = balik_pintu(1.3, 1.50); H = Ponsel(gbr_chat('Sari', [['...']], 'k0.png'), 1.0); kt = mat('kantong_c', (.085, .088, .095), .92, color2=(.060, .062, .068), nscale=7, bump=.3, bscale=38); g = light('AREA', (1.2, 3.3, .9), 0, (.7, .88, 1), .06, gl=False); light('AREA', (.75, 2.7, 1.25), 3.5, KN, .3, target=(1.28, 3.45, .82), gl=False); light('AREA', (1.35, 2.5, .9), 1.4, BR, .3, target=(1.3, 3.4, .8), gl=False); c = Cam(52); tg = W('s09a', 'geter', 1.3) - .15; kk = box((0, 0, 0), (.088, .118, .010), kt, None, .004, seg=3); kk['tempel'] = 1
    def u(t, d):
        n.diam(t * .2); bpy.context.view_layer.update(); T0, T1 = titik(n, 'thigh_l', False), titik(n, 'thigh_l'); z = (T0 - T1).normalized(); nrm = Vector((-.55, -.84, 0)); nrm = (nrm - z * z.dot(nrm)).normalized(); on = t > tg; v = Vector((.0022 * sin(t * 95), 0, .0012 * sin(t * 80))) * (on and (t - tg) % 1.0 < .62); P = T0.lerp(T1, .36) + nrm * .098 + v; H.e.matrix_world = bk(0, z, nrm, P + z * .010); kk.matrix_world = bk(0, z, nrm, P - z * .038 + nrm * .011); kuat_layar(H.o, .55 if on else .002); g.data.energy = .10 * on; g.location = P + z * .05 + nrm * .06; g.rotation_euler = (z * .6 - nrm).to_track_quat('-Z', 'Y').to_euler(); w = ease((t - tg - .9) / .7); n.letak('l', (1.40, 3.20, .98), (.1, -.5, -1), (1, .2, 0), siku=(-.2, -1, -.4)); n.rileks('l', .6); b0 = n.ambil('l'); n.letak('l', P + z * .085 + nrm * .035, (.10, .12, -1), -nrm, siku=(-.2, -.9, .2)); n.rileks('l', .8); n.pasang_pose('l', b0, n.ambil('l'), w); r.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((.78 + .03 * e + a, 2.62 + .06 * e, .98 + b), (P.x - .02, P.y, P.z + .06))
    return u
def rani_hp(img, k=.7, sisi='r', maju=.34, turun=.20, condong=.62, **a):
    """Rani di balik pintu memegang HP di depan dada."""
    K, R, r, n = balik_pintu(1.2, 1.50, **a); H = Ponsel(img, k); n.kepala(x=20); P = hp_dada(n, maju, turun, sisi, condong); return K, R, r, n, H, P
def s09b():
    K, R, r, n, H, P = rani_hp(gbr_chat('Sari', [['...']], 'k1.png'), .9, maju=.26, turun=.25); [o.__setattr__('hide_render', True) for o in K.p.children]; muka(n, 7, (-.6, -.7, .15), KN); g = light('AREA', tuple(P.translation + P.to_3x3() @ Vector((0, 0, .05))), .7, (.70, .88, 1), .10, target=tuple(titik(n, 'head', False)), gl=False); c = Cam(50)
    def u(t, d): q = ease((t + .1) / .6); n.diam(t * .3); n.kepala(x=6 + 14 * q); S0 = P.copy(); S0.translation = P.translation + Vector((.10, -.10, -.36)); n.pegang('r', H.e, antara_m(S0, P, q), 'hp', siku=(.2, .8, -1)); n.rileks('l'); g.data.energy = .30 * q; n.ekspresi(takut=.6, kaget=.35 * q, kedip=kd(t)); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.30 + .04 * e + a, 2.62 + .05 * e, 1.34 + b), (1.24, 3.56, 1.17))
    return u
def s09c():
    a0, b0 = gbr_chat('Sari', [['...']], 'k1.png'), gbr_chat('Sari', [['Kamu sembunyi', 'di mana?']], 'k2.png'); K, R, r, n, H, P = rani_hp(gbr_dua(a0, b0, 'k3.png'), .95, maju=.40, turun=.22); [o.__setattr__('hide_render', True) for o in K.p.children]; sembunyi_muka(n); light('AREA', tuple(P.translation + Vector((.1, -.4, .3))), 1.6, KN, .3, target=tuple(P.translation), gl=False); c = Cam(44)
    def u(t, d): n.diam(t * .3); n.kepala(x=20); n.pegang('r', H.e, P, 'hp', siku=(.2, .8, -1)); n.rileks('l'); r.akhir(t); q = t > .35; uv(H.o, .5 if q else 0, 1 if q else .5); z = 1.12 - .12 * ease((t - .35) / .25) if q else 1; kuat_layar(H.o, .95 * (1.35 if .35 < t < .5 else 1)); di_layar(n, t, d, c, P, (.355, .31))
    return u
def s10a():
    K, R, r, n, H, P = rani_hp(gbr_chat('Sari', [['Kamu sembunyi', 'di mana?']], 'k2.png'), .9, maju=.27, turun=.24); [o.__setattr__('hide_render', True) for o in K.p.children]; ms = P.to_3x3() @ Vector((0, 0, 1)); y = P.to_3x3() @ Vector((0, 1, 0)); g = light('AREA', tuple(P.translation + ms * .03), .7, (.72, .88, 1), .08, target=tuple(P.translation + ms), gl=False); light('AREA', (.5, 2.9, 1.7), 5, KN, .35, target=tuple(P.translation), gl=False); light('AREA', (.6, 4.0, 1.2), 1.5, BR, .3, target=tuple(P.translation), gl=False); c = Cam(50); tp = W('s10a', 'layarnya', .5) - .15
    def u(t, d):
        n.diam(t * .3); n.kepala(x=18); n.pegang('r', H.e, P, 'hp', siku=(.2, .8, -1)); q = ease((t - tp) / .40); b0 = n.ambil('l'); n.letak('l', P.translation + ms * (.030 + .10 * (1 - q)) - y * .010, y * .35 + Vector((0, 1, 0)), -ms, siku=(-.2, -.9, -.8)); n.jari('l', 6, 6); n.pasang_pose('l', b0, n.ambil('l'), ease((t - tp + .45) / .45)); g.data.energy = .7 * (1 - .85 * q); n.ekspresi(takut=.8, kaget=.3, kedip=kd(t)); r.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((.42 + .04 * e + a, 2.78 + .04 * e, 1.52 + b), (P.translation.x + .05, P.translation.y - .01, P.translation.z + .04))
    return u
def s10b():
    K, R, r, n, H, P = rani_hp(gbr_chat('Sari', [['Kamu sembunyi', 'di mana?']], 'k2.png'), .5, maju=.24, turun=.27); [o.__setattr__('hide_render', True) for o in K.p.children]; ms = P.to_3x3() @ Vector((0, 0, 1)); y = P.to_3x3() @ Vector((0, 1, 0)); muka(n, 4, (-.5, -.75, .12), KN); light('AREA', tuple(P.translation + ms * .05), .2, (.70, .88, 1), .10, target=tuple(titik(n, 'head', False)), gl=False); c = Cam(45)
    def u(t, d): n.diam(t * .3); n.putar('spine_02', 5); n.kepala(x=12, z=-8 * ease((t - .9) / .5)); n.pegang('r', H.e, P, 'hp', siku=(.2, .8, -1)); n.letak('l', P.translation + ms * .030 - y * .010, y * .35 + Vector((0, 1, 0)), -ms, siku=(-.2, -.9, -.8)); n.jari('l', 6, 6); ucap(n, 's10b', t, takut=.75, kaget=.15); r.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((.62 + .04 * e + a, 2.55 + .05 * e, 1.36 + b), (1.20, 3.50, 1.19))
    return u
def s11a():
    K = kamar(1.2, jam='00.02', pintu=1.42, layar=('teras_mati', 'ruang', 'kolong_kosong', None)); j_, n = jas_diri(-.15, 2.05, MK - .55); H = Ponsel(gbr_chat('Rani', [['...']], 'jh.png', (150, 60, 50)), .7); light('AREA', (.8, 1.2, 2.3), 12, BR, .6, target=(-.1, 2.1, 1.3), gl=False); light('AREA', (.6, 3.4, 2.0), 5, KN, .4, target=(-.1, 2.1, 1.4), gl=False); c = Cam(31); tk = W('s11a', 'dengar', 1.6) - .1
    def u(t, d): g = 1 - ease((t - tk) / .15); n.diam(t * .3); n.kepala(x=16 + 3 * sin(t * 5) * g - 12 * (1 - g)); D = hp_dada(n, .30, .30, 'r'); D.translation.z += .010 * sin(t * 6) * g - .05 * (1 - g); n.pegang('r', H.e, D, 'hp', siku=(0, 1, -1)); n.rileks('l'); j_.ayun(0, t * g); j_.akhir(); a, b = shake(t, .004); e = ease(t / d); c.at((1.00 - .14 * e + a, 3.55 - .12 * e, 1.62 + b), (-.18, 2.05, 1.44))
    return u
def putar_tudung(s, t0, t1, lens, z0, z1):
    K = kamar(1.25, jam='00.02', pintu=1.42, layar=('teras_mati', 'ruang', 'kolong_kosong', None)); j_, n = jas_diri(-.15, 2.05, 3.95); light('AREA', (.7, 1.6, 2.1), 6, BR, .4, target=(-.1, 2.1, 1.75), gl=False); light('AREA', (.2, 3.5, 1.9), 6, KN, .35, target=(-.1, 2.1, 1.7), gl=False); c = Cam(lens)
    def u(t, d): q = ease((t - t0) / (t1 - t0)); n.diam(t * .1); n.r.rotation_euler.z = 3.95 - .85 * q; n.putar('spine_03', 0, 0, -12 * q); n.kepala(x=6, z=26 - 62 * q); j_.ayun(0, 0); j_.akhir(); bpy.context.view_layer.update(); h = titik(n, 'head', False); a, b = shake(t, .003); e = ease(t / d); c.at((.92 + a, 3.32 - .10 * e, 1.62 + b), (h.x, h.y, h.z + z0 + (z1 - z0) * e))
    return u
def s11b(): return putar_tudung('s11b', .0, 2.3, 52, .02, .02)
def s11c(): 
    K = kamar(1.25, jam='00.02', pintu=1.42); j_, n = jas_diri(-.15, 2.05, 3.05); light('AREA', (.7, 1.6, 2.1), 6, BR, .4, target=(-.1, 2.1, 1.75), gl=False); light('AREA', (.2, 3.5, 1.9), 7, KN, .35, target=(-.1, 2.1, 1.7), gl=False); c = Cam(70)
    def u(t, d): q = ease(t / 1.4); n.diam(t * .1); n.r.rotation_euler.z = 3.0 - .15 * q; n.kepala(x=2 + 8 * q, z=-30, y=6 * q); j_.ayun(0, 0); j_.akhir(); bpy.context.view_layer.update(); h = titik(n, 'head', False); a, b = shake(t, .003); e = ease(t / d); c.at((.92 + a, 3.32 - .22 * e, 1.62 + b), (h.x, h.y, h.z + .02))
    return u
def lubang_kunci(K): balok([(-.70, .030, 1.04, .070, .014, .22)], mat('kuningan_t', (.72, .52, .18), .3, metal=.35, coat=.4), K.p, 'plat_l', .004)
def s12a():
    K = kamar(1.2, pintu=1.42, jam='00.02'); R = Ruang(1.3); light('AREA', (-.6, 6.6, 2.5), 30, KN, .9, target=(.75, 4.4, 1.0), gl=False); light('AREA', (1.9, 6.4, 1.8), 8, BR, .7, target=(.7, 4.6, 1.0), gl=False); r = Rani((.70, 3.55, 0), pi); n = r.n; c = Cam(32); tb = W('s12a', 'kubanting', 1.6)
    def u(t, d):
        j = min(2.0 * t, 1.15); y = 3.55 + j; q = ease((t - .62) / .35); n.r.location.x, n.r.location.y = .70 - .06 * q, y; n.r.rotation_euler.z = pi * (1 - q); n.langkah(j, .5, .8) if j < 1.15 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); a_ = 1.42 * (1 - ease((t - tb + .42) / .42)); K.buka(a_); w = ease((t - .70) / .25)
        if w > 0: b0 = n.ambil('r'); kb = pintu_luar(K, a_); nr = Vector((-sin(a_), cos(a_), 0)); n.letak('r', kb + nr * .035, -nr + Vector((0, 0, -.15)), (0, 0, -1), siku=(-.7, .3, -1)); n.genggam_gagang('r'); g = min(1, .30 / max(.30, n.meleset + .30)) if n.meleset > .05 else 1; n.pasang_pose('r', b0, n.ambil('r'), w * g)
        n.putar('spine_01', 10 * w * (1 - ease((t - tb) / .3))); n.kepala(x=2); n.ekspresi(takut=.9, bicara=.35, kaget=.2, kedip=kd(t)); r.akhir(t, .9 * (t < 1.4) + .15); h = max(0, 1 - (t - tb) * 5) * (t > tb); a, b = shake(t, .007 + .02 * h); e = ease(t / d); c.at((-.55 + .10 * e + a, 7.35 - .20 * e, 1.45 + b), (.66, 4.25, 1.04))
    return u
def s12b():
    K = kamar(1.0, pintu=0, jam='00.02'); R = Ruang(1.2); lubang_kunci(K); r = Rani((.66, 4.60, 0), 0); n = r.n; g = AnakKunci(K.m); q0 = Vector((.435, 4.052, 1.075)); tl = TL('r'); light('AREA', (-.4, 5.2, 1.7), 7, KN, .35, target=(.45, 4.1, 1.08), gl=False); light('AREA', (.0, 4.9, .8), 2, BR, .3, target=(.45, 4.1, 1.05), gl=False); c = Cam(47); tk = W('s12b', 'kukunci', .5)
    def u(t, d): g_ = ease((t - tk - .10) / .40); s = .0022 * (1 - g_ * .6); n.diam(t * .3); n.putar('spine_02', 8); put = Matrix.Translation(q0 + Vector((s * sin(t * 47), .050, s * sin(t * 39 + 1)))) @ Matrix.Rotation(-1.45 * g_, 4, 'Y') @ bk(0, (0, 1, 0), (-1, 0, 0), (0, 0, 0)); n.pegang('r', tl, put, 'kunci', siku=(-.9, .35, -.8)); n.letak('l', (.80, 4.075, 1.26), (0, 0, 1), (0, -1, 0), siku=(.9, .2, -1)); n.rileks('l', .3); g.k = 1; g.e.matrix_world = put; g.gantung(t); n.kepala(x=16, z=-6); n.ekspresi(takut=.8, kedip=kd(t)); r.akhir(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((-.02 + .03 * e + a, 4.92 - .04 * e, 1.26 + b), (.47, 4.12, 1.08))
    return u
def s13a():
    K = kamar(1.0, pintu=0, jam='00.02'); R = Ruang(1.25); r = Rani((.78, 4.95, 0), 0); n = r.n; muka(n, 12, (-.6, -.7, .25), KN); light('AREA', (1.3, 4.5, 1.4), 3, BR, .4, target=(.8, 5.3, 1.2), gl=False); light('AREA', (-1.0, 7.0, 2.4), 14, KN, .8, target=(.8, 6.2, 1), gl=False); c = Cam(40)
    def u(t, d): j = min(.30 * max(0, t - .2), .75); n.r.location.y = 4.95 + j; n.langkah(-j, 0, .25) if 0 < j < .75 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); n.putar('spine_03', -4.5 * max(0, sin(t * 5.2))); n.kepala(x=2, z=10 * sin(t * 1.4)); ucap(n, 's13a', t, takut=.55, kaget=.15); r.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((.26 + a, 4.16, 1.40 + b), (.74, 5.2 + j, 1.14))
    return u
def s13b():
    K = kamar(1.6, pintu=0, jam='00.02'); R = Ruang(.9); K.p.location.z = .062; light('AREA', (.75, 2.6, .9), 16, HG, .8, target=(.75, 4.1, .02), gl=False); light('AREA', (-.3, 5.8, 1.4), 7, KN, .5, target=(.7, 4.1, .4), gl=False); j_, n = jas_diri(.76, 3.74, pi); c = Cam(52); em = mat('celah2', (.9, .6, .3), .9, emit=(1, .74, .40), power=.9, fog=False); balok([(.75, 3.05, .05, 1.6, .02, .16)], em, None, 'cahaya_dalam')
    def u(t, d): n.diam(t * .2); g = ease((t - 1.0) / .5) - ease((t - 2.0) / .5); n.r.location.x = .76 + .025 * g; n.r.location.z = n.z; j_.ayun(0, t); j_.akhir(); a, b = shake(t, .002); e = ease(t / d); c.at((.60 + a, 5.55 - .22 * e, .10 + b), (.75, 4.0, .16))
    return u
def rani_ruang(x, y, rz, kuat=1.2, kamar_=False): R = ruang(kuat); K = kamar(.9, pintu=0, jam='00.02') if kamar_ else None; r = Rani((x, y, 0), rz); return R, K, r, r.n
def s14a():
    R, K, r, n = rani_ruang(.95, 5.9, pi); H = Ponsel(gbr_telepon(), .62); n.kepala(x=20); P = hp_dada(n, .40, .22, condong=.62); sembunyi_muka(n); light('AREA', tuple(P.translation + Vector((-.5, -.3, .5))), 4, KN, .3, target=tuple(P.translation), gl=False); c = Cam(44)
    def u(t, d): n.diam(t * .3); n.kepala(x=20); g = (t % 1.1) < .72; Q = P.copy(); Q.translation = P.translation + Vector((.0022 * sin(t * 95) * g, 0, .0016 * sin(t * 80) * g)); n.pegang('r', H.e, Q, 'hp', siku=(.8, .1, -1)); n.rileks('l'); kuat_layar(H.o, .68 if g else .48); r.akhir(t); di_layar(n, t, d, c, P, (.36, .315))
    return u
def s14b():
    R, K, r, n = rani_ruang(.95, 6.1, pi - .25, 1.2, True); r.hpt('l'); muka(n, 11, (-.6, .85, .25), KN); light('AREA', (1.6, 7.3, 1.5), 3, BR, .5, target=(.95, 6.1, 1.2), gl=False); c = Cam(44)
    def u(t, d): n.diam(t * .3); q = ease((t - .9) / .6); n.rileks('r'); n.kepala(x=2 - 8 * q, z=-38 * q); n.putar('spine_03', 0, 0, -8 * q); lirik(n, -.0022 * ease((t - .7) / .25) * (1 - .5 * q)); n.ekspresi(takut=.35, kaget=.15 * q, kedip=kd(t)); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.72 - .04 * e + a, 7.95 - .12 * e, 1.40 + b), (1.02, 6.1, 1.20))
    return u
def s15a():
    R, K, r, n = rani_ruang(.88, 5.15, pi - .08, 1.15, True); r.hpt('r'); muka(n, 10, (-.6, .85, .25), KN); light('AREA', (-.5, 6.4, 2.3), 14, KN, .7, target=(.7, 4.2, 1.1), gl=False); c = Cam(37)
    def u(t, d): n.diam(t * .3); q = ease((t - .7) / .9); n.kepala(x=2 + 16 * q, z=-6 * q); ucap(n, 's15a', t, takut=.25, marah=.12 * q); r.akhir(t, dunia=antara_m(r.di_telinga(), hp_dada(n, .29, .22), q) if q > 0 else None); a, b = shake(t, .005); e = ease(t / d); c.at((.18 + .05 * e + a, 7.55 - .16 * e, 1.42 + b), (.76, 5.0, 1.12))
    return u
def link(): return gbr_chat('Pak Surya', [['Ini CCTV-nya, Mbak'], ['cctv-vila.id/live']], 'lk.png', (92, 118, 140))
def s16a():
    R, K, r, n = rani_ruang(.95, 5.9, pi); H = Ponsel(link(), .60); n.kepala(x=20); P = hp_dada(n, .40, .22, condong=.62); sembunyi_muka(n); light('AREA', tuple(P.translation + Vector((-.5, -.3, .5))), 4, KN, .3, target=tuple(P.translation), gl=False); c = Cam(44)
    def u(t, d): n.diam(t * .3); n.kepala(x=20); n.pegang('r', H.e, P, 'hp', siku=(.8, .1, -1)); q = ease((t - .8) / .5) * (1 - ease((t - 1.6) / .15) * .25 + ease((t - 1.75) / .15) * .25); n.ketik_hp('r', .15 + .75 * q); n.rileks('l'); kuat_layar(H.o, .60 * (1.25 if 1.7 < t < 1.8 else 1)); r.akhir(t); di_layar(n, t, d, c, P, (.36, .31))
    return u
def s16b():
    R, K, r, n = rani_ruang(.95, 5.9, pi - .2); H = Ponsel(gbr_cctv('pintu_jaga', 'pj.png'), .8); muka(n, 8, (-.6, .85, .25), KN); P = hp_dada(n, .27, .26); g = light('AREA', tuple(P.translation + P.to_3x3() @ Vector((0, 0, .04))), 0, GC, .10, target=tuple(titik(n, 'head', False)), gl=False); c = Cam(50)
    def u(t, d): n.diam(t * .3); n.kepala(x=18); n.pegang('r', H.e, P, 'hp', siku=(.8, -.1, -1)); n.ketik_hp('r', .5 + .4 * sin(t * 3)); n.rileks('l'); g.data.energy = 2.2 * ease((t - .35) / .25) * (.92 + .08 * sin(t * 23)); ucap(n, 's16b', t, takut=.2); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.62 - .04 * e + a, 7.45 - .12 * e, 1.38 + b), (.94, 5.9, 1.14))
    return u
def pintu_jaga_cctv():
    terang_cctv([((-1.0, 7.2, 2.8), (.7, 4.4, .8), 190, 1.1), ((2.0, 6.5, 2.7), (.8, 4.2, .9), 60, .8)]); K = Kamar(kursi=None, nyala=0, jam='00.03', pintu=1.45); R = Ruang(.3); c = Cam(44); return K, R, c
def s17a():
    K, R, c = pintu_jaga_cctv()
    def u(t, d): K.buka(.35 + 1.10 * ease((t - .5) / 1.6) + .02 * sin(t * 3)); e = ease(t / d); c.at((-.75 + .08 * e, 7.35 - .25 * e, 2.30), (.76, 4.2, 1.05))
    return u
def s17b():
    R, K, r, n = rani_ruang(.72, 5.75, pi + .55, 1.2, True); H = Ponsel(gbr_cctv('pintu_jaga', 'pj.png'), .8); muka(n, 11, (-.75, .25, .25), KN); light('AREA', (.0, 6.2, 2.3), 14, KN, .6, target=(.7, 4.2, 1.1), gl=False); c = Cam(36); tk = .75
    def u(t, d): q = ease((t - tk) / .5); n.diam(t * .3); n.r.rotation_euler.z = pi + .55 + .75 * q; n.putar('spine_03', 0, 0, 18 * q); n.kepala(x=18 * (1 - q), z=46 * q); D = hp_dada(n, .28, .27 + .06 * q); n.pegang('r', H.e, D, 'hp', siku=(.6, .6, -1)); n.rileks('l'); ucap(n, 's17b', t, takut=.45 + .3 * q, kaget=.35 * q); r.akhir(t, .1 + .3 * q * (t < 1.6)); a, b = shake(t, .005); e = ease(t / d); c.at((-1.05 + .08 * e + a, 6.55 - .05 * e, 1.44 + b), (.62, 5.05, 1.12))
    return u
def s18a():
    R, K, r, n = rani_ruang(.80, 5.7, pi + .15, 1.2, True); H = Ponsel(gbr_cctv('pintu_jaga', 'pj.png'), .7); muka(n, 10, (-.6, .8, .2), KN); c = Cam(48)
    def u(t, d): n.diam(t * .3); q = ease((t - .5) / .5) * (1 - ease((t - 1.9) / .4)); n.kepala(x=16 - 14 * q, z=50 * q); n.putar('spine_03', -2.5 * max(0, sin(t * 5)), 0, 12 * q); n.pegang('r', H.e, hp_dada(n, .27, .27), 'hp', siku=(.6, .1, -1)); n.rileks('l'); ucap(n, 's18a', t, takut=.65); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((.55 + a, 7.45 - .10 * e, 1.40 + b), (.78, 5.7, 1.18))
    return u
def s18b():
    R, K, r, n = rani_ruang(.80, 5.7, pi + .10, 1.2, True); muka(n, 5.5, (-.6, .8, .2), KN); light('AREA', (1.6, 6.8, 1.4), 2.5, BR, .4, target=(.8, 5.7, 1.3), gl=False); c = Cam(66)
    def u(t, d): n.diam(t * .3); n.kepala(x=1 + 3 * max(0, sin(t * 3)), z=3 * sin(t * 1.4), y=4 * sin(t * .9)); ucap(n, 's18b', t, takut=.45, sedih=.20); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.60 + a, 7.25 - .16 * e, 1.40 + b), (.78, 5.7, 1.315))
    return u
def s19a():
    R = ruang(1.35); light('AREA', (.6, 9.0, 2.5), 34, KN, .9, target=(1.5, 11.9, 1.2), gl=False); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.split('.')[0] in ('pigura', 'lukisan')]; m = R.m; balok([(x, 11.975, 1.45, .06, .06, 1.22) for x in (-.05, .72)] + [(.335, 11.975, z, .83, .06, .06) for z in (.86, 2.04)] + [(.335, 11.975, 1.45, .035, .05, 1.16)], m['kg'], None, 'jendela_d'); balok([(.335, 11.992, 1.45, .74, .01, 1.14)], mat('kaca_gelap', (.006, .010, .016), .06, coat=1), None, 'kaca_d'); c = Cam(31)
    def u(t, d): a, b = shake(t, .004); e = ease(t / d); c.at((1.40 + a, 7.6 + .3 * e, 1.38 + b), (1.50, 12, 1.06))
    return u
def s19b():
    R = ruang(1.35); P2.lubang_loteng(); light('AREA', (1.2, 6.4, 1.2), 14, KN, .6, target=(2.6, 8.8, 1.8), gl=False); light('AREA', (2.4, 9.6, 2.9), 3, BL, .4, target=(2.6, 9.9, 2.5), gl=False); c = Cam(30)
    def u(t, d): a, b = shake(t, .004); e = ease(t / d); c.at((2.05 + a, 5.05 + .2 * e, .62 + b), (2.58, 8.6, 1.86))
    return u
def s90c():
    """Sampul: Rani di balik pintu menutup mulut, tudung hitam menoleh ke arahnya."""
    K, R, r, n = balik_pintu(1.5, 1.50); muka(n, 13, (-.75, -.75, .2), KN); j_, m = jas_diri(.28, 3.05, .85); light('AREA', (-.6, 1.6, 2.1), 9, BR, .5, target=(.3, 3.0, 1.7), gl=False); light('AREA', (.7, 1.8, 2.2), 7, KN, .4, target=(.4, 3.0, 1.6), gl=False); c = Cam(33)
    def u(t, d): n.diam(0); n.r.location.y = 3.42; n.kepala(x=-2, z=26); tutup_mulut_t(n, 'r'); n.letak('l', (1.485, 3.12, .95), (0, -.3, -1), (1, 0, 0), siku=(-.2, -.9, -.5)); n.ekspresi(takut=1, kaget=.6); r.akhir(0); m.diam(0); m.r.location.z = m.z; m.kepala(x=16, z=42); j_.ayun(0, 0); j_.akhir(); c.at((.86, .72, 1.40), (.84, 3.3, 1.36))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
