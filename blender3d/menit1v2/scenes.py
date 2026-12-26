"""Satu Menit Part 1 (tulis ulang). Set dan tokoh dari menit..menit5, semua shot baru: hangat = sekarang, hijau (lewat komposit) = CCTV."""
import os, sys, math, json, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DV = os.path.join(B, 'menit1v2')
if 'menit_p5' not in sys.modules: sp = importlib.util.spec_from_file_location('menit_p5', B + '/menit5/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules['menit_p5'] = m_; sp.loader.exec_module(m_)
P5 = sys.modules['menit_p5']; from menit_p5 import *; M = P5.M
import bpy, numpy as np; from mathutils import Vector, Matrix
pi, sin, cos = math.pi, math.sin, math.cos; MK = -pi / 2; HG = (1, .72, .40); PU = (1, .96, .90)
baca = lambda f: json.load(open(f'{DV}/{f}.json')) if os.path.exists(f'{DV}/{f}.json') else {}
KATA, MULUT = baca('kata'), baca('mulut')
def cepat(m, *a, _r=M.raih, **k):
    """Hitung arah tangan tanpa mengevaluasi baju dan rambut (hanya tulang yang dipakai): jauh lebih cepat."""
    L = [o for o in bpy.context.scene.objects if o.type in ('MESH', 'CURVES', 'FONT') and not o.hide_viewport]; [o.__setattr__('hide_viewport', True) for o in L]
    try: return _r(m, *a, **k)
    finally: [o.__setattr__('hide_viewport', False) for o in L]
if not getattr(M.raih, 'cpt', 0): cepat.cpt = 1; M.raih = cepat
class Rani(P5.Rani):
    def __init__(s, *a, **k): super().__init__(*a, **k); s.n.o['baju'].modifiers['longgar'].strength -= .010
def W(s, k, d=1.0): return KATA.get(s, {}).get(k, d)
def ucap(n, s, t, **k):
    """Mulut mengikuti rekaman suara; saat diam memakai ekspresi k."""
    L = MULUT.get(s) or [[0, 0]]; b, l = L[max(0, min(len(L) - 1, round(t * 30)))]; k = dict(k); k['senyum'] = min(1, k.get('senyum', 0) + .30 * l); n.ekspresi(bicara=min(1, b * 1.15), kedip=kd(t), **k)
def lirik(n, x=0, z=0):
    """Geser iris dan pupil (meter, ruang badan diam): x- = kanan tokoh, z- = ke bawah."""
    for k in ('iris', 'pupil'): n.o[k].location = (x, (x * x + z * z) / .024, z)
def sg(): suasana(.0035, (.006, .012, .014), (.012, .020, .036))
def bk(R, F, N, p):
    """Matriks benda: y = F, z = N, letak p."""
    z = Vector(N).normalized(); y = Vector(F); y = (y - z * z.dot(y)).normalized(); m = Matrix((y.cross(z), y, z)).transposed().to_4x4(); m.translation = Vector(p); return m
def antara_m(a, b, q): m = a.to_quaternion().slerp(b.to_quaternion(), q).to_matrix().to_4x4(); m.translation = a.translation.lerp(b.translation, q); return m
class Ponsel:
    """HP yang selalu berada di tangan; layar = gambar."""
    def __init__(s, img, k=.6):
        s.e = empty('hp_v'); s.e['tempel'] = 1; box((0, 0, 0), (.070, .146, .009), mat('hp_v', (.030, .034, .045), .25, coat=.6), s.e, .005, seg=3); s.o = bidang([(-.0325, -.069, .0050), (.0325, -.069, .0050), (.0325, .069, .0050), (-.0325, .069, .0050)], gambar('hp_i', img, k), s.e); box((.018, .052, -.0052), (.020, .026, .002), mat('hp_tk', (.008, .008, .010), .3, coat=1), s.e, .001)
def kamar(kuat=1, lp=True, **a):
    """Kamar jaga SEKARANG, gaya video lama: remang kebiruan-hijau dari layar + lampu meja kuning kecil."""
    sg(); a.setdefault('kursi', None); a.setdefault('jam', '21.00'); K = Kamar(lampu=0, **a); K.l.data.energy = 8 * kuat
    if lp:
        m = K.m; x, y = -1.13, 1.06; lathe('lm_alas', lambda S, T: np.stack([x + .062 * S * np.cos(T), y + .062 * S * np.sin(T), .755 + .016 * (1 - S ** 3)], -1).reshape(-1, 3), 32, 6, m['kn'], None, .002); tube([(x, y, .76), (x, y, 1.02)], .008, m['kn']); lathe('lm_kap', lambda S, T: np.stack([x + (.055 + .055 * S) * np.cos(T), y + (.055 + .055 * S) * np.sin(T), 1.17 - .15 * S], -1).reshape(-1, 3), 36, 5, mat('kap_lm', (.55, .36, .16), .9, emit=HG, power=1.1), None, .003); light('POINT', (x, y, 1.06), 10 * kuat, HG, .06, gl=False)
    light('AREA', (1.35, 1.0, 2.4), 15 * kuat, (.62, .80, .95), 1.2, target=(-.5, 2.2, .9), gl=False); return K
def ruang(kuat=1, **a): sg(); R = Ruang(1.2 * kuat, **a); light('AREA', (1.6, 5.2, 2.75), 21 * kuat, (.62, .80, .95), 1.6, target=(-.4, 8.6, .6), gl=False); return R
def bukit_halus():
    """Bukit bergelombang halus di luar jendela (yang lama patah berbentuk segitiga)."""
    [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith('bukit')]
    for i, (d, h, c) in enumerate(((46, 4.6, (.020, .034, .036)), (90, 11, (.030, .046, .056)), (150, 21, (.042, .062, .080)))):
        Y = np.linspace(-420, 420, 480); z = h * (.72 + .20 * np.sin(Y * .021 + i * 2.1) + .10 * np.sin(Y * .047 + i)); n = len(Y); mesh('lereng', [(-d, y, q) for y, q in zip(Y, z)] + [(-d + 9, y, -14) for y in Y], [(k, k + 1, n + k + 1, n + k) for k in range(n - 1)], mat(f'lereng{i}', c, .95, fog=False, emit=c, power=.5), None, True)
def terang_cctv(L):
    """Penerangan rata untuk gambar CCTV; warnanya dijadikan hijau di komposit."""
    suasana(.001, (.02, .02, .02), (.03, .03, .03)); [light('AREA', p, k, (1, 1, 1), s, target=tg, gl=False) for p, tg, k, s in L]
CR = [((-1.2, 5.4, 2.8), (.6, 9.5, .6), 260, 1.2), ((1.9, 8.8, 2.85), (.9, 12, .9), 150, 1.2)]
CK = [((.9, .4, 2.55), (-.4, 2.4, .6), 95, .9), ((-.6, 3.5, 2.6), (.5, 2.6, .5), 45, .9)]
def benda_tangan(n, k, o, akhir):
    """Benda o (dunia akhir = matrix saat tangan k berpose akhir) mengikuti tangan. Panggil f() tiap frame setelah pose."""
    bpy.context.view_layer.update(); b = n.r.pose.bones['hand_' + k]; off = (n.r.matrix_world @ b.matrix).inverted() @ akhir
    def f(): bpy.context.view_layer.update(); o.matrix_world = n.r.matrix_world @ n.r.pose.bones['hand_' + k].matrix @ off
    return f

def gbr_telepon():
    from PIL import Image, ImageDraw, ImageFont
    f = '/dev/shm/telp.png'; A, H = 540, 1110; im = Image.new('RGB', (A, H), (24, 40, 58)); d = ImageDraw.Draw(im); F = lambda n, s: ImageFont.truetype(f'{B}/cepat/fonts/Poppins-{n}.ttf', s); d.ellipse((170, 130, 370, 330), fill=(92, 118, 140)); d.ellipse((232, 168, 308, 244), fill=(200, 212, 222)); d.pieslice((200, 250, 340, 390), 180, 360, fill=(200, 212, 222)); d.text((270, 430), 'Pak Surya', font=F('Bold', 78), fill=(255, 255, 255), anchor='mm'); d.text((270, 520), 'memanggil...', font=F('Bold', 38), fill=(170, 200, 220), anchor='mm'); [d.ellipse((x - 72, 830, x + 72, 974), fill=c) for x, c in ((140, (214, 48, 44)), (400, (52, 180, 84)))]; im.save(f); return f
def gbr_foto():
    """Kiri: percakapan. Kanan: foto Rani dan Sari. Dilihat lewat jendela UV yang bergeser."""
    from PIL import Image
    f = '/dev/shm/foto2.png'; a = Image.open(M.chat()).resize((540, 1110)); b = Image.new('RGB', (540, 1110), (8, 8, 8)); p = DV + '/foto.jpg'
    if os.path.exists(p): q = Image.open(p); w, h = q.size; k = 1110 / h; q = q.resize((round(w * k), 1110)); b.paste(q, ((540 - q.size[0]) // 2, 0))
    im = Image.new('RGB', (1080, 1110)); im.paste(a, (0, 0)); im.paste(b, (540, 0)); im.save(f); return f
def uv(o, x0, x1, y0=0, y1=1): [o.data.uv_layers[0].data[i].__setattr__('uv', q) for i, q in enumerate(((x0, y0), (x1, y0), (x1, y1), (x0, y1)))]
def muka(n, k, d, w=HG, sz=.4): bpy.context.view_layer.update(); p = titik(n, 'head', False) + Vector((0, 0, .06)); return light('AREA', tuple(p + Vector(d)), k * .60, w, sz, target=tuple(p), gl=False)
def foto():
    """Bukan shot: bahan foto di HP (dirender sekali jadi foto.jpg)."""
    sg(); R = Ruang(1.4); r = Rani((-.02, 9.75, 0), .12); s_ = Sari((.36, 9.72, 0), -.14); light('AREA', (.2, 7.6, 2.1), 60, PU, 1.4, target=(.2, 9.7, 1.2), gl=False); c = Cam(48)
    def u(t, d): r.n.diam(0); s_.n.diam(0); r.n.kepala(y=9, z=6); s_.n.kepala(y=-9, z=-6); r.n.ekspresi(tertawa=.45, senyum=.8); s_.n.ekspresi(tertawa=.45, senyum=.8); r.akhir(0); s_.akhir(0); c.at((.17, 8.05, 1.36), (.17, 9.7, 1.24))
    return u
# ---------- shot
def s01a():
    terang_cctv(CR); R = Ruang(.35); R.buka(1.62); j_ = Jas((1.2, 10.6, 0), 0); n = j_.n; c = Cam(34)
    def u(t, d): j = .66 * t; n.r.location.x = 1.56 - .05 * t; n.r.location.y = 10.9 - j; n.r.rotation_euler.z = -.05; n.langkah(j, 0, .45); n.kepala(x=6, z=-34 * ease((t - 1.0) / 1.4)); j_.ayun(j, t); j_.akhir(); c.at((-.80, 6.75, 2.35), (1.30 - .05 * t, 10.4 - .5 * t, 1.40 + .06 * t))
    return u
def layar_dekat(maju, img):
    K = kamar(.8, layar=('teras', img, 'kamar', None)); r = Rani((-.44, 1.86, 0), MK); n = r.n; light('AREA', (-1.02, 2.02, 1.48), 1.1, GC, .30, target=(-.5, 1.9, 1.36), gl=False); return K, r, n
def s02a():
    K, r, n = layar_dekat(0, 'ruang_jas'); muka(n, 6, (.0, 1.0, .3)); c = Cam(44)
    def u(t, d): e = ease(t / 2.4); n.diam(t * .3); n.putar('spine_01', 3 + 9 * e); n.putar('spine_02', 2 + 9 * e); n.kepala(x=-8 * e, z=3 * sin(t * 1.3)); ucap(n, 's02a', t, kaget=.15); r.akhir(t); kuat_layar(K.ly[1], 1.5 * (.95 + .05 * sin(t * 21))); a, b = shake(t, .003); c.at((-.98 + a, 3.02 - .10 * e, 1.42 + b), (-.60 - .05 * e, 1.95, 1.27))
    return u
def s02b():
    K, r, n = layar_dekat(1, 'ruang_jas'); muka(n, 9, (.35, 1.1, .3)); c = Cam(33)
    def u(t, d): q = ease((t - .55) / .32); n.diam(t * .3); n.r.rotation_euler.z = MK - .35 * q; n.putar('spine_01', 8 * (1 - q)); n.putar('spine_03', 0, 0, -26 * q); n.kepala(z=-58 * q, x=-2); n.ekspresi(kaget=.15 + .45 * q, takut=.35 * q, kedip=1 if .55 < t < .68 else 0); r.akhir(t, .05 + .5 * q * (t < 1.3)); a, b = shake(t, .004 + .004 * q); e = ease(t / d); c.at((.62 - .06 * e + a, 2.72 - .05 * e, 1.52 + b), (-.62, 1.90, 1.26))
    return u
def s03a():
    R = ruang(1.05); r = Rani((1.52, 12.55, 0), -.12); n = r.n; m = R.m; k = empty('koper'); k['tempel'] = 1; kp = mat('koper', (.040, .200, .240), .4, color2=(.030, .150, .180), nscale=4, coat=.4); balok([(0, 0, .36, .38, .23, .56)], kp, k, 'koper_b', .035); balok([(q * .11, -.119, .36, .025, .01, .50) for q in (-1, 0, 1)], m['pl'], k, 'koper_g'); [ball((a * .14, b * .07, .035), .034, m['ht'], k, 2) for a in (-1, 1) for b in (-1, 1)]; balok([(q * .09, .07, .77, .016, .016, .28) for q in (-1, 1)] + [(0, .07, .91, .21, .028, .028)], m['bs'], k, 'koper_h'); light('AREA', (.4, 9.0, 2.5), 45, HG, 1.0, target=(1.4, 11.6, 1.1), gl=False); c = Cam(31); V = 1.0
    def u(t, d):
        R.buka(1.65 * ease((t + .55) / .8)); j = min(V * t, 2.6); y = 12.55 - j; n.r.location.x, n.r.location.y = 1.52 - .10 * j, y
        if j < 2.6: n.langkah(j, 0, .55)
        else: n.diam(t * .4); n.r.location.z = n.z
        pasang(n, 'l', (22, 30, 4, 0)); n.jari('l', 60); w = ease((t - .8) / .7); n.kepala(z=34 * w * sin((t - .8) * 1.5), x=-9 * w); n.ekspresi(senyum=.4, kaget=.15 * w, kedip=kd(t)); r.akhir(t, .15); h = titik(n, 'middle_01_l'); a_ = math.radians(-24); k.rotation_euler = (a_, 0, 0); k.location = (h.x, h.y - (.07 * cos(a_) - .91 * sin(a_)), max(.02, h.z - (.07 * sin(a_) + .91 * cos(a_)))); a, b = shake(t, .006); e = ease(t / d); c.at((.45 + .15 * e + a, 7.7 + .25 * e, 1.46 + b), (1.18, 11.2, 1.02))
    return u
class AnakKunci:
    """Kunci kuning: badan dijepit jempol dan telunjuk, gantungan merah menggantung lurus ke bawah."""
    def __init__(s, m):
        KU = mat('kuningan_t', (.72, .52, .18), .3, metal=.35, coat=.4); s.e = empty('kunci_v'); s.g = empty('gantungan_v'); s.e['tempel'] = s.g['tempel'] = 1; torus(.0125, .0042, KU, s.e, (0, 0, 0), 'Z', 28, 8); tube([(0, -.012, 0), (0, -.066, 0)], .0042, KU, s.e); balok([(.008, -.060, 0, .015, .009, .004), (.007, -.046, 0, .012, .007, .004)], KU, s.e, 'gigi_k'); torus(.010, .0013, m['bs'], s.g, (0, 0, -.010), 'Y', 24, 6); balok([(0, 0, -.046, .030, .006, .052)], mat('gantungan', (.62, .58, .44), .5, coat=.3), s.g, 'gantung', .002)
    def gantung(s, t, rebah=0): s.g.matrix_world = Matrix.Translation(s.e.matrix_world.translation + s.e.matrix_world.to_3x3() @ Vector((0, .010, 0))) @ Matrix.Rotation(rebah, 4, 'X') @ Matrix.Rotation(.30 * sin(t * 9) * math.exp(-t * .9), 4, 'Y')
def s03b():
    R = ruang(1.0); r = Rani((0, 0, 0)); n = r.n; X, Y = .02, 6.82; k = AnakKunci(R.m); P = Vector((-.02, 7.27, .396)); K0 = bk(0, (.35, -.95, 0), (0, 0, 1), P); PG = lambda p, q=0: bk(0, (-.55, -.10 - .25 * q, .80), (.10, 1, .1), p); berlutut(n, X, Y, pi, 24); light('AREA', (.7, 8.0, 1.7), 9, KN, .5, target=tuple(P + Vector((0, 0, .3))), gl=False); light('AREA', (-.9, 7.7, 1.5), 3, (.7, .85, 1), .5, target=(0, 7.0, .8), gl=False); c = Cam(46); tg = .62; A = P + Vector((0, 0, .012)); Z_ = Vector((.03, 7.40, .82)); tl = empty('bantu')
    def u(t, d):
        w = ease((t - tg - .08) / .9); berlutut(n, X, Y, pi, 24 - 15 * w); q = ease(t / tg); p = (A + Vector((-.06, -.10, .16))).lerp(A, q).lerp(Z_, w); D = PG(p, w); n.pegang('r', tl, D, 'kunci', siku=(.8, -.4, -.7)); n.rileks('l')
        if t < tg - .10: a_ = n.ambil('r'); n.rileks('r'); n.tekuk('r', 'index', 30, 14, 4); n.jempol('r', 0, 6, 4)
        g = ease((t - tg + .05) / .22); k.e.matrix_world = antara_m(K0, n.telapak('r') @ n._off('r', 'kunci'), g) if g < 1 else n.telapak('r') @ n._off('r', 'kunci'); k.gantung(max(0, t - tg), -1.45 * (1 - ease((t - tg) / .35))); n.kepala(x=24 - 4 * w); n.ekspresi(senyum=.3, kedip=kd(t)); r.akhir(t); a, b = shake(t, .003); f = ease(t / d); c.at((.42 + a, 8.04 - .10 * f, .98 + b), (-.01, 7.24, .58 + .26 * w))
    return u
SF = (.02, 8.52, .468)
def hp_dada(n, maju=.30, turun=.26, sisi='r', condong=.55):
    """Matriks HP yang dipegang di depan dada, layar menghadap wajah."""
    bpy.context.view_layer.update(); R3 = n.r.matrix_world.to_3x3(); H = titik(n, 'head', False); q = 1 if sisi == 'l' else -1; p = H + R3 @ Vector((.045 * q, -maju, -turun)); return bk(0, R3 @ Vector((0, -condong, 1)), (H + Vector((0, 0, .05))) - p, p)
def tangan_paha1(n, k):
    """Tangan bebas bertumpu rileks di paha."""
    bpy.context.view_layer.update(); R3 = n.r.matrix_world.to_3x3(); q = 1 if k == 'l' else -1; p = titik(n, 'calf_' + k, False).lerp(titik(n, 'thigh_' + k, False), .42) + Vector((0, 0, .092)); n.letak(k, p, R3 @ Vector((-.25 * q, -1, -.12)), (0, 0, -1), siku=R3 @ Vector((.9 * q, .3, -.4))); n.rileks(k, .6)
def s04a():
    R = ruang(1.05); r = Rani((0, 0, 0)); n = r.n; H = Ponsel(M.chat(), .75); pz = lambda t: (duduk(n, *SF, 0, 5, 6, 86), n.putar('spine_03', -1.2 * sin(t * 1.5)), n.kepala(x=20, z=-4 + 2 * sin(t * 1.2))); pz(0); P = hp_dada(n); light('AREA', (-.7, 6.5, 1.7), 10, KN, .5, target=(0, 8.3, 1.0), gl=False); light('AREA', tuple(P.translation + P.to_3x3() @ Vector((0, 0, .04))), .5, (.70, .88, 1), .08, target=tuple(titik(n, 'head', False)), gl=False); c = Cam(47)
    def u(t, d): pz(t); q = (t * 1.35 + .1) % 1; j = ease(q / .4) if q < .4 else 1 - ease((q - .4) / .5); n.pegang('r', H.e, P, 'hp', siku=(-.8, -.1, -1)); n.ketik_hp('r', j); tangan_paha1(n, 'l'); ucap(n, 's04a', t, senyum=.30); r.akhir(t); g = (t * 1.35 + .1 - q + ease(q / .4)) * .16; uv(H.o, 0, 1, max(0, .5 - g), max(.5, 1 - g)); a, b = shake(t, .004); f = ease(t / d); c.at((-.78 + .05 * f + a, 7.05 + .10 * f, 1.18 + b), (-.04, 8.32, .97))
    return u
def s04b():
    R = ruang(1.0); r = Rani((1.10, 9.8, 0), 0); n = r.n; H = Ponsel(gbr_foto(), .42); n.kepala(x=20); P = hp_dada(n, .40, .22, condong=.62); ms = P.to_3x3() @ Vector((0, 0, 1)); light('AREA', (.1, 9.9, 2.0), 6, KN, .4, target=tuple(P.translation), gl=False); light('AREA', tuple(P.translation + ms * .25 + Vector((-.25, 0, .1))), .8, (.8, .9, 1), .15, target=tuple(P.translation), gl=False); c = Cam(46); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith('rani') and ('helai' in o.name or o.name.split('.')[-1] in ('mata', 'iris', 'pupil', 'gigi', 'bulumata'))]
    def u(t, d): n.diam(t * .3); n.kepala(x=20); q = ease((t - .15) / .32); w = ease((t - .55) / .4); n.pegang('r', H.e, P, 'hp', siku=(-.8, -.1, -1)); n.ketik_hp('r', q); a0 = n.ambil('r'); n.genggam_hp('r'); n.pasang_pose('r', a0, n.ambil('r'), w); r.akhir(t); z = .16 * ease((t - .9) / 1.7); uv(H.o, .5 * q + .25 * z * q, .5 * q + .5 - .25 * z * q, .5 * z + .10 * z, 1 - .5 * z + .10 * z); a, b = shake(t, .0025); f = ease(t / d); p = P.translation + ms * (.36 - .04 * f) + Vector((a, 0, b)); c.at(tuple(p), tuple(P.translation + Vector((0, 0, -.012))))
    return u
def s05a():
    R = ruang(1.05); r = Rani((0, 0, 0)); n = r.n; H = Ponsel(gbr_telepon(), .8); pose = lambda q: (duduk(n, *SF, 0, 6 + 34 * q, 6, 86), n.kepala(x=16)); P = Vector((.03, 7.62, .3985)); K0 = bk(0, (-.18, 1, 0), (0, 0, 1), P); light('AREA', (.6, 6.6, 1.9), 9, KN, .5, target=tuple(P), gl=False); light('AREA', (-.4, 7.3, 1.6), 2.5, (.7, .85, 1), .4, target=(0, 7.9, .3), gl=False); c = Cam(37)
    def u(t, d): q = ease((t - .9) / 1.3); pose(q); n.letak('r', Vector((-.12, 8.02, .72)).lerp(Vector((-.01, 7.74, .465)), q), (.25, -1, -.12), (0, -.10, -1), siku=(-.9, .1, .1)); n.rileks('r', 1.1 - .3 * q); tangan_paha1(n, 'l'); r.akhir(t); g = (t % 1.1) < .75; H.e.matrix_world = Matrix.Translation(Vector((.0035 * sin(t * 95) * g, .0025 * sin(t * 80 + 1) * g, 0))) @ K0 @ Matrix.Rotation(.03 * sin(t * 88) * g + .05 * t, 4, 'Z'); kuat_layar(H.o, .9 if g else .6); a, b = shake(t, .003); f = ease(t / d); c.at((.05 + a, 7.28 + .03 * f, 1.26 - .10 * f + b), (.03, 7.68, .40))
    return u
def rani_telp(sisi='r', maju=4): r = Rani((0, 0, 0)); n = r.n; duduk(n, *SF, 0, maju, 6, 86); r.hpt(sisi); return r, n
def s05b():
    R = ruang(1.05); r, n = rani_telp(); light('AREA', (-.8, 6.5, 1.7), 10, KN, .5, target=(0, 8.4, 1.0), gl=False); light('AREA', (.9, 6.9, 1.6), 3, (.7, .85, 1), .5, target=(0, 8.4, 1.1), gl=False); c = Cam(44)
    def u(t, d):
        q = ease((t + .05) / .70); duduk(n, *SF, 0, 4, 6, 86); n.putar('spine_03', -1.2 * sin(t * 1.5)); g = max(0, sin((t - .75) * 7)) * (t > .75) * (t < 2.4); n.kepala(z=0, x=2 + 11 * g + 10 * (1 - q)); tangan_paha1(n, 'l'); n.ekspresi(senyum=.45 + .15 * g, kedip=kd(t)); r.akhir(t, dunia=antara_m(hp_dada(n, .27, .22), r.di_telinga(), q) if q < 1 else None); a, b = shake(t, .004); e = ease(t / d); c.at((-.55 + .06 * e + a, 6.55 + .16 * e, 1.16 + b), (-.03, 8.3, .99))
    return u
def s05c():
    R = ruang(1.05); r, n = rani_telp(); light('AREA', (-.8, 7.0, 1.7), 8, KN, .5, target=(0, 8.4, 1.15), gl=False); light('AREA', (.9, 7.2, 1.5), 2.2, (.7, .85, 1), .5, target=(0, 8.4, 1.1), gl=False); c = Cam(60)
    def u(t, d): duduk(n, *SF, 0, 4, 6, 86); n.putar('spine_03', -1.2 * sin(t * 1.5)); q = ease((t - .9) / .7) * (1 - ease((t - 2.2) / .5)); g = max(0, sin((t - 2.5) * 8)) * (t > 2.5); n.kepala(z=22 * q, x=2 + 11 * g, y=-4 * q); tangan_paha1(n, 'l'); n.ekspresi(senyum=.35 * (1 - q), kaget=.18 * q, kedip=kd(t)); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((-.62 + .06 * e + a, 7.02 + .10 * e, 1.22 + b), (-.05, 8.42, 1.10))
    return u
class Embun:
    """Kabut tipis di kaca: lapisan halus yang menipis di jalur usapan tangan."""
    def __init__(s, y0=5.30, y1=7.70, z0=.55, z1=2.36, d=.02):
        Y, Z = np.arange(y0, y1 + d, d), np.arange(z0, z1 + d, d); s.Y, s.Z = np.meshgrid(Y, Z, indexing='ij'); a, b = s.Y.shape; g = np.random.default_rng(4); s.A = .30 + .05 * np.sin(s.Y * 7) * np.cos(s.Z * 6 + 1) + .10 * np.clip((1.5 - s.Z) / 1, 0, 1); s.o = mesh('embun', [(-2.985, y, z) for y, z in zip(s.Y.ravel(), s.Z.ravel())], [(i * b + j, (i + 1) * b + j, (i + 1) * b + j + 1, i * b + j + 1) for i in range(a - 1) for j in range(b - 1)], None, None, True); s.o['tempel'] = 1; s.o.visible_shadow = False
        s.c = s.o.data.attributes.new('tebal', 'FLOAT', 'POINT'); m = bpy.data.materials.new('embun_h'); nt = m.node_tree; N, L = nt.nodes, nt.links; out = next(n for n in N if n.type == 'OUTPUT_MATERIAL'); [N.remove(n) for n in list(N) if n.type == 'BSDF_PRINCIPLED']; at = N.new('ShaderNodeAttribute'); at.attribute_name = 'tebal'; tr = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (.20, .28, .36, 1); em.inputs[1].default_value = .55; mx = N.new('ShaderNodeMixShader'); L.new(at.outputs['Fac'], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0]); m.cycles.emission_sampling = 'NONE'; s.o.data.materials.append(m)
    def usap(s, L_, r=.075):
        k = np.ones_like(s.A)
        for p in L_: k = np.minimum(k, 1 / (1 + np.exp(-(np.hypot(s.Y - p[1], (s.Z - p[2]) * .8) - r) / .012)))
        s.c.data.foreach_set('value', (s.A * (.06 + .94 * k)).astype(np.float32).ravel()); s.o.data.update()
def jendela(X=-2.56, Y=6.24):
    suasana(.0016, (.014, .022, .032), (.040, .062, .110)); R = Ruang(.95); bukit_halus(); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith('kaca_j')]; light('AREA', (-3.4, 6.5, 2.2), 7, BL, 1.6, target=(-.8, 6.3, .6), gl=False); r = Rani((X, Y, 0), MK); n = r.n; E = Embun(); L = [Vector((-2.962, Y + a, z)) for a, z in ((.17, 1.36), (.02, 1.43), (-.14, 1.36), (.02, 1.27), (.17, 1.34))]; return R, r, n, E, L
def usapan(L, t, sp=1.35): q = max(0, t * sp); i = int(q) % (len(L) - 1); f = ease(q % 1); return L[i].lerp(L[i + 1], f)
def gosok(n, E, L, t):
    E.usap([usapan(L, k) for k in np.arange(0, t + .001, 1 / 15)]); p = usapan(L, t); n.letak('r', p + Vector((.012, 0, -.03)), (-.05, .12, 1), (-1, 0, 0), siku=(.3, .8, -1)); n.jari('r', 5, 4)
def s06a():
    R, r, n, E, L = jendela(); light('AREA', (-.6, 7.6, 2.2), 15, KN, .8, target=(-2.6, 6.2, 1.2), gl=False); c = Cam(37)
    def u(t, d): n.diam(t * .3); n.kepala(z=-10 + 16 * ease((t - 1.0) / 1.2), x=-3); gosok(n, E, L, t); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((-1.30 - .16 * e + a, 6.92 - .05 * e, 1.52 + b), (-2.95, 6.14, 1.30))
    return u
def s06b():
    R, r, n, E, L = jendela(); light('AREA', (-1.2, 6.9, 2.0), 7, KN, .5, target=(-2.6, 6.2, 1.3), gl=False); lj = ball((-44, 24, 3.3), .30, mat('lampu_jauh', (1, .7, .3), .5, emit=(1, .72, .35), power=16, fog=False), None, 2); c = Cam(40)
    def u(t, d): n.diam(t * .3); n.kepala(z=-4); gosok(n, E, L, t + 2.6); r.akhir(t); lj.scale = (.30 * (.8 + .2 * sin(t * 13)),) * 3; a, b = shake(t, .004); e = ease(t / d); c.at((-2.10 - .14 * e + a, 5.86, 1.44 + b), (-3.1, 6.32, 1.38))
    return u
def s06c():
    """Kedua tangan menarik kerah sweter ke depan dada, bahu naik sedikit."""
    R = ruang(1.0); bukit_halus(); rz = .95; r = Rani((-2.30, 6.3, 0), rz); n = r.n; R3 = n.r.matrix_world.to_3x3(); H = n.m; light('AREA', (-.6, 5.2, 1.8), 10, KN, .5, target=(-2.3, 6.3, 1.2), gl=False); light('AREA', (-2.4, 4.6, 1.8), 3, (.65, .82, 1), .6, target=(-2.3, 6.3, 1.2), gl=False); c = Cam(56)
    def u(t, d):
        n.diam(t * .3); q = ease(t / .55); s = .5 - .5 * cos(max(0, t - .5) * 5.5); n.putar('spine_03', 6 * q); n.kepala(x=9 * q, z=-14 * ease((t - .9) / .7), y=4 * q); bpy.context.view_layer.update(); K_ = titik(n, 'neck_01', False)
        for k, z in (('l', 1), ('r', -1)): a_ = n.ambil(k); p = K_ + R3 @ Vector((z * (.075 - .030 * s) , -.115 - .010 * (z > 0), -.055 - .020 * s)); n.letak(k, p, R3 @ Vector((-.62 * z, -.10, .62)), R3 @ Vector((-.25 * z, 1, -.05)), siku=R3 @ Vector((.55 * z, -.25, -1))); n.jari(k, 58, 40); b_ = n.ambil(k); n.pasang_pose(k, a_, b_, q)
        ucap(n, 's06c', t, sedih=.20); r.akhir(t, .12); a, b = shake(t, .004); e = ease(t / d); c.at((-1.02 - .06 * e + a, 5.10 + .05 * e, 1.36 + b), (-2.26, 6.25, 1.20))
    return u
def cangkir(m):
    e = empty('cangkir_v'); e['tempel'] = 1; lathe('cg', lambda S, T: np.stack([(.032 + .007 * S) * np.cos(T), (.032 + .007 * S) * np.sin(T), -.045 + .09 * S], -1).reshape(-1, 3), 32, 6, m['pu'], e, .003); lathe('cg_a', lambda S, T: np.stack([.033 * S * np.cos(T), .033 * S * np.sin(T), 0 * S - .044], -1).reshape(-1, 3), 24, 3, m['pu'], e, 0); torus(.021, .005, m['pu'], e, (0, -.054, 0), 'X', 20, 8); return e
def rani_meja(K, x=-.36):
    K.kursi(x + .02, 1.90, MK); r = Rani((0, 0, 0)); n = r.n; f = lambda maju=0: duduk(n, x, 1.90, .465, MK, maju, 5, 84); f(); return r, n, f
def s07a():
    K = kamar(1.0, layar=('teras', 'ruang', 'kamar', None)); r, n, f = rani_meja(K); H = n.m; e = cangkir(K.m); [o.__setattr__('hide_render', True) for o in e.children if len(o.data.vertices) > 100 and 'torus' in o.name.lower()]; tmp = empty('mulut'); muka(n, 7, (-.6, -.7, .25), KN); c = Cam(42); f_ = Vector((-1, 0, 0)); Mj = bk(0, (-1, -.25, 0), (0, 0, 1), (-.80, 1.66, .800))
    def u(t, d):
        q = ease((t - .25) / .80) * (1 - ease((t - 1.85) / .7)); f(-2 * q); n.kepala(x=2 - 8 * q, z=-4); bpy.context.view_layer.update(); tempel(n, 'head', tmp); bpy.context.view_layer.update(); m = tmp.matrix_world @ Vector((0, H['cy'] - H['b'] - .004, H['mz'] + .002)); th = .16 + .52 * ease((q - .55) / .45); up = Vector((0, 0, 1)); ax = up * cos(th) - f_ * sin(th); dp = f_ * cos(th) + up * sin(th); cc = m - ax * .045 + dp * .036; Mm = bk(0, dp + Vector((0, -.25, 0)) , ax, cc); n.pegang('l', e, antara_m(Mj, Mm, q), 'gelas', siku=(-.1, -.75, -1)); n.letak('r', (-.70, 2.14, .795), (-1, -.25, 0), (0, 0, -1), siku=(.3, .8, -.4)); n.rileks('r', .7); n.ekspresi(senyum=.15 * (1 - q), kedip=kd(t), bicara=.18 * (q > .9)); r.akhir(t); a, b = shake(t, .004); g = ease(t / d); c.at((-1.02 + a, .74 + .08 * g, 1.42 + b), (-.46, 1.92, 1.06))
    return u
def s07b():
    K = kamar(1.0, layar=('teras', 'ruang', 'kamar', None)); r, n, f = rani_meja(K); muka(n, 6, (-.55, -.65, .2)); c = Cam(47)
    def u(t, d): q = ease((t - .7) / .6); f(4 + 8 * q); n.kepala(x=2 - 10 * q, z=-6 * q); [(n.letak(k, (-.76, y, .795), (-1, .2 * z, 0), (0, 0, -1), siku=(.3, .8 * -z, -.4)), n.rileks(k, .7)) for k, y, z in (('l', 1.70, 1), ('r', 2.06, -1))]; ucap(n, 's07b', t, kaget=.28 * q); r.akhir(t); a, b = shake(t, .003); g = ease(t / d); c.at((-1.10 + a, 1.12 + .03 * g, 1.30 + b), (-.42 - .13 * q, 1.87, 1.13 - .03 * q))
    return u
def s07c():
    terang_cctv(CR); R = Ruang(.35); k = Kucing((.38, 8.42, .455)); c = Cam(47); tb = W('s07c', 'lompat', 1.0) - .40; k.pose('duduk')
    def u(t, d): k.lompat(t, tb); c.at((-1.2, 5.6, 2.2), (.44, 8.02, .42))
    return u
def kusen_genggam(n, k, z, y=4.085):
    """Tangan bertumpu di sisi dalam kusen kamar jaga: jari melingkar ke tepi depan, jempol terlipat di balik kusen."""
    x, N = (.345, (-1, 0, 0)) if k == 'l' else (1.155, (1, 0, 0)); n.letak(k, (x + (.030 if k == 'l' else -.030), y, z), (0, 1, .22), N, siku=((-.2 if k == 'l' else .2), -.6, -1)); [n.tekuk(k, j, 10, 70, 45) for j in ('index', 'middle', 'ring', 'pinky')]; n.jempol(k, 60, 45, 50)
def s08a():
    K = kamar(1.9, pintu=.7); R = Ruang(1.4, dinding_a=True); light('AREA', (.4, 6.9, 2.4), 15, KN, .8, target=(.38, 8.4, .5), gl=False); r = Rani((.42, 3.16, 0), pi); n = r.n; kc = Kucing((.38, 8.42, .455), .5); c = Cam(29)
    def u(t, d):
        q = ease((t - .1) / .85); a_ = .7 + .9 * q; K.buka(a_); w = ease((t - .8) / .9); x, y = .42 + .26 * w, 3.16 + .60 * w; n.r.location.x, n.r.location.y = x, y
        if .02 < w < .98: n.langkah(.68 * w, 0, .4)
        else: n.diam(t * .3); n.r.location.z = n.z
        n.putar('spine_02', 10 * w); z = ease((t - .80) / .45)
        if z < 1: b0 = n.ambil('r'); ar = Vector((cos(a_), sin(a_), 0)); nr = Vector((-sin(a_), cos(a_), 0)); kb = Vector((1.135, 4.0, 1.0)) - ar * .70 - nr * .060; n.letak('r', kb - nr * .035 + Vector((0, 0, .004)), nr * 1 + Vector((0, 0, -.15)), (0, 0, -1), siku=(.8, -.2, -1)); n.genggam_gagang('r'); n.pasang_pose('r', n.ambil('r'), b0, z)
        if w > .3: b0 = n.ambil('l'); kusen_genggam(n, 'l', 1.22); n.pasang_pose('l', b0, n.ambil('l'), ease((w - .3) / .6))
        n.kepala(z=8 * sin(t * 1.5), x=4); r.akhir(t); kc.e.scale = (1.12, 1.12, 1.12 * (1 + .03 * sin(t * 2.4))); a, b = shake(t, .005); e = ease(t / d); c.at((-.10 + .32 * e + a, 1.30 + .50 * e, 1.58 + b), (.62, 5.4, 1.04))
    return u
def s08b():
    R = ruang(1.05); k = Kucing((.38, 8.42, .455), .5); P = [list(p) for p in Kucing.P['tidur']]; P[7], P[8], P[9] = (.22, .02, .06), (.24, -.12, .10), (.16, -.20, .13); P[2] = (-.205, -.120, .118); P[3] = (-.19, -.17, .03); Kucing.P['ekor'] = tuple(tuple(p) for p in P); T_ = [list(p) for p in Kucing.P['tidur']]; T_[2], T_[3] = P[2], P[3]; Kucing.P['tidur_k'] = tuple(tuple(p) for p in T_); light('AREA', (-.5, 6.9, 1.5), 4, HG, .5, target=(.4, 8.4, .5), gl=False); c = Cam(52)
    def u(t, d): k.pose('tidur_k', 'ekor', .9 * max(0, sin(t * 3.2)) ** 1.5); [m.__setattr__('scale', (.0001,) * 3 if i < 2 else (.0050, .0105, .0016)) for i, m in enumerate(k.m)]; k.h.rotation_euler.z = .35; k.e.scale = (1.12 * (1 + .012 * sin(t * 3)), 1.12 * (1 + .02 * sin(t * 3)), 1.12 * (1 + .065 * sin(t * 3))); a, b = shake(t, .003); e = ease(t / d); c.at((-.08 + .05 * e + a, 7.20 + .14 * e, .80 + b), (.36, 8.36, .53))
    return u
def s09a():
    R = ruang(1.05); k = Kucing((.38, 8.42, .455), .5); light('AREA', (-.7, 6.4, 1.8), 15, HG, .5, target=(.4, 8.2, .3), gl=False); c = Cam(38); tb = W('s09a', 'bangun', 1.9) - .75; tl = W('s09a', 'lompat', 2.9) - .40
    def u(t, d):
        if t < tl: q = ease((t - tb) / .6); k.pose('tidur', 'duduk', q); k.e.rotation_euler = (0, 0, .5 + (math.atan2(1.0, -.24) - .5) * q); k.e.location = (.38, 8.42, .455); k.e.scale = (1.12, 1.12, 1.12 * (1 + .05 * sin(t * 3)))
        else: k.lompat(t, tl)
        a, b = shake(t, .004); e = ease(t / d); c.at((1.45 - .15 * e + a, 5.95 + .10 * e, .92 + b), (.38, 8.05, .46))
    return u
def s09b():
    K = kamar(.9, pintu=1.60); R = Ruang(1.0); r = Rani((.68, 3.96, 0), pi - .10); n = r.n; muka(n, 11, (-.6, 1.1, .35), KN); light('AREA', (.0, 5.4, 1.5), 2.5, (.65, .82, 1), .4, target=(.5, 4.1, 1.25), gl=False); c = Cam(56)
    def u(t, d): n.diam(t * .3); q = ease((t - .35) / .5); n.putar('spine_02', 6 * (1 - q)); kusen_genggam(n, 'l', 1.24); n.kepala(z=10 - 10 * q, x=12 - 14 * q); n.putar('spine_03', -4 * q); n.ekspresi(kaget=.35 + .45 * q, takut=.25 * q, bicara=.30 * q, kedip=1 if 1.25 < t < 1.36 or 1.55 < t < 1.64 else 0); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.46 + a, 5.85 - .22 * e, 1.40 + b), (.60, 4.0, 1.29))
    return u
def s10a():
    K = kamar(1.0, jam='21.00', layar=('teras', 'ruang', 'kamar', None)); r = Rani((-.30, 1.95, 0), MK - .15); n = r.n; muka(n, 11, (.4, 1.1, .4)); c = Cam(41)
    def u(t, d): n.diam(t * .3); q = ease((t - .65) / .5); n.r.rotation_euler.z = MK - .15 - .75 * q; n.putar('spine_03', 0, 0, -14 * q); n.kepala(z=-44 * q, x=4 - 15 * q); n.ekspresi(kaget=.15 + .2 * q, kedip=kd(t)); r.akhir(t, .15); a, b = shake(t, .004); e = ease(t / d); c.at((-.62 + a, 3.50 - .10 * e, 1.62 + b), (-.33, 1.95, 1.24))
    return u
def s10b():
    K = kamar(1.0, jam='21.00'); r = Rani((-.62, 2.50, 0), pi); n = r.n; light('AREA', (.3, 2.6, 1.4), 5, HG, .5, target=(-.5, 4, 2.1), gl=False); light('AREA', (-.55, 3.70, 1.95), .5, (1, .12, .05), .3, target=(-.55, 4, 2.2), gl=False); c = Cam(42)
    def u(t, d): n.diam(t * .3); n.kepala(x=-10 - 16 * ease(t / .7), z=10 * sin(t * 1.8)); r.akhir(t, .1); K.jam.hide_render = bool(.86 < (t + .1) % 1); a, b = shake(t, .003); e = ease(t / d); c.at((-.22 - .06 * e + a, 1.55 + .62 * e, 1.02 + .10 * e + b), (-.55, 3.95, 1.98))
    return u
def s10c():
    terang_cctv(CR); R = Ruang(.35); k = Kucing((.62, 7.42, .012), 1.9); P = [list(p) for p in Kucing.P['duduk']]; P[8], P[9] = (.30, -.09, .09), (.33, -.17, .14); Kucing.P['duduk2'] = tuple(tuple(p) for p in P); c = Cam(45)
    def u(t, d): k.pose('duduk', 'duduk2', .5 + .5 * sin(t * 4)); k.e.rotation_euler.z = 1.9 + .5 * ease((t - .8) / .7); e = ease(t / d); c.at((-1.0 + .1 * e, 5.5 + .2 * e, 1.95), (.52, 7.42, .42))
    return u
def rani_tunjuk():
    K = kamar(1.0, depan=False, layar=('teras', 'ruang', 'kamar', None), jam='21.02'); r = Rani((-.60, 1.95, 0), MK + .38); n = r.n; n.kepala(x=6, z=8); r.hpt('r'); return K, r, n
def tunjuk_layar(n, dekat=0):
    """Telunjuk kiri menunjuk layar; dekat 1 = menyentuh kaca."""
    T = Vector((XL + .008 + .05 * (1 - dekat), 1.70, 1.05)); f = Vector((-1, -.12, .10)).normalized(); n.letak('l', T - f * .113, f, (0, .35, -1), siku=(.1, -.5, -1)); n.tunjuk('l')
def s11a():
    K, r, n = rani_tunjuk(); muka(n, 6.5, (-.2, -1.0, .3), KN); c = Cam(40)
    def u(t, d): n.diam(t * .2); n.putar('spine_01', 5); n.kepala(x=4, z=8 + 6 * sin(t * 2)); tunjuk_layar(n, max(0, sin((t - .3) * 8)) if t > .3 else 0); ucap(n, 's11a', t, marah=.12); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((-.30 - .06 * e + a, .02 + .15 * e, 1.42 + b), (-.74, 1.92, 1.14))
    return u
def s11b():
    K, r, n = rani_tunjuk(); muka(n, 5.5, (-.15, -.9, .3), KN); c = Cam(50)
    def u(t, d): n.diam(t * .2); q = ease((t - .7) / 1.9); n.putar('spine_01', 5 * (1 - q)); n.kepala(x=4 + 9 * q, z=8 + 20 * q, y=5 * q); b0 = n.ambil('l'); tunjuk_layar(n); n.pasang_pose('l', n.ambil('l'), b0, q); ucap(n, 's11b', t, marah=.10 * (1 - q), sedih=.35 * q, kaget=.12); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((-.45 + a, .30 + .12 * e, 1.38 + b), (-.72, 1.95, 1.12))
    return u
def s12a():
    terang_cctv(CR); light('AREA', (1.5, 14.5, 2.2), 30, (1, 1, 1), 1, target=(1.5, 12, 1), gl=False); R = Ruang(.35); c = Cam(50); t0 = W('s12a', 'kebuka', 2.8) - 1.5
    def u(t, d): R.buka(.03 * abs(sin(t * 15)) * (.2 < t < t0) + 1.55 * ease((t - t0) / 1.9)); c.at((-.95, 6.6, 2.30), (1.30, 12, 1.05))
    return u
def s12b():
    terang_cctv(CR); light('AREA', (1.5, 14.8, 2.4), 60, (1, 1, 1), 1, target=(1.5, 12, 1.2), gl=False); R = Ruang(.35); R.buka(1.62); j_ = Jas((1.52, 13.0, 0), 0); n = j_.n; c = Cam(33); V = .72
    def u(t, d): j = V * t; y = 12.95 - j; w = ease((11.7 - y) / 1.2); n.r.location.x, n.r.location.y = 1.50 - .20 * w, y; n.langkah(j, 0, .35); g = M.tunduk(y - 12.02); n.putar('spine_01', 14 * g); n.putar('spine_02', 30 * g); n.putar('spine_03', 10 * g); n.kepala(x=4 + 24 * g); j_.ayun(j, t); j_.akhir(); c.at((-.55, 7.0, 2.42), (1.20, 11.7, 1.18))
    return u
def s13a():
    terang_cctv(CR); light('AREA', (-.2, 6.6, 2.2), 28, (1, 1, 1), .4, target=(1.3, 9, 1.8), gl=False); R = Ruang(.35); R.buka(1.62); j_ = Jas((1.38, 9.45, 0), -.42); n = j_.n; bpy.context.view_layer.update(); H = titik(n, 'head', False); c = Cam(56)
    def u(t, d): j = .28 * min(t, 1.1); n.r.location.y = 9.45 - j; (n.langkah(j, 0, .3) if t < 1.1 else (n.diam(t * .2), n.r.location.__setattr__('z', n.z))); q = ease((t - .9) / 1.2); n.kepala(x=26 - 46 * q, z=-14 * q); j_.ayun(j, t); j_.akhir(); c.at((-.10, 6.9, 2.52), (H.x - .04, H.y - .22, H.z - .01))
    return u
def s13b():
    K = kamar(1.0, jam='00.00', layar=('teras', 'ruang_jas', 'kamar', None)); r = Rani((-.50, 2.58, 0), MK); n = r.n; ks = K.kursi(.12, 2.12, MK + .15); KA = mat('kursi_abu', (.120, .135, .130), .55, coat=.2); [(o.data.materials.clear(), o.data.materials.append(KA)) for o in ks.children if o.name.startswith('kursi_k')]; light('AREA', (-.5, 1.3, 1.9), 7, (.66, .82, 1), .5, target=(.35, 2.2, .8), gl=False); muka(n, 15, (-.55, -.95, .3), KN, .6); c = Cam(33); tb = .95
    def u(t, d):
        j = min(.62 * max(0, t - .1), .78); n.r.location.x = -.50 + j; n.langkah(-j, 0, .3) if 0 < j < .78 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); g = ease((t - tb) / .5); ks.location.x = .12 + .22 * g; ks.rotation_euler.z = MK + .15 + .35 * g; n.kepala(x=2, z=-20 * ease((t - 1.35) / .2) * (1 - ease((t - 1.8) / .25))); n.putar('spine_02', -5 * ease(t / .5)); h_ = ease((t - .55) / .4); b0 = n.ambil('l'); SK = ks.matrix_world @ Vector((-.08, .21, .995)); n.letak('l', SK + Vector((0, 0, .026)), (.75, -.65, -.12), (0, 0, -1), siku=(.4, -.9, -.5)); n.genggam_gagang('l'); n.pasang_pose('l', b0, n.ambil('l'), h_ if n.meleset < .12 else h_ * .5); ucap(n, 's13b', t, takut=.55, kaget=.25); r.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((-1.08 + a, 1.36, 1.46 + b), (-.40 + .60 * e, 2.48, 1.02))
    return u
def s14a():
    R = ruang(1.15); light('AREA', (.3, 9.8, 2.6), 20, KN, .8, target=(1.5, 11.6, 1.0), gl=False); light('AREA', (-.6, 5.4, 2.4), 16, (.66, .82, 1), .8, target=(1.3, 8.0, 1.0), gl=False); r = Rani((1.42, 5.9, 0), pi); n = r.n; c = Cam(33)
    def u(t, d): j = min(2.75 * t, 5.05); n.r.location.y = 5.9 + j; k = ease((j - 4.4) / .6); n.langkah(j, .9 * (1 - k), 1); n.kepala(x=-4, z=16 * sin(t * 3)); n.ekspresi(takut=.7, bicara=.35, kaget=.2, kedip=kd(t)); r.akhir(t, 1.1); a, b = shake(t, .010); e = ease(t / d); c.at((.05 + .25 * e + a, 4.75 + 1.9 * e, 1.46 + b), (1.42, 7.6 + 3.6 * e, 1.02))
    return u
def s14b():
    R = ruang(1.05); light('AREA', (.5, 10.6, 2.0), 13, KN, .6, target=(1.35, 11.7, 1.1), gl=False); light('AREA', (.6, 11.2, 1.7), 4, KN, .3, target=(1.25, 11.85, 1.1), gl=False); r = Rani((1.56, 11.30, 0), pi); n = r.n; c = Cam(46); tk = W('s14b', 'berarti', 1.0); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.parent == R.p and o.type == 'CURVE']; gg = empty('gagang_v'); KU = mat('kuningan_p', (.36, .25, .09), .35, metal=.4, coat=.3); tube([(-.88, -.088, 1.110), (-.65, -.088, 1.104)], .0125, KU, R.p); balok([(-.84, -.040, 1.06, .062, .012, .24)], KU, R.p, 'plat_t', .004); g0 = Vector((-.765, -.088, 1.107))
    def u(t, d):
        g = t < tk - .05; s = abs(sin(t * 15)) if g else 0; R.buka(.022 * s); q = ease((t - tk) / .6); w = ease((t - tk - 1.1) / .5); n.diam(t * .3); n.putar('spine_01', 6 - 6 * s); bpy.context.view_layer.update(); G = R.p.matrix_world @ g0; n.pegang('l', gg, bk(0, (0, 0, 1), (0, 1, -.12), G), 'gagang', siku=(-.25, -.45, -1)); n.letak('r', (1.70, 11.905, 1.20), (.1, 0, 1), (0, 1, 0), siku=(.8, -.2, -1)); n.rileks('r', .35); n.kepala(x=16 - 12 * q, z=8 + 46 * w); n.ekspresi(takut=.45 + .35 * q, kaget=.3 * w, kedip=kd(t)); r.akhir(t, .1 + .3 * w); a, b = shake(t, .004 + .006 * s); e = ease(t / d); c.at((.60 + .05 * e + a, 11.16 - .03 * e, 1.44 + b), (1.27, 11.82, 1.10))
    return u
def s15a():
    R = ruang(1.1); light('AREA', (.2, 6.2, 2.5), 24, HG, 1, target=(1.35, 9.4, 1.2), gl=False); r = Rani((1.40, 10.6, 0), 0); r.hpt('r'); n = r.n; c = Cam(43)
    def u(t, d): j = 1.38 * t; n.r.location.y = 10.6 - j; n.langkah(j, .10, .8); n.kepala(x=4, z=10 * sin(t * 2.2)); ucap(n, 's15a', t, takut=.5); r.akhir(t, .5); a, b = shake(t, .010); c.at((.92 + a, 8.60 - j, 1.42 + b), (1.38, 10.6 - j, 1.19))
    return u
def s15b():
    K = kamar(1.15, pintu=1.35, jam='00.01'); R = Ruang(.8); r = Rani((.60, 3.12, 0), pi); n = r.n; e = empty('kunci_p'); e['tempel'] = 1; q0 = Vector((.435, 3.948, 1.075)); AnakP = empty('kunci_i', (0, 0, 0), e); KU = mat('kuningan_t', (.72, .52, .18), .3, metal=.35, coat=.4); torus(.0135, .0045, KU, AnakP, (0, 0, 0), 'Z', 28, 8); tube([(0, -.012, 0), (0, -.066, 0)], .0040, KU, AnakP); [o.__setitem__('tempel', 1) for o in AnakP.children]; balok([(-.70, -.030, 1.04, .070, .014, .22)], KU, K.p, 'plat_a', .004); tk = W('s15b', 'kukunci', 1.4); muka(n, 7, (-.9, -.5, .2), KN); light('AREA', (-.5, 2.9, 1.3), 5.0, (.66, .82, 1), .3, target=(.45, 3.95, 1.05), gl=False); c = Cam(38); tl = empty('bantu')
    def u(t, d):
        q = ease((t - .05) / .80); a_ = 1.35 * (1 - q); K.buka(a_); h = ease((t - .55) / .45); n.r.location.y = 3.12 + .28 * h; n.langkah(.28 * h, 0, .2) if .02 < h < .98 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); w = ease((t - .75) / .45); g = ease((t - tk - .05) / .40); p = ease((t - tk - .75) / .5); n.putar('spine_02', 9 * w); bpy.context.view_layer.update()
        ar = Vector((cos(a_), sin(a_), 0)); nr = Vector((-sin(a_), cos(a_), 0)); D = Vector((1.135, 4.0, 1.30)) - ar * .33 - nr * .034; n.letak('r', D, (0, 0, 1) if q > .5 else (0, .2, 1), nr, siku=(.9, -.2, -1)); n.rileks('r', .35)
        b0 = n.ambil('l'); put = Matrix.Translation(q0 + Vector((0, -.050, 0))) @ Matrix.Rotation(1.45 * g, 4, 'Y') @ bk(0, (0, -1, 0), (1, 0, .0), (0, 0, 0)); n.pegang('l', tl, put, 'kunci', siku=(-.9, -.35, -.8)); n.pasang_pose('l', b0, n.ambil('l'), w); AnakP.matrix_world = n.telapak('l') @ n._off('l', 'kunci') if w < .98 else put; n.kepala(x=14, z=40 * p); n.ekspresi(takut=.8, kaget=.2, kedip=kd(t)); r.akhir(t, .1 + .2 * p); a, b = shake(t, .005); f = ease(t / d); c.at((-.76 + .06 * f + a, 2.42 + .12 * f, .84 + b), (.58, 3.62 + .06 * f, 1.14))
    return u
def s16a():
    terang_cctv(CK); K = Kamar(kursi=(.80, 2.62, 2.0), nyala=.5, jam='00.02', pintu=1.60); balok([(.75, 5.4, 1.4, 2.4, .05, 2.8)], mat('lorong', (.20, .20, .20), .9), None, 'lorong'); j_ = Jas((.30, 3.05, 0), 0); n = j_.n; c = Cam(24)
    def u(t, d): f = ease((t - .9) / 1.8); j = .95 * f; n.r.location.x, n.r.location.y = .30 - .42 * f, 3.05 - .55 * f; n.r.rotation_euler.z = -.15 - .75 * f; (n.langkah(j, 0, .35) if .01 < f < .99 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z))); n.kepala(x=14, z=24 * sin(t * 1.6) * (1 - f) - 14 * f); j_.ayun(j, t); j_.akhir(); c.at((1.32, .16, 2.50), (-.05, 2.62, 1.18))
    return u
def s16b():
    terang_cctv(CK); K = Kamar(depan=False, kursi=None, nyala=.5, jam='00.02'); j_ = Jas((0, 0, 0), 0, rok=False); j_.jongkok(-.20, 1.86, MK); n = j_.n; c = Cam(35); vl = raih2(n, 'l', (-.74, 1.50, .790), 'middle_01')
    def u(t, d): q = ease((t - .5) / 1.6); n.r.location.z += 0; n.putar('spine_03', 9 + 13 * q); n.putar('spine_02', 9 + 5 * q); n.kepala(x=-6 + 34 * q, y=12 * q, z=8 * q); pasang(n, 'l', vl); n.jari('l', 16); j_.akhir(); c.at((.66, -.10, 1.55), (-.55, 1.86, .80))
    return u
def kolong(maju=44):
    terang_cctv([((-.75, .1, .75), (-1.0, 1.9, .42), 26, .4), ((.9, .3, 2.3), (-.4, 1.9, .6), 80, .8)]); K = Kamar(depan=False, kursi=None, nyala=.4, jam='00.02', kaki=False); r = Rani((0, 0, 0)); n = r.n
    def ringkuk(t): duduk(n, -1.20, 1.93, .036, pi / 2 - .62, 10, 5, 122); [(n.putar('thigh_' + k, -122, 0, 3 * q), n.putar('calf_' + k, 134), n.putar('foot_' + k, -12)) for k, q in (('l', 1), ('r', -1))]; n.putar('spine_01', 16); n.putar('spine_02', 14 + 1.2 * sin(t * 6)); n.putar('spine_03', 8 + 1.6 * sin(t * 6 + 1)); n.kepala(x=-20 + .8 * sin(t * 19), z=10 + .8 * sin(t * 23))
    ringkuk(0); r.akhir(0); bpy.context.view_layer.update(); H = n.m; e = empty('mulut'); tempel(n, 'head', e); bpy.context.view_layer.update(); p = e.matrix_world @ Vector((0, H['cy'] - H['b'] - .020, H['mz'] - .004)); hn = (e.matrix_world.to_3x3() @ Vector((0, 1, 0))).normalized(); hs = (e.matrix_world.to_3x3() @ Vector((1, 0, .45))).normalized(); n.letak('r', p - hs * .012, hs, hn, siku=(.1, -.6, -1)); n.jari('r', 14, 10); v = n.ambil('r'); print('sisa r', round(n.meleset, 3)); vl = raih2(n, 'l', titik(n, 'calf_l', False) + Vector((.05, -.05, -.06)), 'middle_01'); j_ = Jas((0, 0, 0), 0, rok=False); j_.jongkok(-.08, 1.92, MK, maju, 26); return K, r, n, ringkuk, v, vl, j_
def s17a():
    K, r, n, ringkuk, v, vl, j_ = kolong(30); c = Cam(27); n.diam(); vg = n.ambil('r'); ringkuk(0)
    def u(t, d): ringkuk(t); n.pasang_pose('r', vg, v, .45 + .55 * ease((t - 1.2) / .6)); pasang(n, 'l', vl); n.jari('l', 30); n.ekspresi(takut=1, kaget=.35); r.akhir(t); q = ease((t - .3) / 1.8); j_.n.putar('spine_03', 4 + 14 * q); j_.n.kepala(x=2 + 22 * q); j_.akhir(); c.at((-.30, -.62, .92), (-.55, 1.90, .62))
    return u
def s17b():
    K, r, n, ringkuk, v, vl, j_ = kolong(40); c = Cam(35)
    def u(t, d): ringkuk(t); n.pasang_pose('r', v); pasang(n, 'l', vl); n.jari('l', 30); n.ekspresi(takut=1, kaget=.55, kedip=1 if 1.0 < t < 1.12 else 0); lirik(n, .0018 * ease((t - .6) / .2)); r.akhir(t); q = ease(t / 2.6); j_.n.putar('spine_03', 13 + 7 * q); j_.n.kepala(x=-16 + 10 * q, z=8); j_.akhir(); c.at((-.72 + .05 * q, -.12, .60), (-.70, 1.90, .70))
    return u
def rani_samping():
    K = kamar(1.0, kursi=(.50, .62, 2.6), layar=('teras_mati', 'ruang', 'kolong', None), jam='00.01'); r = Rani((-.30, 1.75, 0), MK - .15); n = r.n; light('AREA', (.3, 2.9, .5), 9, HG, .5, target=(-1.2, 1.8, .25), gl=False); return K, r, n
def s18a():
    K, r, n = rani_samping(); muka(n, 7, (.4, 1.1, .2)); c = Cam(27)
    def u(t, d): j = .22 * ease((t - .5) / .9); n.r.location.x = -.30 + j; n.langkah(-j, 0, .2) if .01 < j < .21 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); q = ease((t - 1.0) / .6); n.kepala(x=2 + 6 * q, z=-26 * q); ucap(n, 's18a', t, takut=.75, kaget=.2); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((1.10 - .12 * e + a, 3.62 - .12 * e, 1.06 + b), (-.66, 1.68, .88))
    return u
def s18b():
    K, r, n = rani_samping(); muka(n, 4, (-.45, .75, .15)); light('AREA', (-1.0, 1.9, 1.4), .3, HJ, .3, target=(-.4, 1.8, 1.36), gl=False); c = Cam(66)
    def u(t, d): n.diam(t * .3); q = ease((t - .55) / .9); n.kepala(x=-2 + 15 * q, z=-8); lirik(n, 0, .0004 - .0021 * q); n.ekspresi(takut=.85, kaget=.45, kedip=1 if .42 < t < .52 else 0); r.akhir(t); a, b = shake(t, .002); e = ease(t / d); h = titik(n, 'head', False); c.at((-1.04 + a, 2.30 - .02 * e, 1.36 + b), (h.x - .06, h.y + .01, h.z + .055))
    return u
def s19a():
    K = kamar(1.0, layar=('teras_mati', 'ruang_dekat', 'kolong', None), jam='00.01'); r = Rani((-.34, 1.85, 0), MK); n = r.n; muka(n, 9, (.75, 1.0, .3)); c = Cam(43)
    def u(t, d): q = ease((t - 1.1) / .35); n.diam(t * .3); n.r.rotation_euler.z = MK - .75 * q; n.putar('spine_03', 0, 0, -22 * q); n.kepala(z=-56 * q, x=20 * (1 - q)); n.ekspresi(takut=.6 + .4 * q, kaget=.2 + .5 * q, kedip=1 if 1.1 < t < 1.22 else 0); r.akhir(t, .05 + .4 * q * (t < 2)); a, b = shake(t, .005); e = ease(t / d); c.at((.46 - .08 * e + a, 3.18 - .10 * e, 1.40 + b), (-.36, 1.90, 1.22))
    return u
def s19b():
    K = kamar(.75, lp=False); light('AREA', (-.9, 1.1, 1.5), 9, HG, .5, target=(.5, 3.6, .3), gl=False); K.p.location.z = .045; light('AREA', (.0, .6, 1.2), 7, HG, .5, target=(.6, 2.4, .3), gl=False); r = Rani((.56, 2.62, 0), pi); n = r.n; em = mat('celah', (.9, .6, .3), .9, emit=(1, .74, .40), power=0, fog=False); balok([(.75, 4.06, .024, .80, .02, .050)], em, None, 'celah'); l = light('AREA', (.75, 3.93, .035), 0, HG, .72, sy=.03, target=(.75, 2.4, .0), gl=False); g = [box((0, 3.985, .024), (.13, .02, .058), mat('gelap2', (.004, .003, .003), 1, fog=False), None, .002) for _ in (0, 1)]; [o.__setitem__('tempel', 1) for o in g]; c = Cam(40); tb = .10
    def u(t, d):
        k = ease((t - tb) / .9); kd_ = k * (1 - .35 * ease((t - 1.5) / .5)); terang(em, 7 * kd_); l.data.energy = 7 * kd_; [o.__setattr__('location', (1.30 - .62 * ease((t - 1.15) / 1.0) + i * .22, o.location.y, o.location.z)) for i, o in enumerate(g)]; j = .26 * ease((t - .7) / .8); n.r.location.y = 2.62 - j; n.langkah(-j, 0, .2) if .01 < j < .25 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); n.kepala(); r.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((.22 + a, 1.14 + .10 * e, .17 + b), (.66, 4.0, .19))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
