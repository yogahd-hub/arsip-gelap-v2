"""Jangan Lihat Punggungnya Part 4. Kamar Bu Ratmi, foto, wujud sundel bolong. Punggung Nisa tidak pernah terlihat."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dasar4 import *
DS = os.path.dirname(os.path.abspath(__file__)); muat(DS); DUR = rencana(os.path.basename(DS)); GLS = P2.GLS
# ---------- kamar Bu Ratmi: meja di dinding kanan, foto di dinding depan, kunci gerbang di dinding kanan dekat pintu
KN_, HPM, CK, KG, FT = (.50, 2.05), Vector((1.13, 1.74)), Vector((1.06, 2.16)), Vector((1.478, .78, 1.46)), Vector((-.30, .016, 1.50))
def layar_rara(nama='jlp4_hp', baris=('siap, besok pagi', 'aku sampai'), retak=0, balas=None):
    from PIL import Image, ImageDraw, ImageFont
    f = f'/dev/shm/{nama}.png'; W_, H_ = 540, 1128; im = Image.new('RGB', (W_, H_), (12, 18, 24)); d = ImageDraw.Draw(im); F = lambda n, s: ImageFont.truetype(f'{B}/cepat/fonts/Poppins-{n}.ttf', s); d.rectangle((0, 0, W_, 190), fill=(26, 44, 52)); d.ellipse((34, 62, 134, 162), fill=(206, 120, 140)); d.text((84, 112), 'R', font=F('Bold', 56), fill=(40, 16, 22), anchor='mm'); d.text((160, 112), 'Rara', font=F('Bold', 60), fill=(235, 240, 240), anchor='lm'); y = 300; w = max(d.textlength(b, font=F('Bold', 54)) for b in baris); d.rounded_rectangle((26, y, 26 + w + 56, y + 40 + 76 * len(baris)), 30, fill=(52, 74, 84)); [d.text((54, y + 52 + 76 * i), b, font=F('Bold', 54), fill=(240, 244, 244), anchor='lm') for i, b in enumerate(baris)]; d.rounded_rectangle((26, 1010, 514, 1098), 40, fill=(30, 42, 50))
    if balas is not None:
        d.rounded_rectangle((18, 610, 522, 716), 44, fill=(74, 102, 112)); d.text((48, 662), balas + '|', font=F('Bold', 48), fill=(250, 252, 252), anchor='lm'); d.rectangle((0, 740, W_, H_), fill=(24, 34, 40)); r_ = ('qwertyuiop', 'asdfghjkl', 'zxcvbnm')
        for i, L_ in enumerate(r_): x0 = (W_ - len(L_) * 53) / 2; [(d.rounded_rectangle((x0 + 53 * j + 3, 760 + 92 * i, x0 + 53 * j + 50, 838 + 92 * i), 8, fill=(58, 76, 84)), d.text((x0 + 53 * j + 26, 799 + 92 * i), q, font=F('Bold', 32), fill=(225, 232, 232), anchor='mm')) for j, q in enumerate(L_)]
        d.rounded_rectangle((130, 1042, 410, 1110), 10, fill=(58, 76, 84))
    if retak:
        r = random.Random(5); c = (390, 330)
        for i in range(15):
            a = i / 15 * 6.283 + r.uniform(-.2, .2); p = c
            for k in range(r.randint(4, 8)): a += r.uniform(-.35, .35); q = (p[0] + math.cos(a) * r.uniform(50, 120), p[1] + math.sin(a) * r.uniform(50, 120)); d.line((*p, *q), fill=(205, 220, 224), width=r.choice((3, 4, 6))); p = q
        for R in (60, 130): d.line([(c[0] + math.cos(a) * R * r.uniform(.8, 1.2), c[1] + math.sin(a) * R * r.uniform(.8, 1.2)) for a in np.linspace(0, 6.283, 11)], fill=(190, 206, 210), width=3)
    im.save(f); return f
class PonselR(Ponsel):
    def __init__(s, gambar, kuat=1.4):
        a = P2.layar_hp; P2.layar_hp = lambda *q, **k: gambar
        try: super().__init__(kuat)
        finally: P2.layar_hp = a
def tuas_r(K): f = tuas(K); o = [q for q in bpy.data.objects if q.name.startswith('tuas')][-1]; o.scale.x = -1; return lambda a: f(-a)
def kunci_gerbang(p=KG):
    """Kunci besar tergantung di paku, dinding kanan. Kembalikan empty untuk diayun."""
    m = mat('besi_kg', (.20, .165, .11), .42, metal=.8, bump=.2, bscale=60); ball((p.x + .010, p.y, p.z + .012), (.016, .006, .006), mat('paku_kg', (.35, .35, .36), .35, metal=.8), None, 3)['tempel'] = 1; e = empty('kunci_g', (p.x, p.y, p.z + .010)); e['tempel'] = 1; torus(.030, .0062, m, e, (0, 0, -.034), 'X', 30, 10); tube([(0, 0, -.066), (0, 0, -.185)], .0065, m, e, 10); balok([(0, -.020, -.158, .007, .030, .013), (0, -.020, -.180, .007, .030, .013), (0, -.032, -.169, .007, .008, .030)], m, e, 'gigi_g', .001); [o.__setitem__('tempel', 1) for o in e.children_recursive]; return e
def uap(x, y, z):
    m = mat('uap_m', (.70, .74, .74), 1, fog=False); nt = m.node_tree; N, L = nt.nodes, nt.links
    if 'uapx' not in N: o = next(q for q in N if q.type == 'OUTPUT_MATERIAL'); s0 = o.inputs[0].links[0].from_socket; lw = N.new('ShaderNodeLayerWeight'); lw.name = 'uapx'; lw.inputs[0].default_value = .35; r = N.new('ShaderNodeMapRange'); L.new(lw.outputs['Facing'], r.inputs[0]); r.inputs[1].default_value = 0; r.inputs[2].default_value = .85; r.inputs[3].default_value = .075; r.inputs[4].default_value = 0; t = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); L.new(r.outputs[0], mx.inputs[0]); L.new(t.outputs[0], mx.inputs[1]); L.new(s0, mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0])
    S = [ball((x, y, z), 1, m, None, 3) for _ in range(7)]; [o.__setitem__('tempel', 1) for o in S]; [o.__setattr__('visible_shadow', False) for o in S]
    def u(t, dx=0, dy=0, dz=0):
        for i, o in enumerate(S): v = (t * .42 + i / 7) % 1; o.location = (x + dx + .012 * sin(v * 7 + i), y + dy + .010 * sin(v * 6 + i * 2), z + dz + .16 * v); r = (.008 + .020 * v) * min(1, (1 - v) * 3, v * 6 + .05); o.scale = (r, r, r * 2.1)
    return u
def kamar_r(lampu=.8, malam=True, benda=True, cangkir=True, **a):
    K = Kamar('ratmi', malam, lampu=lampu, kosong=True, **a); P.lemari(1.13, 2.76, 0, putar=0, gaya='kayu', warna='jati', ukuran=(.66, .42, 1.75)); K.mj = P.meja(1.20, 2.03, 0, putar=-90, gaya='kayu', warna='jati', ukuran=(.98, .50, .74)); K.kn = P.kursi(*KN_, 0, putar=0, gaya='makan'); K.ft = P.bingkai(*FT, putar=180, ukuran=(.32, .40), gambar=D4 + '/foto.jpg', warna='cokelat tua'); K.kg = kunci_gerbang(); P.alas(-.05, 1.25, 0, gaya='karpet', warna=(.13, .105, .055), ukuran=(.9, 1.2))
    if benda:
        z = K.mj.atas; m = mat('gunting_l', (.40, .41, .42), .28, metal=.9); h = mat('gunting_g', (.05, .012, .010), .45); e = empty('gunting', (1.27, 1.87, z + .006)); e.rotation_euler.z = .9; e['tempel'] = 1
        for s_ in (-1, 1): q = empty('bilah_g', (0, 0, .002 * s_), e); q.rotation_euler.z = .16 * s_; torus(.017, .0042, h, q, (.012 * s_, -.072, 0), 'Z', 24, 8); balok([(.004 * s_, .035, 0, .011, .125, .0022)], m, q, 'bilah', .0008); tube([(.008 * s_, -.055, 0), (.002 * s_, -.020, 0)], .0032, h, q, 8)
        bn = mat('benang_m', (.30, .018, .016), .85, bump=.6, bscale=300); [balok([(1.36, 1.74, z + k, .036, .036, .006)], mat('kelos', (.30, .20, .10), .6), None, 'kelos', .003) for k in (.004, .046)]; ball((1.36, 1.74, z + .025), (.0155, .0155, .019), bn, None, 4)['tempel'] = 1; tube([(1.345, 1.74, z + .010), (1.31, 1.79, z + .003), (1.25, 1.77, z + .003), (1.22, 1.82, z + .003)], .0009, bn, None, 6)
        K.hp = PonselR(layar_rara()); K.hp.e.location = (HPM.x, HPM.y, z + .0052); K.hp.e.rotation_euler.z = -.10; K.hp.nyala(0); K.hl = light('AREA', (HPM.x, HPM.y, z + .05), 0, KN, .10, target=(HPM.x, HPM.y, 3), gl=False)
    if cangkir: K.ck = P.gelas(CK.x, CK.y, K.mj.atas, gaya='cangkir', isi='teh', warna='putih')
    return K
def nyala_hp(K, q): K.hp.nyala(q); K.hl.data.energy = 1.6 * q
def cangkir_di(n, k, g, p, rz=0): M_ = Matrix.Translation(p) @ Matrix.Rotation(rz, 4, 'Z'); n.letak(k, M=M_ @ n._off(k, GLS).inverted(), siku=arah(n, (.7 if k == 'l' else -.7, .2, -1))); n.pegang_gelas(k); n.ikut(k, g.e, GLS)
def duduk_ns(n, t, K, maju=3): duduk_k(n, t * .4, K.kn, maju=maju)
RT = (.36, 1.12, 0)
# ---------- s01-s02
def s01a():
    L = Lorong(True, buka={1: 40}, bilik={1: 1.0}, paku=True, lampu=.75); L.kain(0); L.lb[1].data.color = (1, .62, .28); L.lb[1].data.energy = 60; light('AREA', (-1.25, 1.85, 1.3), 14, (1, .62, .28), .4, target=(.2, 2.8, .8), gl=False); n = nisa((0, 6, 0), 0); isi((.55, 1.5, 2.0), (0, 4.4, 1.2), 9, KN, .6); c = Cam(39); T = DUR('s01a') + .1
    def u(t, d): jalan(n, 'walk', (.10, 7.6), (-.12, 3.55), t, detik=T); mata(n, (-1.0, 1.7, 1.2), .8, x=2); n.ekspresi(takut=.65, kaget=.2, kedip=kd(t)); n.rambut(t, .3); y = n.r.location.y; a, b = shake(t, .007); e = ease(t / d); c.at((.50 + a, 1.05 - .1 * e, 1.44 + b), (-.02, 5.0 - .6 * e, 1.08))
    return u
def s02a():
    L = lorong_tiga(lampu=.8); O = [(sekar(lubang=0), .02, 3.00), (dewi(), -.60, 3.45), (yuli(), .60, 3.45)]; isi((-.4, .9, 2.2), (0, 3.2, 1.2), 22, KN, .7); isi((.7, 1.4, 1.2), (0, 3.2, 1.2), 5, BR, .4); c = Cam(37)
    def u(t, d):
        for i, (m, x, y) in enumerate(O): siap(m, t * .3 + i, x, y, -x * .25); mata(m, (-.45, .4, 1.35), .85, x=3); m.kepala(x=3, z=-6 + 2 * i, y=6 * sin(t * .9 + i)); m.ekspresi(senyum=.9, kedip=0); m.rambut(t, .5)
        a, b = shake(t, .004); e = ease(t / d); c.at((.34 - .50 * e + a, .25 + .1 * e, 1.44 + b), (.0, 3.3, 1.06))
    return u
def s02b():
    L = Lorong(True, buka={1: 40}, bilik={1: 1.0}, paku=True, lampu=.8); L.kain(0); L.lb[1].data.color = (1, .62, .28); n = nisa((.55, 2.6, 0), 0); isi((-.8, 1.7, 1.6), (.55, 2.6, 1.3), 5, (1, .66, .34), .4); isi((.8, 1.6, 1.8), (.55, 2.6, 1.3), 4, KN, .4); c = Cam(56)
    def u(t, d): siap(n, t * .3, .55, 2.6, -.15); q = ease((t - .35) / .5); n.kepala(x=2, z=14 - 58 * q); lirik(n, -.0022 * q, 0); n.ekspresi(takut=.55, kaget=.25 * q, kedip=kd(t)); n.rambut(t, .1); a, b = shake(t, .003); e = ease(t / d); muka_k(c, n, -.15, -56, 1.36 - .10 * e, .05 + b, .0, (a, 0))
    return u
# ---------- s03-s05
def s03a():
    K = kamar_r(.9, buka=50); lorong_r(K); m = ratmi(); isi((-.4, 2.2, 2.2), (.7, .7, 1.1), 20, KN, .7); c = Cam(43)
    def u(t, d):
        q = ease((t - .1) / 1.2); K.p.buka(46 * (1 - q)); siap(m, t * .3, .80, .84 - .26 * q, .04); m.putar('spine_02', 9); m.kepala(x=6, z=-6 * q); upd()
        for k, z in (('l', 1.18), ('r', 1.12)): p = K.p.ketuk('depan', z); f = (K.p.ketuk('belakang', z) - p).normalized(); r = Vector((-f.y, f.x, 0)); r = r if r.x > 0 else -r; m.letak(k, p + r * (.13 if k == 'l' else -.14) - f * .024, (0, .1, 1), f, siku=(1 if k == 'l' else -1, .5, -.8)); m.jari(k, 5, 3)
        m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-.30 + a, 2.62 - .10 * e, 1.46 + b), (.72, .70, 1.06))
    return u
def s03b():
    K = kamar_r(.9); n = nisa((.15, 1.75, 0), .35); muka(n, 4, (.5, -.7, .3), KN); isi((-.5, .5, 1.7), (.2, 1.7, 1.3), 5, BR, .4); c = Cam(74)
    def u(t, d): siap(n, 0, .15, 1.75, .35); n.kepala(x=2, z=-4); w = sin((t - .1) * 6.5); lirik(n, .0004, .0016 * w); n.ekspresi(takut=.45, kaget=.25, kedip=0); n.rambut(t, 0); a, b = shake(t, .002); e = ease(t / d); muka_k(c, n, .35, 42, 1.18 - .08 * e, .02 + b, .02, (a, 0))
    return u
def s04a():
    K = kamar_r(.9); tuas_r(K); m = ratmi(); k = P2.kunci_(); isi((1.3, .9, 2.0), (1.0, .2, 1.1), 5, BR, .3); isi((1.40, 1.1, 1.4), (.98, .45, .95), 5, KN, .3); c = Cam(42); KP = Vector((K.gx, K.gy + .010, 1.128)); tc = max(.75, DUR('s04a') - 1.0)
    def u(t, d):
        siap(m, 0, .80, .62, .0); m.putar('spine_02', 6); m.kepala(x=26, z=10); upd(); a_ = 180 * ease((t - .10) / .45); q = ease((t - tc) / .22); w = ease((t - tc - .15) / .55); p0 = KP + Vector((0, .024 + .11 * q, 0)); S_ = titik(m, 'thigh_l', False) + Vector((.150, -.045, .02)); p = p0.lerp(S_, w); p.y -= 0; p.x += .05 * sin(pi * w); k.location = p; k.rotation_euler = (-1.3 * w, math.radians(a_), 0); m.letak('l', p + Vector((.012, .088 * (1 - w) + .01 * w, -.026 + .075 * w)), Vector((-.10, -.94, .20)).lerp(Vector((-.1, -.25, -1)), w), Vector((-.85, .1, -.35)).lerp(Vector((-1, 0, 0)), w), siku=(.9, .6, -.6)); m.pegang_kunci('l'); m.rambut(0, 0); a, b = shake(t, .003); e = ease(t / d); c.at((1.43 + a, .66 + .02 * e, 1.62 + b), (1.05 - .02 * w, .10 + .16 * w, 1.09 - .07 * w))
    return u
def s04b():
    K = kamar_r(.9, cangkir=False); m, n = ratmi(), nisa(); g = P.gelas(0, 0, 0, gaya='cangkir', isi='teh', warna='putih'); u_ = uap(0, 0, 0); isi((-1.0, 1.2, 2.0), (.45, 1.6, 1.0), 14, KN, .5); c = Cam(35)
    def u(t, d):
        siap(m, t * .3, .40, 1.10, pi); m.putar('spine_02', 8); m.kepala(x=10, z=-3); q = ease((t - .15) / .8); p = Vector((.43, 1.38, 1.02)).lerp(Vector((.45, 1.52, .97)), q); cangkir_di(m, 'r', g, p, 0); m.letak('l', p + Vector((-.055, .0, -.010)), (.1, 1, .1), (.6, 0, .8), siku=(-.7, .1, -1)) if False else None; m.ekspresi(senyum=.6, kedip=kd(t, 4)); m.rambut(t, 0); u_(t, p.x, p.y, p.z + .08)
        duduk_ns(n, t, K, 4); n.kepala(x=2 + 6 * q, z=2); upd(); w = ease((t - .7) / .7); [n.letak(k, Vector((KN_[0] + s_ * (.16 - .085 * w), 1.70 - .09 * w, .66 + .34 * w)), (-s_ * .35 * w, -1, .15), Vector((0, 0, 1)) * w * .3 + Vector((-s_ * w, 0, -(1 - w))), siku=(s_ * .8, .4, -.8)) or n.jari(k, 22, 12) for k, s_ in (('l', 1), ('r', -1))]; n.ekspresi(takut=.4, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-1.28 + .06 * e + a, 1.42, 1.38 + b), (.45, 1.52, 1.02))
    return u
def rt_bicara(m, t, s, sen=.35, rz=None, x=2, z=0): siap(m, t * .3, *RT[:2], yaw(RT, (*KN_, 0)) if rz is None else rz); m.kepala(x=x + 2 * sin(t * 1.9), z=z, y=4 * sin(t * 1.2)); ucap_tokoh(m, 'BU RATMI', s, t, senyum=sen)
def s05a():
    K = kamar_r(.9); m, n = ratmi(RT, pi), nisa(); muka(m, 4, (-.5, .7, .3), KN); c = Cam(56)
    def u(t, d): rt_bicara(m, t, 's05a', .5, x=8); m.rambut(t, 0); duduk_ns(n, t, K); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, m, pi, 40, 1.42 - .10 * e, -.02 + b, .02, (a, 0))
    return u
def s05b():
    K = kamar_r(.9); m, n = ratmi(RT, pi), nisa(); muka(m, 4, (.5, .7, .3), KN); c = Cam(62)
    def u(t, d): rt_bicara(m, t, 's05b', .55, x=8, z=4); q = ease((t - 1.7) / .5); m.kepala(x=8, z=4, y=9 * q); m.rambut(t, 0); duduk_ns(n, t, K); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, m, pi, -38, 1.26 - .14 * e, -.03 + b, .02, (a, 0))
    return u
# ---------- s06-s10 foto
def s06a():
    K = kamar_r(.9, cangkir=False); n = nisa((*KN_, 0), 0); g = P.gelas(0, 0, 0, gaya='cangkir', isi='teh', warna='putih'); u_ = uap(0, 0, 0); muka(n, 5, (-.6, -.6, .1), KN); c = Cam(44)
    def u(t, d): duduk_ns(n, t, K); q = ease((t - .5) / .5); n.kepala(x=6 - 4 * q, z=6 - 30 * q); lirik(n, -.0012 * q, 0); upd(); w = ease(t / .6); p = Vector((KN_[0] - .02, 1.60 + .03 * w, .90 + .05 * w)); p.x -= .03; cangkir_di(n, 'r', g, p, pi); n.letak('l', p + Vector((.062, .030, .020)), (-.10, -.95, .25), (-1, -.1, .1), siku=(.8, .3, -.8)); n.jari('l', 24, 12); u_(t, p.x, p.y, p.z + .08); n.ekspresi(takut=.35, kaget=.45 * q, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-.42 + .04 * e + a, .86, 1.32 + b), (.48, 1.88, 1.07))
    return u
def s06b():
    K = kamar_r(.9); isi((-.2, 1.0, 1.9), (-.3, 0, 1.5), 3.2, BR, .3); isi((-.9, .8, 1.6), (-.3, 0, 1.5), 1.4, KN, .3); c = Cam(56)
    def u(t, d): a, b = shake(t, .002); e = t / d; c.at((-.16 - .05 * e + a, .92 - .22 * e, 1.52 + b), (-.30, .02, 1.505))
    return u
RF = (-.67, .38, 0)
def usap(m, t, K): siap(m, t * .25, *RF[:2], .98); m.putar('spine_02', 4); m.kepala(x=1, z=-4); upd(); q = .5 + .5 * sin(t * 2.2); m.letak('l', (-.482, .085, 1.40 + .07 * q), (.42, -.20, .88), (.25, -.96, 0), siku=(.1, .9, -1)); m.jari('l', 12, 30)
def s07a():
    K = kamar_r(.9, cangkir=False); m, n = ratmi(RF, .9), nisa(); isi((.9, 1.0, 1.9), (-.5, .4, 1.3), 10, KN, .5); c = Cam(43)
    def u(t, d): usap(m, t, K); ucap_tokoh(m, 'BU RATMI', 's07a', t, senyum=.25); m.rambut(t, 0); duduk_ns(n, t, K); pangkuan(n); n.kepala(x=0, z=-26); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((1.10 - .04 * e + a, 2.50, 1.46 + b), (-.42, .42, 1.25))
    return u
def s07b():
    K = kamar_r(.9); m = ratmi(RF, .9); isi((.5, 1.1, 1.8), (-.6, .4, 1.4), 6, KN, .4); isi((.0, 1.4, 2.0), (-.5, .3, 1.4), 3, BR, .3); c = Cam(40)
    def u(t, d): usap(m, t, K); m.kepala(x=1, z=-2 + 3 * sin(t)); ucap_tokoh(m, 'BU RATMI', 's07b', t, senyum=.15, sedih=.30); m.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((.42 - .06 * e + a, 1.02, 1.50 + b), (-.46, .24, 1.42))
    return u
def s08a():
    L = Lorong(True, paku=True, lampu=.9); isi((.3, 7.2, 2.3), (0, 8.9, 1.2), 9, BR, .5); c = Cam(37)
    def u(t, d): L.kain(0, tarik=(.05, 1.1, .5 * sin(t * 2.4))); a, b = shake(t, .004); e = ease(t / d); c.at((-.35 + a, 4.6 + .55 * e, 1.48 + b), (0, 8.8, 1.14))
    return u
def s08b():
    L = Lorong(True, paku=True, lampu=.9); L.kain(0); m = sekar(lubang=0); isi((.1, 6.5, 2.1), (0, 8.3, 1.2), 14, KN, .6); c = Cam(36); T = DUR('s08b') + .15
    def u(t, d): jalan(m, 'walk-female', (-.52, 8.22), (.55, 8.12), t, detik=T); m.kepala(x=3, z=-10); m.ekspresi(senyum=.55, kedip=kd(t, 3)); m.rambut(t, .15); a, b = shake(t, .004); e = ease(t / d); c.at((-.10 + .10 * e + a, 5.55, 1.46 + b), (0, 8.4, 1.12))
    return u
def s09a():
    K = kamar_r(.9); m = ratmi(RF, .9); muka(m, 4, (.7, .5, .3), KN); y1 = yaw(RF, (*KN_, 0)); c = Cam(56)
    def u(t, d): q = ease((t - .15) / .8); siap(m, t * .3, *RF[:2], .9 + (y1 - .9) * .55 * q); m.kepala(x=2, z=30 * (1 - q) * .4 + 26 * q, y=5 * q); ucap_tokoh(m, 'BU RATMI', 's09a', t, senyum=.3 + .3 * q); m.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(m, 'head', False); c.at((.36 - .06 * e + a, .98, 1.42 + b), (h.x + .03, h.y, h.z + .01))
    return u
def s09b():
    K = kamar_r(.9); m = ratmi(RF, pi); y1 = yaw(RF, (*KN_, 0)); muka(m, 4.5, (.2, .8, .2), KN); c = Cam(66)
    def u(t, d): siap(m, t * .3, *RF[:2], y1); m.kepala(x=2, z=0, y=8 * ease((t - .6) / 1.0)); ucap_tokoh(m, 'BU RATMI', 's09b', t, senyum=.65); m.rambut(t, 0); a, b = shake(t, .002); e = ease(t / d); muka_k(c, m, y1, -36, 1.26 - .16 * e, -.02 + b, .02, (a, 0))
    return u
def s10a():
    K = kamar_r(.9, cangkir=False); n = nisa(); g = P.gelas(0, 0, 0, gaya='cangkir', isi='teh', warna='putih'); isi((-.2, .9, 1.2), (.5, 1.9, 1.1), 8, KN, .5); c = Cam(35)
    def u(t, d): duduk_ns(n, t, K, 5); q = ease((t - .3) / 1.9); n.putar('spine_03', 6 * q, 0, 12 * q); mata(n, (-.25, .5, 1.45), .85, x=-2); n.ekspresi(takut=.6, kaget=.15, kedip=0); upd(); p = Vector((.62, 1.62, 1.00)).lerp(Vector((1.00, 1.86, K.mj.atas + .002)), q); p.z += .06 * sin(pi * q); cangkir_di(n, 'l', g, p, pi + .8 * q); n.letak('r', (.40, 1.72, .60), (.2, -1, 0), (0, 0, -1), siku=(-.8, .3, -.5)); n.rileks('r', .7); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((.36 + .05 * e + a, .48, .92 + b), (.76, 1.92, .96))
    return u
# ---------- s11-s15
def s11a():
    K = kamar_r(.9); u_ = uap(CK.x, CK.y, K.mj.atas + .085); isi((.6, 1.7, 1.5), (1.06, 2.16, .8), 2.4, BR, .3); isi((1.35, 1.5, 1.4), (1.06, 2.16, .8), 1.4, KN, .3); c = Cam(56)
    def u(t, d): u_(t); a, b = shake(t, .002); e = ease(t / d); c.at((.72 + .04 * e + a, 1.58, 1.10 - .02 * e + b), (CK.x, CK.y, K.mj.atas + .070))
    return u
def s11b():
    K = kamar_r(.9); n = nisa(); isi((-.6, .7, 2.0), (.5, 1.9, .9), 13, KN, .5); c = Cam(39)
    def u(t, d): q = ease((t - .5) / .9); duduk_ns(n, t, K, 3 + 8 * q); n.r.location.y -= .055 * q; w = ease((t - 1.5) / .3) - .6 * ease((t - 2.6) / .3); n.kepala(x=2, z=-16 + 42 * w); lirik(n, .0024 * w, 0); pangkuan(n); n.ekspresi(takut=.55, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-.72 + .04 * e + a, .48, 1.34 + b), (.50, 1.88, .84))
    return u
def s12a():
    K = kamar_r(.9); m = ratmi(RT, pi); muka(m, 4, (-.4, .8, .2), KN); y1 = yaw(RT, (*KN_, 0)); c = Cam(47)
    def u(t, d): siap(m, t * .3, *RT[:2], y1); s_ = ease((t - .3) / .6); q = ease((t - 1.3) / .5); m.kepala(x=3, z=-22 * q * (t < 2.2) , y=4); ucap_tokoh(m, 'BU RATMI', 's12a', t, senyum=.25 + .5 * s_); upd(); b0 = m.ambil('r'); m.letak('r', (.70, 1.40, 1.13), (.82, .55, -.22), (-.3, .2, -1), siku=(.3, -.5, -1)); m.tunjuk('r'); m.pasang_pose('r', b0, m.ambil('r'), q); m.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-.34 + .04 * e + a, 2.58, 1.42 + b), (.44, 1.14, 1.16))
    return u
def s12b():
    K = kamar_r(.9); m = ratmi(RT, pi); muka(m, 4, (.4, .8, .2), KN); c = Cam(66)
    def u(t, d): rt_bicara(m, t, 's12b', .55, x=5, z=-3); m.rambut(t, 0); a, b = shake(t, .002); e = ease(t / d); muka_k(c, m, pi, 36, 1.28 - .14 * e, -.03 + b, .02, (a, 0))
    return u
def s13a():
    K = kamar_r(.75); isi((.7, 1.4, 1.7), (1.15, 1.8, .75), 2.6, BR, .3); c = Cam(43)
    def u(t, d): q = ease((t - .55) / .08); nyala_hp(K, q); g = .003 * sin(t * 90) * (.55 < t < 1.1); K.hp.e.location.x = HPM.x + g; a, b = shake(t, .003); e = ease(t / d); c.at((.92 + .03 * e + a, 1.40, 1.62 - .14 * e + b), (1.20, 1.80, .74))
    return u
def s13b():
    K = kamar_r(.6); c = Cam(60)
    def u(t, d): nyala_hp(K, 1); a, b = shake(t, .002); e = ease(t / d); c.at((HPM.x - .015 + a, HPM.y - .15, K.mj.atas + .44 - .07 * e + b), (HPM.x + .003, HPM.y + .018, K.mj.atas))
    return u
NT, RN = (1.17, 1.24, 0), (.46, 1.18, 0)      # Nisa membelakangi dinding kanan, Bu Ratmi di depannya
def berdua_r(kuat=1.0): K = kamar_r(.9); m, n = ratmi(RN, pi / 2), nisa(NT, -pi / 2); isi((.55, .35, 1.9), (1.1, 1.24, 1.25), 9 * kuat, KN, .5); return K, m, n
def pose_nt(n, t): siap(n, t * .3, *NT[:2], -pi / 2)
def s14a():
    K, m, n = berdua_r(); c = Cam(47)
    def u(t, d): pose_nt(n, t); q = ease(t / .3); n.putar('spine_02', 5 * q); n.kepala(x=0, z=2); ucap(n, 's14a', t, takut=.45, marah=.15); n.rambut(t, .1); siap(m, t * .3, .18, 1.18, pi / 2); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((.16 + .04 * e + a, .22, 1.40 + b), (1.10, 1.22, 1.18))
    return u
def s14b():
    K, m, n = berdua_r(.7); muka(m, 3.5, (.7, -.4, .2), KN); c = Cam(80)
    def u(t, d): siap(m, t * .3, *RN[:2], pi / 2); q = ease((t - .5) / .6); m.kepala(x=2, z=-2 + 9 * q, y=5 * q); lirik(m, -.0010 + .0036 * q, 0); m.ekspresi(senyum=.35, kedip=0); m.rambut(t, 0); pose_nt(n, 0); n.rambut(0, 0); a, b = shake(t, .002); e = ease(t / d); muka_k(c, m, pi / 2, -40, 1.16 - .14 * e, .02 + b, .02, (a, 0))
    return u
def elus(m, n, t):
    pose_nt(n, t); n.kepala(x=-3, z=5, y=-4); siap(m, t * .3, .62, 1.20, pi / 2); m.kepala(x=2, z=-2, y=4 * sin(t)); upd(); H = titik(n, 'head', False); s_ = .022 * sin(t * 2.4); m.letak('r', (H.x - .070, H.y - .098, H.z + .000 + s_), (.62, .10, .78), (.10, 1, .05), siku=(-.2, -.8, -1)); m.jari('r', 12, 6)
def s15a():
    K, m, n = berdua_r(.8); isi((.6, 2.4, 1.8), (1.0, 1.2, 1.3), 8, KN, .5); c = Cam(42)
    def u(t, d): elus(m, n, t); ucap_tokoh(m, 'BU RATMI', 's15a', t, senyum=.45); n.ekspresi(takut=.8, kaget=.2, kedip=kd(t)); m.rambut(t, 0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((.74 + .03 * e + a, 2.36, 1.14 + b), (.90, 1.20, 1.27))
    return u
def s15b():
    K, m, n = berdua_r(.8); muka(m, 3, (.5, -.6, .2), KN); c = Cam(50)
    def u(t, d): elus(m, n, t); ucap_tokoh(m, 'BU RATMI', 's15b', t, senyum=.6); n.ekspresi(takut=.85, kedip=0); m.rambut(t, 0); n.rambut(t, 0); a, b = shake(t, .002); e = ease(t / d); h = titik(m, 'head', False); c.at((h.x + .60 + a, h.y - .98 + .08 * e, h.z - .10 + b), (h.x + .20, h.y, h.z + .01))
    return u
# ---------- s16-s18 pintu
def s16a():
    K, m, n = berdua_r(); tuas_r(K); c = Cam(39)
    def u(t, d): q = ease((t - .15) / .35); pose_nt(n, t); n.kepala(x=2, z=52 * q); n.ekspresi(takut=.7, kaget=.6 * q, kedip=0); siap(m, t * .3, .55, 1.28, pi / 2); m.kepala(x=2, z=-58 * q); m.ekspresi(senyum=.3 * q, kedip=0); m.rambut(t, 0); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((-.42 + a, .30 + .04 * e, 1.44 + b), (.90, 1.24, 1.10))
    return u
def celah_r(K, kuat=1.0, g=.075):
    for e, s in K.p.daun: e.location.z = g; e.scale.z = 1 - g * .51
    X = K.XP; balok([(X, -.95, -.03, 3.4, 1.7, .06)], tegel(), None, 'lantai_l'); balok([(X, -1.95, 1.2, 3.4, .06, 2.4)], K.m['hj'], None, 'dinding_l'); [light('AREA', (x, -1.2, 1.5), 15 * kuat, BR, .5, target=(X, 0, .02), gl=False) for x in (X - .75, X + .65)]
def s16b():
    K = kamar_r(.25, benda=False, cangkir=False, luar_=.5); celah_r(K, 1.4); O = [(sekar(lubang=0), .75, -.24), (dewi(), .43, -.30), (yuli(), 1.07, -.30)]; isi((.75, .7, .35), (.75, 0, .03), 3.2, KN, .2); isi((.75, -1.3, .5), (.75, -.3, .03), 5, KN, .5); c = Cam(41)
    def u(t, d):
        for i, (m, x, y) in enumerate(O): siap(m, 0, x, y, pi); q = ease((t - .5 * i) / .5); m.r.location.y = y - .30 * (1 - q); m.rambut(0, 0)
        a, b = shake(t, .002); e = ease(t / d); c.at((.92 - .04 * e + a, 1.16 - .20 * e, .110 + b), (.75, -.12, .085))
    return u
def s17a():
    K = kamar_r(.8); lorong_r(K); g = tuas_r(K); m = ratmi(); isi((1.2, 1.7, 2.0), (.7, .6, 1.1), 14, KN, .6); c = Cam(36); tb = .75
    def u(t, d):
        a_ = ease(t / .35); g(28 * a_ * (1 - ease((t - tb) / .3))); q = ease((t - tb) / 1.1); K.p.buka(105 * ease((t - tb - .12) / 1.2)); w = min(1, max(0, (t - tb + .1) / 1.0)); x, y = .93 - .38 * w, .63 + .52 * w; siap(m, t * .3, x, y, .0); m.putar('spine_02', 8 * (1 - w)); m.kepala(x=6 * (1 - q), z=26 * q); upd(); p = K.p.gagang('depan'); b0 = m.ambil('l'); v = 1 - ease((t - tb - .35) / .4)
        if v > 0: m.letak('l', (p.x - .04, p.y + .04, 1.075), (-.2, -.95, -.1), (.0, .1, -1), siku=(.8, .5, -.9)); m.genggam_gagang('l'); m.pasang_pose('l', b0, m.ambil('l'), v)
        m.ekspresi(senyum=.5, kedip=kd(t, 4)); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((1.28 + a, 2.36 - .05 * e, 1.46 + b), (.58, .42, 1.08))
    return u
def s17b():
    K = kamar_r(.25, buka=92, benda=False, cangkir=False, luar_=.55); lorong_r(K); m = sundel((.75, -.42, 0), pi); kd2 = light('AREA', (.75, -1.80, 1.7), 60, BR, .7, target=(.75, 0, 1.0), gl=False); kd3 = light('AREA', (.35, -1.3, 2.4), 24, KN, .4, target=(.75, -.3, 1.4), gl=False); isi((.2, 1.2, .5), (.75, -.4, 1.2), 2.2, BU, .4); c = Cam(37); th = .02
    def u(t, d): f = 1 if t < .25 else (.12 if noise1(t * 6.5, 5) < -.10 else .75 + .25 * sin(t * 37)); kd2.data.energy = 60 * f; kd3.data.energy = 24 * f; siap(m, t * .25, .75, -.40 + .05 * ease(t / d), pi); m.kepala(x=14, z=0, y=9 * ease((t - .9) / 1.6)); m.rambut(t, .7); a, b = shake(t, .004); e = ease(t / d); c.at((.62 + a, 2.05 - .28 * e, .50 + b), (.75, -.30, 1.10))
    return u
def s18a():
    K = kamar_r(.5, buka=165, benda=False, cangkir=False); lorong_r(K); m = sundel((.75, -.1, 0), pi); isi((1.25, .9, 1.6), (.75, -.05, 1.42), 7, KN, .25); isi((.2, .7, 1.2), (.75, -.05, 1.42), 2.5, BU, .3); isi((.75, -1.6, 2.0), (.75, -.1, 1.5), 14, BR, .4); c = Cam(64)
    def u(t, d): siap(m, t * .25, .75, -.08, pi); q = ease((t - 1.6) / .9); m.kepala(x=12 - 9 * q, z=-4 * q, y=5 * sin(t * .9)); m.sibak_ = .22 * q; m.ekspresi(senyum=.35, kedip=0); lirik(m, .0010 * q, 0); m.rambut(t, .5); a, b = shake(t, .002); e = ease(t / d); muka_k(c, m, pi, -22, 1.42 - .30 * e, .01 + b, -.01, (a, 0))
    return u
def s18b():
    K = kamar_r(.7, buka=165); lorong_r(K); m, n = sundel((.75, -.3, 0), pi), nisa(); isi((-.9, 1.2, 2.1), (.8, .8, 1.1), 16, KN, .6); isi((.75, -1.6, 2.1), (.75, 0, 1.3), 14, BR, .4); c = Cam(35); T = DUR('s18b') + .3
    def u(t, d):
        jalan(m, 'walk-female', (.80, -.42), (.70, .56), t, detik=T); m.kepala(x=12, z=10, y=6 * sin(t * 1.3)); m.rambut(t, .5); u_ = min(t, 1.7)
        if t < 1.7: jalan(n, 'walk-backwards', (.58, 1.50), (1.14, 1.42), u_, detik=1.7, mundur=1)
        else: gerak(n, 'walk-backwards', 0, _f=20, ke=('idle-subtle', t, ease((t - 1.7) / .3)))
        n.r.rotation_euler.z = -.85; upd(); mata(n, titik(m, 'head', False), .8, x=0); n.ekspresi(takut=1, kaget=.6, kedip=0); n.rambut(t, .15); a, b = shake(t, .006); e = ease(t / d); c.at((-1.26 + .05 * e + a, 1.98, 1.48 + b), (.78, .86, .98))
    return u
# ---------- s19-s20 pilihan
def s19a():
    K = kamar_r(.6); isi((.6, 1.3, 1.6), (1.15, 1.8, .75), 2, BR, .3); c = Cam(47)
    def u(t, d): nyala_hp(K, .8 + .2 * sin(t * 5)); a, b = shake(t, .004); e = ease(t / d); c.at((.86 + .05 * e + a, 1.50, 1.40 - .16 * e + b), (HPM.x + .02, HPM.y + .02, .74))
    return u
def s19b():
    K = kamar_r(.7); isi((.9, 1.2, 1.9), (1.47, .78, 1.4), 2.6, BR, .3); isi((.8, .4, 1.4), (1.47, .78, 1.4), 1.6, KN, .3); c = Cam(54)
    def u(t, d): K.kg.rotation_euler.x = .16 * sin(t * 3.4) * math.exp(-t * .25); a, b = shake(t, .003); e = ease(t / d); c.at((.62 + .10 * e + a, .98, 1.44 + b), (1.47, .78, 1.355))
    return u
def pilih_ns(n, t): siap(n, t * .3, 1.20, 1.26, -pi / 2)
def s20a():
    K = kamar_r(.7); n = nisa(); muka(n, 5, (-.7, -.3, .2), KN); c = Cam(50)
    def u(t, d): pilih_ns(n, t); nyala_hp(K, 1); q = ease((t - .4) / .3); w = ease((t - 1.4) / .3); n.kepala(x=6, z=-26 * q + 56 * w); lirik(n, -.0018 * q + .0036 * w, 0); n.ekspresi(takut=.85, kaget=.3, kedip=0); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); muka_k(c, n, -pi / 2, 28, 1.24 - .10 * e, .02 + b, .0, (a, 0))
    return u
def s20b():
    K = kamar_r(.7); n = nisa(); isi((.4, 1.4, 1.8), (1.15, 1.6, .9), 7, KN, .4); c = Cam(47)
    def u(t, d): pilih_ns(n, t); nyala_hp(K, 1); n.putar('spine_02', 8); n.kepala(x=24, z=-34); upd(); q = ease((t - .1) / .8); p = Vector((.90, 1.45, 1.04)).lerp(Vector((HPM.x - .02, HPM.y - .165, .865)), q); n.letak('r', p + Vector((.002 * gemetar(t), 0, .002 * gemetar(t + 2))), (.12, .90, -.38), (0, -.3, -1), siku=(-.7, -.2, -.8)); n.jari('r', 12, 4); n.ekspresi(takut=.8, kedip=0); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((.40 + .04 * e + a, 1.98, 1.38 + b), (1.03, 1.70, .82))
    return u
def s20c():
    K = kamar_r(.7); n = nisa(); isi((.6, 1.0, 1.9), (1.45, .8, 1.35), 5, KN, .4); isi((.9, .3, 1.7), (1.45, .8, 1.35), 2.4, BR, .3); c = Cam(47)
    def u(t, d): pilih_ns(n, t); n.kepala(x=-2, z=34); upd(); q = ease((t - .1) / .8); K.kg.rotation_euler.x = .06 * sin(t * 3.4); p = Vector((1.18, 1.02, 1.12)).lerp(Vector((1.425, .925, 1.33)), q); n.letak('l', p + Vector((0, .002 * gemetar(t), .002 * gemetar(t + 2))), (.20, -.92, .20), (.85, .1, .1), siku=(-.5, .2, -1)); n.jari('l', 14, 6); n.ekspresi(takut=.8, kedip=0); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((.50 + .05 * e + a, .62, 1.46 + b), (1.44, .82, 1.335))
    return u
# ---------- sampul
def s90c():
    K = kamar_r(.8, buka=94, benda=False, cangkir=False); lorong_r(K); m, s_ = ratmi(), sundel((.80, -.62, 0), pi); g = P.gelas(0, 0, 0, gaya='cangkir', isi='teh', warna='putih'); isi((.75, -1.7, 2.2), (.8, -.6, 1.2), 20, BR, .4); isi((.4, .7, 1.9), (.8, -.6, 1.3), 9, KN, .4); isi((.7, 2.5, 1.8), (.05, 1.4, 1.25), 9, KN, .4); u_ = uap(0, 0, 0); c = Cam(35)
    def u(t, d): siap(s_, 0, .80, -.55, pi); s_.kepala(x=12, y=8); s_.rambut(0, .3); siap(m, 0, .06, 1.36, pi - .30); m.kepala(x=3, z=14); upd(); p = Vector((.18, 1.66, 1.03)); cangkir_di(m, 'r', g, p, 0); m.letak('l', p + Vector((-.050, .010, -.012)), (.75, .5, .1), (.3, -.1, 1), siku=(-.8, .1, -1)); m.jari('l', 20, 8); u_(.8, p.x, p.y, p.z + .08); m.ekspresi(senyum=.95); m.rambut(0, 0); c.at((.66, 2.95, 1.40), (.20, .75, 1.21))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
