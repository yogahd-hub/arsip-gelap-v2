"""Jangan Lihat Punggungnya Part 5 (tamat). Punggung Nisa hanya terlihat di s23c, shot terakhir."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'jlp4'))
from dasar4 import *; from dasar import _muat
P4 = _muat('jlp4_sc', 'jlp4'); from jlp4_sc import kamar_r, layar_rara, PonselR, HPM, NT
DS = os.path.dirname(os.path.abspath(__file__)); muat(DS); DUR = rencana(os.path.basename(DS))
class HPr(PonselR):
    """HP retak; ganti(i) menukar isi layar."""
    def __init__(s, isi_=(None,), kuat=1.2): F = [layar_rara(f'jlp5_hp{i}', retak=1, balas=b) for i, b in enumerate(isi_)]; super().__init__(F[0], kuat); s.t = next(n for n in s.m.node_tree.nodes if n.type == 'TEX_IMAGE'); s.I = [s.t.image] + [bpy.data.images.load(f) for f in F[1:]]
    def ganti(s, i): s.t.image = s.I[i]
def kamar5(lampu=.7, **a): K = kamar_r(lampu, buka=165, cangkir=False, **a); lorong_r(K); K.hp.e.location.z = -9; K.hl.data.energy = 0; return K
def ns_dinding(n, t): siap(n, t * .3, *NT[:2], -pi / 2)
SD = (.42, 1.06, 0)
def sd_depan(m, t, x=SD[0], y=SD[1]): siap(m, t * .25, x, y, yaw((x, y, 0), NT))
def pegang_hp(n, h, t, dz=0, k='r', jari=True):
    """HP di depan dada; kembalikan titik dan arah layar."""
    upd(); H = titik(n, 'head', False); f, r = arah(n, (0, -1, 0)), arah(n, (-1, 0, 0)); p = Vector((H.x, H.y, H.z)) + f * .30 + r * .05 + UP * (-.20 + dz); ny = (H + UP * .07 - p).normalized(); n.pegang(k, h.e, bk(0, f * .35 + UP, ny, p), 'hp', siku=(r if k == 'r' else -r) * .7 - f * .3 - UP, jari=jari); return p, ny
# ---------- s01-s06 kamar Bu Ratmi
def s01a():
    K = kamar5(.8); n = nisa(NT, -pi / 2); h = HPr(); z0 = K.mj.atas + .0052; isi((.3, 1.3, 1.8), (1.1, 1.7, .9), 5, KN, .4); l_ = light('AREA', (HPM.x, HPM.y, z0 + .05), .35, KN, .10, target=(HPM.x, HPM.y, 3), gl=False); c = Cam(38); M0 = Matrix.Translation((HPM.x, HPM.y, z0)) @ Matrix.Rotation(-.10, 4, 'Z')
    def u(t, d):
        siap(n, t * .3, 1.20, 1.28, -pi / 2); n.putar('spine_02', 9); n.kepala(x=26, z=-34); upd(); q = ease((t - .08) / .36); w = ease((t - .55) / .5); p = Vector((.86, 1.42, 1.10)).lerp(Vector((HPM.x - .012, HPM.y - .115, z0 + .050)), q)
        if t < .5: n.letak('r', p, (.10, .88, -.42), (0, -.2, -1), siku=(-.7, -.2, -.6)); n.jari('r', 12 + 26 * q, 8 + 20 * q); h.e.matrix_world = M0
        else: M1 = Matrix.Translation((HPM.x - .20 * w, HPM.y - .22 * w, z0 + .26 * w)) @ Matrix.Rotation(-.10 - .5 * w, 4, 'Z') @ Matrix.Rotation(-.55 * w, 4, 'Y'); h.e.matrix_world = M1; V = M1.to_3x3(); n.letak('r', M1.translation + V @ Vector((.006, -.070, .030)), V @ Vector((-.1, .95, -.2)), V @ Vector((0, -.1, -1)), siku=(-.7, -.2, -.6)); n.jari('r', 40, 26); l_.location = M1.translation + V @ Vector((0, 0, .05))
        n.ekspresi(takut=.9, kedip=0); n.rambut(t, .2); a, b = shake(t, .006); e = ease(t / d); c.at((.36 + .05 * e + a, 1.98, 1.42 + b), (1.06 - .10 * w, 1.58, .88 + .10 * w))
    return u
def kam_layar(c, p, ny, n, t, d, jauh=.36, samping=.075, a_=.004): a, b = shake(t, a_); r = arah(n, (-1, 0, 0)); c.at(tuple(p + ny * (jauh - .05 * ease(t / d)) + r * (samping + a) + UP * (.05 + b)), tuple(p - UP * .004))
def s01b():
    K = kamar5(.6); n = nisa(NT, -pi / 2); h = HPr(); c = Cam(43)
    def u(t, d): ns_dinding(n, t); n.kepala(x=-30, z=48); p, ny = pegang_hp(n, h, t); f = 1 if t > .75 else (.35 if noise1(t * 9, 2) < .05 else .9); h.nyala(f); n.rambut(t, 0); [o.__setattr__('visible_camera', not (o.name.startswith('nisa.helai') or o.name.startswith('nisa.kulit') and False)) for o in n.r.children_recursive]; kam_layar(c, p, ny, n, t, d)
    return u
def s02a():
    K = kamar5(.8); n, m = nisa(NT, -pi / 2), sundel(SD, 0); h = HPr(); isi((-.9, 1.6, 2.1), (.9, 1.1, 1.1), 16, KN, .6); c = Cam(29)
    def u(t, d): ns_dinding(n, t); q = ease((t - .2) / .6); mata(n, titik(m, 'head', False), .7, x=2); pegang_hp(n, h, t, -.10 + .04 * q); h.nyala(1); n.ekspresi(takut=1, kaget=.5, kedip=0); n.rambut(t, .1); sd_depan(m, t, .34, .80); m.kepala(x=12, z=4 * sin(t * .8), y=10 * ease((t - .6) / 1.8)); m.rambut(t, .5); a, b = shake(t, .005); e = ease(t / d); c.at((.20 + .05 * e + a, 2.98 - .08 * e, 1.44 + b), (.76, 1.02, 1.06))
    return u
def s02b():
    L = Lorong(True, buka={1: 80}, bilik={1: 1.0}, paku=True, lampu=.75); L.kain(0); L.lb[1].data.color = (1, .66, .34); m, y = dewi(), yuli(); isi((-.7, 1.6, 1.8), (.5, 1.7, 1.2), 9, (1, .72, .42), .5); isi((-.4, -.3, 2.0), (.4, 1.6, 1.2), 9, KN, .5); c = Cam(39)
    def u(t, d):
        for o, x, y_, j in ((m, .46, 1.30, 0), (y, .02, 2.45, 1)): siap(o, t * .3 + j, x, y_, -pi / 2 + .25); mata(o, (-1.0, 1.7, 1.3), .8, x=3); o.kepala(x=4, z=-14 + 5 * sin(t * .9 + j), y=6 * sin(t * .8 + j * 2)); o.ekspresi(senyum=.8, kedip=0); o.rambut(t, .1)
        a, b = shake(t, .004); e = ease(t / d); c.at((-.72 + a, -.62 + .16 * e, 1.46 + b), (.22, 1.80, 1.08))
    return u
KT = ('', 'jangan', 'jangan ke sini', 'jangan ke sini, Ra')
def s03a():
    K = kamar5(.6); n = nisa(NT, -pi / 2); h = HPr(KT); isi((.5, .9, 1.9), (.9, 1.2, 1.2), 3, KN, .3); c = Cam(37)
    def u(t, d): ns_dinding(n, t); n.kepala(x=-30, z=48); p, ny = pegang_hp(n, h, t, 0, jari=False); g = max(0, sin(t * 17)) * (t < 2.0); n.ketik_hp('r', .10 + .28 * g + .12 * sin(t * 5)); n.ikut('r', h.e, 'hp'); h.nyala(1); h.ganti(0 if t < .75 else 1 if t < 1.25 else 2 if t < 1.75 else 3); n.rambut(t, 0); [o.__setattr__('visible_camera', not o.name.startswith('nisa.helai')) for o in n.r.children_recursive]; kam_layar(c, p, ny, n, t, d, .40, .080, .006)
    return u
def gengam(m, n, t): cengkeram(m, 'l', n, 'r', (.0, .55, .85), q=.80, tebal=.052)
def s03b():
    K = kamar5(.7); n, m = nisa(NT, -pi / 2), sundel(SD, 0); h = HPr(KT[3:]); isi((.5, 2.2, 1.7), (.85, 1.2, 1.1), 6, KN, .4); isi((.2, .5, 1.6), (.85, 1.2, 1.1), 3, BR, .3); c = Cam(47); tp = max(.6, W('s03b', 'dipegang', 1.5) - .05)
    def u(t, d):
        sd_depan(m, t, .50, 1.36); m.kepala(x=16); m.rambut(t, .3); ns_dinding(n, t); n.kepala(x=6, z=4); q = ease((t - tp + .30) / .28); g = max(0, t - tp - .22); p, ny = pegang_hp(n, h, t, -.10 + .012 * gemetar(t) * q); Mh = h.e.matrix_world.copy(); u.M = Mh if g <= 0 else getattr(u, 'M', Mh)
        b0 = m.ambil('l'); gengam(m, n, t); m.pasang_pose('l', b0, m.ambil('l'), q)
        if g > 0: n.jari('r', 14, 8); M_ = u.M.copy(); M_.translation.z = max(.02, M_.translation.z - 4.9 * g * g); M_.translation.x -= .25 * g; h.e.matrix_world = M_ @ Matrix.Rotation(3.2 * g, 4, 'X')
        h.nyala(1); n.ekspresi(takut=1, kaget=.8 * q, kedip=0); n.rambut(t, .1); a, b = shake(t, .005 + .006 * q); e = ease(t / d); w = titik(n, 'hand_r', False); c.at((w.x - .10 + a, 2.28 - .08 * e, 1.36 + b), (w.x + .02, 1.30, w.z + .02))
    return u
def s04a():
    K = kamar5(.7); n, m = nisa(NT, -pi / 2), sundel(SD, 0); isi((1.2, .7, 1.8), (.45, 1.0, 1.45), 3, KN, .3); isi((.6, 2.0, 1.7), (.45, 1.0, 1.45), 2.4, BR, .3); c = Cam(40)
    def u(t, d): ns_dinding(n, t); mata(n, titik(m, 'head', False), .6, x=-2); n.rambut(t, 0); sd_depan(m, t, .40, 1.02); m.sibak_ = .45; m.kepala(x=5, z=6, y=8 * sin(t * 1.1)); ucap_tokoh(m, 'SEKAR', 's04a', t, senyum=.6); m.rambut(t, .35); a, b = shake(t, .003); e = ease(t / d); c.at((1.455, 1.50 + a, 1.50 + b), (.44 + .05 * e, 1.03, 1.42))
    return u
def muka_sd(sd, jarak, lens, sb):
    K = kamar5(.7); m = sundel(SD, yaw(SD, NT)); isi((1.15, .75, 1.85), (.42, 1.06, 1.5), 2.8, KN, .25); isi((1.0, 1.7, 1.5), (.42, 1.06, 1.5), 1.6, BU, .3); c = Cam(lens); ps = yaw(SD, NT)
    def u(t, d): sd_depan(m, t); q = ease((t - .2) / 1.0); m.sibak_ = sb[0] + (sb[1] - sb[0]) * q; m.kepala(x=6 - 5 * q, z=3 * sin(t), y=9 * q); lirik(m, .0004, 0); m.ekspresi(senyum=.45 + .45 * q, kedip=0); m.rambut(t, .35); a, b = shake(t, .002); e = ease(t / d); muka_k(c, m, ps, sd, jarak - .16 * e, .02 + b, .0, (a, 0))
    return u
def s05a(): return muka_sd(26, 1.12, 47, (.15, .55))
def s05b(): return muka_sd(-24, 1.00, 58, (.55, 1.0))
def s06a():
    K = kamar5(.8); n = nisa(NT, -pi / 2); muka(n, 5, (-.7, -.4, .2), KN); c = Cam(60)
    def u(t, d): ns_dinding(n, t); q = ease((t - .9) / .35); n.kepala(x=0, z=-10 + 46 * q); lirik(n, -.0012 + .0036 * q, 0); n.ekspresi(takut=.8, kaget=.3 * q, kedip=1 if .72 < t < .84 else 0); n.rambut(t, .05); a, b = shake(t, .003); e = ease(t / d); muka_k(c, n, -pi / 2, -30, 1.30 - .10 * e, .02 + b, .0, (a, 0))
    return u
def s06b():
    L = Lorong(True, buka={1: 80}, bilik={1: .6}, paku=True, lampu=.9); isi((.2, 7.0, 2.3), (0, 8.9, 1.2), 10, BR, .5); c = Cam(43)
    def u(t, d): L.kain(0, tarik=(.0, 1.1, .8 * sin(t * 2.6))); a, b = shake(t, .004); e = ease(t / d); c.at((-1.04 + .22 * e + a, 1.42 + .35 * e, 1.44 + b), (-.02, 8.8, 1.16))
    return u
# ---------- s07-s09 lari ke cermin
def s07a():
    K = kamar5(.7); n, m = nisa(NT, -pi / 2), sundel(SD, 0); isi((.5, 2.2, 1.7), (.85, 1.2, 1.1), 6, KN, .4); isi((.2, .5, 1.6), (.85, 1.2, 1.1), 3, BR, .3); c = Cam(43)
    def u(t, d):
        sd_depan(m, t, .50, 1.36); m.kepala(x=16); m.rambut(t, .3); ns_dinding(n, t); upd(); H = titik(n, 'head', False); q = ease((t - .38) / .16); g = .010 * sin(t * 34) * (1 - q); n.letak('r', (H.x - .30 + g, H.y + .05, H.z - .30), (-.85, .1, .5), (.3, .3, -.9), siku=(.2, .7, -1)); n.jari('r', 40, 22); b0 = m.ambil('l'); gengam(m, n, t); u.P = m.ambil('l') if q <= 0 or not hasattr(u, 'P') else u.P; m.pasang_pose('l', u.P if q > 0 else m.ambil('l'))
        q > 0 and (m.jari('l', 40 * (1 - q) + 10, 14), n.letak('r', (H.x - .30 + .16 * q, H.y + .05 - .16 * q, H.z - .30 + .05 * q), (-.6, -.1, .8), (.3, .3, -.9), siku=(.3, .7, -1)), n.jari('r', 60, 34)); n.ekspresi(takut=1, kedip=0); n.rambut(t, .1); a, b = shake(t, .008); e = ease(t / d); c.at((.74 + a, 2.26, 1.34 + b), (.88, 1.28, 1.05))
    return u
def s07b():
    L = Lorong(True, buka={1: 80}, bilik={1: 1.0}, paku=True, lampu=.95); L.kain(0); L.lb[1].data.color = (1, .66, .34); n, m = nisa((0, 4, 0), pi), sundel((-.2, 1.9, 0), pi); isi((-.5, 8.2, 2.1), (0, 5.4, 1.2), 15, KN, .6); isi((-.6, 1.0, 2.2), (-.2, 1.9, 1.3), 9, BR, .4); c = Cam(39); T = DUR('s07b') + .1
    def u(t, d): jalan(n, 'walk', (.02, 3.0), (.12, 6.25), t, detik=T); mata(n, (-.2, 8.9, 1.3), .7, x=2); n.ekspresi(takut=.9, kaget=.3, kedip=kd(t)); n.rambut(t, .35); siap(m, t * .25, -.25, 1.85 + .1 * t, pi); m.kepala(x=12, y=8); m.rambut(t, .5); a, b = shake(t, .007); e = ease(t / d); c.at((.46 + a, 8.50, 1.46 + b), (-.02, 5.2, 1.08))
    return u
def s08a():
    L = Lorong(True, paku=True, lampu=1.0); L.kain(0); m, y = dewi(), yuli(); isi((.3, 3.6, 2.1), (0, 6, 1.2), 15, KN, .6); c = Cam(43)
    def u(t, d):
        for o, x, y_, j in ((m, -.27, 6.0, 0), (y, .33, 6.12, 1)): siap(o, t * .3 + j, x, y_, .05); mata(o, (-.35, 3.6, 1.35), .8, x=3); o.kepala(x=3, z=-4 - 4 * j, y=7 * sin(t * .9 + j)); o.ekspresi(senyum=.25 + .3 * ease((t - 1.2) / .8), kedip=0); o.rambut(t, .1)
        a, b = shake(t, .006); e = ease(t / d); c.at((.32 + a, 3.35 + .40 * e, 1.50 + b), (.02, 6.0, 1.14))
    return u
def s08b():
    L = Lorong(True, paku=True, lampu=1.0); L.kain(0); m, y = dewi(), yuli(); isi((.0, 3.8, 2.3), (0, 6.2, .9), 16, KN, .7); c = Cam(35); T = 1.25
    def u(t, d):
        for o, s_, y_, j in ((m, -1, 6.0, 0), (y, 1, 6.12, 1)): q = ease((t - .15 - .12 * j) / T); gerak(o, 'walk-female', max(0, t) * .75, ke=('idle-subtle', t, 1 - ease(t / .2) if t < .2 else ease((t - T) / .3))); o.r.rotation_euler.z = -s_ * (pi / 2 - .35) * q; o.r.location.x, o.r.location.y = s_ * (.30 + .38 * q), y_; upd(); mata(o, (0, 3.9, 1.4), .8, x=4); o.ekspresi(senyum=.75, kedip=0); o.rambut(t, .1)
        a, b = shake(t, .004); e = ease(t / d); c.at((.02 + a, 3.55 + .15 * e, 2.46 + b), (0, 6.15, .78))
    return u
NC = (.70, 8.40, 0)      # Nisa di samping cermin, punggungnya ke dinding kanan
def ns_cermin(n, t, rz=-pi / 2): siap(n, t * .3, *NC[:2], rz)
def s09a():
    L = Lorong(True, paku=True, lampu=1.0); n = nisa(NC, -pi / 2); isi((-.7, 7.2, 1.9), (.5, 8.5, 1.3), 11, KN, .5); isi((-.3, 8.2, 2.4), (.2, 8.9, 1.4), 4, BR, .3); c = Cam(43)
    def u(t, d):
        q = ease((t - .15) / .4); w = .5 + .5 * sin(max(0, t - .5) * 8); siap(n, t * .3, .70 + .02 * w * q, 8.46 - .05 * w * q, -pi / 2 - .35); n.putar('spine_02', 8 - 8 * w); upd(); y0 = 8.79 - .075 * w * q
        for k, z in (('r', 1.40), ('l', 1.20)): n.letak(k, (.40, y0, z + .02 * w), (-.55, .55, .2), (.35, .85, -.1), siku=(.4, -.7, -.8)); n.jari(k, 30 + 34 * q, 20 + 20 * q)
        L.kain(0, tarik=(.40, 1.32, 1.4 * q * (.55 + .9 * w))); n.kepala(x=2, z=-12); n.ekspresi(takut=.7, marah=.35, kedip=kd(t)); n.rambut(t, .15); a, b = shake(t, .006); e = ease(t / d); c.at((-.62 + a, 7.05 + .05 * e, 1.46 + b), (.44, 8.60, 1.24))
    return u
def s09b():
    L = Lorong(True, paku=True, lampu=1.0, rt=False); isi((-.8, 8.2, 2.35), (-.2, 8.9, 2.0), 4, KN, .3); isi((.4, 8.2, 1.8), (-.2, 8.9, 2.0), 2, BR, .3); c = Cam(50); P0 = [o.location.copy() for o in L.pk]; J = [(0, .15), (9, .35), (1, .62), (2, .90), (10, 1.05), (3, 1.22), (4, 1.5)]
    def u(t, d):
        L.kain(0, sudut=1.25 * ease((t - .30) / 1.1) + .05 * sin(t * 22) * (t > .3))
        for i, t0 in J: s_ = max(0, t - t0); L.pk[i].location = P0[i] + Vector((.35 * s_ * (.5 - (i % 3) * .4), -.95 * s_, .55 * s_ - 4.9 * s_ * s_)); L.pk[i].rotation_euler.x = 14 * s_
        a, b = shake(t, .006); c.at((-.02 + a, 7.95, 1.70 + b), (-.24, 8.90, 1.96))
    return u
# ---------- s10-s14
def s10a():
    L = Lorong(True, buka={1: 80}, bilik={1: .8}, paku=True, lampu=.9); L.kain(0); m = sundel((0, 5, 0), pi); isi((-.6, 7.4, 1.4), (0, 5.5, 1.2), 12, KN, .5); isi((0, 3.2, 2.4), (0, 5.2, 1.5), 13, BR, .5); c = Cam(35); T = DUR('s10a') + .2
    def u(t, d): jalan(m, 'walk-female', (-.05, 4.2), (.05, 6.15), t, detik=T); m.kepala(x=13, z=0, y=7 * sin(t * 2)); m.sibak_ = .15 + .15 * sin(t * 3); m.rambut(t, 1.9); a, b = shake(t, .008); e = ease(t / d); c.at((.34 + a, 7.95, .46 + b), (.0, 5.5, 1.10 + .10 * e))
    return u
def s10b():
    L = Lorong(True, buka={1: 80}, bilik={1: 1.1}, paku=True, lampu=.9); L.lb[1].data.color = (1, .66, .34); m = ratmi((-.62, 1.75, 0), pi - .5); isi((.2, 3.6, 1.8), (-.6, 1.75, 1.3), 8, KN, .4); c = Cam(50)
    def u(t, d): q = ease(t / .35); siap(m, t * .3, -.72 + .14 * q, 1.70, pi - .45); m.putar('spine_02', 9 * q); m.kepala(x=-3, z=-4); upd(); m.letak('r', (-.34, 2.16 + .03 * sin(t * 6), 1.24), (.15, .9, .35), (.2, .3, -1), siku=(.7, -.2, -1)) if False else m.letak('l', (-.70, 2.18 + .02 * sin(t * 6), 1.24), (.05, .9, .45), (.1, .5, -.9), siku=(-.6, -.1, -1)); m.jari('l', 8, 4); ucap_tokoh(m, 'BU RATMI', 's10b', t, takut=.75, kaget=.35); m.rambut(t, .3); a, b = shake(t, .006); e = ease(t / d); c.at((.12 + a, 4.05 - .28 * e, 1.44 + b), (-.60, 1.85, 1.26))
    return u
def s11a():
    L = Lorong(True, kain=0, lampu=1.0); n = nisa(NC, -pi / 2); isi((-.7, 7.0, 2.0), (.5, 8.5, 1.2), 11, KN, .5); c = Cam(36); tk = max(.05, W('s11a', 'jatuh', .6) - .45)
    def u(t, d): q = min(1, max(0, t - tk) / .62); L.kain(q, sudut=1.2 * (1 - q)); ns_cermin(n, t); n.kepala(x=2, z=-34 + 50 * ease((t - .9) / .4)); n.ekspresi(takut=.7, kaget=.4, kedip=0); n.rambut(t, .3); a, b = shake(t, .005); e = ease(t / d); c.at((-.52 + a, 5.55 + .15 * e, 1.46 + b), (.18, 8.6, 1.12))
    return u
SK = (-.05, 6.75, 0)
def s11b():
    L = Lorong(True, kain=1, lampu=1.0); r = yaw(NC, SK); n = nisa(NC, r); muka(n, 5, (-.5, -.8, .2), KN); c = Cam(56)
    def u(t, d): siap(n, t * .3, *NC[:2], r); q = ease(t / .4); n.kepala(x=0, z=0, y=3); ucap(n, 's11b', t, takut=.55, sedih=.15); n.rambut(t, .25); a, b = shake(t, .003); e = ease(t / d); muka_k(c, n, r, 30, 1.34 - .14 * e, .02 + b, .0, (a, 0))
    return u
def s12a():
    L = Lorong(True, kain=1, lampu=1.0, buka={1: 80}, bilik={1: .6}); m = sundel((-.05, 6.9, 0), pi, 1); isi((.55, 8.7, 2.1), (0, 6.9, 1.2), 17, KN, .5); isi((-.7, 8.3, 1.4), (0, 6.9, 1.1), 7, BR, .4); isi((0, 5.2, 2.4), (0, 6.9, 1.4), 9, BR, .5); c = Cam(37); T = max(2.2, DUR('s12a') - .9)
    def u(t, d): q = ease((t - .35) / T); siap(m, t * .3, -.05, 6.9, pi + pi * q); gerak(m, 'walk-female', t * .5, ke=('idle-subtle', t, .55 if .02 < q < .98 else 1)); m.r.rotation_euler.z = pi + pi * q; m.r.location.x, m.r.location.y = -.05, 6.9; m.kepala(x=10 * (1 - q), z=0); m.rambut(t, .5); sibak_rambut(m); a, b = shake(t, .004); e = ease(t / d); c.at((-.38 + a, 8.78 - .10 * e, 1.52 + b), (-.03, 6.9, 1.12))
    return u
def s12b():
    L = Lorong(True, kain=1, lampu=1.0); m = sundel((0, 7.3, 0), 0); isi((.85, 8.2, 1.8), (0, 7.3, 1.5), 6, KN, .3); isi((.7, 6.6, 1.7), (0, 7.3, 1.5), 3, BR, .3); c = Cam(62)
    def u(t, d): siap(m, t * .3, 0, 7.3, .12); q = ease((t - .15) / 1.0); m.putar('spine_02', 0, 0, 12 * q); m.putar('spine_03', 0, 0, 16 * q); m.kepala(x=2, z=20 + 48 * q); m.sibak_ = .35 + .55 * q; lirik(m, .0030 * ease((t - .9) / .4), 0); m.ekspresi(kaget=.3 * q, takut=.25, kedip=0); m.rambut(t, .3); h = titik(m, 'head', False); a, b = shake(t, .003); e = ease(t / d); c.at((.92 + a, 7.62 - .02 * e, h.z + .06 + b), (h.x + .02, h.y, h.z + .02))
    return u
def cermin_s(mk=sundel, x=-.05, y=8.02, rz=-.10, kuat=1.0):
    L = Lorong(True, kain=1, lampu=.95); m = mk((x, y, 0), rz, 1); isi((-.5, 6.4, 2.0), (x, y, 1.2), 10, BR, .5); isi((.62, 8.80, 2.0), (x, y + .1, 1.10), 24 * kuat, (.90, .93, 1), .45); isi((-.80, 8.70, 1.5), (x, y + .1, 1.05), 9 * kuat, KN, .4); return L, m
def s13a():
    L, m = cermin_s(); c = Cam(47)
    def u(t, d): siap(m, t * .2, -.05, 8.02, -.10); m.kepala(x=6, z=30, y=0); m.sibak_ = .4; m.ekspresi(kaget=.3, kedip=0); m.rambut(t, .4); sibak_rambut(m); a, b = shake(t, .003); e = ease(t / d); c.at((.74 + a, 6.15 + .30 * e, 1.42 + b), (-.02, 9.1, 1.14))
    return u
def raba(m, t, k='r'):
    """Tangan ke belakang, jari meraba tepi lubang punggung."""
    upd(); q = 1 if k == 'l' else -1; b = m.r.pose.bones['spine_03']; M_ = m.r.matrix_world @ b.matrix @ b.bone.matrix_local.inverted(); L_ = m.lub; w = sin(t * 2.2); P = M_ @ Vector((L_['c'][0] + q * L_['rx'] * (1.12 + .10 * w), L_['y0'] + .118, L_['c'][1] - L_['rz'] * (.62 - .25 * w))); R = M_.to_3x3(); m.letak(k, P, R @ Vector((-q * .45, -.10, .88)), R @ Vector((-q * .15, -1, 0)), siku=R @ Vector((q * 1.0, .55, -.2))); m.jari(k, 16 + 8 * w, 8)
def s13b():
    L = Lorong(True, kain=1, lampu=1.0); m = sundel((0, 7.2, 0), 0, 1); isi((.6, 8.6, 2.2), (0, 7.3, 1.2), 15, KN, .5); isi((-.7, 8.2, 1.7), (0, 7.3, 1.1), 6, BR, .4); c = Cam(47)
    def u(t, d): siap(m, t * .2, 0, 7.2, 0); m.kepala(x=16, z=18); b0 = m.ambil('r'); raba(m, t); q = ease((t - .1) / .9); m.pasang_pose('r', b0, m.ambil('r'), q); m.rambut(t, .3); sibak_rambut(m); a, b = shake(t, .003); e = ease(t / d); c.at((.34 + a, 8.56 - .10 * e, 1.98 + b), (-.02, 7.30, 1.16))
    return u
def s14a():
    L = Lorong(True, kain=1, lampu=1.0); m = sekar_p((0, 7.0, 0), 0); muka(m, 6, (-.6, -.7, .2), KN); c = Cam(60)
    def u(t, d): siap(m, t * .3, 0, 7.0, 0); m.putar('spine_03', -1.6 * abs(sin(t * 5))); m.kepala(x=2, z=-3, y=5 * sin(t)); ucap_tokoh(m, 'SEKAR', 's14a', t, takut=.65, sedih=.7); m.rambut(t, .2); a, b = shake(t, .003); e = ease(t / d); muka_k(c, m, 0, 28, 1.42 - .16 * e, .02 + b, .0, (a, 0))
    return u
def s14b():
    L = Lorong(True, paku=False, kain=1, lampu=1.0, buka={1: 80}, bilik={1: .9}); m = ratmi((-.15, 3.0, 0), pi); isi((.4, 4.6, 1.9), (-.15, 3.0, 1.3), 8, KN, .4); c = Cam(47)
    def u(t, d): siap(m, t * .3, -.15, 3.0, pi - .1); m.kepala(x=5, z=0); upd(); b0 = m.ambil('r'); z_ = m.m['mz']; m.m['mz'] = z_ - .028; tutup_mulut_t(m, 'r'); m.m['mz'] = z_; q = ease((t - .25) / .7); m.pasang_pose('r', b0, m.ambil('r'), q); m.putar('spine_03', -1.4 * abs(sin(t * 4))); m.ekspresi(takut=.8, sedih=.6, kaget=.3, kedip=kd(t, 4)); m.rambut(t, .1); a, b = shake(t, .003); e = ease(t / d); c.at((.42 + a, 4.72 - .18 * e, 1.44 + b), (-.13, 3.0, 1.20))
    return u
# ---------- s15-s17 angin
class Terbang:
    """Selembar kain yang terbang lalu tersedot ke satu titik, atau jatuh ke lantai."""
    def __init__(s, p, w, h, warna, seed=0): s.p, s.w, s.h, s.sd = Vector(p), w, h, seed; s.U, s.V = 14, 44; s.o = mesh('terbang', np.zeros((s.U * s.V, 3)), [(i * s.V + j, (i + 1) * s.V + j, (i + 1) * s.V + j + 1, i * s.V + j + 1) for i in range(s.U - 1) for j in range(s.V - 1)], P.bahan('kain', warna)); s.o['tempel'] = 1; q = s.o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .004; s.v, s.u = np.meshgrid(np.linspace(-.5, .5, s.U), np.linspace(0, 1, s.V), indexing='ij')
    def _isi(s, X): s.o.data.vertices.foreach_set('co', X.astype(np.float32).ravel()); s.o.data.update(); s.o.data.shade_smooth()
    def sedot(s, T, q, t, lengkung=(0, 0, .35)):
        """q 0..1: ujung depan (u = 1) sampai duluan di titik T."""
        T = np.array(T); A = np.array(s.p); k = np.clip(q * 1.75 - (1 - s.u) * .75, 0, 1); k = k * k * (3 - 2 * k); d = T - A; f = d / max(1e-6, np.linalg.norm(d)); sd = np.cross(f, [0, 0, 1.0]); sd /= max(1e-6, np.linalg.norm(sd)); ph = s.sd * 1.7; L_ = (1 - s.u)[..., None] * (-f) * s.h * (1 - k)[..., None] * min(1, q * 3 + .2) + (1 - s.u)[..., None] * np.array([0, 0, -1.0]) * s.h * max(0, 1 - q * 3 - .2); lb = s.w * np.maximum(.05, (1 - k) ** .8); g = (.05 + .05 * (1 - k)) * np.sin(s.u * 9 - t * 13 + ph + s.v * 3)
        X = A + d * k[..., None] + L_ + sd * (s.v * lb)[..., None] + np.array([0, 0, 1.0]) * (g * np.minimum(1, k * 6 + q * 2) * (1 - k ** 4))[..., None] + np.array(lengkung) * (np.sin(k * pi))[..., None] + sd * (.03 * np.sin(s.v * 14 + ph) * (1 - k))[..., None]; s._isi(X)
    def jatuh(s, z0, t, delay=0):
        k = max(0, t - delay); z = z0 - 2.2 * k * k; r = np.random.default_rng(s.sd + 3); a = s.sd * 1.1; x, y = s.v * s.w, (s.u - .5) * s.h; dt = min(1, k / .7); lipat = .055 * (np.sin(s.u * 17 + a) * np.cos(s.v * 9 + a) + .7 * np.sin(s.v * 13 - s.u * 7)) ; zb = .012 + np.abs(lipat) * .9; zu = z + .22 * (s.u - .5) * (1 - dt) + lipat * 1.6 + .05 * np.sin(s.u * 6 - t * 8 + a); ca, sa = math.cos(a), math.sin(a); X = np.stack([s.p.x + (x * ca - y * sa) * (.78 + .1 * np.sin(s.u * 5)), s.p.y + (x * sa + y * ca) * .78, np.maximum(zb, zu)], -1); s._isi(X)
KNS = [((-.80, 4.9, 2.0), .55, 1.2, (.20, .035, .030)), ((.82, 5.6, 1.9), .50, 1.1, (.30, .27, .20)), ((-.75, 6.6, 1.1), .60, 1.0, (.10, .15, .13)), ((.55, 4.3, 1.0), .70, 1.0, (.26, .22, .13)), ((.10, 8.75, .5), .80, 1.5, (.150, .088, .050))]
def titik_lubang(m, dy=.02): upd(); b = m.r.pose.bones['spine_03']; M_ = m.r.matrix_world @ b.matrix @ b.bone.matrix_local.inverted(); return M_ @ Vector((m.lub['c'][0], m.lub['y0'] + dy, m.lub['c'][1])), M_.to_3x3()
def s15a():
    L = Lorong(True, kain=None, lampu=1.0); m = sekar_p((.0, 6.9, 0), -.9, 1); K_ = [Terbang(p, w, h, c_, i) for i, (p, w, h, c_) in enumerate(KNS)]; isi((-.5, 4.6, 2.1), (0, 6.6, 1.2), 17, KN, .6); isi((.5, 8.6, 2.0), (0, 6.9, 1.2), 11, BR, .5); c = Cam(34)
    def u(t, d):
        siap(m, t * .3, .0, 6.9, -.95); m.putar('spine_01', -6); m.kepala(x=-14, z=6); m.ekspresi(takut=.9, kaget=.7, kedip=0); m.rambut(t, 2.0); T, R = titik_lubang(m, .10)
        for i, k in enumerate(K_): k.sedot(T, .10 + .80 * min(1, max(0, (t + .25 - .22 * i) / 2.2)), t, (R @ Vector(((.55 if i % 2 else -.55), .35, .10 + .1 * (i % 3)))))
        a, b = shake(t, .012); e = ease(t / d); c.at((-.58 + a, 4.05 + .2 * e, 1.50 + b), (.04, 6.8, 1.14))
    return u
def s15b():
    L = Lorong(True, kain=None, lampu=1.0); m = sekar_p((.0, 7.0, 0), 0, 1); W_ = [((-.85, 8.4, 1.75), .34, 1.1, (.20, .035, .030)), ((.80, 8.3, 1.0), .36, 1.1, (.30, .27, .20)), ((.55, 8.5, 1.95), .30, 1.0, (.10, .15, .13)), ((-.60, 8.5, .75), .40, 1.2, (.150, .088, .050))]; K_ = [Terbang(p, w, h, c_, i) for i, (p, w, h, c_) in enumerate(W_)]; isi((.5, 8.7, 2.1), (0, 7.2, 1.2), 15, KN, .5); isi((-.7, 8.3, 1.4), (0, 7.2, 1.1), 7, BR, .4); c = Cam(52)
    def u(t, d):
        siap(m, t * .3, 0, 7.0, 0); m.putar('spine_01', -5); m.kepala(x=-8); m.rambut(t, 1.2); sibak_rambut(m); T, R = titik_lubang(m, .015)
        for i, k in enumerate(K_): k.sedot(T, .30 + .62 * min(1, max(0, (t + .3 - .16 * i) / 2.0)), t, (0, .10, .08))
        a, b = shake(t, .009); e = ease(t / d); c.at((.22 + a, 8.80 - .14 * e, 1.46 + b), (0, 7.1, 1.18))
    return u
def s16a():
    L = Lorong(True, kain=1, lampu=1.0); m, r_ = sekar_p((0, 6.7, 0), 0), ratmi((0, 7.4, 0), 0); isi((-.4, 4.9, 2.0), (0, 6.7, 1.25), 14, KN, .5); isi((.6, 8.0, 2.2), (0, 6.9, 1.3), 9, BR, .4); c = Cam(43); T = max(.8, W('s16a', 'meluk', 1.3) - .25)
    def u(t, d):
        siap(m, t * .3, 0, 6.7, 0); m.kepala(x=6, z=-4, y=9 * ease((t - T - .3) / .8)); q = ease((t - T) / .45)
        if t < T: jalan(r_, 'walk', (.62, 8.25), (.20, 7.16), t, detik=T); r_.r.rotation_euler.z = -.25
        else: siap(r_, t * .3, .20 + .11 * q, 7.16 - .24 * q, -.25 + .10 * q); r_.putar('spine_02', 9 * q); r_.kepala(x=4, z=4 * q, y=10 * q)
        upd(); f0 = titik(m, 'spine_01', False)
        for k, s_ in (('l', 1), ('r', -1)): b0 = r_.ambil(k); r_.letak(k, (f0.x - s_ * .02 + s_ * .035, f0.y - .175 - .03 * (k == 'l'), f0.z + .10 + .05 * (k == 'l')), (-s_ * .97, -.15, .05), (0, 1, 0), siku=(s_ * 1.0, .1, -.35)); r_.rileks(k, .7); r_.pasang_pose(k, b0, r_.ambil(k), q)
        m.ekspresi(sedih=.8, takut=.4 * (1 - q), kedip=.7 * ease((t - T - .5) / .6)); r_.ekspresi(sedih=.9, takut=.3, kedip=.6 * q); m.rambut(t, 1.3 - .8 * q); r_.rambut(t, .3); a, b = shake(t, .006); e = ease(t / d); c.at((-.42 + a, 4.65 + .20 * e, 1.45 + b), (.04, 6.75, 1.20))
    return u
def s16b():
    L = Lorong(True, kain=1, lampu=1.0); O = [((-.35, 6.2, 0), .75, 1.0, KNS[0][3]), ((.38, 6.7, 0), .65, .95, KNS[1][3]), ((-.10, 7.2, 0), .75, .95, KNS[2][3]), ((.15, 5.4, 0), .70, .9, KNS[3][3])]; K_ = [Terbang(p, w, h, c_, i) for i, (p, w, h, c_) in enumerate(O)]; isi((-.4, 4.4, 2.2), (0, 6.6, .8), 15, KN, .6); S = [(o, o.data.energy) for o in bpy.data.objects if o.type == 'LIGHT']; c = Cam(36); th = max(.25, W('s16b', 'hilang', .7) - .10)
    def u(t, d):
        f = 0.0 if th - .30 < t < th + .02 else (.35 if th + .02 <= t < th + .10 else 1); f = f if t >= th - .30 else 1; [o.data.__setattr__('energy', e0 * f) for o, e0 in S]; L.lp.nyala(f); tt = t - th + .10
        for i, k in enumerate(K_): k.o.hide_render = bool(t < th - .15); k.jatuh(1.55 - .12 * i, max(0, tt), .10 * i)
        a, b = shake(t, .004); e = ease(t / d); c.at((-.30 + a, 3.70 + .25 * e, 1.62 + b), (.02, 7.0, .92))
    return u
class Pecah:
    """Cermin jadi pecahan: retak menjalar dari satu titik, lalu jatuh satu-satu."""
    def __init__(s, L, c0=(.06, 1.36)):
        L.cermin.hide_render = True; k = L.cermin.data.materials[0]; balok([(0, 8.952, 1.10, .90, .004, 1.92)], mat('alas_cermin', (.030, .024, .020), .9), None, 'alas_c')['tempel'] = 1; g = random.Random(11); A = sorted(i / 15 * 2 * pi + g.uniform(-.13, .13) for i in range(15)); R = (0, .10, .24, .44, .75, 1.7); c0 = np.array(c0); s.P = []; X0, X1, Z0, Z1 = -.44, .44, .15, 2.05
        V = {(i, j): c0 + (0 if j == 0 else R[j] * g.uniform(.82, 1.2) if j < 5 else R[j]) * np.array((math.cos(A[i]), math.sin(A[i]))) for i in range(15) for j in range(6)}
        def klip(pl):
            for ax, lim, sg_ in ((0, X0, 1), (0, X1, -1), (1, Z0, 1), (1, Z1, -1)):
                o = []
                for a, b in zip(pl, pl[1:] + pl[:1]):
                    da, db = (a[ax] - lim) * sg_, (b[ax] - lim) * sg_
                    if da >= 0: o.append(a)
                    if da * db < 0: o.append(a + (b - a) * da / (da - db))
                pl = o
                if len(pl) < 3: return None
            return pl
        for i in range(15):
            for j in range(5):
                q = [V[i, j], V[i, j + 1], V[(i + 1) % 15, j + 1], V[(i + 1) % 15, j]]; q = q[1:] if j == 0 else q; q = klip([np.array(v) for v in q])
                if q: m_ = np.mean(q, 0); s.P.append((np.array(q), m_, float(np.linalg.norm(m_ - c0)), g.uniform(0, 1), g.uniform(-1, 1), g.uniform(-1, 1)))
        VV, F = [], []
        for q, *_ in s.P: j = len(VV); VV += [(v[0], 8.945, v[1]) for v in q]; F.append(tuple(range(j, j + len(q))))
        s.o = mesh('pecahan', VV, F, k, None, False); s.o['tempel'] = 1; s.c0 = c0; s.jr = [torus(.001, .001, k, None, (0, -9, 0), 'Y', 8, 6)] if False else []
    def u(s, t, t0, t1):
        X = []; w = max(0, t - t0) * 3.2
        for q, m_, r, a, b, c_ in s.P:
            rt = 1 if r < w else 0; sk = 1 - .030 * rt; Y = [m_ + (v - m_) * sk for v in q]; f = max(0, t - t1 - a * .75 - r * .10); ang = b * .012 * rt + c_ * 5 * f; an2 = b * 3 * f; tl = c_ * .018 * rt; ca, sa = math.cos(an2), math.sin(an2); zf = -4.9 * f * f
            for v in Y: dx, dz = v - m_; dx, dz = dx * ca - dz * sa, dx * sa + dz * ca; y = 8.944 + dz * math.sin(ang) + dx * tl - .55 * f * (.4 + a); X.append((m_[0] + dx + .25 * b * f, min(y, 8.944 if f == 0 else 8.94), max(.006 + .01 * a, m_[1] + dz * math.cos(ang) + zf)))
        s.o.data.vertices.foreach_set('co', np.array(X, np.float32).ravel()); s.o.data.update()
def s17a():
    L = Lorong(True, kain=1, lampu=1.0); K_ = Pecah(L); isi((-.7, 7.2, 1.9), (0, 8.9, 1.2), 9, KN, .5); isi((.7, 7.6, 2.3), (0, 8.9, 1.5), 6, BR, .4); c = Cam(39); t0 = .12; t1 = max(.6, W('s17a', 'pecah', .8) + .12)
    def u(t, d): K_.u(t, t0, t1); a, b = shake(t, .010 * math.exp(-max(0, t - t1) * 1.5) + .003); e = ease(t / d); c.at((-.52 + a, 6.95 + .10 * e, 1.46 + b), (.02, 8.94, 1.08))
    return u
def s17b():
    L = Lorong(True, kain=1, lampu=1.0); m, y = dewi(), yuli(); isi((.2, 8.0, 2.1), (0, 5.9, 1.2), 17, KN, .6); c = Cam(30)
    def u(t, d):
        for o, s_, y_, j in ((m, -1, 5.75, 0), (y, 1, 5.95, 1)): siap(o, t * .3 + j, s_ * .62, y_, pi + s_ * .55); mata(o, (.62, 8.3, 1.35), .75, x=3); o.kepala(x=3, z=(-16 if s_ < 0 else 22), y=7 * ease((t - .8 - .3 * j) / .9)); o.ekspresi(senyum=.35 + .6 * ease((t - .5) / 1.0), kedip=kd(t, 3 + j)); o.rambut(t, .05)
        a, b = shake(t, .004); e = ease(t / d); c.at((-.22 + a, 8.45 - .30 * e, 1.50 + b), (0, 5.85, 1.12))
    return u
# ---------- s18-s23 pagi
RR = (.12, -7.45, 0)
def pagi_(gerbang=82): return Depan(False, gerbang)
def s18a():
    D = pagi_(); r = rara(RR, pi); k = koper(); isi((-1.8, -5.2, 2.6), (0, -7.4, 1.0), 48, PGJ, .9); c = Cam(39)
    def u(t, d): D.update(t); siap(r, t * .4, *RR[:2], pi); upd(); k.location = (-.30, -7.50, 0); k.rotation_euler.z = pi + .1; w = sin(t * 9); r.letak('r', (.37 + .04 * w, -7.36, 1.40), (.35 * w, -.05, 1), (0, 1, 0), siku=(.7, .1, -1)); r.jari('r', 6, 3); r.kepala(x=0, z=10, y=5 * sin(t * 2)); r.ekspresi(senyum=1, tertawa=.25, kedip=kd(t, 6)); r.rambut(t, .3); a, b = shake(t, .005); e = ease(t / d); c.at((-.62 + a, -4.55 - .22 * e, 1.44 + b), (.05, -7.45, 1.00))
    return u
def s18b():
    D = pagi_(); r = rara(RR, pi); k = koper(); isi((-1.3, -5.6, 2.2), (.1, -7.4, 1.3), 30, PGJ, .7); c = Cam(56)
    def u(t, d): D.update(t); siap(r, t * .4, *RR[:2], pi); k.location = (-.30, -7.50, 0); k.rotation_euler.z = pi + .1; r.kepala(x=-2, z=14, y=6 * ease((t - .4) / .6)); lirik(r, .0008, 0); r.ekspresi(senyum=.9, tertawa=.35 * ease((t - .6) / .5), kedip=kd(t, 6)); r.rambut(t, .35); a, b = shake(t, .003); e = ease(t / d); muka_k(c, r, pi, -32, 1.75 - .14 * e, .02 + b, -.06, (a, 0))
    return u
def pelukan():
    """Nisa menghadap -y, Rara menghadap +y. Kamera dari belakang Rara: muka Nisa di bahunya."""
    D = pagi_(); n, r = nisa((0, -6.40, 0), 0), rara((0, -6.8, 0), pi)
    def f(t):
        D.update(t); siap(n, t * .3, .06, -6.47, 0); n.putar('spine_02', 11); siap(r, t * .3, -.07, -6.75, pi); r.putar('spine_02', 4); r.kepala(x=8, z=12, y=-6); n.kepala(x=6, z=12, y=8); upd(); s_ = titik(r, 'spine_03', False)
        for k, q in (('l', 1), ('r', -1)): n.letak(k, (s_.x + q * .095, s_.y - .150 - .02 * (k == 'l'), s_.z - .02 - .13 * (k == 'l') + .008 * sin(t * 2)), (-q * .95, -.1, .15 * q), (0, 1, 0), siku=(q * 1.0, .1, -.3)); n.rileks(k, .6)
        for k, q in (('l', 1), ('r', -1)): r.letak(k, (-q * .20, -6.36, 1.02), (-q * -.5, .8, .1), (q * 1.0, 0, 0), siku=(-q, .1, -.6)); r.rileks(k, .6)
    return n, r, f
def s19a():
    n, r, f = pelukan(); isi((1.0, -8.2, 2.2), (0, -6.5, 1.35), 9, PGJ, .7); c = Cam(56)
    def u(t, d): f(t); n.ekspresi(sedih=.75, takut=.15, kedip=.55 * ease((t - .5) / .8)); n.rambut(t, .25); r.rambut(t, .25); h = titik(n, 'head', False); a, b = shake(t, .003); e = ease(t / d); c.at((.62 - .05 * e + a, -7.95, 1.52 + b), (h.x - .02, h.y, h.z - .06))
    return u
def s19b():
    n, r, f = pelukan(); isi((.6, -8.3, 2.0), (0, -6.5, 1.35), 7.5, PGJ, .7); c = Cam(74)
    def u(t, d): f(t); q = ease((t - .5) / .5); n.kepala(x=4, z=10, y=6); lirik(n, -.0006, -.0006 * (1 - q)); n.ekspresi(sedih=.65, senyum=.15 * q, kedip=1 if 1.1 < t < 1.22 else .12); n.rambut(t, .25); r.rambut(t, .25); h = titik(n, 'head', False); a, b = shake(t, .002); e = ease(t / d); c.at((.50 + a, -7.75, 1.46 + b), (h.x + .01, h.y, h.z + .02 - .02 * e))
    return u
RB, NB = (.18, -5.55, 0), (-.62, -4.75, 0)
def s20a():
    D = pagi_(); r = rara(RB, 0); n = nisa(NB, 0); k = koper(); y1 = yaw(RB, NB); isi((-1.7, -4.4, 2.3), (.2, -5.5, 1.2), 26, PGJ, .7); c = Cam(45)
    def u(t, d): D.update(t); siap(r, t * .3, *RB[:2], y1); q = ease((t - .9) / .6); P2.P1.pegang_koper(r, k, .09 * q); r.kepala(x=2, z=-2, y=8 * ease((t - .5) / .6)); ucap_tokoh(r, 'RARA', 's20a', t, senyum=.65); r.rambut(t, .3); siap(n, t * .3, *NB[:2], yaw(NB, RB)); n.rambut(t, .2); a, b = shake(t, .004); e = ease(t / d); c.at((.42 - .05 * e + a, -3.25, 1.42 + b), (.16, -5.5, 1.08))
    return u
def s20b():
    D = pagi_(); r, n = rara((0, -5, 0), pi), nisa((0, -6, 0), pi); k = koper(); isi((-1.6, -1.9, 2.6), (0, -4.5, 1.0), 34, PGJ, .9); c = Cam(37); T = DUR('s20b') + .15
    def u(t, d): D.update(t); jalan(r, 'walk-female', (-.18, -4.9), (-.12, -3.15), t, detik=T); P2.P1.pegang_koper(r, k, .10); r.kepala(x=0, z=8 * sin(t * 2)); r.ekspresi(senyum=.8, kedip=kd(t, 6)); r.rambut(t, .35); jalan(n, 'walk-female', (.46, -6.0), (.44, -4.45), t, detik=T, mulai=.4); mata(n, titik(r, 'head', False), .7, x=4); n.ekspresi(senyum=.12, kedip=kd(t)); n.rambut(t, .25); a, b = shake(t, .005); e = ease(t / d); c.at((-.45 + a, -.55, 1.62 + b), (.06, -4.2, 1.02))
    return u
def ns_bangku(n, t, D, maju=-3):
    p = D.bg.e.location; duduk_tepi(n, 'sitting-idle', t * .4, p.x, p.y, D.bg.duduk + .07, 0, tepi=D.bg.tepi); maju and n.putar('spine_02', maju); upd(); pangkuan(n)
def s21a():
    D = pagi_(); n = nisa((-1.9, -.4, 0)); r = rara((-.95, -1.05, 0)); isi((-1.2, -2.8, 2.2), (-1.9, -.3, .9), 22, PGJ, .8); c = Cam(37)
    def u(t, d): D.update(t); ns_bangku(n, t, D); q = ease((t - .8) / .7); n.r.location.y += .015 * q; mata(n, (-.95, -1.05, 1.3), .7, x=-2); n.ekspresi(senyum=.35, kedip=kd(t)); n.rambut(t, .15); siap(r, t * .3, -1.02, -1.02, yaw((-1.02, -1.02), (-1.9, -.4))); r.r.location.z += .07; upd(); r.kepala(x=6); r.rambut(t, .25); a, b = shake(t, .004); e = ease(t / d); c.at((-.52 + a, -2.02 + .10 * e, 1.40 + b), (-1.72, -.36, .92))
    return u
def s22a():
    D = pagi_(); n = nisa((-1.9, -.4, 0)); isi((-1.0, -1.9, 1.8), (-1.9, -.35, 1.1), 11, PGJ, .5); c = Cam(60)
    def u(t, d): D.update(t); ns_bangku(n, t, D); q = ease((t - .5) / 1.3); n.kepala(x=2 + 3 * q, z=22 - 16 * q); lirik(n, 0, -.0008 * q); n.ekspresi(senyum=.55 * (1 - q), takut=.45 * q, kedip=1 if .4 < t < .5 else 0); n.rambut(t, .15); a, b = shake(t, .002); e = ease(t / d); muka_k(c, n, 0, 48, 1.40 - .14 * e, .0 + b, .0, (a, 0))
    return u
def s22b():
    D = pagi_(); n = nisa((-1.9, -.4, 0)); e_, md, kk = badan_kibar(n, .024); isi((-1.3, -2.4, 2.0), (-1.9, -.3, .9), 17, PGJ, .7); c = Cam(47); ts = max(.02, W('s22b', 'siulan', .1))
    def u(t, d): ns_bangku(n, t, D); q = ease((t - ts) / .5); e_.location = (t * .1, t * .6, t * .1); md.strength = kk * q * (.7 + .3 * sin(t * 9)); n.kepala(x=4, z=-6 + 40 * ease((t - 1.6) / .6)); lirik(n, .0020 * ease((t - 1.5) / .4), 0); n.ekspresi(takut=.6 * q, kaget=.25 * q, kedip=kd(t)); n.rambut(t, .1 + 1.5 * q); a, b = shake(t, .003); e = ease(t / d); c.at((-1.10 + a, -2.15 + .12 * e, 1.24 + b), (-1.88, -.32, .92))
    return u
NE, RE = (-.30, -2.55, 0), (.66, -3.85, 0)
def s23a():
    D = pagi_(); r = rara(RE, yaw(RE, NE)); ps = yaw(RE, NE); isi((-.8, -2.2, 2.0), (.66, -3.85, 1.25), 26, PGJ, .6); c = Cam(56)
    def u(t, d): D.update(t); siap(r, t * .3, *RE[:2], ps); r.kepala(x=2, z=0, y=13 * ease((t - .2) / .6)); ucap_tokoh(r, 'RARA', 's23a', t, kaget=.20, senyum=.12); r.rambut(t, .25); a, b = shake(t, .003); e = ease(t / d); muka_k(c, r, ps, -34, 1.55 - .10 * e, .02 + b, -.04, (a, 0))
    return u
def s23b():
    D = pagi_(); n = nisa(NE, yaw(NE, RE)); ps = yaw(NE, RE); isi((.9, -3.9, 2.0), (-.3, -2.55, 1.25), 7, PGJ, .6); c = Cam(52)
    def u(t, d): D.update(t); siap(n, t * .3, *NE[:2], ps); q = ease((t - .15) / .9); n.kepala(x=3, z=2, y=9 * q); n.ekspresi(senyum=.25 + .70 * q, kedip=0); n.rambut(t, .2); a, b = shake(t, .002); e = ease(t / d); muka_k(c, n, ps, 30, 1.60 - .12 * e, .02 + b, -.08, (a, 0))
    return u
def rapikan_celana(n):
    """Celana di balik sweter dibuang supaya tidak menyembul di dekat lubang."""
    mb = n.o['baju'].data; Z = np.empty(len(mb.vertices) * 3, np.float32); mb.vertices.foreach_get('co', Z); zb = float(np.percentile(Z[2::3], .5)) + .045; me = n.o['celana'].data; b = bmesh.new(); b.from_mesh(me); bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.z > zb], context='VERTS'); b.to_mesh(me); b.free()
def s23c():
    D = pagi_(); ps = yaw(NE, RE); n = nisa(NE, ps); rapikan_celana(n); bolong(n, darah=.70, rx=.092, rz=.130, turun=.7); r = rara(RE, yaw(RE, NE)); isi((-1.4, -1.0, 2.3), (-.3, -2.5, 1.15), 20, PGJ, .7); isi((-.3, -1.9, 2.1), (.66, -3.85, 1.2), 22, PGJ, .5); c = Cam(35)
    def u(t, d): siap(n, t * .3, *NE[:2], ps); n.kepala(x=3, z=2, y=9); n.rambut(t, .5); sibak_rambut(n); siap(r, t * .3, *RE[:2], yaw(RE, NE)); r.kepala(x=0, z=2, y=11 + 3 * sin(t * .9)); r.ekspresi(kaget=.15, senyum=.20, kedip=kd(t, 6)); r.rambut(t, .25); a, b = shake(t, .003); e = ease(t / d); c.at((-.78 + .05 * e + a, -1.02 - .28 * e, 1.46 + b), (.00, -3.0, 1.10))
    return u
# ---------- sampul
def s90c():
    L = Lorong(True, kain=0, lampu=1.15); n, m = nisa(NC, -pi / 2), sundel((-.42, 7.15, 0), 0); isi((-.6, 6.0, 2.0), (.5, 8.5, 1.2), 16, KN, .5); isi((.5, 5.6, 1.7), (-.4, 7.1, 1.2), 14, KN, .4); isi((-.2, 8.0, 2.45), (0, 8.9, 1.4), 8, BR, .4); c = Cam(33)
    def u(t, d):
        L.kain(0, sudut=1.55, tarik=(.42, 1.30, 1.8)); siap(n, 0, .72, 8.42, -pi / 2 - .30); upd()
        for k, z in (('r', 1.40), ('l', 1.20)): n.letak(k, (.42, 8.73, z), (-.55, .55, .2), (.35, .85, -.1), siku=(.4, -.7, -.8)); n.jari(k, 60, 36)
        n.kepala(x=0, z=26); n.ekspresi(takut=1, kaget=.5, kedip=0); n.rambut(0, .3); siap(m, 0, -.46, 7.10, pi / 2 + .55); m.kepala(x=10, z=6, y=8); m.rambut(0, .7); c.at((.18, 4.72, 1.46), (.10, 8.3, 1.18))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
