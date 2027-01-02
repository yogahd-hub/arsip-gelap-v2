"""Satu Menit Part 4. Memakai set, tokoh, dan ruang bawah tanah dari menit3; di sini hanya shot dan layar HP baru."""
import os, sys, math, json, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D4 = os.path.join(B, 'menit4')
if 'menit_p3' not in sys.modules: sp = importlib.util.spec_from_file_location('menit_p3', B + '/menit3/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules['menit_p3'] = m_; sp.loader.exec_module(m_)
P3 = sys.modules['menit_p3']; from menit_p3 import *; M, P2, D3 = P3.M, P3.P2, P3.D3
import bpy; from mathutils import Vector, Matrix
pi = math.pi; ATAS = (0, 6.66, 2.4); TURUN = (0, 6.39, 2.2)      # bordes atas; satu anak tangga di bawahnya
def tinggi_anak(y):
    """Permukaan tangga semen, dihaluskan."""
    return max(0, min(2.4, (y - 3.60) / .25 * .2 + .06))
def panggilan():
    from PIL import Image, ImageDraw, ImageFont
    W, H = 540, 1110; im = Image.new('RGB', (W, H), (16, 24, 30)); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(f'{B}/cepat/fonts/Poppins-Bold.ttf', s); d.ellipse((170, 170, 370, 370), fill=(70, 84, 92)); d.ellipse((232, 212, 308, 292), fill=(150, 164, 170)); d.pieslice((200, 296, 340, 436), 180, 360, fill=(150, 164, 170)); d.text((W // 2, 470), 'Pak Surya', font=F(70), fill=(244, 246, 244), anchor='mm'); d.text((W // 2, 550), 'panggilan masuk', font=F(36), fill=(130, 210, 160), anchor='mm'); d.ellipse((60, 830, 200, 970), fill=(200, 44, 44)); d.ellipse((340, 830, 480, 970), fill=(44, 170, 84)); d.line((100, 900, 160, 900), fill=(255, 255, 255), width=20); d.line((384, 902, 404, 924), fill=(255, 255, 255), width=16); d.line((404, 924, 440, 876), fill=(255, 255, 255), width=16); im.save('/dev/shm/tlp.png'); return '/dev/shm/tlp.png'
def layar_muka():
    """Rekaman 'berdua' dengan pantulan samar wajah Rani."""
    from PIL import Image
    a = Image.open(hp_cctv('berdua', '00:16:20', 'v9.png')).convert('RGB'); b = Image.open(D3 + '/cctv/muka_rani.jpg').convert('RGB'); w, h = b.size; b = b.crop((204, 92, 342, 306)).resize((540, 837)); c = Image.new('RGB', a.size, (0, 0, 0)); c.paste(b, (0, 150)); Y, X = np.mgrid[0:a.size[1], 0:a.size[0]]; k = np.clip(2.2 * (1 - ((X - 270) / 235) ** 2 - ((Y - 590) / 390) ** 2), 0, 1)[..., None]; x = np.asarray(a).astype(float) * (1 - .25 * k) + np.asarray(c).astype(float) * .55 * k; Image.fromarray(x.clip(0, 255).astype('uint8')).save('/dev/shm/v10.png'); return '/dev/shm/v10.png'
class Suram(P3.Bawah):
    """Ruang bawah tanah dengan bohlam menyala."""
    def __init__(s, k=1, **a): suasana(.004, (.004, .007, .008), (.002, .003, .004)); super().__init__(2.1 * k, **a); light('AREA', (-.9, .5, 2.2), 5, BL, .6, target=(.1, 2.2, .5), gl=False)
def di_tangga(mode, p=ATAS, rok=True): j = Surya((p[0], p[1], 0), 0, rok, mode); return j
def tegak_di(j, z, t=0): n = j.n; n.diam(t * .1); n.r.location.z = n.z + z
def lampu_atas(k=1): light('AREA', (-.36, 5.9, 4.9), 7 * k, BL, .3, target=(0, 6.66, 4.2), gl=False); light('AREA', (.34, 5.0, 3.2), 7 * k, KN, .3, target=(0, 6.66, 3.9), gl=False)
def pasangan(xr=-.22, xs=.30, y=1.95, rr=.12, rs=-.12, dy=.03):
    """Rani dan Sari berlutut berdampingan menghadap kamera (-Y)."""
    r = Rani((0, 0, 0)); berlutut(r.n, xr, y, rr); s_ = Sari((0, 0, 0)); berlutut(s_.n, xs, y + dy, rs); bpy.context.view_layer.update(); return r, s_
# ---------- shot
def s01a():
    suasana(.004); R = RuangT(.6); r = Rani((*UB, 0), MK - .25); n = r.n; h = titik(n, 'head', False); light('AREA', (1.6, 8.6, 1.9), 1.7, KN, .4, target=tuple(h), gl=False); light('AREA', tuple(h + Vector((-.34, -.12, -.30))), .32, HJ, .12, target=tuple(h + Vector((0, 0, .03))), gl=False); light('AREA', (2.0, 10.4, 1.7), 2, BL, .4, target=tuple(h), gl=False); c = Cam(62)
    def u(t, d): n.diam(t * .3); q = ease((t - 1.5) / .8); n.kepala(x=14 * (1 - q) - 1, z=4 * q); n.ekspresi(marah=.30 * q, senyum=.22 * q, takut=.25 * (1 - q), kedip=kd(t)); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((1.42 + .10 * e + a, 8.86, h.z + .02 + b), (h.x - .02, h.y, h.z + .035))
    return u
def s02a():
    suasana(.004); R = RuangT(.6); light('AREA', (2.3, 8.0, 2.3), 3.0, KN, .4, target=(1.0, 5.8, 1.7), gl=False); return lewat_bahu(hp_cctv('rani_tangga', '00:11:50', 'w1.png'), -1, 50, .86, .8)
def s03a():
    suasana(.004); K = Kamar(kursi=None, layar=P2.LY2, pintu=1.45); R = RuangT(.8); r = Rani((1.55, 7.9, 0), 0); n = r.n; a0, a1 = Vector((1.50, 7.7)), Vector((.86, 5.2)); dr = a1 - a0; Lg = dr.length; rz = math.atan2(dr.x, -dr.y); n.r.rotation_euler.z = rz; light('AREA', (-.4, 5.0, 2.1), 7, KN, .5, target=(1.1, 6.6, 1.1), gl=False); light('AREA', (.75, 4.3, 1.7), 2.5, HJ, .4, target=(1.0, 6.0, 1.1), gl=False); c = Cam(34)
    def u(t, d): j = min(Lg, Lg * t / (d + .1)); p = a0 + dr * (j / Lg); n.r.location.x, n.r.location.y = p; n.langkah(j, 0, .6); n.kepala(z=5 * sin(t * .8), x=2); n.ekspresi(marah=.2, takut=.25, kedip=kd(t)); r.akhir(t, .1); a, b = shake(t, .006); e = ease(t / d); c.at((.05 + a, 4.35, 1.42 + b), (p.x - .04, p.y, 1.10))
    return u
def s03b():
    suasana(.004); R = RuangT(.45); u, e, bh = hp_dekat(hp_cctv('jas_jaga', '00:12:10', 'w2.png'), z0=.50, z1=.41); return u
def s04a():
    suasana(.004); K = Kamar(kursi=None, layar=P2.LY2, pintu=1.50); K.l.data.energy = 12; R = RuangT(.9); j_ = Surya((.72, 5.55, 0), 0); jn = j_.n; r = Rani((1.70, 6.45, 0), -.55); n = r.n; light('AREA', (-.8, 6.4, 2.2), 9, KN, .5, target=(1.2, 5.6, 1), gl=False); tb = (M_J('s04a', 'baru') or 1.9); V = 1.0; c = Cam(27); a0, a1 = Vector((1.70, 6.45)), Vector((2.05, 9.2)); dr = a1 - a0; Lg = dr.length; r1 = math.atan2(dr.x, -dr.y)
    def u(t, d):
        j = min(2.75, V * t); y = 5.55 - j; jn.r.location.x, jn.r.location.y = .72 - .25 * ease((3.6 - y) / .8), y; g = M.tunduk(y - 4.03)
        if j < 2.75: jn.langkah(j, .05, .4)
        else: jn.diam(t * .1); jn.r.location.z = jn.z
        jn.putar('spine_02', 28 * g); jn.kepala(x=10 + 24 * g); j_.ayun(j, t); j_.akhir()
        w = ease((t - tb) / .38); q = max(0, t - tb - .28); s_ = min(Lg, 1.9 * q); p = a0 + dr * (s_ / Lg); n.r.location.x, n.r.location.y = p; n.r.rotation_euler.z = -.55 + (r1 + .55) * w
        if s_ > 0: n.langkah(s_, .45, 1)
        else: n.diam(t * .3); n.r.location.z = n.z
        n.kepala(x=2, z=-8 * (1 - w)); n.ekspresi(takut=.4, marah=.2); r.akhir(t, .3); a, b = shake(t, .007); c.at((-.55 + a, 9.05, 1.62 + b), (1.10 + 1.0 * ease((t - tb - .2) / .8), 5.9 + 1.75 * ease((t - tb - .2) / .8), 1.08))
    return u
def s05a():
    suasana(.004); R = RuangT(.7); r = Rani((2.40, 9.22, 0), pi / 2 - .30); n = r.n; berlutut(n, 2.40, 9.22, pi / 2 - .30, 12); light('AREA', (1.5, 8.2, 1.7), 5, KN, .4, target=(2.95, 9.2, .8), gl=False); light('AREA', (2.9, 9.3, .5), .0, BL, .2, target=(2.5, 9.1, .8), gl=False); to = (M_J('s05a', 'gudang') or 3.0) + .3; kn = lambda q: (R.kecil(q), bpy.context.view_layer.update(), R.kn.matrix_world.translation.copy())[2]; V = [raih2(n, 'r', kn(q) + Vector((-.035, 0, .01)), 'middle_01') for q in (0, .28, .56)]; R.kecil(0); c = Cam(40); H_ = bpy.context.view_layer
    def u(t, d): q = ease((t - to) / 1.7); berlutut(n, 2.40, 9.22, pi / 2 - .30, 12); n.kepala(x=6, z=-6); R.kecil(.56 * q); v = campur(V[0], V[1], q * 2) if q < .5 else campur(V[1], V[2], q * 2 - 1); v0 = (-8, -10, -20, 0); pasang(n, 'r', campur(v0, v, ease((t - to + 1.2) / .7))); n.jari('r', 46); n.ekspresi(takut=.3, kedip=kd(t)); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((1.62 + .14 * e + a, 8.12 + .10 * e, 1.12 + b), (2.74, 9.10, .72))
    return u
def s06a():
    G = Suram(1.1, pintu=0); r = Rani((0, 6.3, 0), 0); n = r.n; light('AREA', (0, 7.3, 5.0), 9, BL, .4, target=(0, 5.2, 1.8), gl=False); light('AREA', (.3, 5.2, 3.9), 5, KN, .3, target=(0, 5.2, 1.2), gl=False); V = .36; c = Cam(26)
    def u(t, d):
        y = 6.45 - V * t; n.r.location.x = .03 * sin(t * 2); n.r.location.y = y; n.langkah(V * t * 1.15, 0, .35); n.r.location.z += tinggi_anak(y + .02); vl = (-24, 34, -30, 0); pasang(n, 'l', vl); n.jari('l', 8); n.kepala(x=18, z=4 * sin(t)); r.akhir(t, .1); G.A.update(t); a, b = shake(t, .006); e = ease(t / d); c.at((.10 + a, 7.35 - .25 * e, 4.62 - .10 * e + b), (0, 4.75 - .3 * e, 1.75 - .2 * e))
    return u
def pelukan():
    r = Rani((0, 0, 0)); s_ = Sari((0, 0, 0)); n, m = r.n, s_.n
    def pose(t=0, g=0): berlutut(n, -.185, 2.06, pi / 2, 4); berlutut(m, .185, 1.86, -pi / 2, 5); n.kepala(x=8, z=0, y=0); m.kepala(x=2, z=8, y=0); m.putar('spine_03', 3 + 1.6 * sin(t * 6) * g)
    pose(); bpy.context.view_layer.update(); ps, pr = titik(m, 'spine_03', False), titik(n, 'spine_03', False); v = dict(rl=raih2(n, 'l', ps + Vector((.150, .05, .02)), 'middle_01'), rr=raih2(n, 'r', ps + Vector((.150, .10, -.06)), 'middle_01'), sl=raih2(m, 'l', pr + Vector((-.165, -.10, .04)), 'middle_01'), sr=raih2(m, 'r', pr + Vector((-.165, -.05, -.05)), 'middle_01'))
    def u(t): pose(t, 1); pasang(n, 'l', v['rl']); pasang(n, 'r', v['rr']); pasang(m, 'l', v['sl']); pasang(m, 'r', v['sr']); [x.jari(h, 18) for x in (n, m) for h in 'lr']
    return r, s_, u
def s07a():
    G = Suram(1.1); r, s_, pk = pelukan(); light('AREA', (-1.0, .9, 1.5), 3.2, KN, .5, target=(0, 1.95, .85), gl=False); c = Cam(40); t1 = M_J('s07a', 'ran') or 2.0
    def u(t, d):
        pk(t); s_.n.bicara(t, sedih=.7, senyum=.15) if t1 < t < t1 + 2.0 else s_.n.ekspresi(sedih=.75, kedip=1 if t < t1 else kd(t)); r.n.ekspresi(takut=.25, sedih=.3, kedip=kd(t)); r.akhir(t); s_.akhir(t); G.A.update(t); a, b = shake(t, .005); e = ease(t / d); c.at((-.95 + .08 * e + a, .42 + .12 * e, 1.18 + b), (.02, 1.95, .80))
    return u
def hadap(xr=-.34, xs=.34, y=1.95): r = Rani((0, 0, 0)); berlutut(r.n, xr, y, pi / 2 - .12); s_ = Sari((0, 0, 0)); berlutut(s_.n, xs, y, -pi / 2 + .12); bpy.context.view_layer.update(); return r, s_
def s08a():
    G = Suram(1.0); r, s_ = hadap(); n = s_.n; h = titik(n, 'head', False); light('AREA', tuple(h + Vector((-.7, -.6, .25))), 1.7, KN, .3, target=tuple(h), gl=False); r.akhir(0); c = Cam(62); te = (M_J('s08a', 'seminggu') or 2.4) + .55
    def u(t, d): berlutut(n, .34, 1.95, -pi / 2 + .12, 6 + 1.2 * sin(t * 2)); n.kepala(x=6 + 8 * ease((t - te) / .8), z=-6 - 4 * sin(t * .9)); n.bicara(t, sedih=.85, takut=.2) if t < te else n.ekspresi(sedih=.9, takut=.25, kedip=kd(t)); s_.akhir(t); a, b = shake(t, .004); e = ease(t / d); q = titik(n, 'head', False) if t == 0 else h; c.at((h.x - .98 + .08 * e + a, h.y - .50, h.z + .06 + b), (h.x - .03, h.y - .01, h.z + .015))
    return u
def s08b():
    G = Suram(1.0); r, s_ = hadap(-.36, .30); n = r.n; h = titik(n, 'head', False); light('AREA', tuple(h + Vector((.6, -.7, .2))), 1.8, KN, .3, target=tuple(h), gl=False); s_.n.kepala(x=12); s_.akhir(0); c = Cam(56)
    def u(t, d): berlutut(n, -.36, 1.95, pi / 2 - .12, 2); n.kepala(x=2, z=4); q = ease((t - .9) / .8); n.ekspresi(kaget=.30 * q, takut=.30 + .35 * q, kedip=0 if t > .8 else kd(t)); r.akhir(t); G.A.update(t); a, b = shake(t, .004); e = ease(t / d); c.at((.98 - .10 * e + a, 1.52 + .02 * e, 1.20 + b), (h.x + .03, h.y, h.z + .02))
    return u
def pegang_lutut(n, img, x, y, rz, **k):
    """HP di depan dada saat berlutut."""
    return pegang(n, img, k.pop('ms', (-.42, .80, .62)), k.pop('off', (-.04, -.31, .80)), 'r', **k)
def s09a():
    G = Suram(.8); r = Rani((0, 0, 0)); n = r.n; pz = lambda: (berlutut(n, .10, 1.7, 0), n.kepala(x=22)); pz(); P, ms, V, l, e_ = pegang_lutut(n, panggilan(), .1, 1.7, 0, cahaya=.45); light('AREA', tuple(P + Vector((-.6, .3, .7))), 1.0, KN, .3, target=tuple(P), gl=False); tb = M_J('s09a', 'bunyi') or 4.0; tm = tb - .35; bh = next(m for m in bpy.data.materials if m.name.startswith('hp_i')); em = bh.node_tree.nodes['em']; c = Cam(64, fstop=8); p0 = e_.matrix_world.translation.copy()
    def u(t, d): pz(); genggam_hp(n, V); on = ease((t - tm) / .12); em.inputs[1].default_value = .0005 + 1.15 * on; l.data.energy = .45 * on; e_.location = p0 + ms * 0 + Vector((.0016 * sin(t * 95) * (1 if t > tm and (t * 1.4) % 1 < .6 else 0), 0, 0)); r.akhir(t); a, b = shake(t, .003); f = ease(t / d); p = P + ms * (.60 - .12 * f) + Vector((a, 0, b)); c.at(tuple(p), tuple(P))
    return u
def telepon_lutut(r, x, y, rz):
    """hpt dihitung saat berlutut."""
    berlutut(r.n, x, y, rz); r.hpt('r'); return r
def s10a():
    G = Suram(1.0); r, s_ = pasangan(); telepon_lutut(r, -.22, 1.95, .12); n, m = r.n, s_.n; light('AREA', (.3, .5, 1.6), 3.6, KN, .5, target=(.05, 1.95, .9), gl=False); vm = tutup_dada(m); c = Cam(37)
    def u(t, d): berlutut(n, -.22, 1.95, .12, 2); r.telepon(); n.kepala(x=2, z=10 * ease((t - 2.6) / .5)); n.ekspresi(takut=.55, kaget=.2 * ease((t - 2.6) / .3), kedip=kd(t)); r.akhir(t); berlutut(m, .30, 1.98, -.30, 6 + sin(t * 3)); [pasang(m, h, vm[h]) for h in 'lr']; [m.jari(h, 40) for h in 'lr']; m.kepala(x=4, z=-14 + 20 * sin(t * 6.2) * ease((t - .7) / .4)); m.ekspresi(takut=1, sedih=.5, kedip=kd(t, 4)); s_.akhir(t, .12); G.A.update(t); a, b = shake(t, .005); e = ease(t / d); c.at((.05 + a, .12 + .14 * e, 1.12 + b), (.04, 1.95, .80))
    return u
def tutup_dada(m): bpy.context.view_layer.update(); rz = m.r.rotation_euler.z; f = Vector((math.sin(rz), -math.cos(rz), 0)); l = Vector((math.cos(rz), math.sin(rz), 0)); p = titik(m, 'spine_03') + f * .175 + Vector((0, 0, -.02)); return {'l': raih2(m, 'l', p - l * .01, 'middle_01'), 'r': raih2(m, 'r', p + l * .01 + Vector((0, 0, -.045)), 'middle_01')}
def s11a():
    G = Suram(1.0); r = Rani((0, 0, 0)); telepon_lutut(r, 0, 1.95, .35); n = r.n; h = titik(n, 'head', False); light('AREA', tuple(h + Vector((-.7, -.8, .2))), 1.8, KN, .3, target=tuple(h), gl=False); c = Cam(66)
    def u(t, d): berlutut(n, 0, 1.95, .35); r.telepon(); n.kepala(x=0, z=0); q = ease((t - (M_J('s11a', 'dobel') or 1.3)) / .6); n.ekspresi(takut=.5 + .3 * q, kaget=.25 * q, kedip=kd(t)); mata(n, -.005 * ease((t - 2.3) / .3)); r.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((h.x - .66 + a, h.y - 1.0 + .08 * e, h.z + .04 + b), (h.x - .035, h.y, h.z + .01))
    return u
def mata(n, dx):
    for k in ('iris', 'pupil'):
        if k in n.o: n.o[k].location.x = dx
def s11b():
    G = Suram(.8); light('AREA', (.2, 3.4, 1.6), 2.0, KN, .3, target=(0, 5.0, 1.4), gl=False); c = Cam(27)
    def u(t, d): a, b = shake(t, .005); e = ease(t / d); c.at((.06 + a, 2.75 + .22 * e, .55 + b), (0, 6.4, 2.95))
    return u
def s12a():
    G = Suram(.9); lampu_atas(1.6); j_ = di_tangga('gelap'); n = j_.n; j_.n.r.location.z = n.z + 2.4; j_.hpt('r'); c = Cam(33)
    def u(t, d): tegak_di(j_, 2.4, t); n.kepala(x=14); j_.telepon(); j_.ayun(0, 0); j_.akhir_hp(); a, b = shake(t, .005); e = ease(t / d); c.at((.08 + a, 2.75 + .55 * e, .90 + .20 * e + b), (0, 6.66, 3.36 + .10 * e))
    return u
def s13a():
    G = Suram(.8); j_ = di_tangga('buka'); n = j_.n; tegak_di(j_, 2.4); n.kepala(x=8); j_.akhir(0); bpy.context.view_layer.update(); h = titik(n, 'head', False); H = n.m; ku = light('AREA', tuple(h + Vector((.42, -.75, .12))), 5.0, KN, .25, target=tuple(h + Vector((0, 0, .06))), gl=False); light('AREA', tuple(h + Vector((-.40, -.05, .55))), 14, BL, .25, target=tuple(h), gl=False); lk = light('AREA', tuple(h + Vector((-.38, -1.1, -.1))), 0, KN, .3, target=tuple(h), gl=False)
    top = lambda q: j_.hd.matrix_world @ Vector((0, H['cy'] - H['b'] * .55, H['ez'] + (H['top'] - H['ez']) * 1.28)); sisi = lambda k: j_.hd.matrix_world @ (lambda o: o.data.vertices[int(np.argmin(np.linalg.norm(j_.V0[0][1] - np.array([k * H['a'] * 1.36, H['cy'] - H['b'] * .55, H['ez'] + .07]), axis=1)))].co)(j_.V0[0][0]); VR, VL = [], []
    for q in (0, .35): j_.q = q; j_.akhir(0); bpy.context.view_layer.update(); VL.append(raih2(n, 'l', sisi(1) + Vector((-.005, -.01, 0)), 'middle_02')); VR.append(raih2(n, 'r', sisi(-1) + Vector((.005, -.01, 0)), 'middle_02'))
    tb = (M_J('s13a', 'tudungnya') or .7) + .15; c = Cam(60)
    def u(t, d):
        q = ease((t - tb) / 1.7); tegak_di(j_, 2.4, t); n.kepala(x=8 - 4 * q, z=0, y=0); j_.q = q; naik = ease((t - .05) / .55); v0 = {'l': (-10, 10, -24, 0), 'r': (-10, -10, -24, 0)}; lep = ease((t - tb - .95) / .9)
        for k, W in (('l', VL), ('r', VR)): v = campur(W[0], W[1], min(1, q / .35)); pasang(n, k, campur(campur(v0[k], v, naik), v0[k], lep)); n.jari(k, 42)
        n.ekspresi(senyum=1, tertawa=.30, kedip=0); ku.data.energy = .55 + 4.5 * ease((q - .12) / .8); lk.data.energy = 4.0 * ease((t - tb - .9) / 1.2); j_.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((h.x + .16 + a, h.y - 1.55 + .28 * e, h.z - .10 + b), (h.x, h.y, h.z + .055))
    return u
def s14a():
    G = Suram(.9); lampu_atas(1.3); j_ = di_tangga('buka'); n = j_.n; j_.q = 1; h = titik(n, 'head', False) + Vector((0, 0, 2.4)); light('AREA', tuple(h + Vector((.38, -1.0, .05))), 6, KN, .3, target=tuple(h), gl=False); c = Cam(44)
    def u(t, d): tegak_di(j_, 2.4, t); q = ease((t - .15) / .8); n.kepala(x=8, y=16 * q, z=0); n.bicara(t, senyum=.9, tertawa=.2) if t < 1.75 else n.ekspresi(senyum=1, tertawa=.30); j_.ayun(0, 0); j_.akhir(t); a, b = shake(t, .003); c.at((h.x + .10 + a, h.y - 1.95, h.z - .22 + b), (h.x, h.y, h.z - .16))
    return u
def s14b():
    G = Suram(.9); light('AREA', (.4, 5.0, 3.3), 12, KN, .3, target=(0, 6.5, 2.5), gl=False); light('AREA', (-.4, 5.6, 2.9), 5, BL, .3, target=(0, 6.5, 2.5), gl=False); j_ = di_tangga('buka'); n = j_.n; j_.q = 1; tt = (M_J('s14b', 'turun') or .6) - .1; c = Cam(40)
    def u(t, d):
        q = ease((t - tt) / .55); w = ease((t - tt - .55) / .55); n.diam(0); n.r.location.y = 6.66 - .27 * (.45 * q + .55 * w); n.putar('thigh_r', -26 * sin(pi * min(1, q * .72)) * (1 - w) - 0, -4); n.putar('calf_r', 22 * sin(pi * q) + 0); n.putar('thigh_l', 14 * q * (1 - w), 4); n.putar('calf_l', 20 * q * (1 - w) + 26 * sin(pi * w)); n.r.location.z = n.z + 2.4 - .2 * (.35 * q + .65 * w) ; j_.ayun(.15 * sin(pi * w), 0); j_.akhir(t); a, b = shake(t, .003) ; k = .012 * math.exp(-max(0, t - tt - 1.0) * 6) * (t > tt + 1.0); c.at((.30 + a, 4.80, 2.74 + b - k), (0, 6.45, 2.56))
    return u
def s15a():
    G = Suram(1.0); r, s_ = pasangan(-.18, .27, 1.95, .10, -.55); n, m = r.n, s_.n; P, ms, V, l, e_ = pegang(n, None, (0, .74, .67), (-.02, -.31, .78), 'r', .8, HJ); bpy.context.view_layer.update(); ar = titik(n, 'lowerarm_l', False); vm = {'l': raih2(m, 'l', ar + Vector((.045, -.03, .03)), 'middle_01'), 'r': raih2(m, 'r', ar + Vector((.045, -.04, .09)), 'middle_01')}; light('AREA', (.3, .4, 1.9), 3.0, KN, .5, target=(.05, 1.9, .8), gl=False); c = Cam(36)
    def u(t, d): berlutut(n, -.18, 1.95, .10, 4); n.kepala(x=26, z=0); genggam_hp(n, V); n.ekspresi(takut=.6, kaget=.15, kedip=kd(t)); r.akhir(t); berlutut(m, .27, 1.98, -.55, 6); [pasang(m, h, vm[h]) for h in 'lr']; [m.jari(h, 40) for h in 'lr']; m.kepala(x=18, z=-22); m.ekspresi(takut=.8, sedih=.5, kedip=kd(t, 4)); s_.akhir(t); G.A.update(t); a, b = shake(t, .005); e = ease(t / d); c.at((-.10 + a, .50 + .10 * e, 2.12 - .05 * e + b), (.05, 1.85, .72))
    return u
def layar_lutut(img, z0, z1, pudar=False):
    G = Suram(.7); r = Rani((0, 0, 0)); n = r.n; pz = lambda: (berlutut(n, .10, 1.7, 0), n.kepala(x=22)); pz(); P, ms, V, l, e_ = pegang_lutut(n, img, .1, 1.7, 0, cahaya=.45, wr=HJ); light('AREA', tuple(P + Vector((-.6, .3, .7))), .8, KN, .3, target=tuple(P), gl=False); c = Cam(66, fstop=8)
    def u(t, d): pz(); genggam_hp(n, V); r.akhir(t); a, b = shake(t, .003); f = ease(t / d); p = P + ms * (z0 + (z1 - z0) * f) + Vector((a, 0, b)); c.at(tuple(p), tuple(P))
    return u
def s16a(): return layar_lutut(hp_cctv('berdua', '00:16:20', 'w3.png'), .52, .36)
def s17a():
    G = Suram(1.0, depan=False); r = Rani((.60, 2.55, 0), .45); n = r.n; light('AREA', (.2, .9, 2.0), 4.5, KN, .5, target=(.6, 2.6, 1.2), gl=False); c = Cam(30); tk = M_J('s17a', 'saklar') or 1.3
    def u(t, d): n.diam(t * .3); q = ease((t - tk + .6) / .6); n.kepala(z=58 * q, x=2); n.putar('spine_02', 0, 0, 10 * q); n.ekspresi(takut=.45, kaget=.15 * q, kedip=kd(t)); r.akhir(t, .1); G.A.update(t); G.lg.data.energy = .55; a, b = shake(t, .005); e = ease(t / d); c.at((.62 + .06 * e + a, .10 + .14 * e, 1.42 + b), (1.02, 2.3, 1.22))
    return u
def s17b():
    G = Suram(.9); lampu_atas(1.4); j_ = di_tangga('buka', TURUN); n = j_.n; j_.q = 1; tegak_di(j_, 0); bpy.context.view_layer.update(); n.r.location.z = n.z; P, ms, V, l, e_ = pegang(n, None, (.06, .62, .78), (-.08, -.42, 1.66), 'r', 1.6, HJ, (.02, .02, .022)); e_.matrix_world.translation += Vector((0, 0, 2.2)); l.location.z += 2.2; c = Cam(35)
    def u(t, d): tegak_di(j_, 2.2, t); n.putar('spine_03', 5); n.kepala(x=26); genggam_hp(n, V); n.ekspresi(senyum=1); j_.ayun(0, 0); j_.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.12 + a, 3.15 + .30 * e, 1.45 + .1 * e + b), (0, 6.39, 3.42))
    return u
def s18a():
    G = Suram(1.0); r = Rani((.02, 1.75, 0), 0); n = r.n; j_ = di_tangga('gelap', TURUN); tegak_di(j_, 2.2); j_.akhir(); h = titik(n, 'head', False); light('AREA', tuple(h + Vector((.6, -.9, .2))), 2.4, KN, .3, target=tuple(h), gl=False); light('AREA', tuple(h + Vector((-.6, -.5, -.3))), .5, HJ, .2, target=tuple(h), gl=False); lampu_atas(1.0); c = Cam(50)
    def u(t, d): n.diam(t * .3); n.kepala(x=0, z=0, y=3 * sin(t * .7)); n.bicara(t * .8, takut=.45) if t < 4.9 else n.ekspresi(takut=.5, kedip=kd(t)); r.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((h.x + .02 + a, h.y - 1.22 + .16 * e, h.z - .02 + b), (h.x, h.y, h.z + .015))
    return u
def s19a():
    G = Suram(.9); r = Rani((1.02, 2.20, 0), pi / 2 - .20); n = r.n; v = raih2(n, 'r', Vector((1.350, 2.0, 1.385)), 'middle_01'); n.diam(); n.kepala(x=6); pasang(n, 'r', v); n.jari('r', 48); r.akhir(0); light('AREA', (.6, 1.2, 1.9), 3.0, KN, .3, target=(1.45, 2.0, 1.35), gl=False); c = Cam(45)
    return lambda t, d: c.at((.42, 1.55, 1.50), (1.43, 2.0, 1.375))
def s19b(): u = layar_lutut(layar_muka(), .40, .40); return lambda t, d: u(1, 5)
try: KATA = json.load(open(D4 + '/kata.json'))
except Exception: KATA = {}
def M_J(s, k): return KATA.get(s, {}).get(k, 0)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
