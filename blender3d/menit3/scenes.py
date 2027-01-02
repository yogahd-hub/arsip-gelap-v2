"""Satu Menit Part 3. Set dan tokoh lama dari menit (P1) dan menit2 (P2); baru: ruang bawah tanah C, Sari, Pak Surya di balik tudung, pintu kecil di bawah tangga."""
import os, sys, math, json, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D3 = os.path.join(B, 'menit3')
if 'menit_p2' not in sys.modules: sp = importlib.util.spec_from_file_location('menit_p2', B + '/menit2/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules['menit_p2'] = m_; sp.loader.exec_module(m_)
P2 = sys.modules['menit_p2']; M = P2.M; from menit_p2 import *
import bpy, numpy as np; from mathutils import Vector, Matrix
TB3 = D3 + '/tokoh.blend'; pi = math.pi; UB = (2.70, 9.25)       # tempat Rani di bawah tangga
M.Kucing.P['lihat'] = ((.11, 0, .11), (-.07, 0, .19), (-.175, -.01, .235), (-.11, -.05, .02), (-.11, .05, .02), (.06, -.10, .02), (.06, .10, .02), (.22, .02, .05), (.30, .07, .05), (.33, .14, .06))
class RuangT(P2.Ruang):
    """Ruang tengah + pintu kecil di bawah tangga; tangga tanpa papan tegak supaya ada sela."""
    def __init__(s, *a, **k):
        super().__init__(*a, **k); [o.__setattr__('hide_render', True) for o in milik('tegak_t')]; m = s.m; balok([(2.985, 9.24 + q * .335, .62, .05, .06, 1.24) for q in (-1, 1)] + [(2.985, 9.24, 1.26, .05, .73, .06)], m['kg'], None, 'kusen_k'); balok([(2.994, 9.24, .61, .006, .61, 1.22)], m['gl'], None, 'gelap_k'); s.pk = empty('engsel_k', (2.972, 9.545, 0)); balok([(0, -.305, .62, .026, .60, 1.20)], m['kp'], s.pk, 'daun_k', .004); balok([(-.016, -.305, z, .012, .50, .09) for z in (.22, 1.02)], m['kg'], s.pk, 'palang_k'); balok([(-.020, -.545, .70, .016, .035, .12)], m['bs'], s.pk, 'plat_k'); s.kn = ball((-.052, -.545, .72), .022, m['kn'], s.pk, 3)
    def kecil(s, a): s.pk.rotation_euler.z = -a      # membuka ke arah ruangan
class Surya(M.Jas):
    """Orang jas hujan dengan wajah Pak Surya. mode: 'gelap' (lubang hitam), 'dagu' (hanya dagu terlihat), 'buka' (tudung bisa diturunkan)."""
    def __init__(s, loc, rz=0, rok=True, mode='gelap'):
        old = M.TB; M.TB = TB3
        try: super().__init__(loc, rz, rok)
        finally: M.TB = old
        n = s.n; H = n.m; s.mode = mode; n.o['kerah'].data.materials.clear(); n.o['kerah'].data.materials.append(s.M); [x.data.materials.clear() or x.data.materials.append(s.M) for k, x in n.o.items() if k.startswith('laras') or k.startswith('sepatu')]; s.kos = next(o for o in s.hd.children if o.name.startswith('ball') or (o.type == 'MESH' and not o.name.startswith('tudung'))); s.k0 = tuple(s.kos.scale); 'kacamata' in n.o and setattr(n.o['kacamata'], 'hide_render', mode != 'buka')
        if mode == 'dagu': a = H['top'] + .03; b = H['mz'] + .020; s.kos.location = (0, H['cy'] - .012, (a + b) / 2); s.kos.scale = (H['a'] * 1.37, H['b'] * 1.33, (a - b) / 2)
        if mode == 'buka': s.kos.hide_render = True; [h['ob'].__setattr__('hide_render', False) for h in n.hr]
        F = np.linspace(0, 2 * pi, 73); tube([tuple(s.fn_hd(np.array([[.5 + .240 * sin(f)]]), np.array([[-math.acos(.63 * cos(f))]]))[0]) for f in F], .0115, s.M, s.hd)['tempel'] = 1      # keliman menutup tepi lubang
        s.pv = Vector((0, H['cy'] + H['b'] * .85, H['leh'] + .03)); s.q = 0
    def akhir(s, t=0):
        super().akhir()
        if s.mode == 'dagu': s.kp.matrix_world = s.kp.matrix_world @ Matrix.Translation((0, .02, -.11))
        if s.mode == 'buka':
            s.n.rambut(t, 0); q = s.q; s._tudung(q); s.kp.matrix_world = s.kp.matrix_world @ Matrix.Translation((0, .012 * q, -.105 * ease(q * 1.6)))
    def _tudung(s, q):
        """Bagian atas tudung jatuh ke belakang; kerahnya tetap di leher."""
        if not hasattr(s, 'V0'):
            s.V0 = []
            for o in s.hd.children:
                if o is s.kos: continue
                if o.type == 'CURVE': sp_ = o.data.splines[0]; P = np.array([tuple(p.co)[:3] for p in (sp_.points if len(sp_.points) else sp_.bezier_points)], np.float32); s.V0.append((o, P)); continue
                P = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', P); s.V0.append((o, P.reshape(-1, 3).copy()))
            s.V0.sort(key=lambda v: v[0].type != 'MESH')
        H = s.n.m; zc = H['ez'] + .012; dz = (H['ez'] - H['leh']) + .035
        for o, P in s.V0:
            w = np.clip((P[:, 2] - (zc - .56 * dz)) / (.50 * dz), 0, 1); w = w * w * (3 - 2 * w); th = np.radians(-118 * q) * w; k = 1 - .16 * q * w; y = (P[:, 1] - s.pv.y) * k; z = (P[:, 2] - s.pv.z) * k; Q = P.copy(); Q[:, 0] *= 1 + .06 * np.sin(np.pi * q) * w; Q[:, 1] = s.pv.y + y * np.cos(th) - z * np.sin(th) + .03 * q * w; Q[:, 2] = s.pv.z + y * np.sin(th) + z * np.cos(th); r_ = (1 - w) * ease(q * 1.5); Q[:, 2] -= r_ * (np.maximum(Q[:, 2] - H['leh'], 0) * .86 + .075); Q[:, 1] -= .035 * r_ * (P[:, 1] < s.pv.y - .05)
            if o.type == 'CURVE':
                sp_ = o.data.splines[0]
                for p, v in zip(sp_.points if len(sp_.points) else sp_.bezier_points, Q): p.co = (*map(float, v), 1) if len(sp_.points) else tuple(map(float, v))
                continue
            o.data.vertices.foreach_set('co', Q.ravel()); o.data.update()
    def hpt(s, sisi='r'):
        """HP di telinga, di luar tudung."""
        n = s.n; H = n.m; q = 1 if sisi == 'l' else -1; x = q * (H['a'] * 1.42 + .020); e = s.hp = empty('hp_t'); e['tempel'] = 1; box((x, H['cy'] - .045, H['ez'] - .06), (.011, .078, .160), mat('hp_sc', (.03, .032, .036), .25, coat=.6), e, .005, (.30, 0, 0))['tempel'] = 1; bidang([(x - q * .0065, H['cy'] - .075, H['ez'] - .125), (x - q * .0065, H['cy'] - .015, H['ez'] - .125), (x - q * .0065, H['cy'] - .035, H['ez'] + .005), (x - q * .0065, H['cy'] - .095, H['ez'] + .005)], mat('hp_sl', (0, 0, 0), .3, emit=(.6, .8, 1), power=2), e)['tempel'] = 1; s.akhir(); tempel(n, 'head', e); bpy.context.view_layer.update(); s.vt = raih2(n, sisi, e.matrix_world @ Vector((x + q * .030, H['cy'] - .055, H['ez'] - .075)), 'middle_02'); s.sisi = sisi; return s
    def telepon(s): pasang(s.n, s.sisi, s.vt); s.n.jari(s.sisi, 36)
    def akhir_hp(s, t=0): s.akhir(t); tempel(s.n, 'head', s.hp)
class Sari:
    def __init__(s, loc, rz=0):
        n = s.n = Manusia(TB3, 'sari', loc, rz, warna={'baju': (.56, .36, .030), 'celana': (.014, .014, .016)}); s.poni = None
        for o_ in [n.o['baju'], n.o['celana']] + [q for q in getattr(n, 'tabrak', []) if len(q.data.vertices) == len(n.o['baju'].data.vertices)]: q = o_.modifiers.new('halus', 'SMOOTH'); q.factor = .5; q.iterations = 10; q = o_.modifiers.new('longgar', 'DISPLACE'); q.strength = .013 if o_ is not n.o['celana'] else .008; q.mid_level = 0
    def akhir(s, t, a=.03): s.n.rambut(t, a)
def ringkuk(n, x, y, rz, t=0, maju=12, kepala=(0, 0, 0), z=.036):
    """Duduk di lantai memeluk lutut."""
    duduk(n, x, y, z, rz, 10, 5, 122); [(n.putar('thigh_' + k, -122, 0, 3 * q), n.putar('calf_' + k, 134), n.putar('foot_' + k, -12)) for k, q in (('l', 1), ('r', -1))]; n.putar('spine_01', maju + 2); n.putar('spine_02', maju + .7 * sin(t * 3)); n.putar('spine_03', maju * .6 + .8 * sin(t * 3)); n.kepala(x=kepala[0], z=kepala[1], y=kepala[2])
def peluk_lutut(n, rz):
    bpy.context.view_layer.update(); f = Vector((math.sin(rz), -math.cos(rz), 0)); l = Vector((math.cos(rz), math.sin(rz), 0)); a, b = titik(n, 'calf_l', False), titik(n, 'calf_r', False); m = (a + b) / 2 + f * .045 + Vector((0, 0, -.085)); return raih2(n, 'l', m - l * .035 + Vector((0, 0, .015)), 'middle_01'), raih2(n, 'r', m + l * .035 + Vector((0, 0, -.02)), 'middle_01')
class Bawah:
    """C: ruang bawah tanah x -1.5..1.5, y 0..4, langit-langit 2.3; tangga semen naik dari y 3.7 ke bordes z 2.4 (y 6.7..7.6)."""
    def __init__(s, lampu=1, depan=True, kanan=True, pintu=0):
        m = s.m = bahan(); w = mat('semen_basah', (.115, .118, .108), .38, color2=(.050, .055, .050), nscale=1.3, bump=.45, bscale=14, coat=.45); lm = mat('lumut', (.075, .090, .060), .55, color2=(.045, .050, .040), nscale=2.4, bump=.4, bscale=18, coat=.25); s.w = w
        balok([(0, 1.95, -.03, 3.1, 4.1, .06)], w, None, 'lantai_c'); balok([(0, 1.95, 2.33, 3.1, 4.1, .06)], lm, None, 'plafon_c'); W = [(-1.53, 1.95, 1.15, .06, 4.1, 2.3), (-1.0, 4.03, 1.15, 1.0, .06, 2.3), (1.0, 4.03, 1.15, 1.0, .06, 2.3)]
        if kanan: W.append((1.53, 1.95, 1.15, .06, 4.1, 2.3))
        if depan: W.append((0, -.03, 1.15, 3.1, .06, 2.3))
        balok(W, w, None, 'dinding_c'); balok([(q * .53, 5.85, 2.6, .06, 3.7, 5.2) for q in (-1, 1)] + [(0, 7.73, 3.8, 1.1, .06, 2.9)], lm, None, 'lorong_c'); balok([(0, 4.03, 2.6, 1.1, .06, .60)], w, None, 'ambang_c'); balok([(0, 5.9, 5.23, 1.1, 3.8, .06)], lm, None, 'atap_c')
        milik('ambang_c')[0].hide_render = True; balok([(0, 3.85 + i * .25, .1 + i * .2 - (.1 + i * .2) / 2, 1.0, .25, .2 + i * .2) for i in range(12)], w, None, 'tangga_c', .006); balok([(0, 7.2, 1.2, 1.0, .98, 2.4)], w, None, 'bordes')
        s.p = empty('engsel_c', (.36, 7.68, 2.4)); balok([(-.36, 0, .84, .71, .04, 1.66)], m['kp'], s.p, 'daun_c', .004); balok([(-.36, -.026, z, .60, .012, .10) for z in (.3, 1.4)], m['kg'], s.p, 'palang_c'); s.p.rotation_euler.z = pintu
        tube([(0, 1.9, 2.3), (0, 1.9, 2.08)], .006, m['ht']); s.bh = ball((0, 1.9, 2.03), .042, mat('bohlam_c', (1, .8, .5), .3, emit=KN, power=11 * lampu), None, 3); s.l = light('POINT', (0, 1.9, 1.95), 26 * lampu, KN, .05); s.l.visible_glossy = False
        lathe('ember', lambda S, T: np.stack([-1.1 + (.10 + .035 * S) * np.cos(T), 3.35 + (.10 + .035 * S) * np.sin(T), .005 + .26 * S], -1).reshape(-1, 3), 36, 6, mat('ember_b', (.03, .10, .22), .4, coat=.3), None, .004); balok([(-.85, 1.75, .012, .75, 1.7, .014)], mat('tikar', (.30, .22, .10), .85, color2=(.20, .14, .06), nscale=5, pola=('garis', (.16, .05, .03), .11), bump=.4, bscale=80), None, 'tikar')
        balok([(-1.40, .14, 2.16, .09, .15, .09)], m['pl'], None, 'kamera_c', .01); ball((-1.37, .225, 2.14), .022, m['ht'], None, 3); ball((-1.36, .19, 2.205), .006, mat('led_c', (0, 0, 0), .4, emit=(1, .1, .05), power=6), None, 2)
        balok([(1.465, 2.0, 1.36, .07, .22, .32)], m['pa'], None, 'kotak_s', .010); balok([(1.426, 2.0, 1.33, .008, .09, .15)], m['ht'], None, 'alur_s', .003); s.sk = empty('tuas', (1.425, 2.0, 1.33)); tube([(0, 0, 0), (-.055, 0, .040)], .012, mat('tuas_m', (.45, .04, .02), .35, coat=.5), s.sk); ball((-.060, 0, .044), .017, mat('tuas_m', (.45, .04, .02), .35, coat=.5), s.sk, 3); s.led = ball((1.424, 2.0, 1.465), .014, mat('led_s', (0, 0, 0), .4, emit=(.1, 1, .25), power=9), None, 3); s.lg = light('POINT', (1.38, 2.0, 1.465), .55, (.15, 1, .3), .02); tube([(1.49, 2.0, 1.52), (1.49, 2.0, 2.3)], .010, m['ht'])
        q = mat('genangan', (.030, .034, .032), .02, coat=1); [ball((x, y, .001), 1, q, None, 4).__setattr__('scale', (a, b, .0025)) for x, y, a, b in ((.55, 1.2, .34, .20), (-.2, 2.9, .28, .17), (.9, 2.9, .20, .26), (-.55, .55, .22, .13))]; P_ = ((.55, 1.2), (-.2, 2.9), (.9, 2.9), (-.55, .55)); s.A = Tetes(lambda t: P_[int(t * 1.7) % 4], 2.25, 7)
def hp_cctv(f, jam, nama): return chat2(None, jam, nama, f'{D3}/cctv/{f}.jpg')
def grid(ke4, nama, jam='00:11:05'):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 540, 1110; im = Image.new('RGB', (W, H), (14, 20, 24)); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(f'{B}/cepat/fonts/Poppins-Bold.ttf', s); d.text((W // 2, 120), jam, font=F(76), fill=(236, 240, 236), anchor='mm'); d.text((W // 2, 262), 'CCTV VILA', font=F(36), fill=(120, 220, 150), anchor='mm')
    for i, p in enumerate((f'{B}/menit/cctv/teras_mati.jpg', D3 + '/cctv/pintu_kosong.jpg', f'{B}/menit/cctv/kolong_kosong.jpg', D3 + '/cctv/sari_jauh.jpg' if ke4 else None)):
        x, y = 8 + (i % 2) * 266, 350 + (i // 2) * 210
        if p: im.paste(Image.open(p).convert('RGB').resize((258, 200)), (x, y))
        else: d.rectangle((x, y, x + 258, y + 200), fill=(2, 3, 3), outline=(40, 50, 46), width=3)
        if i == 3 and ke4: d.rectangle((x - 3, y - 3, x + 261, y + 203), outline=(150, 255, 180), width=6)
    im.save('/dev/shm/' + nama); return '/dev/shm/' + nama
def hp_dekat(img, lampu=.5, z0=.55, z1=.45, tgt=0, lens=72, kiri=False, jari=None, wr=HJ, ceil=3.5):
    """Bidikan dekat HP Rani. Mengembalikan (update, e, bahan gambar)."""
    r = Rani((1.10, 9.8, 0), 0); n = r.n; n.kepala(x=20); P, ms, V, l, e = pegang(n, img, (-.42, .80, .62), cahaya=lampu, wr=wr); light('AREA', (.1, 9.9, 2.0), ceil, KN, .4, target=tuple(P), gl=False); c = Cam(lens, fstop=8); bh = next(m for m in bpy.data.materials if m.name.startswith('hp_i'))
    def u(t, d): n.diam(t * .3); n.kepala(x=20); genggam_hp(n, V); r.akhir(t); a, b = shake(t, .003); f = ease(t / d); p = P + ms * (z0 + (z1 - z0) * f) + Vector((a, 0, .01 + b)); c.at(tuple(p), tuple(P + Vector((0, 0, tgt))))
    return u, e, bh
def kedipkan(bh, t, tk, lama=.55): bh.node_tree.nodes['em'].inputs[1].default_value = 1.15 * ((.15 if int((t - tk) * 7.5) % 2 == 0 else 1.5) if tk <= t < tk + lama else 1)
def ijo(tempat=2, jam='00:10:20', lampu=1, lens=26, no=None, nama='RUANG TENGAH'): c = Cam(lens); return c, Rekam(c, no or tempat, nama, jam)
# ---------- shot
def s01a():
    suasana(.004); R = RuangT(.5); u, e, bh = hp_dekat(hp_cctv('tangkap', '00:08:30', 'v1.png'), z0=.52, z1=.40); return u
def s02a():
    suasana(.004); K = Kamar(kursi=None, nyala=0); gagang(K); R = RuangT(1.0); r = Rani((.80, 5.0, 0), pi); n = r.n; light('AREA', (.2, 10.6, 2.3), 10, KN, .6, target=(1.2, 8.4, 1.1), gl=False); a0, a1 = Vector((.85, 4.9)), Vector((1.42, 10.35)); dr = a1 - a0; Lg = dr.length; rz = math.atan2(dr.x, -dr.y); n.r.rotation_euler.z = rz; n.r.location.x, n.r.location.y = a0; c = Cam(31); hp = empty('hp_g'); hp['tempel'] = 1; box((0, 0, 0), (.075, .009, .155), mat('hp_c', (.05, .055, .07), .25, coat=.6), hp, .005)['tempel'] = 1; bidang([(-.034, -.0052, -.072), (.034, -.0052, -.072), (.034, -.0052, .072), (-.034, -.0052, .072)], mat('hp_n', (0, 0, 0), .3, emit=HJ, power=1.2), hp)['tempel'] = 1
    def u(t, d):
        q = min(1, t / (d - .1)); j = Lg * (q * .85 + .15 * q * q); p = a0 + dr * (j / Lg); n.r.location.x, n.r.location.y = p; n.langkah(j, .42, 1); n.jari('r', 55); n.kepala(z=0, x=4); n.ekspresi(takut=.75, kaget=.2, bicara=.15); r.akhir(t, .4); h = titik(n, 'middle_01_r'); f = titik(n, 'hand_r', False); v = (h - f).normalized(); hp.location = h + v * .02 + Vector((0, .012, 0)); hp.rotation_euler = (math.atan2(v.y, -v.z) * .6, 0, rz); a, b = shake(t, .010); y = p.y; c.at((.42 + a, 11.72, 1.42 + b), (.95 + .25 * q, min(y + .4, 10.8), 1.10 + .10 * q))
    return u
def pintu_depan(R):
    [o.__setattr__('hide_render', True) for o in R.kc.children]; g = R.m['gl']; ball((-.84, -.0435, .985), 1, g, R.p, 3).scale = (.0062, .0022, .0062); balok([(-.84, -.0435, .974, .0052, .003, .018)], g, R.p, 'lubang_kunci')
def s03a():
    suasana(.004); R = RuangT(.8); pintu_depan(R); r = Rani((1.42, 11.44, 0), pi); n = r.n; light('AREA', (.5, 10.4, 2.2), 7, KN, .5, target=(1.4, 11.8, 1.1), gl=False); g = Vector((1.215, 11.862, 1.105)); v = raih2(n, 'l', g, 'middle_01'); v2 = raih2(n, 'l', g + Vector((.0, -.035, 0)), 'middle_01'); vr = raih2(n, 'r', (1.62, 11.86, 1.22), 'middle_01'); c = Cam(37); tk = M_J('s03a', 'terkunci') or 2.0
    def u(t, d): n.diam(t * .3); k = max(0, sin((t - tk + 1.1) * 9)) * (tk - 1.1 < t < tk + 1.0); n.putar('spine_01', 5 - 5 * k); pasang(n, 'l', campur(v, v2, k)); n.jari('l', 46); pasang(n, 'r', vr); n.jari('r', 6); R.buka(.006 * k); n.kepala(x=10, z=6); r.akhir(t, .15); a, b = shake(t, .009); e = ease(t / d); c.at((2.02 - .05 * e + a, 9.75 + .28 * e, 1.62 + b), (1.32, 11.8, 1.12))
    return u
def s03b():
    suasana(.003); R = RuangT(.7); pintu_depan(R); light('AREA', (.75, 11.1, 1.5), 5, KN, .25, target=(1.17, 11.95, 1.0)); c = Cam(84, fstop=5.6)
    def u(t, d): a, b = shake(t, .002); e = ease(t / d); c.at((.98 + a, 11.05 + .16 * e, 1.10 + b), (1.172, 11.91, 1.015 - .010 * e))
    return u
def s04a():
    suasana(.004); K = Kamar(kursi=None, layar=P2.LY2); K.l.data.energy = 10; R = RuangT(.8); gagang(K); j_ = Surya((.72, 2.85, 0), pi); n = j_.n; light('AREA', (.0, 2.6, 2.2), 9, HJ, .6, target=(.75, 4.2, .8), gl=False); light('AREA', (-.8, 6.4, .9), 4, KN, .5, target=(.75, 4.6, .5), gl=False); tb = max(.05, (M_J('s04a', 'kebuka') or 1.6) - .2); t0 = tb + .9; V, jm = .50, 2.35; pos = lambda t: (.72, 2.85 + min(jm, V * max(0, t - t0))); A = Tetes(pos); c = Cam(25)
    def u(t, d):
        K.buka(1.52 * ease((t - tb) / 1.2)); x, y = pos(t); j = y - 2.85; n.r.location.x, n.r.location.y = x, y; g = M.tunduk(4.03 - y)
        if 0 < j < jm: n.langkah(j, 0, .3)
        else: n.diam(t * .2); n.r.location.z = n.z
        n.putar('spine_02', 28 * g); n.kepala(x=8 + 24 * g); j_.ayun(j, t); j_.akhir(); A.update(t); a, b = shake(t, .004); e = ease(t / d); c.at((.18 + a, 6.75 - .10 * e, .15 + b), (.74, 4.3, .82))
    return u
def s05a():
    suasana(.004); R = RuangT(.8); k = Kucing((.44, 8.97, .925), -pi / 2 + .25); r = Rani((0, 0, 0)); n = r.n; RZ = 2.45; ringkuk(n, .16, 9.36, RZ, 0, 6, (-14, 0, 0)); vl, vr = peluk_lutut(n, RZ); light('AREA', (1.4, 10.4, 1.5), 8, KN, .5, target=(.2, 9.4, .6), gl=False); light('AREA', (-.8, 10.9, 1.9), 3, BL, .5, target=(.2, 9.4, .6), gl=False); c = Cam(35)
    def u(t, d): q = ease((t - (M_J('s05a', 'kucingnya') or 1.6) + .2) / .7); k.pose('duduk', 'lihat', q); ringkuk(n, .16, 9.36, RZ, t, 6, (4 - 34 * q, -26 * q, 0)); pasang(n, 'l', vl); pasang(n, 'r', vr); [n.jari(h, 30) for h in 'lr']; n.ekspresi(takut=.5 - .25 * q, senyum=.12 * q, kedip=kd(t)); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((1.72 - .08 * e + a, 10.75 - .10 * e, .98 + b), (.20, 9.28, .66))
    return u
def s06a():
    suasana(.004); R = RuangT(.45); u0, e, bh = hp_dekat(hp_cctv('pintu_kosong', '00:09:20', 'v2.png')); tk = M_J('s06a', 'kedip') or 3.4
    def u(t, d): u0(t, d); kedipkan(bh, t, tk - .05, .7)
    return u
def s07a():
    suasana(.004, (.002, .010, .004), (0, .002, .001)); R = RuangT(0); hijau((-1.4, 5.6, 2.75), (.6, 8.0, .4), 130, .5); hijau((1.7, 6.4, 2.75), (.6, 7.4, .6), 60, .4); j_ = Surya((1.05, 5.0, 0), pi); n = j_.n; k = Kucing((.38, 8.42, .455), .5); c, L = ijo(2, '00:10:05', lens=25); V, jm = .52, 2.75; a0, a1 = Vector((.95, 5.0)), Vector((.86, 7.75)); dr = (a1 - a0).normalized(); rz = math.atan2(dr.x, -dr.y)
    def u(t, d):
        j = min(jm, V * t); p = a0 + dr * j; n.r.location.x, n.r.location.y = p; n.r.rotation_euler.z = rz
        if j < jm: n.langkah(j, 0, .35)
        else: n.diam(t * .2); n.r.location.z = n.z
        n.kepala(x=12); j_.ayun(j, t); j_.akhir(); L.update(t); c.at((-2.55, 4.6, 2.60), (.35, 7.55, .92))
    return u
def rapat(n, t): n.diam(t * .3)
def lampu_bt(k=1): light('AREA', (1.2, 8.3, 1.9), 5 * k, KN, .5, target=(2.7, 9.25, 1.1), gl=False); light('AREA', (1.9, 10.6, 1.4), 2.2 * k, BL, .4, target=(2.7, 9.25, 1.1), gl=False)
def s08a():
    suasana(.004); R = RuangT(.8); lampu_bt(1.2); r = Rani((1.70, 9.18, 0), pi / 2); n = r.n; c = Cam(33); Lg = UB[0] - 1.70
    def u(t, d):
        q = min(1, t / 1.15); w = ease((t - 1.0) / .6); n.r.location.x = 1.70 + Lg * q; n.r.location.y = 9.18 + .07 * q; n.r.rotation_euler.z = pi / 2 + pi * w
        if q < 1: n.langkah(Lg * q, .15, 1)
        else: n.diam(t * .3); n.r.location.z = n.z
        n.putar('spine_02', 8 * (1 - w)); n.kepala(x=6, z=30 * w * sin((t - 1.6) * 1.4)); n.ekspresi(takut=.7, kaget=.2, kedip=kd(t)); r.akhir(t, .15); a, b = shake(t, .007); e = ease(t / d); c.at((.62 + .12 * e + a, 8.10 + .10 * e, 1.30 + b), (2.62, 9.22, 1.02))
    return u
def s08b():
    suasana(.004); R = RuangT(.45); u0, e, bh = hp_dekat(hp_cctv('ke_tangga', '00:09:55', 'v3.png'), z0=.50, z1=.42)
    def u(t, d): u0(t, d); kedipkan(bh, t, 0, .45)
    return u
def s09a():
    suasana(.004); R = RuangT(.7); lampu_bt(1.1); r = Rani((*UB, 0), MK); n = r.n; r.hpt('r'); v = tutup_mulut(r, 'l'); c = Cam(43); tg = M_J('s09a', 'voice') or 1.3; hp = [o for o in bpy.context.scene.objects if o.parent == r.hp]
    def u(t, d): n.diam(t * .2); n.kepala(x=12, z=6); q = ease((t - tg + .5) / .5); w = ease((t - tg - .3) / .5); pasang(n, 'r', campur((-20, -8, -70, 0), r.vt, q)); n.jari('r', 34); [o.__setattr__('hide_render', bool(q < .86)) for o in hp]; pasang(n, 'l', campur((-6, 8, -16, 0), v, w)); n.jari('l', 12); n.ekspresi(takut=.85, kaget=.4 * w, kedip=kd(t)); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((1.32 + a, 8.55 + .10 * e, 2.18 - .06 * e + b), (2.64, 9.22, 1.20))
    return u
def s10a():
    suasana(.003); R = RuangT(.6); r = Rani((*UB, 0), MK); n = r.n; h = titik(n, 'head', False); light('AREA', (1.7, 8.8, 1.6), 1.6, KN, .3, target=(2.7, 9.25, 1.38), gl=False); light('AREA', (2.2, 9.5, 1.0), .5, HJ, .15, target=(2.65, 9.25, 1.36), gl=False); r.akhir(0); bpy.context.view_layer.update(); ez = n.m['ez'] + n.m['sol']; c = Cam(165); tl = (M_J('s10a', 'kepikiran') or 3.0); mt = [n.o[k] for k in ('iris', 'pupil') if k in n.o]; b0 = [o.location.copy() for o in mt]
    def u(t, d): n.diam(t * .1); q = ease((t - tl) / .28); [setattr(o, 'location', p + Vector((.0040 * q, 0, 0))) for o, p in zip(mt, b0)]; n.kepala(z=5 * ease((t - tl - .3) / .8), x=0); n.ekspresi(takut=.7, kaget=.25, kedip=kd(t, 3)); r.akhir(t); a, b = shake(t, .0025); e = ease(t / d); c.at((1.72 + .06 * e + a, 9.20, ez + .01 + b), (2.60, 9.25, ez + .002))
    return u
def s11a():
    suasana(.004, (.002, .010, .004), (0, .002, .001)); K = Kamar(kursi=(.75, 1.2, 2.2), nyala=0, jam='00:11', pintu=1.45); hijau((.9, .5, 2.6), (-.1, 2.6, .5), 80, .5); hijau((-.9, 3.3, 2.6), (.1, 2.4, .8), 25, .4); balok([(.75, 5.4, 1.4, 2.4, .05, 2.8)], mat('lorong', (.05, .05, .05), .9), None, 'lorong'); j_ = Surya((.0, 2.45, 0), 2.62); n = j_.n; c = Cam(25); L = Rekam(c, 3, 'KAMAR JAGA', '00:10:50')
    def u(t, d): n.diam(t * .1); n.r.location.z = n.z; n.kepala(x=6); j_.ayun(0, 0); j_.akhir(); L.update(t); c.at((1.32, .16, 2.52), (-.02, 2.75, 1.02))
    return u
def sela(r): n = r.n; n.diam(); n.r.location.x, n.r.location.y = 2.60, 8.98; n.r.rotation_euler.z = 0; n.r.location.z = n.z + 1.372 - (n.m['ez'] + n.m['sol'])
def s12a():
    suasana(.003); R = RuangT(.7); r = Rani((2.60, 8.98, 0), 0); n = r.n; light('AREA', (1.9, 7.3, 1.75), 4.5, KN, .3, target=(2.6, 8.9, 1.37), gl=False); light('AREA', (2.42, 8.16, 1.375), .55, (1, .86, .62), .08, target=(2.6, 8.9, 1.385), gl=False); mt = [n.o[k] for k in ('iris', 'pupil') if k in n.o]; b0 = [o.location.copy() for o in mt]; c = Cam(78)
    def u(t, d): sela(r); n.kepala(x=0, z=0); q = sin(t * 1.1) * .5 + .5; [setattr(o, 'location', p + Vector((-.0036 * q, 0, 0))) for o, p in zip(mt, b0)]; n.ekspresi(takut=.8, kaget=.3, kedip=kd(t + .4)); r.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((2.46 + .05 * e + a, 7.18 + .16 * e, 1.405 + b), (2.60, 8.88, 1.372))
    return u
DS = (1.05, 5.70); RD = 2.70      # tempat ia berdiri di tengah ruangan, menghadap kira-kira ke tangga
def berdiri_hp(mode, img=None, ms=(.06, .62, .78), off=(-.08, -.42, 1.66), cahaya=2.4, z=0):
    j_ = Surya((*DS, 0), RD, mode=mode); n = j_.n; P, ms, V, l, e = pegang(n, img, ms, off, 'r', cahaya, HJ, (.02, .02, .022)); return j_, n, P, ms, V, l, e
def s13a():
    suasana(.004); R = RuangT(.75); j_, n, P, ms, V, l, e_ = berdiri_hp('dagu'); light('AREA', (-.6, 5.2, 2.5), 6, KN, .5, target=(1.0, 5.7, 1.5), gl=False); light('AREA', (2.0, 7.6, 1.9), 1.0, KN, .3, target=(2.6, 8.3, 1.3), gl=False); c = Cam(33); A = Tetes(lambda t: DS, .48, 5)
    def u(t, d): n.diam(t * .1); n.r.location.z = n.z; n.putar('spine_03', 5); n.kepala(x=24); genggam_hp(n, V); j_.ayun(0, 0); j_.akhir(); A.update(t); a, b = shake(t, .005); e = ease(t / d); c.at((2.56 + a, 9.13 + .05 * e, 1.418 + b), (1.12, 5.8, 1.44))
    return u
def s13b():
    suasana(.003); R = RuangT(.35); j_, n, P, ms, V, l, e_ = berdiri_hp('dagu', cahaya=1.2); n.kepala(x=22); n.putar('spine_03', 5); j_.akhir(); bpy.context.view_layer.update(); h = titik(n, 'head', False); f = Vector((math.sin(RD), -math.cos(RD), 0)); s_ = Vector((math.cos(RD), math.sin(RD), 0)); light('AREA', tuple(h + f * .62 + Vector((0, 0, -.30))), .75, HJ, .12, target=tuple(h + f * .08), gl=False); light('AREA', tuple(h - f * .3 + s_ * .8 + Vector((0, 0, .5))), 9.0, BL, .3, target=tuple(h), gl=False); c = Cam(60)
    def u(t, d): n.diam(t * .1); n.r.location.z = n.z; n.putar('spine_03', 5); n.kepala(x=22 - 3 * ease(t / d)); genggam_hp(n, V); j_.akhir(); a, b = shake(t, .003); e = ease(t / d); q = h + f * (1.25 - .16 * e) + s_ * (.20 + a) + Vector((0, 0, -.16 + b)); c.at(tuple(q), tuple(h + f * .06 + Vector((0, 0, .055))))
    return u
def lewat_bahu(img, sgn=-1, lens=60, mundur=.72, cahaya=.8):
    j_, n, P, ms, V, l, e_ = berdiri_hp('gelap', img, (.62 * sgn, .74, .62), (-.10, -.47, 1.60), cahaya); light('AREA', tuple(P + Vector((.7, .5, .5))), 1.6, HJ, .3, target=tuple(P), gl=False); c = Cam(lens, fstop=8)
    def u(t, d): n.diam(t * .1); n.r.location.z = n.z; n.kepala(x=18); genggam_hp(n, V); j_.ayun(0, 0); j_.akhir(); a, b = shake(t, .004); f = ease(t / d); p = P + ms * (mundur - .16 * f) + Vector((a, 0, b)); c.at(tuple(p), tuple(P + Vector((0, 0, .01))))
    return u
def s14a(): suasana(.004); R = RuangT(.45); return lewat_bahu(hp_cctv('rani_tangga', '00:11:00', 'v4.png'))
def s15a():
    suasana(.004); R = RuangT(.4); u0, e, bh = hp_dekat(grid(False, 'g0.png'), z0=.52, z1=.42); o = bidang([(-.0365, -.0755, .0057), (.0365, -.0755, .0057), (.0365, .0755, .0057), (-.0365, .0755, .0057)], gambar('hp_j', grid(True, 'g1.png'), 1.25), e); o['tempel'] = 1; tk = M_J('s15a', 'nyala') or 2.0
    def u(t, d): u0(t, d); o.hide_render = not (t >= tk + .45 or (t >= tk and int((t - tk) * 7.5) % 2 == 0))
    return u
def hijau_c(k=2): suasana(.004, (.002, .010, .004), (0, .002, .001)); s = Bawah(0); s.lg.data.energy = 0; hijau((-.9, .5, 2.2), (.1, 2.2, .3), 34 * k, .5); hijau((1.0, .6, 2.2), (-.1, 2.0, .5), 16 * k, .4); return s
def s16a():
    G = hijau_c(); y = Sari((0, 0, 0)); n = y.n; ringkuk(n, .10, 2.35, -.35, 0, 16, (30, 0, 0)); vl, vr = peluk_lutut(n, -.35); c = Cam(27); L = Rekam(c, 4, '', '00:11:40')
    def u(t, d): ringkuk(n, .10, 2.35, -.35, t, 16, (30 + 2 * sin(t * 2.3), 0, 0)); pasang(n, 'l', vl); pasang(n, 'r', vr); [n.jari(h, 34) for h in 'lr']; n.ekspresi(sedih=.8, kedip=1); y.akhir(t); G.A.update(t); L.update(t); c.at((-1.18, .30, 2.12), (.02, 2.45, .62))
    return u
def s16b():
    G = hijau_c(); y = Sari((0, 0, 0)); n = y.n; rz = -.42; ringkuk(n, .10, 2.35, rz, 0, 14, (-20, 0, 0)); vl, vr = peluk_lutut(n, rz); hijau((-.7, 1.0, 1.3), (.1, 2.3, .8), 5, .3); c = Cam(52); L = Rekam(c, 4, '', '00:11:45')
    def u(t, d): q = ease((t - .35) / 1.1); ringkuk(n, .10, 2.35, rz, t, 14, (26 - 80 * q, -4 * q, 0)); pasang(n, 'l', vl); pasang(n, 'r', vr); [n.jari(h, 34) for h in 'lr']; n.ekspresi(sedih=.75, takut=.4, kedip=kd(t)); y.akhir(t); G.A.update(t); L.update(t); c.at((-.98, .42, 1.92), (.05, 2.28, .66))
    return u
def kertas():
    from PIL import Image, ImageDraw, ImageFont
    W, H = 840, 600; im = Image.new('RGB', (W, H), (226, 224, 208)); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(f'{B}/cepat/fonts/Poppins-Bold.ttf', s); r = np.random.default_rng(4); [d.line((0, y, W, y + 3), fill=(186, 190, 186), width=2) for y in range(70, H, 62)]
    for i, (t, z) in enumerate((('BUKAN AKU', 126), ('YANG CHAT', 126))):
        x = W / 2 - d.textlength(t, font=F(z)) / 2; y = 150 + i * 165
        for ch in t: im_ = Image.new('L', (200, 220), 0); ImageDraw.Draw(im_).text((30, 20), ch, font=F(z), fill=255); im_ = im_.rotate(float(r.uniform(-5, 5)), resample=Image.BICUBIC); im.paste((18, 18, 24), (int(x) - 30, int(y + r.uniform(-7, 7)) - 20), im_); x += d.textlength(ch, font=F(z))
    im.save('/dev/shm/kertas.png'); return '/dev/shm/kertas.png'
def s17a():
    G = hijau_c(); y = Sari((0, 0, 0)); n = y.n; rz = -.42; f = Vector((math.sin(rz), -math.cos(rz), 0)); s_ = Vector((math.cos(rz), math.sin(rz), 0)); ringkuk(n, .10, 2.35, rz, 0, 6, (-46, 0, 0)); hijau((-.7, .9, 1.5), (.0, 2.1, .8), 7, .3); C0 = Vector((-.95, .55, 1.72)); P = Vector((.10, 2.35, .56)) + f * .44; nn = (C0 - P).normalized(); sx = Vector((0, 0, 1)).cross(nn).normalized(); sy = nn.cross(sx); hw, hh = .175, .125; o = bidang([tuple(P + sx * a * hw + sy * b * hh) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], mat('kertas_b', (.55, .55, .5), .9), None, 'kertas'); o['tempel'] = 1; g = gambar('kertas_g', kertas(), .62); o.data.materials.clear(); o.data.materials.append(g); vl = raih2(n, 'l', P + sx * (hw + .002) - sy * .05 - nn * .010, 'middle_01'); vr = raih2(n, 'r', P - sx * (hw + .002) - sy * .05 - nn * .010, 'middle_01'); c = Cam(50); L = Rekam(c, 4, '', '00:11:55'); bpy.context.view_layer.update()
    e0 = Vector((0, 0, -.30))
    def u(t, d): q = ease((t - .15) / .8); ringkuk(n, .10, 2.35, rz, t, 6, (-46, 0, 0)); pasang(n, 'l', campur([vl[0] + 24, vl[1], vl[2], vl[3]], vl, q)); pasang(n, 'r', campur([vr[0] + 24, vr[1], vr[2], vr[3]], vr, q)); [n.jari(h, 44) for h in 'lr']; n.ekspresi(sedih=.7, takut=.4, kedip=kd(t)); y.akhir(t); o.location = e0 * (1 - q) + Vector((.0025 * sin(t * 13), 0, .002 * sin(t * 17))); G.A.update(t); L.update(t); k = ease(t / d); c.at(tuple(C0 + (P - C0) * .10 * k), tuple(P + Vector((.0, 0, .05))))
    return u
def s18a():
    suasana(.004); K = Kamar(kursi=None, layar=P2.LY2, pintu=1.45); R = RuangT(.8); j_ = Surya((*DS, 0), RD - 1.2); n = j_.n; light('AREA', (-.4, 7.2, .9), 6, KN, .5, target=(1.1, 5.8, .4), gl=False); light('AREA', (2.2, 6.6, 1.3), 2.5, HJ, .4, target=(1.1, 5.8, .5), gl=False); dr = Vector((.42, .91)).normalized(); r1 = math.atan2(dr.x, -dr.y); t0 = 1.5; V = .33; pos = lambda t: tuple(Vector(DS) + dr * V * max(0, t - t0)); A = Tetes(pos); c = Cam(27)
    def u(t, d):
        q = ease((t - .25) / 1.3); x, y = pos(t); j = V * max(0, t - t0); n.r.location.x, n.r.location.y = x, y; n.r.rotation_euler.z = RD - 1.2 + (r1 - RD + 1.2) * q
        if j > 0: n.langkah(j, 0, .3)
        elif .25 < t < 1.55: n.langkah(.30 * sin(pi * q), 0, .1)
        else: n.diam(0); n.r.location.z = n.z
        n.kepala(x=12); j_.ayun(j, t); j_.akhir(); A.update(t); a, b = shake(t, .004); e = ease(t / d); c.at((1.95 + a, 8.55 - .06 * e, .17 + b), (1.25, 6.0, .56))
    return u
def s19a():
    suasana(.004); R = RuangT(.4); u0, e, bh = hp_dekat(hp_cctv('sari_muka', '00:11:30', 'v5.png'), z0=.42, z1=.42)
    return lambda t, d: u0(1, 5)
def s19b():
    suasana(.0035, (.010, .018, .034), (.030, .048, .095)); R = RuangT(.45); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith('kaca_j')]; light('AREA', (-14, 16, 14), 1100, BL, 6, target=(-2, 6, 1)); light('AREA', (-3.5, 6.5, 2.2), 10, BL, 1.6, target=(-.8, 6.3, .6), gl=False); c = Cam(31)
    return lambda t, d: c.at((1.9, 6.5, 1.42), (-3, 6.5, 1.42))
try: KATA = json.load(open(D3 + '/kata.json'))
except Exception: KATA = {}
def M_J(s, k): return KATA.get(s, {}).get(k, 0)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
