"""Satu Menit Part 1 (tulis ulang). Set dan tokoh dari menit..menit5, semua shot baru: hangat = sekarang, hijau (lewat komposit) = CCTV."""
import os, sys, math, json, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DV = os.path.join(B, 'menit1v2')
if 'menit_p5' not in sys.modules: sp = importlib.util.spec_from_file_location('menit_p5', B + '/menit5/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules['menit_p5'] = m_; sp.loader.exec_module(m_)
P5 = sys.modules['menit_p5']; from menit_p5 import *; M = P5.M
import bpy, numpy as np; from mathutils import Vector, Matrix
pi, sin, cos = math.pi, math.sin, math.cos; MK = -pi / 2; HG = (1, .82, .60); PU = (1, .96, .90)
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
    def hpt(s, sisi='r'): o = super().hpt(sisi); q = next(x for x in bpy.data.materials['hp_p'].node_tree.nodes if x.type == 'BSDF_PRINCIPLED').inputs['Base Color']; [bpy.data.materials['hp_p'].node_tree.links.remove(l) for l in list(q.links)]; q.default_value = (.035, .040, .055, 1); return o
def W(s, k, d=1.0): return KATA.get(s, {}).get(k, d)
def ucap(n, s, t, **k):
    """Mulut mengikuti rekaman suara; saat diam memakai ekspresi k."""
    L = MULUT.get(s) or [[0, 0]]; b, l = L[max(0, min(len(L) - 1, round(t * 30)))]; k = dict(k); k['senyum'] = min(1, k.get('senyum', 0) + .30 * l); n.ekspresi(bicara=min(1, b * 1.15), kedip=kd(t), **k)
def lirik(n, x=0, z=0):
    """Geser iris dan pupil (meter, ruang badan diam): x- = kanan tokoh, z- = ke bawah."""
    for k in ('iris', 'pupil'): n.o[k].location = (x, (x * x + z * z) / .024, z)
def sg(): suasana(.0015, (.030, .022, .014), (.05, .07, .12))
def kamar(kuat=1, lp=True, **a):
    """Kamar jaga SEKARANG: lampu meja kuning yang terang."""
    sg(); a.setdefault('kursi', None); a.setdefault('jam', '21.00'); K = Kamar(lampu=1.1 * kuat, **a); K.l.data.energy = 1.6
    if lp:
        m = K.m; x, y = -1.13, 1.06; lathe('lm_alas', lambda S, T: np.stack([x + .062 * S * np.cos(T), y + .062 * S * np.sin(T), .755 + .016 * (1 - S ** 3)], -1).reshape(-1, 3), 32, 6, m['kn'], None, .002); tube([(x, y, .76), (x, y, 1.02)], .008, m['kn']); lathe('lm_kap', lambda S, T: np.stack([x + (.055 + .055 * S) * np.cos(T), y + (.055 + .055 * S) * np.sin(T), 1.17 - .15 * S], -1).reshape(-1, 3), 36, 5, mat('kap_lm', (.75, .50, .22), .9, emit=HG, power=2.2), None, .003); light('POINT', (x, y, 1.06), 13 * kuat, HG, .06, gl=False)
    light('AREA', (1.35, 1.0, 2.4), 16 * kuat, HG, 1.2, target=(-.5, 2.2, .9), gl=False); return K
def ruang(kuat=1, **a): sg(); R = Ruang(1.25 * kuat, **a); light('AREA', (1.6, 5.2, 2.75), 38 * kuat, HG, 1.6, target=(-.4, 8.6, .6), gl=False); return R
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
def hp_layar(P, ms, img, atas=Vector((0, 0, 1))):
    e = empty('hp_c'); e['tempel'] = 1; ms = Vector(ms).normalized(); x = atas.cross(ms).normalized(); y = ms.cross(x); e.matrix_world = Matrix((x, y, ms)).transposed().to_4x4(); e.matrix_world.translation = P; box((0, 0, 0), (.080, .162, .009), mat('hp_c', (.05, .055, .07), .25, coat=.6), e, .006, seg=3); o = bidang([(-.0365, -.0755, .0052), (.0365, -.0755, .0052), (.0365, .0755, .0052), (-.0365, .0755, .0052)], gambar('hp_i', img, .62), e); return e, o, x, y, ms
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
def muka(n, k, d, w=HG, sz=.4): bpy.context.view_layer.update(); p = titik(n, 'head', False) + Vector((0, 0, .06)); return light('AREA', tuple(p + Vector(d)), k * .55, w, sz, target=tuple(p), gl=False)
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
def anak_kunci(e, m, z=0):
    """Kunci pintu kuning dengan gantungan merah."""
    torus(.016, .0045, m['kn'], e, (0, 0, z), 'Z', 28, 8); tube([(0, -.015, z), (0, -.078, z)], .0042, m['kn'], e); balok([(.008, -.070, z, .014, .010, .004), (.007, -.055, z, .012, .008, .004)], m['kn'], e, 'gigi_k'); torus(.013, .0014, m['bs'], e, (0, .026, z), 'Z', 24, 6); balok([(0, .068, z, .034, .058, .006)], mat('gantungan', (.55, .05, .03), .4, coat=.5), e, 'gantung', .002)
def s03b():
    R = ruang(1.0); r = Rani((0, 0, 0)); n = r.n; X, Y = -.08, 6.84; berlutut(n, X, Y, pi, 24); e = empty('kunci_v'); e['tempel'] = 1; anak_kunci(e, R.m); P = Vector((.02, 7.235, .398)); K0 = Matrix.Translation(P) @ Matrix.Rotation(.5, 4, 'Z'); e.matrix_world = K0; v0 = raih2(n, 'r', P + Vector((.10, -.10, .20)), 'index_03'); v1 = raih2(n, 'r', P + Vector((.004, .040, .022)), 'index_03'); v2 = raih2(n, 'r', P + Vector((-.02, -.12, .28)), 'index_03'); pasang(n, 'r', v1); n.jari('r', 40); ik = benda_tangan(n, 'r', e, K0); light('AREA', (.7, 8.0, 1.7), 14, HG, .5, target=tuple(P), gl=False); c = Cam(36); tg = .62
    def u(t, d):
        berlutut(n, X, Y, pi, 24 - 14 * ease((t - tg) / 1.0)); q = ease(t / tg); w = ease((t - tg - .12) / .9); pasang(n, 'r', campur(campur(v0, v1, q), v2, w)); n.jari('r', 12 + 28 * ease((t - tg + .15) / .2)); n.kepala(x=26 - 6 * w); n.ekspresi(senyum=.3, kedip=kd(t)); r.akhir(t)
        if t < tg: e.matrix_world = K0
        else: ik()
        a, b = shake(t, .003); f = ease(t / d); c.at((.55 + a, 8.10 - .06 * f, .98 + b), (-.03, 7.10, .62 + .07 * w))
    return u
SF = (.02, 8.52, .468)
def s04a():
    R = ruang(1.05); r = Rani((0, 0, 0)); n = r.n; duduk(n, *SF, 0, 5, 6, 86); n.kepala(x=18); bpy.context.view_layer.update(); H = titik(n, 'head', False); P = H + Vector((-.06, -.36, -.20)); e, o, x, y, ms = hp_layar(P, H + Vector((0, 0, .03)) - P, M.chat()); vr = raih2(n, 'r', P - ms * .022 - y * .045 - x * .012, 'middle_01'); f0 = raih2(n, 'l', P + ms * .012 - y * .035 + x * .012, 'index_03'); f1 = raih2(n, 'l', P + ms * .012 + y * .030 + x * .012, 'index_03'); f2 = raih2(n, 'l', P + ms * .055 - y * .01 + x * .03, 'index_03'); light('AREA', (-.7, 6.5, 1.7), 15, HG, .5, target=(0, 8.3, 1.0), gl=False); light('AREA', tuple(P + ms * .03), .35, (.75, .88, 1), .08, target=tuple(H), gl=False); c = Cam(43)
    def u(t, d):
        duduk(n, *SF, 0, 5, 6, 86); n.putar('spine_03', -1.2 * sin(t * 1.5)); n.kepala(x=18, z=3 * sin(t * 1.2)); q = (t * 1.35 + .1) % 1; v = campur(f0, f1, ease(q / .4)) if q < .4 else campur(f1, f2, ease((q - .4) / .25)) if q < .65 else campur(f2, f0, ease((q - .65) / .35)); pasang(n, 'r', vr); n.jari('r', 34); pasang(n, 'l', v); [n.putar(f'{g}_{i}_l', 55) for g in ('middle', 'ring', 'pinky') for i in ('01', '02', '03')]; [n.putar(f'index_{i}_l', 6) for i in ('01', '02', '03')]; ucap(n, 's04a', t, senyum=.30); r.akhir(t); g = (t * 1.35 + .1 - q + ease(q / .4)) * .16; uv(o, 0, 1, max(0, .5 - g), max(.5, 1 - g)); a, b = shake(t, .004); f = ease(t / d); c.at((.62 - .05 * f + a, 6.95 + .10 * f, 1.18 + b), (-.02, 8.35, .98))
    return u
def s04b():
    R = ruang(1.0); r = Rani((1.10, 9.8, 0), 0); n = r.n; n.kepala(x=20); bpy.context.view_layer.update(); P = Vector((1.06, 9.47, 1.235)); e, o, x, y, ms = hp_layar(P, (-.42, .80, .62), gbr_foto()); kuat_layar(o, .27); vr = raih2(n, 'r', P - ms * .026 - y * .045 + x * .01, 'middle_01'); f0 = raih2(n, 'l', P + ms * .014 - y * .02 + x * .028, 'index_03'); f1 = raih2(n, 'l', P + ms * .014 - y * .02 - x * .026, 'index_03'); f2 = raih2(n, 'l', P + ms * .02 - y * .16 + x * .10, 'index_03'); light('AREA', (.1, 9.9, 2.0), 9, HG, .4, target=tuple(P), gl=False); c = Cam(66)
    def u(t, d): n.diam(t * .3); n.kepala(x=20); pasang(n, 'r', vr); n.jari('r', 30); q = ease((t - .15) / .32); w = ease((t - .55) / .4); pasang(n, 'l', campur(campur(f0, f1, q), f2, w)); [n.putar(f'{g}_{i}_l', 55) for g in ('middle', 'ring', 'pinky') for i in ('01', '02', '03')]; [n.putar(f'index_{i}_l', 6) for i in ('01', '02', '03')]; r.akhir(t); z = .16 * ease((t - .9) / 1.7); uv(o, .5 * q + .25 * z * q, .5 * q + .5 - .25 * z * q, .5 * z + .10 * z, 1 - .5 * z + .10 * z); a, b = shake(t, .0025); f = ease(t / d); p = P + ms * (.52 - .07 * f) + Vector((a, 0, .01 + b)); c.at(tuple(p), tuple(P + Vector((0, 0, -.004))))
    return u
def s05a():
    R = ruang(1.05); r = Rani((0, 0, 0)); n = r.n; md = 34; pose = lambda q: (duduk(n, *SF, 0, 6 + md * q, 6, 86), n.kepala(x=16)); pose(1); P = Vector((.03, 7.62, .3985)); e, o, x, y, ms = hp_layar(P, (0, 0, 1), gbr_telepon(), Vector((0, 1, 0))); e.matrix_world = Matrix.Translation(P) @ Matrix.Rotation(.18, 4, 'Z'); K0 = e.matrix_world.copy(); v1 = raih2(n, 'r', P + Vector((-.045, .055, .03)), 'middle_02'); v0 = campur(v1, (-30, -20, -60, 0), .55); light('AREA', (.6, 6.6, 1.9), 14, HG, .5, target=tuple(P), gl=False); c = Cam(37)
    def u(t, d): q = ease((t - 1.0) / 1.2); pose(q); pasang(n, 'r', campur(v0, v1, q)); n.jari('r', 14 + 14 * q); r.akhir(t); g = (t % 1.1) < .75; e.matrix_world = Matrix.Translation(Vector((.0035 * sin(t * 95) * g, .0025 * sin(t * 80 + 1) * g, 0))) @ K0 @ Matrix.Rotation(.03 * sin(t * 88) * g + .05 * t, 4, 'Z'); kuat_layar(o, .85 if g else .55); a, b = shake(t, .003); f = ease(t / d); c.at((.05 + a, 7.28 + .03 * f, 1.26 - .12 * f + b), (.03, 7.66, .40))
    return u
def rani_telp(sisi='r', maju=4):
    r = Rani((0, 0, 0)); n = r.n; duduk(n, *SF, 0, maju, 6, 86); r.hpt(sisi); r.telepon(); r.akhir(0); bpy.context.view_layer.update(); ik = benda_tangan(n, sisi, r.hp, r.hp.matrix_world.copy()); return r, n, ik
def s05b():
    R = ruang(1.05); r, n, ik = rani_telp(); hp = r.hp; vl = raih2(n, 'l', (.13, 8.16, .60), 'middle_01'); light('AREA', (-.8, 6.5, 1.7), 15, HG, .5, target=(0, 8.4, 1.0), gl=False); c = Cam(40)
    def u(t, d):
        q = ease((t + .05) / .62); duduk(n, *SF, 0, 4, 6, 86); n.putar('spine_03', -1.2 * sin(t * 1.5)); g = max(0, sin((t - .75) * 7)) * (t > .75) * (t < 2.4); n.kepala(z=0, x=2 + 11 * g); pasang(n, 'r', campur((-38, -20, -52, 0), r.vt, q)); n.jari('r', 34); pasang(n, 'l', vl); n.jari('l', 22); n.ekspresi(senyum=.45 + .15 * g, kedip=kd(t)); r.hp = None if q < .98 else hp; r.akhir(t); ik() if q < .98 else None; a, b = shake(t, .004); e = ease(t / d); c.at((.42 - .08 * e + a, 6.45 + .16 * e, 1.14 + b), (.04, 8.3, .96))
    return u
def s05c():
    R = ruang(1.05); r, n, ik = rani_telp(); light('AREA', (.9, 7.0, 1.7), 12, HG, .5, target=(0, 8.4, 1.15), gl=False); vl = raih2(n, 'l', (.13, 8.16, .60), 'middle_01'); c = Cam(62)
    def u(t, d): duduk(n, *SF, 0, 4, 6, 86); n.putar('spine_03', -1.2 * sin(t * 1.5)); q = ease((t - .9) / .7) * (1 - ease((t - 2.2) / .5)); g = max(0, sin((t - 2.5) * 8)) * (t > 2.5); n.kepala(z=26 * q, x=2 + 11 * g, y=-4 * q); r.telepon(); pasang(n, 'l', vl); n.ekspresi(senyum=.35 * (1 - q), kaget=.18 * q, kedip=kd(t)); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.66 - .06 * e + a, 7.00 + .10 * e, 1.24 + b), (-.02, 8.42, 1.10))
    return u
class Embun:
    """Embun di kaca jendela: ribuan titik air yang hilang di jalur usapan tangan."""
    def __init__(s, y0=5.75, y1=6.75, z0=.95, z1=1.85, n=15000):
        g = np.random.default_rng(4); s.P = np.stack([np.full(n, -2.985), g.uniform(y0, y1, n), g.uniform(z0, z1, n)], 1); s.r = g.uniform(.0016, .0050, n); a = np.arange(6) * pi / 3; s.k = np.stack([0 * a, np.cos(a), np.sin(a)], 1); s.on = np.ones(n); V = (s.P[:, None] + s.k[None] * s.r[:, None, None]).reshape(-1, 3); s.o = mesh('embun', V.tolist(), [tuple(range(i * 6, i * 6 + 6)) for i in range(n)], mat('embun', (.62, .70, .80), .5, alpha=.20, emit=(.6, .7, .85), power=.03), None, False); s.o['tempel'] = 1
    def usap(s, p, r=.055):
        s.on[np.hypot(s.P[:, 1] - p[1], s.P[:, 2] - p[2]) < r] = 0; V = s.P[:, None] + s.k[None] * (s.r * s.on)[:, None, None]; s.o.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); s.o.data.update()
def jendela(X=-2.56, Y=6.24):
    suasana(.0012, (.030, .040, .060), (.085, .12, .21)); R = Ruang(1.0); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith('kaca_j')]; light('AREA', (-14, 16, 14), 3200, BL, 6, target=(-2, 6, 1)); r = Rani((X, Y, 0), MK); n = r.n; E = Embun(); L = [Vector((-2.968, Y + a, z)) for a, z in ((.16, 1.36), (.02, 1.42), (-.12, 1.36), (.02, 1.28), (.16, 1.34))]; V = [raih2(n, 'r', p, 'middle_02') for p in L]; return R, r, n, E, L, V
def usapan(L, V, t, sp=1.35):
    q = max(0, t * sp); i = int(q) % (len(V) - 1); f = ease(q % 1); return L[i].lerp(L[i + 1], f), campur(V[i], V[i + 1], f)
def gosok(n, E, L, V, t):
    for k in np.arange(0, t + .001, 1 / 30): E.usap(usapan(L, V, k)[0])
    p, v = usapan(L, V, t); pasang(n, 'r', v); n.jari('r', 4)
def s06a():
    R, r, n, E, L, V = jendela(); light('AREA', (-.6, 7.6, 2.2), 26, HG, .8, target=(-2.6, 6.2, 1.2), gl=False); c = Cam(37)
    def u(t, d): n.diam(t * .3); n.kepala(z=-10 + 16 * ease((t - 1.0) / 1.2), x=-3); gosok(n, E, L, V, t); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((-1.30 - .16 * e + a, 6.92 - .05 * e, 1.52 + b), (-2.95, 6.14, 1.30))
    return u
def s06b():
    R, r, n, E, L, V = jendela(); light('AREA', (-1.2, 6.9, 2.0), 12, HG, .5, target=(-2.6, 6.2, 1.3), gl=False); lj = ball((-46, 22, 4.6), .34, mat('lampu_jauh', (1, .7, .3), .5, emit=(1, .72, .35), power=26, fog=False), None, 2); c = Cam(40)
    def u(t, d): n.diam(t * .3); n.kepala(z=-4); gosok(n, E, L, V, t + 2.6); r.akhir(t); lj.scale = (.34 * (.8 + .2 * sin(t * 13)),) * 3; a, b = shake(t, .004); e = ease(t / d); c.at((-2.10 - .14 * e + a, 5.86, 1.44 + b), (-3.1, 6.32, 1.38))
    return u
def s06c():
    R = ruang(1.0); r = Rani((-2.30, 6.3, 0), .95); n = r.n; bpy.context.view_layer.update(); T = lambda k, f: titik(n, 'upperarm_' + k, False).lerp(titik(n, 'upperarm_' + k), f); rz = .95; dp = Vector((sin(rz), -cos(rz), 0)); V = [[raih2(n, k, T(o, f) + dp * .085, 'middle_01') for f in (.45, .80)] for k, o in (('l', 'r'), ('r', 'l'))]; light('AREA', (-.6, 5.2, 1.8), 16, HG, .5, target=(-2.3, 6.3, 1.2), gl=False); c = Cam(50)
    def u(t, d):
        n.diam(t * .3); q = ease(t / .55); s = .5 - .5 * cos(max(0, t - .5) * 6); n.putar('spine_03', 5 * q); n.kepala(x=7 * q, z=-16 * ease((t - .9) / .7), y=5 * q)
        for k, v in zip('lr', V): pasang(n, k, campur((-20, 14 if k == 'l' else -14, -60, 0), campur(v[0], v[1], s), q)); n.jari(k, 18)
        ucap(n, 's06c', t, sedih=.20); r.akhir(t, .12); a, b = shake(t, .004); e = ease(t / d); c.at((-1.02 - .06 * e + a, 5.10 + .05 * e, 1.36 + b), (-2.26, 6.25, 1.20))
    return u
def cangkir(m):
    e = empty('cangkir_v'); e['tempel'] = 1; lathe('cg', lambda S, T: np.stack([(.032 + .007 * S) * np.cos(T), (.032 + .007 * S) * np.sin(T), -.045 + .09 * S], -1).reshape(-1, 3), 32, 6, m['pu'], e, .003); lathe('cg_a', lambda S, T: np.stack([.033 * S * np.cos(T), .033 * S * np.sin(T), 0 * S - .044], -1).reshape(-1, 3), 24, 3, m['pu'], e, 0); torus(.021, .005, m['pu'], e, (0, -.054, 0), 'X', 20, 8); return e
def rani_meja(K, x=-.36):
    K.kursi(x + .02, 1.90, MK); r = Rani((0, 0, 0)); n = r.n; f = lambda maju=0: duduk(n, x, 1.90, .465, MK, maju, 5, 84); f(); return r, n, f
def s07a():
    K = kamar(1.0, layar=('teras', 'ruang', 'kamar', None)); r, n, f = rani_meja(K); H = n.m; e = cangkir(K.m); bpy.context.view_layer.update(); tmp = empty('mulut'); tempel(n, 'head', tmp); bpy.context.view_layer.update(); p = tmp.matrix_world @ Vector((0, H['cy'] - H['b'] - .048, H['mz'] - .020)); v1 = raih2(n, 'r', p + Vector((.012, .040, -.012)), 'middle_02'); n.jari('r', 40); KM = Matrix.Translation(p) @ Matrix.Rotation(-.62, 4, 'Y') @ Matrix.Rotation(pi, 4, 'Z'); ik = benda_tangan(n, 'r', e, KM); v0 = raih2(n, 'r', (-.76, 2.06, .90), 'middle_02'); vl = raih2(n, 'l', (-.62, 1.74, .62), 'middle_01'); muka(n, 7, (-.6, -.7, .25)); c = Cam(39)
    def u(t, d): q = ease((t - .25) / .75) * (1 - ease((t - 1.75) / .7)); f(-2 * q); n.kepala(x=2 - 9 * q, z=-4); pasang(n, 'r', campur(v0, v1, q)); n.jari('r', 40); pasang(n, 'l', vl); n.ekspresi(senyum=.15, kedip=kd(t), bicara=.12 * (q > .9)); ik(); r.akhir(t); a, b = shake(t, .004); g = ease(t / d); c.at((-1.02 + a, .74 + .08 * g, 1.42 + b), (-.42, 1.90, 1.02))
    return u
def s07b():
    K = kamar(1.0, layar=('teras', 'ruang', 'kamar', None)); r, n, f = rani_meja(K); muka(n, 6, (-.55, -.65, .2)); vl, vr = [raih2(n, k, (-.80, y, .785), 'middle_01') for k, y in (('l', 1.72), ('r', 2.02))]; c = Cam(47)
    def u(t, d): q = ease((t - .7) / .6); f(4 + 8 * q); n.kepala(x=2 - 10 * q, z=-6 * q); pasang(n, 'l', vl); pasang(n, 'r', vr); ucap(n, 's07b', t, kaget=.28 * q); r.akhir(t); a, b = shake(t, .003); g = ease(t / d); c.at((-1.10 + a, 1.12 + .03 * g, 1.30 + b), (-.42 - .13 * q, 1.87, 1.13 - .03 * q))
    return u
def s07c():
    terang_cctv(CR); R = Ruang(.35); k = Kucing((.38, 8.42, .455)); c = Cam(47); tb = W('s07c', 'lompat', 1.0) - .40; k.pose('duduk')
    def u(t, d): k.lompat(t, tb); c.at((-1.2, 5.6, 2.2), (.44, 8.02, .42))
    return u
def s08a():
    K = kamar(1.35, pintu=.7); R = Ruang(1.35, dinding_a=True); light('AREA', (.4, 6.9, 2.4), 22, HG, .8, target=(.38, 8.4, .5), gl=False); r = Rani((.42, 3.16, 0), pi); n = r.n; kc = Kucing((.38, 8.42, .455), .5); kn = lambda a: Vector((1.135 - .70 * cos(a) + .055 * sin(a), 4.0 - .70 * sin(a) - .055 * cos(a), 1.0)); A = (.7, 1.1, 1.5); V = [raih2(n, 'r', kn(a) + Vector((-.02, -.03, .01)), 'middle_02') for a in A]; c = Cam(29); n.r.location = (.70, 3.78, n.z); vj = raih2(n, 'l', (.36, 3.95, 1.20), 'middle_01')
    def u(t, d):
        q = ease((t - .1) / .85); a_ = .7 + .9 * q; K.buka(a_); w = ease((t - .8) / .9); x, y = .42 + .28 * w, 3.16 + .62 * w; n.r.location.x, n.r.location.y = x, y
        if .02 < w < .98: n.langkah(.68 * w, 0, .4)
        else: n.diam(t * .3); n.r.location.z = n.z
        h = min(1.999, q * 2); i = int(h); v = campur(V[i], V[min(2, i + 1)], h - i); z = ease((t - .75) / .5); pasang(n, 'r', campur(v, (6, -22, 12, 0), z)); n.jari('r', 40 - 20 * z)
        if w > .3: pasang(n, 'l', campur((4, n.ln, 14, 0), vj, ease((w - .3) / .6)))
        n.putar('spine_02', 10 * w); n.kepala(z=8 * sin(t * 1.5), x=4); r.akhir(t); kc.e.scale = (1.12, 1.12, 1.12 * (1 + .03 * sin(t * 2.4))); a, b = shake(t, .005); e = ease(t / d); c.at((-.10 + .32 * e + a, 1.30 + .50 * e, 1.58 + b), (.62, 5.4, 1.04))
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
    K = kamar(.8, pintu=1.60); R = Ruang(1.1); r = Rani((.74, 4.22, 0), pi - .12); n = r.n; muka(n, 9, (-.6, 1.1, .35)); vj = raih2(n, 'l', (.33, 4.08, 1.12), 'middle_01'); c = Cam(62)
    def u(t, d): n.diam(t * .3); q = ease((t - .35) / .5); pasang(n, 'l', vj); n.jari('l', 20); n.kepala(z=10 - 10 * q, x=12 - 14 * q); n.putar('spine_03', -4 * q); n.ekspresi(kaget=.35 + .45 * q, takut=.25 * q, bicara=.30 * q, kedip=1 if 1.25 < t < 1.36 or 1.55 < t < 1.64 else 0); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.34 + a, 5.98 - .22 * e, 1.40 + b), (.72, 4.2, 1.32))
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
    K = kamar(1.0, depan=False, layar=('teras', 'ruang', 'kamar', None), jam='21.02'); r = Rani((-.655, 1.95, 0), MK + .38); n = r.n; n.kepala(x=6, z=8); r.hpt('r'); T = Vector((XL + .010, 1.66, 1.05)); v0 = raih2(n, 'l', T + Vector((.07, .02, .01)), 'index_03'); v1 = raih2(n, 'l', T + Vector((.006, 0, 0)), 'index_03'); return K, r, n, v0, v1
def tunjuk(n, v): pasang(n, 'l', v); [n.putar(f'{f}_{i}_l', 52) for f in ('middle', 'ring', 'pinky') for i in ('01', '02', '03')]; [n.putar(f'index_{i}_l', 4) for i in ('01', '02', '03')]
def s11a():
    K, r, n, v0, v1 = rani_tunjuk(); muka(n, 10, (-.2, -1.0, .3)); c = Cam(37)
    def u(t, d): n.diam(t * .2); n.putar('spine_01', 5); n.kepala(x=4, z=8 + 6 * sin(t * 2)); r.telepon(); tunjuk(n, campur(v0, v1, max(0, sin((t - .3) * 8)) if t > .3 else 0)); ucap(n, 's11a', t, marah=.12); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((-.30 - .06 * e + a, .02 + .15 * e, 1.42 + b), (-.74, 1.92, 1.12))
    return u
def s11b():
    K, r, n, v0, v1 = rani_tunjuk(); muka(n, 9, (-.15, -.9, .3)); c = Cam(52); vb = (8, 20, 14, 0)
    def u(t, d): n.diam(t * .2); q = ease((t - .7) / 1.9); n.putar('spine_01', 5 * (1 - q)); n.kepala(x=4 + 9 * q, z=8 + 20 * q, y=5 * q); r.telepon(); tunjuk(n, campur(v0, vb, q)); ucap(n, 's11b', t, marah=.10 * (1 - q), sedih=.35 * q, kaget=.12); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((-.55 + a, .34 + .12 * e, 1.38 + b), (-.71, 1.95, 1.17))
    return u
def s12a():
    terang_cctv(CR); light('AREA', (1.5, 14.5, 2.2), 30, (1, 1, 1), 1, target=(1.5, 12, 1), gl=False); R = Ruang(.35); c = Cam(50); t0 = W('s12a', 'kebuka', 2.8) - 1.5
    def u(t, d): R.buka(.03 * abs(sin(t * 15)) * (.2 < t < t0) + 1.55 * ease((t - t0) / 1.9)); c.at((-.95, 6.6, 2.30), (1.30, 12, 1.05))
    return u
def s12b():
    terang_cctv(CR); light('AREA', (1.5, 14.8, 2.4), 60, (1, 1, 1), 1, target=(1.5, 12, 1.2), gl=False); R = Ruang(.35); R.buka(1.62); j_ = Jas((1.52, 13.0, 0), 0); n = j_.n; c = Cam(33); V = .72
    def u(t, d): j = V * t; y = 12.95 - j; w = ease((11.7 - y) / 1.2); n.r.location.x, n.r.location.y = 1.50 - .20 * w, y; n.langkah(j, 0, .35); g = M.tunduk(y - 12.02); n.putar('spine_02', 26 * g); n.kepala(x=4 + 26 * g); j_.ayun(j, t); j_.akhir(); c.at((-.55, 7.0, 2.42), (1.20, 11.7, 1.18))
    return u
def s13a():
    terang_cctv(CR); light('AREA', (-.2, 6.6, 2.2), 28, (1, 1, 1), .4, target=(1.3, 9, 1.8), gl=False); R = Ruang(.35); R.buka(1.62); j_ = Jas((1.38, 9.45, 0), -.42); n = j_.n; bpy.context.view_layer.update(); H = titik(n, 'head', False); c = Cam(56)
    def u(t, d): j = .28 * min(t, 1.1); n.r.location.y = 9.45 - j; (n.langkah(j, 0, .3) if t < 1.1 else (n.diam(t * .2), n.r.location.__setattr__('z', n.z))); q = ease((t - .9) / 1.2); n.kepala(x=26 - 46 * q, z=-14 * q); j_.ayun(j, t); j_.akhir(); c.at((-.10, 6.9, 2.52), (H.x - .04, H.y - .22, H.z - .01))
    return u
def s13b():
    K = kamar(1.0, jam='00.00', layar=('teras', 'ruang_jas', 'kamar', None)); r = Rani((-.50, 2.32, 0), MK); n = r.n; ks = K.kursi(.34, 2.42, MK + .2); muka(n, 13, (-.55, -.95, .3), sz=.6); c = Cam(33); tb = .95
    def u(t, d):
        j = min(.62 * max(0, t - .1), .78); n.r.location.x = -.50 + j; n.langkah(-j, 0, .3) if 0 < j < .78 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z)); g = ease((t - tb) / .5); ks.location.x = .34 + .52 * g; ks.rotation_euler.z = MK + .2 + .9 * g; n.kepala(x=2, z=-20 * ease((t - 1.35) / .2) * (1 - ease((t - 1.8) / .25))); n.putar('spine_02', -5 * ease(t / .5)); ucap(n, 's13b', t, takut=.55, kaget=.25); r.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((-1.08 + a, 1.42, 1.46 + b), (-.44 + .62 * e, 2.34, 1.05))
    return u
def s14a():
    R = ruang(1.1); light('AREA', (.6, 9.6, 2.7), 40, HG, 1, target=(1.4, 7.0, .9), gl=False); light('AREA', (.5, 11.7, 2.4), 26, HG, .8, target=(1.42, 9.6, 1.1), gl=False); r = Rani((1.45, 5.4, 0), pi); n = r.n; c = Cam(27)
    def u(t, d): j = min(2.65 * t, 5.0); n.r.location.y = 5.4 + j; k = ease((j - 4.4) / .6); n.langkah(j, .9 * (1 - k), 1); n.kepala(x=-4); n.ekspresi(takut=.7, bicara=.35, kaget=.2, kedip=kd(t)); r.akhir(t, 1.1); a, b = shake(t, .010); c.at((.25 + a, 11.75, 1.42 + b), (1.42, 5.4 + j, 1.02))
    return u
def s14b():
    R = ruang(1.05); light('AREA', (.5, 10.6, 2.0), 22, HG, .6, target=(1.35, 11.7, 1.1), gl=False); r = Rani((1.52, 11.34, 0), pi); n = r.n; G = Vector((1.262, 11.862, 1.11)); vl = raih2(n, 'l', G + Vector((0, -.012, .006)), 'middle_02'); v2 = raih2(n, 'l', G + Vector((0, -.045, .000)), 'middle_02'); vr = raih2(n, 'r', (1.72, 11.90, 1.25), 'middle_01'); c = Cam(37); tk = W('s14b', 'berarti', 1.0)
    def u(t, d):
        g = t < tk - .05; s = abs(sin(t * 15)) if g else 0; R.buka(.016 * s); q = ease((t - tk) / .6); w = ease((t - tk - 1.1) / .5); n.diam(t * .3); n.putar('spine_01', 5 - 6 * s); pasang(n, 'l', campur(vl, v2, s)); n.jari('l', 46); pasang(n, 'r', vr); n.jari('r', 6); n.kepala(x=14 - 12 * q, z=8 + 46 * w); n.ekspresi(takut=.45 + .35 * q, kaget=.3 * w, kedip=kd(t)); r.akhir(t, .1 + .3 * w); a, b = shake(t, .004 + .006 * s); e = ease(t / d); c.at((.50 + .04 * e + a, 11.02 - .05 * e, 1.34 + b), (1.42, 11.62, 1.20))
    return u
def s15a():
    R = ruang(1.1); light('AREA', (.2, 6.2, 2.5), 24, HG, 1, target=(1.35, 9.4, 1.2), gl=False); r = Rani((1.40, 10.6, 0), 0); r.hpt('r'); n = r.n; c = Cam(43)
    def u(t, d): j = 1.38 * t; n.r.location.y = 10.6 - j; n.langkah(j, .10, .8); r.telepon(); n.kepala(x=4, z=10 * sin(t * 2.2)); ucap(n, 's15a', t, takut=.5); r.akhir(t, .5); a, b = shake(t, .010); c.at((1.02 + a, 8.55 - j, 1.42 + b), (1.38, 10.6 - j, 1.17))
    return u
def s15b():
    K = kamar(1.05, pintu=1.35, jam='00.01'); R = Ruang(.9); r = Rani((.40, 3.22, 0), pi); n = r.n; e = empty('kunci_p'); e['tempel'] = 1; kn = lambda a: Vector((1.135 - .70 * cos(a) + .055 * sin(a), 4.0 - .70 * sin(a) - .055 * cos(a), 1.0)); A = (1.35, .65, 0); Y = (3.22, 3.32, 3.44); V = []
    for a, y in zip(A, Y): n.r.location.y = y; V.append(raih2(n, 'r', kn(a) + Vector((0, -.03, .01)), 'middle_02'))
    q0 = Vector((.435, 3.952, 1.10)); tube([(0, 0, 0), (0, -.040, 0)], .004, K.m['kn'], e); o = torus(.015, .004, K.m['kn'], e, (0, -.054, 0), 'Y', 24, 8); vk = raih2(n, 'r', q0 + Vector((0, -.055, 0)), 'index_03'); vp = raih2(n, 'l', (.30, 3.90, 1.28), 'middle_01'); tk = W('s15b', 'kukunci', 1.4); muka(n, 6, (.2, -1.1, .2)); c = Cam(31)
    def u(t, d):
        q = ease((t - .1) / .85); K.buka(1.35 * (1 - q)); n.r.location.y = 3.22 + .22 * q; n.diam(t * .3); h = min(1.999, q * 2); i = int(h); w = ease((t - 1.0) / .35); g = ease((t - tk - .05) / .35); pasang(n, 'r', campur(campur(V[i], V[i + 1], h - i), vk, w)); n.jari('r', 40); pasang(n, 'l', campur((4, n.ln, 14, 0), vp, ease((t - .6) / .5))); n.jari('l', 8); e.location = q0 if q > .98 else (0, 0, -5); e.rotation_euler.y = 1.6 * g; p = ease((t - tk - .6) / .5); n.kepala(x=8, z=-62 * p); n.putar('spine_03', 0, 0, -18 * p); n.putar('spine_02', 7 * w); n.ekspresi(takut=.8, kaget=.2, kedip=kd(t)); r.akhir(t, .1 + .2 * p); a, b = shake(t, .005); f = ease(t / d); c.at((-.35 + .08 * f + a, 1.90 + .18 * f, .62 + b), (.52, 3.75, 1.16))
    return u
def s16a():
    terang_cctv(CK); K = Kamar(kursi=(.80, 2.62, 2.0), nyala=.5, jam='00.02', pintu=1.60); balok([(.75, 5.4, 1.4, 2.4, .05, 2.8)], mat('lorong', (.20, .20, .20), .9), None, 'lorong'); j_ = Jas((.30, 3.05, 0), 0); n = j_.n; c = Cam(24)
    def u(t, d): f = ease((t - .9) / 1.8); j = .95 * f; n.r.location.x, n.r.location.y = .30 - .42 * f, 3.05 - .55 * f; n.r.rotation_euler.z = -.15 - .75 * f; (n.langkah(j, 0, .35) if .01 < f < .99 else (n.diam(t * .3), n.r.location.__setattr__('z', n.z))); n.kepala(x=14, z=24 * sin(t * 1.6) * (1 - f) - 14 * f); j_.ayun(j, t); j_.akhir(); c.at((1.32, .16, 2.50), (-.05, 2.62, 1.18))
    return u
def s16b():
    terang_cctv(CK); K = Kamar(depan=False, kursi=None, nyala=.5, jam='00.02'); j_ = Jas((0, 0, 0), 0, rok=False); j_.jongkok(-.20, 1.86, MK); n = j_.n; c = Cam(35); vl = raih2(n, 'l', (-.74, 1.50, .775), 'middle_01')
    def u(t, d): q = ease((t - .5) / 1.6); n.r.location.z += 0; n.putar('spine_03', 9 + 13 * q); n.putar('spine_02', 9 + 5 * q); n.kepala(x=-6 + 34 * q, y=12 * q, z=8 * q); pasang(n, 'l', vl); n.jari('l', 16); j_.akhir(); c.at((.66, -.10, 1.55), (-.55, 1.86, .80))
    return u
def kolong(maju=44):
    terang_cctv([((-.75, .1, .75), (-1.0, 1.9, .42), 26, .4), ((.9, .3, 2.3), (-.4, 1.9, .6), 80, .8)]); K = Kamar(depan=False, kursi=None, nyala=.4, jam='00.02', kaki=False); r = Rani((0, 0, 0)); n = r.n
    def ringkuk(t): duduk(n, -1.20, 1.93, .036, pi / 2 - .62, 10, 5, 122); [(n.putar('thigh_' + k, -122, 0, 3 * q), n.putar('calf_' + k, 134), n.putar('foot_' + k, -12)) for k, q in (('l', 1), ('r', -1))]; n.putar('spine_01', 16); n.putar('spine_02', 14 + 1.2 * sin(t * 6)); n.putar('spine_03', 8 + 1.6 * sin(t * 6 + 1)); n.kepala(x=-20 + .8 * sin(t * 19), z=10 + .8 * sin(t * 23))
    ringkuk(0); r.akhir(0); bpy.context.view_layer.update(); H = n.m; e = empty('mulut'); tempel(n, 'head', e); bpy.context.view_layer.update(); p = e.matrix_world @ Vector((-.012, H['cy'] - H['b'] - .012, H['mz'] - .004)); v = raih2(n, 'r', p, 'middle_01'); vl = raih2(n, 'l', titik(n, 'calf_l', False) + Vector((.05, -.05, -.06)), 'middle_01'); j_ = Jas((0, 0, 0), 0, rok=False); j_.jongkok(-.08, 1.92, MK, maju, 26); return K, r, n, ringkuk, v, vl, j_
def s17a():
    K, r, n, ringkuk, v, vl, j_ = kolong(30); c = Cam(27); vg = campur(v, (-30, -12, -70, 0), .5)
    def u(t, d): ringkuk(t); pasang(n, 'r', campur(vg, v, ease((t - 1.2) / .6))); n.jari('r', 40); pasang(n, 'l', vl); n.jari('l', 30); n.ekspresi(takut=1, kaget=.35); r.akhir(t); q = ease((t - .3) / 1.8); j_.n.putar('spine_03', 4 + 14 * q); j_.n.kepala(x=2 + 22 * q); j_.akhir(); c.at((-.30, -.62, .92), (-.55, 1.90, .62))
    return u
def s17b():
    K, r, n, ringkuk, v, vl, j_ = kolong(40); c = Cam(35)
    def u(t, d): ringkuk(t); pasang(n, 'r', v); n.jari('r', 40); pasang(n, 'l', vl); n.jari('l', 30); n.ekspresi(takut=1, kaget=.55, kedip=1 if 1.0 < t < 1.12 else 0); lirik(n, .0018 * ease((t - .6) / .2)); r.akhir(t); q = ease(t / 2.6); j_.n.putar('spine_03', 13 + 7 * q); j_.n.kepala(x=-16 + 10 * q, z=8); j_.akhir(); c.at((-.72 + .05 * q, -.12, .60), (-.70, 1.90, .70))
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
