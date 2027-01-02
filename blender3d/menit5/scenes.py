"""Satu Menit Part 5 (tamat). Memakai set dan tokoh menit..menit4; baru: grendel pintu kecil, HP di kantong jas, kucing di layar HP."""
import os, sys, math, json, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D5 = os.path.join(B, 'menit5')
if 'menit_p4' not in sys.modules: sp = importlib.util.spec_from_file_location('menit_p4', B + '/menit4/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules['menit_p4'] = m_; sp.loader.exec_module(m_)
P4 = sys.modules['menit_p4']; from menit_p4 import *; P3, P2, M, D3 = P4.P3, P4.P2, P4.M, P4.D3
import bpy; from mathutils import Vector, Matrix
pi = math.pi; RN, SN = (-1.18, 1.78), (-1.20, 1.30)      # Rani dan Sari menempel di dinding kiri, menghadap +X
def nyala(nama, k):
    """Atur terang bahan bercahaya (semua salinannya)."""
    for m in bpy.data.materials:
        if m.name.split('.')[0] == nama: q = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED').inputs['Emission Strength']; m['e0'] = m.get('e0', q.default_value); q.default_value = m['e0'] * k
def halus(o):
    for k, q in (('baju', 170), ('celana', 40)):
        m = o.n.o[k].modifiers; m['halus'].iterations = q; m['longgar'].strength += .010 if k == 'baju' else .004
class Rani(M.Rani):
    def __init__(s, *a, **k): super().__init__(*a, **k); halus(s)
class Sari(P3.Sari):
    def __init__(s, *a, **k): super().__init__(*a, **k); halus(s)
def kusam():
    """Dinding basah tidak memantulkan wajah."""
    for m in bpy.data.materials:
        if m.name.split('.')[0] in ('lumut', 'semen_basah'): q = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED').inputs; q['Coat Weight'].default_value = 0; [m.node_tree.links.remove(l) for l in list(q['Roughness'].links)]; q['Roughness'].default_value = .8
class Gelap(P3.Bawah):
    """Ruang bawah tanah setelah listriknya mati: cahaya biru redup saja."""
    def __init__(s, k=1, **a): suasana(.004, (.003, .006, .011), (.001, .002, .004)); super().__init__(0, **a); kusam(); s.lg.data.energy = 0; nyala('led_s', 0); nyala('led_c', 0); nyala('bohlam_c', 0); s.sk.rotation_euler.y = -1.25; light('AREA', (1.1, .5, 2.2), 7 * k, BL, .6, target=(-.6, 2.0, .7), gl=False); light('AREA', (0, 6.9, 5.0), 13 * k, BL, .5, target=(0, 4.8, 1.2), gl=False)
class RuangG(P3.RuangT):
    """Ruang tengah + grendel besi di sisi luar pintu kecil."""
    def __init__(s, *a, **k):
        super().__init__(*a, **k); b = mat('besi_g', (.20, .19, .18), .42, color2=(.12, .075, .045), nscale=14, metal=.75, bump=.2, bscale=60); z = .93; balok([(-.018, -.50, z, .008, .15, .085)], b, s.pk, 'alas_g', .002); [torus(.0155, .0045, b, s.pk, (-.031, y, z), 'Y', 24, 8) for y in (-.455, -.545)]; balok([(2.952, 8.905, z, .016, .050, .085)], b, None, 'alas_k', .002); torus(.0155, .0045, b, None, (2.938, 8.905, z), 'Y', 24, 8); s.gr = empty('grendel', (-.031, -.36, z), s.pk); tube([(0, -.115, 0), (0, .12, 0)], .0095, b, s.gr); tube([(0, .06, 0), (-.045, .06, .012)], .0085, b, s.gr); ball((-.050, .06, .013), .0135, b, s.gr, 3); s.kunci(1)
        for o in bpy.context.scene.objects:
            if o.parent == s.gr: o['tempel'] = 1
    def kunci(s, q): s.gr.location.y = -.36 - .17 * q       # 1 = mentok, tergerendel
def turun_tangga(j_, t, T, y0, z0, dy, dz):
    """Turun setapak demi setapak: T = waktu mulai tiap langkah."""
    n = j_.n; n.diam(0); y, z, a = y0, z0, 0
    for i, (tk, b, c_) in enumerate(zip(T, dy, dz)):
        q = min(1, max(0, (t - tk) / .62)); w = ease(q); y -= b * w; z -= c_ * ease((q - .35) / .65); k = 'lr'[i % 2]
        if 0 < q < 1: h = sin(pi * q); n.putar('thigh_' + k, -24 * h, 0); n.putar('calf_' + k, 26 * h); a = .12 * h; o = 'rl'[i % 2]; n.putar('thigh_' + o, 8 * h, 0); n.putar('calf_' + o, 10 * h)
    n.r.location.y = y; n.r.location.z = n.z + z; j_.ayun(a, 0); return y, z
def kantong(j_, sisi=1):
    """HP menyala di kantong jas. Mengembalikan (lampu, atur(k), letak dunia)."""
    S_ = j_.S; T = -pi / 2 + .50 * sisi; zt, zb = j_.zp + .17 * S_, .34 * S_; A_ = .27; P = Vector((.226 * S_ * cos(T), j_.yp + .186 * S_ * sin(T), zt + (zb - zt) * A_)); e = empty('kantong', tuple(P), j_.n.r); e.rotation_euler.z = T + pi / 2; e['tempel'] = 1
    kain = mat('kain_kantong', (.006, .0065, .007), .8, emit=(.62, .80, 1), power=.016); O = [box((0, -.012, -.030), (.115, .014, .150), kain, e, .006, seg=2), box((0, -.004, .036), (.062, .008, .040), mat('hp_kantong', (0, 0, 0), .3, emit=(.80, .92, 1), power=5), e, .003, seg=2), box((0, -.017, .038), (.120, .008, .012), j_.M, e, .004, seg=2)]; [o.__setitem__('tempel', 1) for o in O]; bpy.context.view_layer.update(); l = light('POINT', (0, 0, 0), 1.5, (.80, .91, 1), .02); l.parent = e; l.location = (0, -.03, .135); l.visible_glossy = False
    def atur(k): l.data.energy = 1.5 * k; nyala('kain_kantong', k); nyala('hp_kantong', k)
    return l, atur, e
def berdua_dinding():
    r = Rani((*RN, 0), pi / 2); s_ = Sari((*SN, 0), pi / 2); return r, s_
def genggaman(r, s_):
    bpy.context.view_layer.update(); p = Vector((-.955, 1.53, .98)); return raih2(r.n, 'r', p + Vector((0, .035, .02)), 'middle_01'), raih2(s_.n, 'l', p + Vector((.012, -.03, -.015)), 'middle_01')
# ---------- shot
def s01a():
    G = Suram(1.0); r = Rani((1.02, 2.20, 0), pi / 2 - .20); n = r.n; v0 = raih2(n, 'r', Vector((1.330, 2.0, 1.425)), 'middle_02'); v1 = raih2(n, 'r', Vector((1.330, 2.0, 1.365)), 'middle_02'); light('AREA', (.6, 1.2, 1.9), 3.0, KN, .3, target=(1.45, 2.0, 1.35), gl=False); c = Cam(48); tk = (M_J('s01a', 'kupencet') or .2) + .45
    def u(t, d): q = ease((t - tk) / .22); n.diam(t * .2); n.kepala(x=6); pasang(n, 'r', campur(v0, v1, q)); n.jari('r', 34); r.akhir(t); G.sk.rotation_euler.y = -1.25 * q; on = 0 if t > tk + .20 else 1; nyala('led_s', on); G.lg.data.energy = .55 * on; a, b = shake(t, .003); e = ease(t / d); c.at((.46 + .10 * e + a, 1.55 + .03 * e, 1.50 + b), (1.43, 2.0, 1.385))
    return u
def surya_tangga(mode='buka', p=TURUN, hp=True):
    j_ = di_tangga(mode, p); n = j_.n; j_.q = 1; tegak_di(j_, 0); bpy.context.view_layer.update(); n.r.location.z = n.z
    if not hp: return j_, n, None, None, None
    P, ms, V, l, e_ = pegang(n, None, (.06, .62, .78), (-.08, -.42, 1.62), 'r', 1.6, HJ, (.02, .02, .022)); e_.matrix_world.translation += Vector((0, 0, p[2])); l.location.z += p[2]; return j_, n, P + Vector((0, 0, p[2])), V, l
def s02a():
    G = Suram(1.0); kusam(); La = [(o, o.data.energy) for o in bpy.context.scene.objects if o.type == 'LIGHT']; j_, n, P, V, l = surya_tangga(); light('AREA', (0, 6.9, 5.0), 5, BL, .5, target=(0, 5.4, 2.0), gl=False); h = titik(n, 'head', False) + Vector((0, 0, 2.2)); light('AREA', tuple(h + Vector((0, -.60, -.22))), 1.3, HJ, .12, target=tuple(h), gl=False); G.lg.data.energy = 0; nyala('led_s', 0); La = [x for x in La if x[0] != G.lg]; tm = (M_J('s02a', 'mati') or .9) - .05; c = Cam(36)
    def u(t, d): k = 1 if t < tm else .25 if t < tm + .07 else .8 if t < tm + .14 else 0; [setattr(o.data, 'energy', q * k) for o, q in La]; nyala('bohlam_c', k); tegak_di(j_, 2.2, t); n.putar('spine_03', 5); n.kepala(x=24); genggam_hp(n, V); n.ekspresi(senyum=1); j_.ayun(0, 0); j_.akhir(t); a, b = shake(t, .004); e = ease(t / d); c.at((.12 + a, 3.10 + .25 * e, 1.40 + .1 * e + b), (0, 6.39, 3.42))
    return u
def s02b():
    G = Gelap(.35); j_, n, P, V, l = surya_tangga(); h = titik(n, 'head', False) + Vector((0, 0, 2.2)); l2 = light('AREA', tuple(h + Vector((.06, -.62, -.20))), 2.6, HJ, .12, target=tuple(h + Vector((0, 0, .02))), gl=False); t0, t1 = (M_J('s02b', 'hitam') or .1) + .05, (M_J('s02b', 'hilang') or 2.6); c = Cam(62); n.kepala(x=20); hs = h + Vector((0, -.06, .02))
    def u(t, d): k = 1 - .55 * ease((t - t0) / .15); k *= 1 - ease((t - t0 - .3) / max(.6, t1 - t0 - .3)); tegak_di(j_, 2.2, t); n.putar('spine_03', 5); n.kepala(x=20 - 14 * ease((t - t0) / 1.0)); genggam_hp(n, V); n.ekspresi(senyum=1, tertawa=.30); j_.akhir(t); l2.data.energy = 2.6 * k; l.data.energy = 1.6 * k; nyala('hp_n', max(0, 1 - ease((t - t0) / .12))); a, b = shake(t, .003); e = ease(t / d); c.at((hs.x + .14 + a, hs.y - 1.55 + .15 * e, hs.z - .10 + b), (hs.x, hs.y, hs.z + .03))
    return u
def s03a():
    G = Gelap(1.1); r, s_ = berdua_dinding(); n, m = r.n, s_.n; v, w = genggaman(r, s_); light('AREA', (-.9, 3.3, 1.7), 5, BL, .4, target=(-1.15, 1.6, 1.2), gl=False); c = Cam(36)
    def u(t, d): n.diam(t * .3); m.diam(t * .3); n.kepala(z=26 * sin(t * .55), x=2); m.kepala(z=16, x=10, y=0); m.putar('spine_03', 3 + .8 * sin(t * 14)); pasang(n, 'r', v); pasang(m, 'l', w); n.jari('r', 40); m.jari('l', 40); n.ekspresi(takut=.7, kedip=kd(t)); m.ekspresi(takut=.9, kedip=kd(t, 4)); r.akhir(t); s_.akhir(t); G.A.update(t); a, b = shake(t, .006); e = ease(t / d); c.at((.72 - .12 * e + a, .72 + .10 * e, 1.34 + b), (-1.12, 1.58, 1.14))
    return u
def s04a():
    G = Gelap(.8); j_, n, *_ = surya_tangga(hp=False); light('AREA', (0, 7.5, 4.7), 22, BL, .6, target=(0, 6.2, 3.4), gl=False); light('AREA', (.38, 5.2, 4.9), 2.6, BL, .3, target=(0, 6.39, 3.9), gl=False); c = Cam(33)
    def u(t, d): tegak_di(j_, 2.2, t); n.putar('spine_03', 9); n.kepala(x=16, z=42 * sin(t * .95)); n.bicara(t, senyum=.8) if t < 1.55 else n.ekspresi(senyum=1); j_.ayun(0, 0); j_.akhir(t); G.A.update(t); a, b = shake(t, .005); e = ease(t / d); c.at((.10 + a, 3.05 + .30 * e, .85 + .15 * e + b), (0, 6.30, 3.34))
    return u
def s05a():
    G = Gelap(1.2); j_ = Surya((0, 4.14, 0), 0, True, 'gelap'); light('AREA', (.42, 5.4, 2.0), 20, BL, .4, target=(0, 3.9, .3), gl=False); light('AREA', (-1.1, 2.9, .8), 11, BL, .4, target=(0, 3.8, .3), gl=False); t1 = (M_J('s05a', 'satu') or 1.9) - .30; t2 = (M_J('s05a', 'lagi') or 3.0) - .45; c = Cam(34)
    def u(t, d): turun_tangga(j_, t, (t1, t2), 4.14, .4, (.25, .37), (.2, .2)); j_.akhir(); G.A.update(t); k = sum(.010 * math.exp(-max(0, t - q - .6) * 7) * (t > q + .6) for q in (t1, t2)); a, b = shake(t, .004); e = ease(t / d); c.at((.46 + a, 2.28 + .10 * e, .30 + b - k), (0, 3.85, .50 - .10 * e))
    return u
def s06a():
    G = Gelap(1.3); r, s_ = berdua_dinding(); n, m = r.n, s_.n; v, w = genggaman(r, s_); light('AREA', (-.3, .9, 1.6), 3.2, BL, .4, target=(-1.15, 1.6, 1.2), gl=False); ti = M_J('s06a', 'ingat') or 3.6; c = Cam(46)
    def u(t, d): n.diam(t * .3); m.diam(t * .3); q = ease((t - ti + .1) / .35); n.kepala(z=-34 * (1 - q) + 4 * q, x=10 * (1 - q)); m.kepala(z=22, x=14); m.putar('spine_03', 4 + 1.2 * sin(t * 17)); m.putar('spine_02', 0, 0, .8 * sin(t * 19)); pasang(n, 'r', v); pasang(m, 'l', w); n.jari('r', 46); m.jari('l', 42); n.ekspresi(takut=.5, kaget=.42 * q, kedip=0 if q > 0 else kd(t)); m.ekspresi(takut=1, sedih=.4, kedip=kd(t, 4)); r.akhir(t); s_.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((.42 - .14 * e + a, 1.20 + .06 * e, 1.30 + b), (-1.12, 1.56, 1.10))
    return u
def s07a():
    G = Gelap(1.0); r = Rani((*RN, 0), pi / 2); n = r.n; s_ = Sari((*SN, 0), pi / 2); P, ms, V, l, e_ = pegang(n, None, (0, .60, .80), (-.02, -.31, 1.12), 'r', .30, (.75, .88, 1)); vt = raih2(n, 'l', P + ms * .055 + Vector((.01, .02, 0)), 'middle_01'); nyala('hp_n', .22); light('AREA', (-.2, .8, 2.0), 3.0, BL, .4, target=(-1.1, 1.7, 1.1), gl=False); c = Cam(42); tk = (M_J('s07a', 'nomor') or .8)
    def u(t, d): n.diam(t * .2); n.kepala(x=24, z=0); genggam_hp(n, V); q = ease((t - tk) / .5); pasang(n, 'l', campur((-30, 10, -62, 0), vt, q)); n.jari('l', 6); l.data.energy = .42 - .22 * q; n.ekspresi(takut=.6, kedip=kd(t)); r.akhir(t); s_.n.diam(t * .2); s_.n.kepala(z=38, x=20); s_.n.ekspresi(takut=.8); s_.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((-.20 + a, 1.18 + .06 * e, 2.10 + b), (-1.04, 1.72, 1.12))
    return u
SU = (.28, 1.95)      # tempat Pak Surya saat ketahuan
def s07b():
    G = Gelap(.9); j_ = Surya((*SU, 0), MK + .35, True, 'gelap'); n = j_.n; n.r.location.z = n.z; l, atur, e = kantong(j_); atur(0); light('AREA', (-.5, .5, 1.7), 3.0, BL, .4, target=(.2, 1.9, 1.0), gl=False); bpy.context.view_layer.update(); P = e.matrix_world.translation.copy(); f = (e.matrix_world.to_3x3() @ Vector((0, -1, 0))).normalized(); s_ = f.cross(Vector((0, 0, 1))); tn = (M_J('s07b', 'nyala') or 1.6) - .05; c = Cam(48)
    def u(t, d): n.diam(t * .1); j_.ayun(0, 0); j_.akhir(); g = 0 if t < tn else (1 if (t - tn) % 1.6 < 1.05 or t < tn + 1 else .55); atur(g); a, b = shake(t, .003); k = ease(t / d); q = P + f * (.92 - .14 * k) + s_ * (.20 + a) + Vector((0, 0, .10 + b)); c.at(tuple(q), tuple(P + Vector((0, 0, .02))))
    return u
def meraba(j_):
    """Kedua tangan terulur ke depan, meraba udara. Dipanggil saat badan sudah condong."""
    n = j_.n; bpy.context.view_layer.update(); rz = n.r.rotation_euler.z; f = Vector((math.sin(rz), -math.cos(rz), 0)); l = Vector((math.cos(rz), math.sin(rz), 0)); V = {}
    for k, q in (('l', 1), ('r', -1)): s_ = titik(n, 'upperarm_' + k, False); V[k] = [raih2(n, k, s_ + f * a + l * q * b + Vector((0, 0, c_)), 'middle_01') for a, b, c_ in ((.66, .02, -.22), (.60, .20, -.05))]
    return V
def tubuh_raba(n, t): n.diam(t * .1); n.r.location.z = n.z; n.putar('spine_01', 8); n.putar('spine_02', 10); n.kepala(x=-13, z=14 * sin(t * .8))
def s08a():
    G = Gelap(1.3, depan=False); j_ = Surya((*SU, 0), MK + 1.0, True, 'buka'); n = j_.n; j_.q = 1; l, atur, e = kantong(j_); tubuh_raba(n, 0); V = meraba(j_); h = titik(n, 'head', False); light('AREA', tuple(h + Vector((-.22, -.55, -.50))), 5.5, (.80, .91, 1), .15, target=tuple(h), gl=False); r, s_ = berdua_dinding(); a_, m = r.n, s_.n; v, w = genggaman(r, s_); light('AREA', (-.4, .2, 1.9), 5, BL, .4, target=(-1.15, 1.6, 1.1), gl=False); tr = (M_J('s08a', 'tangannya') or 2.3) - .6; c = Cam(27)
    def u(t, d):
        tubuh_raba(n, t); q = ease((t - tr) / .8)
        for k, z in (('l', 0), ('r', 1.7)): x = .5 + .5 * sin(t * 1.9 + z); pasang(n, k, campur((-8, 10 if k == 'l' else -10, -20, 0), campur(V[k][0], V[k][1], x), q)); n.jari(k, 14 + 8 * sin(t * 3 + z))
        n.ekspresi(senyum=1, tertawa=.30); j_.ayun(0, 0); j_.akhir(t); atur(1 if t % 1.6 < 1.05 else .6); a_.diam(t * .2); m.diam(t * .2); a_.kepala(z=-14, x=0, y=0); m.kepala(z=4, x=6); m.putar('spine_03', 4 + sin(t * 16)); pasang(a_, 'r', v); pasang(m, 'l', w); a_.jari('r', 46); m.jari('l', 42); a_.ekspresi(takut=1, kaget=.4); m.ekspresi(takut=1, kedip=1 if t > 2.2 else 0); r.akhir(t); s_.akhir(t); a, b = shake(t, .006); g = ease(t / d); c.at((-.40 + a, -.98 + .22 * g, 1.40 + b), (-.47, 1.7, 1.32))
    return u
def s08c():
    """Sampul: wajah Pak Surya diterangi HP dari kantongnya."""
    G = Gelap(.7, depan=False); j_ = Surya((*SU, 0), .10, True, 'buka'); n = j_.n; j_.q = 1; l, atur, e = kantong(j_); tubuh_raba(n, 0); n.kepala(x=-16, z=0); V = meraba(j_); h = titik(n, 'head', False); light('AREA', tuple(h + Vector((.10, -.62, -.38))), 4.6, (.80, .91, 1), .12, target=tuple(h + Vector((0, 0, .02))), gl=False); light('AREA', tuple(h + Vector((-.6, .5, .15))), 4, BL, .3, target=tuple(h), gl=False); c = Cam(47)
    def u(t, d): tubuh_raba(n, 0); n.kepala(x=-16, z=0); [pasang(n, k, V[k][1]) for k in 'lr']; [n.jari(k, 16) for k in 'lr']; n.ekspresi(senyum=1, tertawa=.35); j_.ayun(0, 0); j_.akhir(0); atur(1); c.at((h.x - .06, h.y - 1.95, h.z - .32), (h.x, h.y, h.z - .10))
    return u
def naik(n, y, t, x=-.24, V=.20): n.r.location.x = x; n.r.location.y = y; n.r.rotation_euler.z = pi; n.langkah(y * 1.15, 0, .3); n.r.location.z += tinggi_anak(y)
def s09a():
    G = Gelap(1.4); r = Rani((-.22, 4.55, 0), pi); s_ = Sari((-.20, 3.95, 0), pi); n, m = r.n, s_.n; light('AREA', (.3, 4.2, 3.6), 7, BL, .4, target=(-.2, 5.6, 2.2), gl=False); y0 = 5.62; naik(n, y0, 0); naik(m, y0 - .62, 0, -.22); bpy.context.view_layer.update(); p = (titik(n, 'pelvis', False) + titik(m, 'spine_03', False)) / 2 + Vector((-.10, 0, -.06)); vr = raih2(n, 'l', p, 'middle_01'); vs = raih2(m, 'l', p + Vector((.01, -.04, -.03)), 'middle_01'); w = raih2(m, 'r', titik(m, 'upperarm_r', False) + Vector((.05, .30, -.10)), 'middle_01'); c = Cam(25)
    def u(t, d): y = y0 + .15 * t; naik(n, y, t); naik(m, y - .62, t, -.22); n.kepala(z=48 * ease((t - 1.0) / .7) * (1 - .6 * ease((t - 3.6) / .7)), x=8); m.kepala(x=4, z=-8); pasang(n, 'l', vr); n.jari('l', 46); pasang(m, 'l', vs); m.jari('l', 42); n.ekspresi(takut=.8); r.akhir(t); s_.akhir(t); G.A.update(t); a, b = shake(t, .007); c.at((.24 + a, y - 1.52, tinggi_anak(y - .62) + 1.50 + b), (-.14, y, tinggi_anak(y) + 1.02))
    return u
def ujung(jn, v):
    """Letak dunia sela ibu jari dan telunjuk saat lengan kanan berpose v."""
    pasang(jn, 'r', v); jn.jari('r', 62); bpy.context.view_layer.update(); o = next(o for o in bpy.context.scene.objects if o.type == 'ARMATURE' and o.name.startswith('jas')); b = o.pose.bones; f = lambda k: o.matrix_world @ b[k].tail; p = f('thumb_03_r').lerp(f('index_02_r'), .5); return p
def s10a():
    G = Gelap(1.3); r = Rani((.08, 6.70, 2.4), pi); n = r.n; n.diam(); n.r.location.z = n.z; j_ = Surya((-.06, 5.74, 0), pi, True, 'gelap'); jn = j_.n; pose = lambda: (jn.diam(0), setattr(jn.r.location, 'z', jn.z + 1.8), jn.putar('spine_01', 5), jn.putar('spine_02', 4), jn.kepala(x=0)); pose(); bpy.context.view_layer.update(); H = Vector((.09, 6.575, 3.14)); T0, T1 = Vector((.09, 6.44, 3.10)), Vector((.09, 6.34, 3.05)); v0 = raih2(jn, 'r', T0, 'middle_02'); v1 = raih2(jn, 'r', T1, 'middle_02'); T0, T1 = [ujung(jn, v) for v in (v0, v1)]; mk = mat('sweter_t', (.285, .040, .024), .9, pola=('garis', (.150, .018, .012), .026), bump=.3, bscale=60); W_ = [organic([('c', tuple(H), tuple(H.lerp(q, .45)), .052, .024), ('c', tuple(H.lerp(q, .45)), tuple(q), .024, .010)], .008, mk, None, 4, 'tarikan') for q in (T0, T1)]; [o.__setitem__('tempel', 1) for o in W_]; light('AREA', (.36, 5.75, 3.75), 3.0, (.72, .84, 1), .25, target=(0, 6.45, 3.12), gl=False); light('AREA', (-.42, 6.0, 3.9), 3.0, (.72, .84, 1), .2, target=(.08, 6.5, 3.1), gl=False); tk = (M_J('s10a', 'ketarik') or 2.3) - .15; c = Cam(25); vn = (-10, 34, -30, 0)
    def u(t, d):
        q = ease((t - tk) / .22); g = q > .5; pose(); a0 = ease((t - tk + .9) / .8); pasang(jn, 'r', campur(campur((-20, -10, -40, 0), v0, a0), v1, q)); jn.jari('r', 20 + 42 * ease((t - tk + .2) / .2)); j_.ayun(0, 0); j_.akhir(); [setattr(o, 'hide_render', h_) for o, h_ in zip(W_, (bool(g or a0 < .97), bool(not g)))]; n.diam(t * .2); n.r.location.z = n.z; n.r.location.y = 6.70 - .035 * q; n.putar('spine_01', -4 * q); r.akhir(t); a, b = shake(t, .004 + .006 * q); e = ease(t / d); c.at((-.45 + a, 6.10 + .03 * e, 3.36 + b), (.10, 6.41, 3.12))
    return u
DN = 9.24
def s11a():
    suasana(.004); R = RuangG(.85); R.kunci(0); r = Rani((0, 0, 0)); s_ = Sari((0, 0, 0)); n, m = r.n, s_.n; KR, KS = (2.38, 9.42, pi / 2 - .10), (2.36, 8.92, pi / 2 + .12); berlutut(n, *KR, 16); berlutut(m, *KS, 16); bpy.context.view_layer.update(); light('AREA', (1.2, 8.0, 1.9), 7, KN, .5, target=(2.8, 9.2, .7), gl=False); x1 = 2.930; V1 = [raih2(n, 'r', (x1, 9.27, .80), 'middle_01'), raih2(n, 'l', (x1, 9.44, .74), 'middle_01'), raih2(m, 'l', (x1, 9.10, .70), 'middle_01'), raih2(m, 'r', (x1 - .01, 9.02, .56), 'middle_01')]; tb = (M_J('s11a', 'banting') or 2.4); c = Cam(35); T_ = ((n, 'r'), (n, 'l'), (m, 'l'), (m, 'r')); v0 = (-52, 0, -66, 0)
    def u(t, d): q = ease((t - tb + .55) / .55); w = ease((t - tb + .75) / .6); k = max(0, 1 - (t - tb) * 6) * (t > tb); berlutut(n, KR[0] - .10 * (1 - w), KR[1], KR[2], 6 + 12 * w); berlutut(m, KS[0] - .10 * (1 - w), KS[1], KS[2], 6 + 12 * w); R.kecil(1.05 * (1 - q) if t > tb - .56 else 1.05); [pasang(o, h, campur(v0, v, w)) for (o, h), v in zip(T_, V1)]; [o.jari(h, 6) for o, h in T_]; n.kepala(x=-4, z=0); m.kepala(x=-4, z=0); n.ekspresi(takut=.8, marah=.3); m.ekspresi(takut=.9); r.akhir(t, .2); s_.akhir(t, .2); a, b = shake(t, .008); e = ease(t / d); c.at((.92 + .10 * e + a + .02 * k, 7.85 + .10 * e, 1.24 + b - .02 * k), (2.62, 9.12, .74))
    return u
def s11b():
    suasana(.003); R = RuangG(.7); r = Rani((0, 0, 0)); n = r.n; berlutut(n, 2.50, 9.36, pi / 2 - .15, 6); kn = lambda q: (R.kunci(q), bpy.context.view_layer.update(), R.gr.matrix_world @ Vector((-.052, .06, .014)))[2]; V = [raih2(n, 'r', kn(q) + Vector((-.020, .020, .012)), 'middle_02') for q in (0, .5, 1)]; light('AREA', (2.0, 8.3, 1.5), 3.2, KN, .25, target=(2.95, 9.0, .93), gl=False); light('AREA', (2.3, 8.6, .6), .5, BL, .2, target=(2.95, 9.0, .93), gl=False); tg = (M_J('s11b', 'kugeser') or 1.7) - .05; c = Cam(43)
    def u(t, d): q = ease((t - tg) / .42); R.kunci(q); v = campur(V[0], V[1], q * 2) if q < .5 else campur(V[1], V[2], q * 2 - 1); berlutut(n, 2.50, 9.36, pi / 2 - .15, 6); n.kepala(x=6); pasang(n, 'r', v); n.jari('r', 44); r.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((2.36 + .05 * e + a, 8.52 + .04 * e, 1.05 + b), (2.945, 9.045, .915))
    return u
def s12a():
    suasana(.004); R = RuangG(.9); r = Rani((0, 0, 0)); s_ = Sari((0, 0, 0)); n, m = r.n, s_.n; light('AREA', (1.0, 7.6, 2.2), 6, KN, .5, target=(2.6, 9.2, .8), gl=False); c = Cam(29)
    def u(t, d):
        j = min(.62, .30 * t)
        for o, x, y in ((n, 2.12, 9.46), (m, 2.05, 8.98)):
            o.r.location.x, o.r.location.y = x - j, y; o.r.rotation_euler.z = pi / 2
            if j < .62: o.langkah(-j, 0, .25)
            else: o.diam(t * .3); o.r.location.z = o.z
        n.kepala(x=10); m.kepala(x=10, z=6); r.akhir(t); s_.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((.72 + a, 6.95 + .10 * e, 1.40 + b), (2.22, 9.2, .92))
    return u
XR, XS = -.02, -.50
def sofa_berdua(maju=5):
    r = Rani((0, 0, 0)); s_ = Sari((0, 0, 0)); duduk(r.n, XR, 8.52, .468, 0, maju, 6, 86); duduk(s_.n, XS, 8.52, .468, 0, maju, 5, 84); bpy.context.view_layer.update(); return r, s_
def tangan_paha(n): bpy.context.view_layer.update(); return {k: raih2(n, k, titik(n, 'calf_' + k, False).lerp(titik(n, 'thigh_' + k, False), .30) + Vector((0, 0, .095)), 'middle_01') for k in 'lr'}
def s13a():
    suasana(.004); R = RuangG(1.0); k = Kucing((.52, 8.42, .455), .5); r, s_ = sofa_berdua(); n, m = r.n, s_.n; vn, vm = tangan_paha(n), tangan_paha(m); light('AREA', (-.9, 6.6, 1.8), 9, KN, .5, target=(-.1, 8.4, .8), gl=False); tl = M_J('s13a', 'lama') or 4.4; c = Cam(35)
    def u(t, d):
        duduk(n, XR, 8.52, .468, 0, 3, 6, 86); n.putar('spine_03', -1.0 * sin(t * 1.5)); n.kepala(x=6, z=-10, y=0); duduk(m, XS, 8.52, .468, 0, 2, 5, 84); m.putar('spine_02', 0, 7, 0); m.putar('spine_03', 0, 7, 0); m.kepala(x=6, y=14, z=6)
        for o, v in ((n, vn), (m, vm)): [(pasang(o, h, v[h]), o.jari(h, 20)) for h in 'lr']
        n.ekspresi(takut=.2, senyum=.12, kedip=kd(t)); m.bicara(t, sedih=.35) if tl - .05 < t < tl + 1.5 else m.ekspresi(sedih=.45, kedip=1 if t < tl - 1 else kd(t)); r.akhir(t); s_.akhir(t); k.e.scale = (1.12, 1.12, 1.12 * (1 + .025 * sin(t * 2.2))); a, b = shake(t, .004); e = ease(t / d); c.at((.04 + a, 5.98 + .22 * e, 1.18 + b), (-.02, 8.4, .82))
    return u
def s14a():
    suasana(.004); R = RuangG(.85); k = Kucing((.52, 8.42, .455), .5); r, s_ = sofa_berdua(); n, m = r.n, s_.n; vn, vm = tangan_paha(n), tangan_paha(m); light('AREA', (1.6, 7.8, 1.8), 4.5, KN, .4, target=(2.9, 9.2, .7), gl=False); light('AREA', (-1.0, 10.4, 2.3), 4, BL, .5, target=(-.2, 8.6, 1.0), gl=False); c = Cam(35)
    def u(t, d):
        duduk(n, XR, 8.52, .468, 0, 3, 6, 86); duduk(m, XS, 8.52, .468, 0, 3, 5, 84)
        for o, v, z in ((n, vn, 62), (m, vm, 58)): o.putar('spine_03', 0, 0, 16); o.kepala(x=4, z=z + 2 * sin(t * .7)); [(pasang(o, h, v[h]), o.jari(h, 20)) for h in 'lr']
        n.ekspresi(takut=.4); m.ekspresi(takut=.5); r.akhir(t); s_.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((-2.78 + .14 * e + a, 8.62, 1.60 + b), (1.2, 8.92, .86))
    return u
def pangku(img, wr=HJ, cahaya=.5):
    r, s_ = sofa_berdua(); n = r.n; n.kepala(x=22); P, ms, V, l, e_ = pegang(n, img, (-.36, .62, .78), (-.03, -.34, .80), 'r', cahaya=cahaya, wr=wr); return r, s_, n, P, ms, V, l, e_
def s14b():
    suasana(.004); R = RuangG(.55); r, s_, n, P, ms, V, l, e_ = pangku(grid(True, 'k1.png', '01:12:00')); s_.akhir(0); light('AREA', tuple(P + Vector((-.6, .3, .8))), 1.6, KN, .3, target=tuple(P), gl=False); em = next(m for m in bpy.data.materials if m.name.startswith('hp_i')).node_tree.nodes['em'].inputs[1]; tn = max(.12, (M_J('s14b', 'nyala') or .1)); c = Cam(64, fstop=8)
    def u(t, d): duduk(n, XR, 8.52, .468, 0, 5, 6, 86); n.kepala(x=22); genggam_hp(n, V); r.akhir(t); g = ease((t - tn) / .10); em.default_value = .0005 + 1.15 * g; l.data.energy = .5 * g; a, b = shake(t, .003); f = ease(t / d); p = P + ms * (.52 - .10 * f) + Vector((a, 0, b)); c.at(tuple(p), tuple(P))
    return u
def s15a():
    suasana(.004); R = RuangG(.6); r, s_, n, P, ms, V, l, e_ = pangku(None, cahaya=1.3); m = s_.n; vm = tangan_paha(m); light('AREA', tuple(P + Vector((-.16, .02, .06))), .9, HJ, .12, target=(-.25, 8.45, 1.1), gl=False); light('AREA', (-1.0, 6.8, 1.9), 4, KN, .5, target=(-.2, 8.4, 1.0), gl=False); c = Cam(46)
    def u(t, d): duduk(n, XR, 8.52, .468, 0, 4, 6, 86); duduk(m, XS, 8.52, .468, 0, 4, 5, 84); q = ease((t - .25) / .6); n.kepala(x=22 * (1 - q) + 2, z=-52 * q); m.kepala(x=18 * (1 - q) + 2, z=52 * q); genggam_hp(n, V); [(pasang(m, h, vm[h]), m.jari(h, 20)) for h in 'lr']; n.ekspresi(takut=.65, kaget=.20 * q, kedip=kd(t)); m.ekspresi(takut=.8, kaget=.15 * q, kedip=kd(t, 4)); r.akhir(t); s_.akhir(t); a, b = shake(t, .005); e = ease(t / d); c.at((-.24 + a, 6.62 + .16 * e, 1.16 + b), (-.26, 8.45, 1.02))
    return u
NK = 18      # jumlah gambar kucing melompat, 10 per detik
def s16a():
    suasana(.004); R = RuangG(.4); u0, e, bh = hp_dekat(hp_cctv('../../menit5/cctv/kucing_00', '01:12:20', 'q00.png'), z0=.44, z1=.38); q = [(-.0365, -.0755, .0052), (.0365, -.0755, .0052), (.0365, .0755, .0052), (-.0365, .0755, .0052)]; L = []
    for i in range(1, NK): o = bidang([(x, y, z + .00012 * i) for x, y, z in q], gambar(f'hp_k{i}', hp_cctv(f'../../menit5/cctv/kucing_{i:02d}', '01:12:20', f'q{i:02d}.png'), 1.15), e); o['tempel'] = 1; L.append(o)
    t0 = (M_J('s16a', 'lompat') or 1.4) - .55
    def u(t, d): u0(t, d); k = int(max(0, min(NK - 1, (t - t0) * 10))); [setattr(o, 'hide_render', i + 1 != k) for i, o in enumerate(L)]
    return u
def s16b():
    suasana(.004); R = RuangG(.95); k = Kucing((.52, 8.42, .455), .5); light('AREA', (-.4, 7.4, 1.9), 6, KN, .4, target=(.5, 8.4, .5), gl=False); c = Cam(43)
    def u(t, d): k.e.scale = (1.12, 1.12, 1.12 * (1 + .03 * sin(t * 2.2))); a, b = shake(t, .004); e = ease(t / d); c.at((.18 + a, 7.62 + .06 * e, 1.92 - .10 * e + b), (.48, 8.44, .50))
    return u
def s17a():
    suasana(.004, (.002, .010, .004), (0, .002, .001)); G = P3.Bawah(0, pintu=2.0); G.lg.data.energy = 0; nyala('bohlam_c', 0); G.sk.rotation_euler.y = 0; hijau((-.9, .5, 2.2), (.1, 2.2, .3), 60, .5); hijau((1.0, .6, 2.2), (-.1, 2.0, .5), 26, .4); balok([(0, 7.692, 3.22, .72, .006, 1.64)], mat('ambang_t', (0, 0, 0), 1, emit=(.40, 1, .50), power=.6), None, 'cahaya_pintu'); hijau((0, 7.3, 4.2), (0, 5.4, 1.6), 16, .3); c = Cam(27); L = Rekam(c, 4, '', '01:13:40')
    def u(t, d): G.A.update(t); L.update(t); c.at((-.88, .10, 1.42), (.06, 4.0, 1.36))
    return u
def s18a():
    suasana(.004); R = RuangG(.75); r = Rani((0, 0, 0)); n = r.n; pz = lambda t=0, x=2.70, g=1: (berlutut(n, x, 9.21, .12, 0), n.putar('spine_02', 0, SG * 9 * g), n.putar('spine_03', 0, SG * 9 * g), n.kepala(x=2, z=0, y=SG * 6 * g)); SG = 1; pz(); bpy.context.view_layer.update(); x1 = titik(n, 'head', False).x; SG = -1; pz(); bpy.context.view_layer.update(); x2 = titik(n, 'head', False).x; SG = 1 if x1 > x2 else -1; X = 2.70 + (2.852 - max(x1, x2)); pz(0, X); bpy.context.view_layer.update(); print('TELINGA', round(X, 3), titik(n, 'head', False)); h = titik(n, 'head', False); v = raih2(n, 'l', (2.930, 9.05, .74), 'middle_01'); light('AREA', (2.2, 8.2, 1.3), 2.0, KN, .3, target=tuple(h), gl=False); light('AREA', (2.3, 8.9, .5), .45, HJ, .15, target=tuple(h), gl=False); ts = M_J('s18a', 'saya') or 2.4; c = Cam(58)
    def u(t, d): q = ease((t - .1) / .8); pz(t, X - .10 * (1 - q), .4 + .6 * q); pasang(n, 'l', v); n.jari('l', 6); w = ease((t - ts - .2) / .25); mata(n, -.003 * w); n.ekspresi(takut=.45 + .5 * w, kaget=.35 * w, kedip=(1 if .9 < t < ts else 0)); r.akhir(t); a, b = shake(t, .003); e = ease(t / d); c.at((2.42 + .04 * e + a, 8.02 + .10 * e, 1.03 + b), (2.835, 9.16, h.z + .005))
    return u
def s19a():
    suasana(.004); R = RuangG(.8); r = Rani((2.40, 9.22, 0), pi / 2); n = r.n; P, ms, V, l, e_ = pegang(n, None, (0, .74, .67), (-.05, -.31, 1.10), 'r', .8, HJ); p0, l0 = e_.matrix_world.translation.copy(), l.location.copy(); light('AREA', (2.0, 7.7, 1.9), 6, KN, .4, target=(1.9, 9.2, 1.1), gl=False); c = Cam(33)
    def u(t, d):
        j = min(.80, .26 * t); n.r.location.x = 2.40 - j
        if j < .80: n.langkah(-j, 0, .3)
        else: n.diam(t * .3); n.r.location.z = n.z
        genggam_hp(n, V); e_.location = p0 + Vector((-j, 0, 0)); l.location = l0 + Vector((-j, 0, 0)); q = ease((t - 2.0) / .5) * (1 - ease((t - 3.4) / .5)); n.kepala(x=2 + 22 * q, z=0); n.ekspresi(takut=.8, kaget=.2, kedip=kd(t)); r.akhir(t); a, b = shake(t, .006); e = ease(t / d); c.at((1.30 + a, 7.55 + .12 * e, 1.36 + b), (2.12 - .12 * e, 9.2, 1.06))
    return u
def s19b():
    suasana(.003); R = RuangG(.6); light('AREA', (2.0, 8.3, 1.5), 2.6, KN, .25, target=(2.95, 9.0, .93), gl=False); light('AREA', (2.3, 8.7, .6), .6, HJ, .2, target=(2.95, 9.0, .93), gl=False); c = Cam(50)
    def u(t, d): a, b = shake(t, .002); e = min(1, t / d); c.at((2.18 + .20 * e + a, 8.42 + .10 * e, 1.05 - .02 * e + b), (2.945, 9.0, .925))
    return u
try: KATA = json.load(open(D5 + '/kata.json'))
except Exception: KATA = {}
def M_J(s, k): return KATA.get(s, {}).get(k, 0)
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
