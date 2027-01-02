"""Jangan Lihat Punggungnya Part 1. Set, tokoh, lubang punggung ada di dasar.py. Punggung Sekar baru terbuka di s16-s18 lewat cermin."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dasar import *; from dasar import _lub
muat(DJ); DUR = rencana('jlp1')
def ganti(n, t, z=0): tegak(n, t); n.r.rotation_euler.z = z; return n
def siap(n, t, x=None, y=None, rz=None):
    tegak(n, t)
    if x is not None: n.r.location.x, n.r.location.y = x, y
    if rz is not None: n.r.rotation_euler.z = rz
    upd()
def mata(n, tuju, k=.8, maks=70, x=None):
    """Kepala menoleh ke titik dunia; kembalikan sudut z."""
    h = titik(n, 'head', False); d = Vector(tuju) - h; a = math.degrees((math.atan2(d.x, -d.y) - n.r.rotation_euler.z + pi) % (2 * pi) - pi); a = max(-maks, min(maks, a)); p = -math.degrees(math.atan2(d.z, math.hypot(d.x, d.y))); n.kepala(z=a * k, x=p * .7 if x is None else x); upd(); return a
def pegang_koper(n, e, dz=0, dx=0): upd(); f, r = arah(n, (0, -1, 0)), arah(n, (-1, 0, 0)); p = n.r.location; q = Vector((p.x, p.y, 0)) + r * (.29 + dx) - f * .05; e.location = (q.x, q.y, dz); e.rotation_euler.z = n.r.rotation_euler.z; n.letak('r', q + UP * (.880 + dz), f * .55 - UP * .5, -UP, siku=r * .8 - f * .6); n.genggam_gagang('r')
# ---------- s01-s03
def s01a():
    L = Lorong(True, buka={2: 0}); m = sekar((0, 2.4, 0), 0, 0); n = nisa((.40, .62, 0), pi); isi((-.5, .8, 2.2), (0, 3.2, 1.1), 16, KN, .6); c = Cam(36); T = max(3.2, DUR('s01a') + .2)
    def u(t, d): siap(n, t * .3, .40, .62, pi); n.kepala(z=8); n.rambut(t, 0); jalan(m, 'walk-backwards', (.05, 2.2), (-.02, 4.5), t, detik=T, mundur=1); m.r.rotation_euler.z = .08; m.kepala(x=2, z=3); m.ekspresi(senyum=.75, kedip=kd(t, 3)); m.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((-.42 + a, -.95 + .10 * e, 1.52 + b), (.06, 3.0, .98))
    return u
def s01b():
    L = Lorong(True); n = nisa((.30, 1.2, 0), pi); muka(n, 8, (-.6, .6, .3), KN); isi((.8, 2.2, 1.7), (.3, 1.2, 1.4), 5, BR, .4); c = Cam(60)
    def u(t, d): siap(n, t * .3); q = ease((t - .5) / .6); w = ease((t - 1.5) / .6); n.r.rotation_euler.z = pi; n.kepala(x=2, z=4 - 5 * w); lirik(n, .0006, 0); n.ekspresi(senyum=.60 * q * (1 - .75 * w), takut=.30 * w, kedip=1 if 1.35 < t < 1.47 else 0); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); muka_k(c, n, pi, 52, 1.36 - .10 * e, .01 + b, .04, (a, 0))
    return u
def s02a():
    D = Depan(False, 82); n = nisa((0, -7.8, 0), pi); k = koper(); isi((1.6, -5.4, 2.2), (0, -7.8, 1.2), 26, (.92, .96, 1), .8); c = Cam(42)
    def u(t, d): siap(n, t * .3, 0, -7.75, pi); pegang_koper(n, k); q = ease((t - .4) / 1.2); n.kepala(x=-7 * q, z=14 - 26 * q); n.ekspresi(senyum=.35 * q, kedip=kd(t)); n.rambut(t, .35); D.update(t); a, b = shake(t, .005); e = ease(t / d); c.at((1.02 + a, -5.05 - .12 * e, 1.42 + b), (.06, -7.75, 1.06))
    return u
def s02b():
    D = Depan(False, 82); n = nisa((0, -6.3, 0), pi); k = koper(); c = Cam(32); T = max(2.6, DUR('s02b') + .2)
    def u(t, d): jalan(n, 'walk-female', (0, -6.35), (.02, -4.15), t, detik=T); pegang_koper(n, k); n.kepala(x=-3, z=5 * sin(t)); n.rambut(t, .3); D.update(t); a, b = shake(t, .006); e = ease(t / d); c.at((1.75 - .15 * e + a, -10.3 + .35 * e, 1.85 + b), (.10, -2.4, 1.38))
    return u
def s03a():
    K = Kamar('nisa', False, tanpa=('plafon',)); n = nisa((-.35, 1.15, 0), pi); k = koper(); c = Cam(27)
    def u(t, d): K.update(t); q = ease((t - .5) / .9); siap(n, t * .3, -.32, 1.05, pi - .5); n.putar('spine_02', 14 * q); n.putar('spine_01', 8 * q); pegang_koper(n, k, .20 * (1 - q), .04); n.kepala(x=16 * q, z=0); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-.10 + a, .18 + .06 * e, 3.55 + b), (.10, 1.62, .2))
    return u
def s03b():
    K = Kamar('nisa', False); n = nisa(); isi((-1.1, .9, 2.0), (.5, 1.5, .9), 16, PGJ, .7); c = Cam(36)
    def u(t, d): K.update(t); tepi_kasur(n, t * .5, K, 1.62); q = ease((t - .3) / 1.0); w = ease((t - 1.6) / .9); n.kepala(x=-14 * q + 8 * w, z=-26 * q + 48 * w); upd(); [n.letak(z, titik(n, 'pelvis', False) + Vector((.02, s_ * .30, -.035)), (-.5, s_ * .7, -.05), (0, 0, -1), siku=(.5, s_, .2)) or n.rileks(z, .3) for z, s_ in (('l', -1), ('r', 1))]; n.ekspresi(senyum=.65, kedip=kd(t)); n.rambut(t, .15); a, b = shake(t, .004); e = ease(t / d); c.at((-1.28 + .06 * e + a, .42 + .05 * e, 1.32 + b), (.48, 1.68, .90))
    return u
# ---------- s04-s05 Bu Ratmi
def s04a():
    L = Lorong(False); m = ratmi((-.36, 1, 0), pi); n = nisa((.36, 1, 0), pi); k = kunci_cincin(5); c = Cam(36); T = max(3.4, DUR('s04a') + .2); isi((.2, 5.4, 2.2), (0, 3, 1.1), 20, PGJ, .8)
    def u(t, d): jalan(m, 'walk', (-.36, 1.0), (-.36, 3.0), t, detik=T); jalan(n, 'walk-female', (.34, .92), (.36, 2.92), t, detik=T, mulai=.4); m.kepala(x=0, z=-14); m.ekspresi(senyum=.35, kedip=kd(t, 4)); n.kepala(x=0, z=26 * sin(t * 1.1)); n.ekspresi(senyum=.4, kedip=kd(t)); upd(); y = m.r.location.y; m.letak('l', (-.62, y + .20, .96), (.1, .9, .2), (.6, 0, .6), siku=(-.7, -.5, -.8)); m.genggam_gagang('l'); p = m.telapak('l').translation; k.location = (p.x + .02, p.y + .02, p.z - .035); k.rotation_euler = (.25 * sin(t * 7), .30 * sin(t * 6), .4); m.rambut(t, 0); n.rambut(t, .2); a, b = shake(t, .005); e = ease(t / d); c.at((.28 + a, 5.95 - .10 * e, 1.46 + b), (0, 2.6, 1.02))
    return u
RT4, NS4 = (-.38, 3.05, 0), (.42, 2.86, 0)
def s04b():
    L = Lorong(False); m = ratmi(RT4, pi); n = nisa(NS4, 0); psi = yaw(RT4, NS4); muka(m, 5, (.6, -.6, .3), PGJ); isi((.6, 4.2, 1.9), (-.38, 3.05, 1.4), 9, KN, .5); c = Cam(58)
    def u(t, d): q = ease((t - .05) / .5); siap(m, t * .3, *RT4[:2], psi - .5 + .3 * q); m.kepala(x=4, z=-20 + 30 * q); ucap_tokoh(m, 'BU RATMI', 's04b', t, senyum=.22); m.rambut(t, 0); siap(n, t * .3, *NS4[:2], yaw(NS4, RT4)); n.kepala(x=2); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); muka_k(c, m, psi, 46, 1.40 - .12 * e, .02 + b, .03, (a, 0))
    return u
def s04c():
    L = Lorong(False); m = ratmi(RT4, 0); n = nisa(NS4, 0); psi = yaw(NS4, RT4); muka(n, 5, (-.6, -.6, .3), PGJ); isi((-.6, 4.2, 1.9), (.42, 2.9, 1.4), 9, KN, .5); c = Cam(60)
    def u(t, d): siap(n, t * .3, *NS4[:2], psi + .15); q = ease((t - .6) / .6); n.kepala(x=2 * q, z=-8, y=7 * q); n.ekspresi(kaget=.18 * q, takut=.12 * q, kedip=1 if .45 < t < .57 else 0); n.rambut(t, .05); siap(m, t * .3, *RT4[:2], yaw(RT4, NS4)); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); muka_k(c, n, psi, 44, 1.36 - .12 * e, .02 + b, .03, (a, 0))
    return u
def s05a():
    L = Lorong(False); m = ratmi(RT4, 0); n = nisa(NS4, 0); psi = yaw(NS4, RT4); muka(n, 5, (-.6, -.6, .3), PGJ); isi((-.6, 4.2, 1.9), (.42, 2.9, 1.4), 9, KN, .5); c = Cam(50)
    def u(t, d): siap(n, t * .3, *NS4[:2], psi + .15); n.kepala(x=0, z=-6, y=5 * ease(t / .5)); ucap(n, 's05a', t, takut=.12, kaget=.10); n.rambut(t, .05); siap(m, t * .3, *RT4[:2], yaw(RT4, NS4)); m.kepala(x=4); m.ekspresi(senyum=.3, kedip=kd(t, 4)); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); muka_k(c, n, psi, -48, 1.62 - .12 * e, .03 + b, .0, (a, 0))
    return u
def s05b():
    L = Lorong(False); m = ratmi(RT4, 0); n = nisa(NS4, 0); k = kunci_cincin(1); lb = balok([(0, 0, -.052, .034, .005, .050)], mat('label_k', (.42, .30, .12), .5), k, 'label', .002); q5 = teks('5', .034, mat('cat_h', (.02, .015, .012), .6), k, (0, -.0035, -.054)); q5['tempel'] = 1; isi((.2, 2.2, 1.8), (.05, 2.95, 1.0), 2.6, PGJ, .4); isi((-.3, 3.9, 1.6), (.05, 2.95, 1.0), 2.2, KN, .4); c = Cam(54); P0 = Vector((.05, 2.92, 1.00)); tj = max(.55, DUR('s05b') * .32)
    def u(t, d): siap(n, 0, *NS4[:2], yaw(NS4, RT4)); siap(m, 0, *RT4[:2], yaw(RT4, NS4)); n.kepala(x=16); m.kepala(x=14); n.letak('r', P0 + Vector((.02, .0, -.030)), (-.92, .20, .05), (0, 0, 1), siku=(.5, .3, -1)); g = ease((t - tj - .12) / .4); n.jari('r', 14 + 42 * g, 10 + 24 * g); q = ease((t - tj - .05) / .4); w = min(1, max(0, (t - tj) / .12)); m.letak('r', P0 + Vector((-.055, .0, .105 + .06 * q)), (.88, -.10, -.42), (.1, 0, -1), siku=(-.4, -.7, -.7)); m.jari('r', 46 - 30 * w, 34 - 20 * w); h = .085 * (1 - w * w); k.location = P0 + Vector((-.012, 0, .012 + h)); k.rotation_euler = (1.45 * w, 0, 1.2); n.rambut(0, 0); m.rambut(0, 0); a, b = shake(t, .003); e = ease(t / d); c.at((.10 + a, 2.28 + .04 * e, 1.44 + b), (.02, 2.95, 1.01))
    return u
# ---------- s06-s08 penghuni
def s06a():
    L = Lorong(False, buka={2: 78, 3: 78, 4: 78}, bilik={2: .5, 3: .5, 4: .5}); n = nisa((.42, 1.05, 0), pi); O = [(sekar((1.2, 2.9, 0), 0, 0), 1, 2.90, -.10), (dewi((-1.2, 4.35, 0)), -1, 4.38, .15), (yuli((1.2, 5.5, 0)), 1, 5.52, .40)]; isi((0, .7, 2.3), (0, 4, 1.2), 26, PGJ, .8); c = Cam(37)
    def u(t, d):
        siap(n, t * .3, .42, 1.05, pi); n.kepala(z=10 * sin(t * 1.3)); n.rambut(t, 0)
        for m, s_, y, t0 in O: q = ease((t - t0) / .6); siap(m, t * .3 + y, s_ * (1.34 - .50 * q), y, -s_ * .55); m.putar('spine_02', 0, -s_ * 6 * q); mata(m, (.42, 1.05, 1.4), .8, x=2); m.ekspresi(senyum=.5 if s_ > 0 else .15, kedip=kd(t, y)); m.rambut(t, 0)
        a, b = shake(t, .004); e = ease(t / d); c.at((-.30 + a, -1.35 + .12 * e, 1.60 + b), (.05, 3.6, 1.02))
    return u
SK2, NS6 = (1.03, 3.235, 0), (-.30, 1.75, 0)
def bersandar(m, t, rz=0): siap(m, t * .3, *SK2[:2], rz); m.putar('spine_01', -2); mata(m, (*NS6[:2], 1.33), .85, x=3)
def di_kusen(kuat=1.0): L = Lorong(False, buka={2: 84}, bilik={2: .5}); m = sekar(SK2, 0, 0); isi((.2, 1.7, 1.9), (1.0, 3.2, 1.2), 6 * kuat, PGJ, .6); return L, m
def s06b():
    L, m = di_kusen(); c = Cam(47)
    def u(t, d): bersandar(m, t); b0 = m.ambil('r'); q = ease((t - .15) / .4); w = sin(max(0, t - .5) * 9) * q; m.letak('r', (.80 + .05 * w, 2.93, 1.33), (.22 * w - .1, -.15, 1), (-.45, -1, 0), siku=(-.7, .1, -1)); m.jari('r', 8, 4); m.pasang_pose('r', b0, m.ambil('r'), q); m.ekspresi(senyum=.8, kedip=kd(t, 3)); m.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((.52 - .03 * e + a, 1.05 + .08 * e, 1.42 + b), (.98, 3.2, 1.08))
    return u
def s07a():
    L, m = di_kusen(); n = nisa(NS6, 0); psi = yaw(NS6, SK2); muka(m, 3, (-.6, -.6, .3), PGJ); c = Cam(52)
    def u(t, d): bersandar(m, t); m.kepala(x=2 + 2 * sin(t * 2.2), z=-34, y=4 * sin(t * 1.7)); ucap_tokoh(m, 'SEKAR', 's07a', t, senyum=.45); m.rambut(t, .1); siap(n, t * .3, *NS6[:2], psi); n.kepala(x=-1); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); h = titik(m, 'head', False); c.at((-.98 + a, 1.42 + .05 * e, 1.50 + b), (h.x - .20, h.y, h.z - .03))
    return u
def s07b():
    L, m = di_kusen(); muka(m, 3.5, (-.7, -.5, .3), PGJ); c = Cam(52)
    def u(t, d): bersandar(m, t); g = max(0, sin((t - .2) * 10)) * ease((t - .1) / .3); m.putar('spine_03', -3 * g); m.kepala(x=-4 - 3 * g, z=-28, y=5 * sin(t * 2)); m.ekspresi(tertawa=.75 * ease(t / .4), senyum=.3, bicara=.12 * g); m.rambut(t, .15); a, b = shake(t, .004); e = ease(t / d); h = titik(m, 'head', False); c.at((.50 + a, h.y - 1.75 + .12 * e, h.z - .02 + b), (h.x - .05, h.y, h.z - .14))
    return u
def s08a():
    L = Lorong(False); m = sekar((.1, 2.4, 0), 0, 0); isi((-.6, 1.6, 1.2), (.1, 3.0, 0), 9, PGJ, .5); c = Cam(44); T = max(2.8, DUR('s08a') + .2)
    def u(t, d): jalan(m, 'walk-backwards', (.12, 2.5), (.12, 4.0), t, detik=T, mundur=1); m.r.rotation_euler.z = 0; m.rambut(t, 0); y = m.r.location.y; a, b = shake(t, .005); e = ease(t / d); c.at((-.52 + a, y - 1.35, .30 + b), (.14, y + .02, .22))
    return u
def s08b():
    L = Lorong(False, buka={2: 86}, bilik={2: .6}); m = sekar((0, 2.95, 0), 0, 0); n = nisa((-.45, 1.0, 0), pi); isi((-.4, 1.4, 2.1), (.6, 3.0, 1.1), 16, PGJ, .7); c = Cam(36); T = max(2.4, DUR('s08b') - .5)
    def u(t, d): u_ = min(t, T); jalan(m, 'walk-backwards', (-.10, 2.92), (1.50, 2.98), u_, detik=T, mundur=1); t > T - .2 and gerak(m, 'walk-backwards', 0, ke=('idle-subtle', t, ease((t - T + .2) / .4))); m.r.rotation_euler.z = -pi / 2 + .55; mata(m, (-.45, 1.0, 1.35), .85, x=2); m.ekspresi(senyum=.7, kedip=0); m.rambut(t, .1); siap(n, t * .3, -.62, .95, pi - .5); n.kepala(z=-14); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((.02 + a, -.85 + .10 * e, 1.58 + b), (.36, 2.85, 1.0))
    return u
# ---------- s09-s11
def makan(L, n, m):
    q = [P.piring(1.80, -1.75, L.mj.atas, isi='nasi'), P.piring(2.28, -1.75, L.mj.atas, isi='nasi'), P.gelas(1.86, -2.02, L.mj.atas), P.gelas(2.22, -1.46, L.mj.atas)]; isi((.9, -3.0, 2.0), (2.0, -1.75, 1.0), 20, PGJ, .7)
    def f(t, nz=0, mz=0):
        for o, k, s_, ph, X in ((n, L.k2, 1, 0, 1.80), (m, L.k1, -1, 1.4, 2.28)):
            duduk_k(o, t * .4 + ph, k, maju=6); g = .5 - .5 * cos(t * 2.1 + ph); o.kepala(x=12 - 6 * g, z=nz if o is n else mz); upd(); T = Vector((X - s_ * .06, -1.75 + .04 * s_, L.mj.atas + .055)); H = titik(o, 'head', False) + Vector((s_ * .17, -.05 * s_, -.03)); z = 'r'; o.letak(z, T.lerp(H, g * .55), (s_ * .8, .2 * s_, -.35 + .5 * g), (-.2 * s_, .5 * s_, -.7), siku=(-.2 * s_, -s_, -.8)); o.jari(z, 46, 36); o.letak('l', (X - s_ * .16, -1.75 + s_ * .22, L.mj.atas + .035), (s_ * .85, -.35 * s_, 0), (0, 0, -1), siku=(-.3 * s_, s_, -.6)); o.rileks('l', .6)
    return f
def s09a():
    L = Lorong(False, tanpa=('t_kiri',)); n, m = nisa(), sekar(lubang=0); f = makan(L, n, m); c = Cam(31)
    def u(t, d): f(t, 0, 4); m.ekspresi(senyum=.5, bicara=.10 + .10 * sin(t * 7), kedip=kd(t, 3)) if False else m.ekspresi(senyum=.55, kedip=kd(t, 3)); n.ekspresi(senyum=.25, kedip=kd(t)); m.rambut(t, 0); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((.62 + .10 * e + a, -3.42 + .08 * e, 1.52 + b), (1.90, -1.62, .86))
    return u
def s09b():
    L = Lorong(False); n, m = nisa(), sekar(lubang=0); f = makan(L, n, m); muka(m, 6, (-.6, -.5, .3), PGJ); c = Cam(50)
    def u(t, d): f(t, 0, 0); m.ekspresi(senyum=.6, kedip=kd(t, 3)); m.rambut(t, 0); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((1.92 + .04 * e + a, -3.28 + .05 * e, 1.30 + b), (2.86, -1.72, 1.04))
    return u
def s10a():
    L = Lorong(False); n = nisa((.12, 3, 0), 0); m = sekar((-.12, 4.4, 0), 0, 0); isi((.2, -.6, 2.2), (0, 2.6, 1.1), 26, PGJ, .8); c = Cam(43); T = max(2.8, DUR('s10a') + .2)
    def u(t, d): jalan(n, 'walk-female', (.20, 3.2), (.20, 1.55), t, detik=T); jalan(m, 'walk', (-.16, 4.35), (-.16, 2.70), t, detik=T, mulai=.5); n.kepala(x=3, z=6 * sin(t * 1.5)); n.ekspresi(kedip=kd(t)); n.rambut(t, .15); m.kepala(x=13, z=9); m.ekspresi(senyum=.35 - .30 * ease((t - .6) / .8), kedip=0); m.rambut(t, .1); a, b = shake(t, .005); e = ease(t / d); c.at((-.55 + a, -1.05 - .10 * e, 1.48 + b), (.03, 2.5, 1.06))
    return u
def s11a():
    L = Lorong(False); n = nisa((.3, 5.6, 0), pi); isi((-.4, 6.3, 2.3), (0, 8.8, 1.2), 14, PGJ, .6); c = Cam(33); T = max(2.8, DUR('s11a') + .2)
    def u(t, d): jalan(n, 'walk-female', (.44, 5.5), (.40, 7.4), t, detik=T); mata(n, (0, 8.9, 1.2), .9, x=2); n.ekspresi(kedip=kd(t)); n.rambut(t, .15); L.kain(0, tarik=(.1, 1.0, .25 * sin(t * 2))); a, b = shake(t, .005); e = ease(t / d); c.at((-.52 + a, 3.75 + .35 * e, 1.52 + b), (.20, 8.4, 1.06))
    return u
def s11b():
    L = Lorong(False); n = nisa((.42, 8.36, 0), pi); isi((.75, 8.0, 1.9), (.42, 8.9, 1.3), 2, PGJ, .35); isi((-.4, 7.9, 1.6), (.42, 8.9, 1.3), 1.8, KN, .35); c = Cam(50); ta = max(1.3, DUR('s11b') * .62)
    def u(t, d): siap(n, t * .2, .36, 8.36, pi - .1); n.kepala(x=6, z=6); q = ease((t - .15) / .6) - .75 * ease((t - ta) / .22); P0 = Vector((.40, 8.62, 1.16)).lerp(Vector((.44, 8.815, 1.30)), max(0, q)); n.letak('r', P0, (.05, .88, .32), (-.35, .1, -1), siku=(.8, -.5, -.8)); n.tunjuk('r'); n.rambut(t, 0); k = max(0, q - .75) * 4; L.kain(0, tarik=(.45, 1.36, .5 * k + .25 * math.exp(-max(0, t - ta) * 3) * sin(max(0, t - ta) * 9))); a, b = shake(t, .003); e = ease(t / d); c.at((-.22 + .04 * e + a, 8.02, 1.62 + b), (.42, 8.84, 1.31))
    return u
# ---------- s12-s13 malam ketiga
YT = 1.90
def tidur(n, K, putar=0, f=0, y=YT): rebah(n, K.XK, y, putar, f, K.ZK - .012)
def s12a():
    K = Kamar('nisa', True, tanpa=('plafon',), lampu=.35); n = nisa(); tidur(n, K); isi((.2, 1.3, 2.2), (.95, 2.6, .5), 10, BU, .5); isi((1.4, 1.2, 2.0), (.95, 2.5, .5), 5, KN, .4); c = Cam(38)
    def u(t, d): K.update(t); tidur(n, K); n.putar('spine_03', -1.2 * sin(t * 2)); n.letak('l', (K.XK + .28, 1.95, K.ZK + .045), (.1, -1, 0), (0, 0, -1), siku=(1, .2, 0)); n.letak('r', (K.XK - .06, 2.10, K.ZK + .215), (.8, -.5, -.05), (0, 0, -1), siku=(-1, -.2, .2)); [n.rileks(z, .7) for z in 'lr']; q = ease((t - .55) / .14); n.kepala(x=-2, z=-10 * ease((t - 1.2) / .6)); lirik(n, -.0018 * ease((t - 1.1) / .3), 0); n.ekspresi(kedip=1 - q, takut=.35 * q); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((.50 + a, 1.72 + .03 * e, 2.92 - .10 * e + b), (.80, 2.22, .4))
    return u
def bangun(n, K, t, q, rz=0):
    """q 0 = berbaring, 1 = duduk di kasur."""
    tidur(n, K); z0 = n.r.location.z; gerak(n, 'laytoidle', 0, _f=20 * q, ke=('sit-ground-idle', t * .4, ease((q - .35) / .65)) if q > .35 else None); n.r.rotation_euler = (0, 0, rz * q); n.r.location.x, n.r.location.y, n.r.location.z = K.XK, YT + .12 * q, z0 * (1 - q) + (K.ZK + .068) * q + .050 * sin(pi * q); upd()
def s12b():
    K = Kamar('nisa', True, lampu=.35); n = nisa((0, 0, K.ZK)); isi((-.6, .8, 2.0), (.9, 2.2, .9), 15, BU, .6); isi((-.9, 2.4, 1.8), (.9, 2.2, .9), 7, KN, .5); c = Cam(40)
    def u(t, d): K.update(t); q = ease((t - .10) / 1.15); bangun(n, K, t, q, -.35); w = ease((t - 1.2) / .5); n.kepala(x=2, z=-30 * w); q > .9 and [lutut_tangan(n, z) for z in 'lr']; n.ekspresi(takut=.45 * q, kaget=.2 * w, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-.95 + .05 * e + a, .55 + .04 * e, 1.42 + b), (.80, 2.05, .80))
    return u
def s13a():
    K = Kamar('nisa', True, lampu=.45); n = nisa(); isi((.9, 2.6, 2.2), (-.4, .9, 1.1), 15, BR, .6); isi((-1.2, 1.6, 1.9), (-.6, .7, 1.1), 7, KN, .4); c = Cam(37); T = max(2.2, DUR('s13a') + .1)
    def u(t, d): K.update(t); jalan(n, 'walk-cautious', (.10, 2.0), (-.66, .74), t, detik=T); n.kepala(x=2, z=5 * sin(t * 2)); n.rambut(t, .05); a, b = shake(t, .005); e = ease(t / d); c.at((.62 + .02 * e + a, 2.86, 1.62 + b), (-.48, .55, 1.0))
    return u
def intip(lampu=1.0):
    """Nisa mengintip dari celah pintu; kamera di lorong."""
    K = Kamar('nisa', True, buka=15, lampu=.25, tanpa=('kanan',)); n = nisa((-1.24, .34, 0), .45); isi((-.10, -.75, 1.75), (-1.22, .28, 1.33), 9 * lampu, KN, .2); isi((-1.5, -1.1, 1.5), (-1.2, 0, 1.3), 4 * lampu, BU, .5); balok([(0, -.6, -.03, 4, 1.0, .06)], tegel(), None, 'lantai_l'); return K, n
def s13b():
    K, n = intip(); K.p.buka(4); c = Cam(70)
    def u(t, d): q = ease((t - .1) / .7); K.p.buka(3 + 12 * q); siap(n, t * .2, -1.245, .36 - .03 * q, .45); w = ease((t - 1.1) / .3); n.kepala(x=2, z=6 + 8 * w); lirik(n, .0012 + .0022 * w, 0); n.ekspresi(takut=.5, kedip=1 if .95 < t < 1.07 else 0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(n, 'head', False); c.at((-.62 + a, -1.02 + .06 * e, h.z + .08 + b), (h.x + .055, h.y - .10, h.z + .055))
    return u
# ---------- s14-s18 cermin
SC, RC = (.10, 8.12, 0), -.62      # Sekar membelakangi cermin, menghadap pintu lima
def cermin_(kain=0, lubang=1, belakang=0, x=SC[0], y=SC[1], **a): L = Lorong(True, kain=kain, lampu=.75, rt=True, **a); m = sekar((x, y, 0), RC, lubang); isi((-.5, 6.6, 2.0), (x, y, 1.2), 9, BR, .5); belakang and isi((.62, 8.80, 2.0), (x, y + .1, 1.10), 26 * belakang, (.90, .93, 1), .45); belakang and isi((-.80, 8.70, 1.5), (x, y + .1, 1.05), 9 * belakang, KN, .4); return L, m
def s14a():
    L, m = cermin_(0, 0, buka={5: 14}, bilik={5: .15}); c = Cam(39)
    def u(t, d): siap(m, t * .25, *SC[:2], RC); m.kepala(x=6, z=0); m.ekspresi(senyum=.12, kedip=0); m.rambut(t, .35); L.kain(0, tarik=(-.1, 1.1, .3 * sin(t * 1.6))); a, b = shake(t, .004); e = ease(t / d); c.at((.62 + a, 4.55 + .30 * e, 1.50 + b), (.02, 8.2, 1.02))
    return u
def s14b():
    L, m = cermin_(0, 0); muka(m, 5, (-.6, -.6, .2), KN); c = Cam(52)
    def u(t, d): siap(m, t * .25, *SC[:2], RC); q = ease((t - .25) / 1.1); m.putar('spine_03', 3 * q); m.kepala(x=6 + 20 * q, z=0); m.ekspresi(senyum=.10, kedip=.45 * q); m.rambut(t, 1.0 + .5 * sin(t * 1.9)); a, b = shake(t, .003); e = ease(t / d); h = titik(m, 'head', False); c.at((h.x + .55 + a, h.y - 1.75 + .12 * e, h.z - .04 + b), (h.x, h.y, h.z - .13))
    return u
def s15a():
    L = Lorong(True, kain=0, rt=False); isi((-.9, 7.6, 2.3), (-.4, 8.9, 1.95), 6, KN, .4); isi((.5, 7.8, 1.6), (-.4, 8.9, 1.9), 4, BR, .5); c = Cam(47)
    def u(t, d): q = ease((t - .55) / 1.1); L.kain(0, sudut=1.15 * q + .04 * sin(t * 7) * q); a, b = shake(t, .003); e = ease(t / d); c.at((.12 + .04 * e + a, 7.78, 1.66 + b), (-.30, 8.92, 1.86 - .05 * e))
    return u
def s15b():
    L, m = cermin_(0, 1, .25, x=.02); c = Cam(38); tk = max(.12, W('s15b', 'merosot', .1) + .05)
    def u(t, d): k = max(0, t - tk); q = min(1, k / .72); L.kain(q, sudut=1.15 * (1 - q)); siap(m, t * .2, .02, SC[1], -.30); m.kepala(x=10, z=-8); m.ekspresi(kedip=0); m.rambut(t, .3 + .6 * math.exp(-k * 2) * (k > 0)); a, b = shake(t, .004); e = ease(t / d); c.at((.03 + a, 4.95 + .22 * e, 1.46 + b), (.02, 8.4, 1.05))
    return u
def s16a():
    L, m = cermin_(1, 1, .45, x=0); muka(m, 4, (-.5, -.6, .2), KN); c = Cam(62)
    def u(t, d): siap(m, t * .2, 0, SC[1], -.35); m.kepala(x=12, z=-6); m.ekspresi(kedip=0); m.rambut(t, .5); sibak_rambut(m); a, b = shake(t, .003); e = ease(t / d); c.at((.62 + .10 * e + a, 6.72, 1.52 + b), (.06 + .04 * e, 8.4, 1.54))
    return u
def s16b():
    K, n = intip(1.1); K.p.buka(15); c = Cam(92)
    def u(t, d): siap(n, 0, -1.245, .33, .45); n.kepala(x=2, z=14); q = ease((t - .3) / .35); lirik(n, .0034, 0); n.ekspresi(kaget=.75 * q, takut=.4 + .3 * q, kedip=0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(n, 'head', False); c.at((-.62 + a, -1.02 + .10 * e, h.z + .08 + b), (h.x + .05, h.y - .10, h.z + .065))
    return u
def pantulan(lens, cam, tg, kuat=1.0, angin=.4, tarik=0):
    L, m = cermin_(1, 1, kuat, x=-.12); c = Cam(lens)
    def u(t, d):
        siap(m, t * .2, -.12, SC[1], -.10); m.putar('spine_03', 1.2 * sin(t * 1.4)); m.kepala(x=10, z=-10); m.rambut(t, angin); tarik and tarik_rambut(m, tarik * (.65 + .35 * sin(t * 2.6)), t); sibak_rambut(m, 1.10, .05 if tarik else 0); a, b = shake(t, .003); e = ease(t / d); c.at((cam[0] + a, cam[1] + .16 * e, cam[2] + b), tg)
    return u
def s17a(): return pantulan(70, (.70, 6.95, 1.26), (-.12, 9.72, 1.08), 1.0)
def s18a(): return pantulan(100, (.70, 6.90, 1.26), (-.10, 9.72, 1.10), 1.1, .8, .9)
def s18b(): return pantulan(125, (.70, 6.90, 1.26), (-.12, 9.72, 1.13), 1.2, 1.1, 1.1)
def s17b():
    K, n = intip(1.1); K.p.buka(17); c = Cam(62)
    def u(t, d): siap(n, 0, -1.26, .33, .45); n.kepala(x=-2, z=12); upd(); b0 = n.ambil('l'); q = ease((t - .15) / .4); z_ = n.m['mz']; n.m['mz'] = z_ - .050; tutup_mulut_t(n, 'l'); n.m['mz'] = z_; n.pasang_pose('l', b0, n.ambil('l'), .3 + .7 * q); n.putar('spine_03', -2 * max(0, sin(t * 9))); lirik(n, .0026, 0); n.ekspresi(kaget=.8, takut=.8, kedip=0); n.rambut(t, 0); a, b = shake(t, .005); e = ease(t / d); h = titik(n, 'head', False); c.at((-.60 + a, -1.02 + .08 * e, h.z - .42 + b), (h.x + .05, h.y - .10, h.z + .01))
    return u
# ---------- s19
def s19a():
    K = Kamar('nisa', True, lampu=.45, tanpa=('plafon',)); n = nisa(); isi((-.2, 1.9, 1.5), (-.7, .9, 0), 9, KN, .4); isi((-1.2, .6, 1.6), (-.7, .9, 0), 6, BR, .5); c = Cam(50); T = max(1.5, DUR('s19a') - .8)
    def u(t, d): jalan(n, 'walk-backwards', (-.70, .62), (-.62, 1.22), min(t, T), detik=T, mundur=1); n.r.rotation_euler.z = 0; n.rambut(t, 0); p = (titik(n, 'foot_l', False) + titik(n, 'foot_r', False)) / 2; a, b = shake(t, .003); e = ease(t / d); c.at((p.x + .48 + a, p.y + .72, 1.12 + b), (p.x, p.y + .02, .04))
    return u
def s19b():
    L, m = cermin_(1, 1, .3, buka={5: 14}, bilik={5: .15}); muka(m, 2.6, (-.6, -.7, .1), KN); c = Cam(56)
    def u(t, d): siap(m, t * .2, *SC[:2], RC); q = ease((t - .05) / .5); m.kepala(x=26 - 26 * q, z=-4 * q, y=7 * ease((t - .9) / .7)); ucap_tokoh(m, 'SEKAR', 's19b', t, senyum=.40); m.rambut(t, .5); sibak_rambut(m); a, b = shake(t, .003); e = ease(t / d); h = titik(m, 'head', False); c.at((h.x + .28 + a, h.y - 1.80 + .28 * e, h.z + .02 + b), (h.x, h.y, h.z - .02))
    return u
def s19c():
    L, m = cermin_(1, 1, .3, buka={5: 14}, bilik={5: .15}); muka(m, 2.6, (-.6, -.7, .1), KN); c = Cam(80)
    def u(t, d): siap(m, t * .2, *SC[:2], RC); q = ease(t / 1.4); m.kepala(x=0, z=-4, y=7 + 9 * q); m.ekspresi(senyum=.45 + .45 * q, kedip=0); m.rambut(t, .5); sibak_rambut(m); a, b = shake(t, .002); e = ease(t / d); h = titik(m, 'head', False); c.at((h.x + .24 + a, h.y - 1.50 + .22 * e, h.z + .03 + b), (h.x, h.y, h.z + .03))
    return u
# ---------- sampul
def s90c():
    L = Lorong(True, kain=0, rt=False); m = sekar((.05, 7.0, 0), 0, 0); muka(m, 9, (-.5, -.8, .1), KN); isi((-.7, 7.8, 2.3), (0, 8.9, 1.4), 9, BR, .5); c = Cam(40)
    def u(t, d): L.kain(0, sudut=1.5); siap(m, 0, .05, 7.0, -.10); m.kepala(x=2, z=-10); m.ekspresi(senyum=.85); m.rambut(0, .1); c.at((.42, 4.35, 1.42), (.02, 7.6, 1.22))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
