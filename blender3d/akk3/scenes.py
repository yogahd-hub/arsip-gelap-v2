"""Angkat Kakimu Part 3. Memakai akk1. Baru di sini: kursi roda yang meluncur dengan Vina berdiri di pijakannya, gelap yang merayap (gelap_sampai), Deni ambruk, bayangan di tembok, dan suster ngesot yang berlutut."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); _B = os.path.dirname(_D)
import importlib.util as _iu
def _muat_(nm, f):
    if nm not in sys.modules: q = _iu.spec_from_file_location(nm, f); m = _iu.module_from_spec(q); sys.modules[nm] = m; q.loader.exec_module(m)
    return sys.modules[nm]
S1 = _muat_('akk1_s', _B + '/akk1/scenes.py'); from akk1_s import *; from dasar_akk import *; import dasar_akk as DS
muat(_D); DUR = rencana('akk3')
_isi1 = isi
def isi(p, tgt, k, *a): return _isi1(p, tgt, k * 1.75, *a)
XK = -.22      # jalur kursi roda; Deni berjalan di x = +.72
def rombongan(x=XK): k = roda(x, 0, 180); a = nenek(); v = vina(); return k, a, v
def nenek_k(a, k, t, maju=0, z=0, x=0): duduk_roda(a, t, k, maju); a.kepala(z=z, x=x)
def senter_(kuat=60): s = PR.senter(warna=(.05, .05, .055), kuat=kuat, sudut=44); s.l.location = (0, .125, 0); return s      # kepala senter ada di +Y
def arah_benda(p, f, atas=(0, 0, 1)):
    """Matriks benda yang +Y-nya menghadap f."""
    y = V(f).normalized(); z = V(atas); z = (z - y * z.dot(y)).normalized(); x = y.cross(z); M = Matrix((x, y, z)).transposed().to_4x4(); M.translation = V(p); return M
def bawa_senter(n, s, t, k='r', turun=.34, maju=.26, f=(0, -1, -.16)): upd(); b = titik(n, 'upperarm_' + k, False); q = -1 if k == 'r' else 1; p = b + arah(n, (q * .04, -maju, -turun + .012 * sin(t * 9))); n.pegang(k, s.e, arah_benda(p, arah(n, f)), 'gagang', siku=arah(n, (q * .6, .6, -.6)))
def deni_jalan(n, t, x, y0, v): sikap(n, 'jalan', t + .25, dari=(x, y0 - .25 * v), ke=(x, y0 - .25 * v + 30), detik=30 / v, berhenti=False)
def tas_(n):
    """Tas kain di bahu kiri, ikut badan."""
    K = Rakit(empty('tas')); m = bahan('kain', (.075, .070, .060)); K.i(m, (0, 0, -.16), (.34, .15, .27), .45, .35, 36); K.p(bahan('kain', (.04, .038, .034)), [(-.12, 0, -.05), (-.07, 0, .18), (.0, 0, .26), (.07, 0, .18), (.12, 0, -.05)], .014, n=6); K.jadi('tas'); K.e['tempel'] = 1; [c.__setitem__('tempel', 1) for c in K.e.children]
    def di(t=0): b = titik(n, 'upperarm_l', False); K.e.matrix_world = Matrix.Translation(b + arah(n, (.10, .03, -.30)) + UP * .0) @ Matrix.Rotation(n.r.rotation_euler.z + pi / 2, 4, 'Z') @ Matrix.Rotation(.06 * sin(t * 6), 4, 'X')
    return di
def gelap_sampai(i, kedip_=None, t=0): return [0 if j < i else (kedip_ if kedip_ is not None and j == i else 1) for j in range(9)]
# ---------- s01-s04 keluar dari bangsal
def s01a():
    S = Bangsal(1); k, a, v = rombongan(0); c = Cam(32)
    def u(t, d): S.nyala([1, 1, kelip(t, 2), 1]); dorong(v, k, t, .05, 5.35, .92, -1); tatap(v, (.3, 0, 1.25), .8, badan=.1); v.ekspresi(takut=.3, kedip=kd(t)); v.rambut(t, .15); nenek_k(a, k, t, z=8 * sin(t * .9)); a.ekspresi(takut=.3, sedih=.2, kedip=kd(t + 1)); a.rambut(t, .1); kam(c, t, d, (.72, .62, 1.32), (-.06, 4.2, .82), (0, .0, -.02), .006)
    return u
def _lr(lens, nyala_=1, **kw): L = Lorong(nyala_, **kw); k, a, v = rombongan(); return L, k, a, v, Cam(lens)
def s02a():
    L, k, a, v, c = _lr(34); lp = isi((.9, 4, .8), (XK, 4, .1), 5, NE, .5)
    def u(t, d): y = dorong(v, k, t, XK, 4.4, 1.25); v.rambut(t, .2); nenek_k(a, k, t); a.rambut(t, .1); yf = y - .86; lp.location.y = yf + .2; x, z = shake(t, .008); c.at((1.05 + x, yf + .62, .26 + z), (XK, yf + .12, .20))
    return u
def s02b():
    L, k, a, v, c = _lr(44); lp = isi((.8, 4, 1.9), (XK, 4, 1.3), 5, NE, .5)
    def u(t, d): y = dorong(v, k, t, XK, 6.0, 1.15); q = ease((t - 2.4) / .4) * (1 - ease((t - 3.1) / .4)); tatap(v, (.3, 30, 1.2), 1 - q, badan=.1); v.kepala(z=52 * q, x=2) if q > .5 else None; v.ekspresi(takut=.45, marah=.10, kedip=kd(t)); v.rambut(t, .25); nenek_k(a, k, t); a.rambut(t, .1); yv = y - .78; lp.location.y = yv + 1.0; x, z = shake(t, .008); c.at((.98 + x, yv + 1.30, 1.34 + z), (XK, yv, 1.18))
    return u
def _deni_samping(lens, y0, v_):
    L, k, a, v, c = _lr(lens); n = deni(); s = senter_(40); tg = tas_(n); return L, k, a, v, n, s, tg, c
def s03a():
    L, k, a, v, n, s, tg, c = _deni_samping(36, 8, 1.1); lp = isi((.2, 9, 2.0), (.5, 8, 1.3), 6, NE, .5)
    def u(t, d): y = dorong(v, k, t, XK, 7.6, 1.05); tatap(v, (0, 40, 1.2), 1, badan=.1); v.ekspresi(takut=.3, kedip=kd(t + 1)); v.rambut(t, .2); nenek_k(a, k, t); a.ekspresi(takut=.25, kedip=kd(t)); a.rambut(t, .1); deni_jalan(n, t, .68, 7.5, 1.05); bawa_senter(n, s, t); tg(t); n.ekspresi(senyum=.15, marah=.10, kedip=kd(t + .5)); n.rambut(t, .1); lp.location.y = y + 1.6; x, z = shake(t, .008); c.at((-.10 + x, y + 2.75, 1.42 + z), (.24, y - .05, 1.04))
    return u
def s03b():
    L, k, a, v, n, s, tg, c = _deni_samping(46, 8, 1.1); lp = isi((.2, 9, 2.1), (.6, 8, 1.4), 6, NE, .5)
    def u(t, d): y = dorong(v, k, t, XK, 10.4, 1.05); v.rambut(t, .2); nenek_k(a, k, t); a.rambut(t, .1); deni_jalan(n, t, .68, 10.3, 1.05); bawa_senter(n, s, t); tg(t); q = ease((t - .5) / .5); n.kepala(z=-14 * q, x=-3); n.ekspresi(senyum=.35 * q, marah=.12, kedip=kd(t)); n.rambut(t, .1); lp.location.y = y + 1.4; x, z = shake(t, .008); c.at((.10 + x, y + 1.95, 1.20 + z), (.56, y - .08, 1.28))
    return u
def _tunjuk(sh, lens, a_, tj, dor, t1=0):
    L, k, a, v, n, s, tg, c = _deni_samping(lens, 0, 0); k.di_(XK, 11.6, 180, 0); isi((-.3, 11.3, 2.1), (.6, 12.0, 1.4), 6, NE, .5)
    def u(t, d):
        T_ = t + t1; siap(v, T_ * .6, XK, 11.6 - .80, pi); pegang_dorong(v, k, t); tatap(v, (.62, 12.3, 1.5), 1, badan=.1); v.rambut(t, 0); nenek_k(a, k, T_); a.rambut(t, 0); siap(n, T_ * .7, .64, 12.25, -1.0); tatap(n, tuple(kepala_(v)), 1, badan=.15); upd(); q = ease((T_ - .2) / .5); w = .02 * sin(T_ * 5); tgn(n, 'r', V((.50, 12.44, .84)).lerp(V((.34, 12.93, 1.41 + w)), q), V((-.1, .15, -1)).lerp(V((-.25, 1, .02)), q), V((1, -.3, 0)).lerp(V((.3, .1, -1)), q), siku=V((.3, .1, -.9))); n.tunjuk('r') if q > .4 else None
        bawa_senter(n, s, t, 'l', maju=.20, turun=.36, f=(0, -1, -.5)); ucap_tokoh(n, 'DENI', sh, t, senyum=.30, marah=.06); n.rambut(t, 0); kam(c, t, d, a_, tj, dor, .005)
    return u
def s04a(): return _tunjuk('s04a', 36, (-.72, 9.72, 1.60), (.48, 13.0, 1.18), (.05, .12, 0))
def s04b(): return _tunjuk('s04b', 42, (-.95, 11.12, 1.48), (.50, 12.3, 1.32), (.05, .08, 0), 2.6)
# ---------- s05-s07 lampu mati dari belakang
def s05a():
    L, k, a, v, c = _lr(34)
    def u(t, d): L.nyala([kelip(t * 1.6, 2, .9), 1, 1, 1, 1, 1, 1, 1, 1]); y = dorong(v, k, t, XK, 14.0, 1.0); v.ekspresi(takut=.2, kedip=kd(t)); v.rambut(t, .2); nenek_k(a, k, t); a.rambut(t, .1); kam(c, t, d, (.62, 17.6, 1.72), (-.05, 9.0, 1.10), (0, .1, 0), .006)
    return u
def s05b():
    L, k, a, v, c = _lr(50); isi((.6, 15.2, 2.0), (XK, 13.6, 1.3), 5, NE, .4); m = W('s05b', 'mati', .95); k.di_(XK, 14.4, 180, 0)
    def u(t, d): L.nyala([0 if t > m else kelip(t * 1.5, 2, .8), 1, 1, 1, 1, 1, 1, 1, 1]); siap(v, t * .5, XK, 13.58, pi); pegang_dorong(v, k, t); q = ease((t - .12) / .45); v.putar('spine_03', 0, 0, -22 * q); v.kepala(z=-62 * q, x=2); pegang_dorong(v, k, t); lirik(v, -.0009 * q, 0); v.ekspresi(takut=.5, kaget=.5 * ease((t - m) / .15), kedip=0 if t > .6 else kd(t)); v.rambut(t, .1); nenek_k(a, k, t); a.rambut(t, 0); kam(c, t, d, (.98, 14.92, 1.36), (-.27, 13.45, 1.28), (-.05, -.06, 0), .005)
    return u
def s06a():
    L = Lorong(1, bulan=.9); c = Cam(27); l = W('s06a', 'lagi', 2.45); J = [-1, .30, 1.35, l - .05, l + .55]
    def u(t, d): L.nyala([(0 if t > J[i] else kelip(t * 2, i, .9) if t > J[i] - .25 else 1) if i < 5 else 1 for i in range(9)]); kam(c, t, d, (.10, 16.4, .34), (-.02, 7.0, 1.62), (0, .45, .05), .004)
    return u
def s07a():
    L, k, a, v, c = _lr(44, gelap_sampai(4)); lp = isi((.9, 13, 1.5), (XK, 13, 1.0), 4.5, NE, .4)
    def u(t, d): w = .9 + .35 * ease(t / 1.2); y = dorong(v, k, t, XK, 13.2, 1.35, badan=10); v.ekspresi(takut=.7, kedip=0); v.rambut(t, .35); nenek_k(a, k, t); a.rambut(t, .2); yv = y - .60; lp.location.y = yv + .5; x, z = shake(t, .012); c.at((.88 + x, yv + .96, 1.18 + z), (XK, yv + .10, 1.02))
    return u
def s07b():
    L = Lorong(gelap_sampai(4), bulan=1.5); g = ngesot(); c = Cam(36); isi((-.9, 11.6, 1.2), (-.1, 9.8, .1), 6, BM, .5)
    def u(t, d): L.nyala(gelap_sampai(4, kelip(t, 3), t)); merayap(g, t, (-.20, 7.6), (.05, 30), T=.62, L=.50, rendah=.45); g.rambut(t, .15); kam(c, t, d, (.52, 13.9, .62), (-.10, 9.6, .34), (0, .22, -.02), .006)
    return u
# ---------- s08-s11 naik
def s08_(sh, lens, y0, t1=0):
    L, k, a, v, c = _lr(lens, gelap_sampai(5)); lp = isi((-1.0, 15, 1.9), (XK, 15, 1.1), 5, NE, .4); lb = isi((.6, 15, 1.6), (XK, 15, 1.1), 2.5, BM, .4)
    def u(t, d): T_ = t + t1; y = dorong(v, k, t, XK, y0, 1.25, badan=12); v.ekspresi(takut=.7, kedip=0); v.rambut(t, .35); nenek_k(a, k, t, 4); q = ease(T_ / .45); tatap(a, (XK - 1.0, y - .26, 1.42), q, badan=.40); ucap_tokoh(a, 'NENEK', sh, t, takut=.55, kaget=.40); a.rambut(t, .25); lp.location.y = y + .9; lb.location.y = y + .5; x, z = shake(t, .010); c.at((-1.20 + x, y + .62, 1.24 + z), (XK - .02, y - .10, 1.08))
    return u
def s08a(): return s08_('s08a', 31, 14.2)
def s08b(): return s08_('s08b', 37, 16.4, 2.2)
def s09a():
    L, k, a, v, c = _lr(32, gelap_sampai(5)); lp = isi((1.0, 16, .8), (XK, 16, .2), 4.5, NE, .4); m = max(.25, W('s09a', 'lompat', .41) - .1)
    def u(t, d):
        y = 15.6 + 1.45 * t
        if t < m: dorong(v, k, t, XK, 15.6, 1.45, badan=10)
        else: k.di_(XK, y, 180, 1.45 * t); menumpang(v, k, t, 1, klem((t - m) / .55))
        v.rambut(t, .4); nenek_k(a, k, t, 4); a.rambut(t, .25); lp.location.y = y - .2; x, z = shake(t, .010); c.at((.98 + x, y - 1.12, .30 + z), (XK, y - .34, .24))
    return u
def s09b():
    L, k, a, v, c = _lr(33, gelap_sampai(5)); n = deni(); s = senter_(55); isi((.3, 20.5, 2.1), (XK, 18.5, 1.0), 9, NE, .6)
    def u(t, d): i = 5 if t < 1.2 else 6 if t < 2.6 else 6; L.nyala([0 if j < i else 1 for j in range(9)]); y = 15.3 + 1.28 * t; k.di_(XK, y, 180, 1.28 * t); menumpang(v, k, t); v.ekspresi(takut=.8, kaget=.3, kedip=0); v.rambut(t, .5); nenek_k(a, k, t, 6); a.ekspresi(takut=.7, kaget=.3, kedip=kd(t)); a.rambut(t, .4); deni_jalan(n, t, .58, 12.8, 1.55); bawa_senter(n, s, t, maju=.34, turun=.22); n.ekspresi(takut=.5, kedip=0); n.rambut(t, .3); kam(c, t, d, (.42, 21.9, 1.22), (-.02, 16.5, .88), (-.05, .55, -.05), .007)
    return u
def _atas(lens, mati):
    L, k, a, v, c = _lr(lens, gelap_sampai(6), bulan=1.6); g = ngesot(); return L, k, a, v, g, c
def s10a():
    L, k, a, v, g, c = _atas(24, 0); m = W('s10a', 'mati', 1.15); isi((.9, 18.3, 2.3), (XK, 18.2, .6), 7, BM, .6)
    def u(t, d): w = 0 if t > m else kelip(t * 2, 3, .9) if t > m - .3 else 1; L.nyala([0] * 5 + [w, w, 1 if t < m else 0, 1 if t < m + .1 else 0]); y = 17.3 + .75 * t; k.di_(XK, y, 180, .75 * t); menumpang(v, k, t); v.kepala(x=-26 * ease((t - m) / .3)); v.ekspresi(takut=.8, kedip=0); v.rambut(t, .3); nenek_k(a, k, t, 6); a.ekspresi(takut=.7); a.rambut(t, .3); g.r.location = (0, -20, 0); g.rambut(0, 0) if t < .05 else None; kam(c, t, d, (.62, 17.0, 2.78), (XK + .02, 18.2, .45), (0, .55, 0), .005)
    return u
def s10b():
    L, k, a, v, g, c = _atas(25, 1); isi((.95, 18.6, 2.2), (XK, 18.6, .2), 11, BM, .6); L.nyala(0)
    def u(t, d): y = 18.35 + .32 * t; k.di_(XK, y, 180, .32 * t); menumpang(v, k, t + 2); v.ekspresi(takut=.9, kaget=.4, kedip=0); v.kepala(x=26); v.rambut(t, .1); nenek_k(a, k, t, 8, x=14); a.ekspresi(takut=.8); a.rambut(t, .1); merayap(g, t, (XK + .02, 16.35), (XK + .02, 40), T=.42, L=.56, rendah=1.0); g.rambut(t, .2); kam(c, t, d, (.86, 18.45, 2.82), (XK + .06, 19.15, .05), (0, .35, 0), .005)
    return u
def _tumpang_muka(lens, t1, toleh):
    L, k, a, v, c = _lr(lens, 0, bulan=1.5); isi((.5, 20.6, 1.9), (XK, 18.8, 1.3), 6, BM, .5); isi((-.9, 20.2, 1.5), (XK, 18.8, 1.2), 2.0, PG, .4)
    def u(t, d): T_ = t + t1; y = 19.6 + .55 * t; k.di_(XK, y, 180, .55 * t); q = ease((t - .15) / .45) * toleh; menumpang(v, k, T_, .6, 1, True, -50 * q); upd(); v.kepala(z=-34 * q + (6 * sin(T_ * 1.4) if not toleh else 0), x=0); lirik(v, -.0010 * q, 0); v.ekspresi(takut=.65, kaget=.25 + .55 * q * ease((t - .7) / .3), kedip=0 if toleh else kd(t)); v.rambut(t, .25); nenek_k(a, k, t, 4); a.ekspresi(takut=.5, kedip=kd(t)); a.rambut(t, .2); x, z = shake(t, .007); yv = y - .66; c.at((.74 + x, yv + 1.62, 1.50 + z), (XK + .03, yv + .12, 1.26))
    return u
def s11a(): return _tumpang_muka(40, 0, 0)
def s11b(): return _tumpang_muka(52, 2, 1)
# ---------- s12-s13 Deni
DY = 15.4; DX = .30
def s12a():
    L = Lorong(0, bulan=1.4); n = deni(); s = senter_(20); isi((-.3, DY + 1.6, 1.3), (DX, DY, 1.55), 7, BM, .4); isi((.95, DY + 1.0, 1.5), (DX, DY, 1.5), 2.6, PG, .35); c = Cam(54)
    def u(t, d): siap(n, t * 2, DX, DY, pi); n.putar('spine_02', 8 + 2 * sin(t * 9)); upd(); bawa_senter(n, s, t * 2, maju=.30, turun=.25); tatap(n, (XK, DY + 5, 1.5), 1, badan=.1); ucap_tokoh(n, 'DENI', 's12a', t, takut=.95, kaget=.55); n.rambut(t, .1); h = kepala_(n, 0); kam(c, t, d, (-.38, DY + 1.45, 1.52), (h.x, h.y, h.z - .05), (.02, -.08, 0), .009)
    return u
def s12b():
    L = Lorong(0, bulan=1.3); n = deni(); siap(n, .5, DX, DY, pi); hr = TanganP('r'), TanganP('l'); A = titik(n, 'foot_l', False); isi((-.9, DY + .9, .7), (A.x, A.y, .12), 2.6, BM, .35); isi((.9, DY + .7, .5), (A.x, A.y, .12), 1.2, PG, .3); c = Cam(42); m = W('s12b', 'megang', .07)
    def u(t, d):
        q = ease((t + .05) / .30); w = .006 * sin(t * 17) * ease((t - .4) / .3); siap(n, .5, DX, DY, pi); n.rambut(0, 0)
        for h, s in zip(hr, (1, -1)): p = V((A.x + s * (.056 + .05 * (1 - q)) + w, A.y + .012 - .25 * (1 - q), .150 + (.035 if s > 0 else -.018) - .05 * (1 - q))); h.jari(20 + 46 * q, 10 + 36 * q); h.di(p, V((-.22 * s, 1, .06)), V((-s, -.10, 0)), [p + V((.02 * s, -.15, -.03)), p + V((.04 * s, -.34, -.075)), p + V((.02 * s, -.85, -.10))])
        kam(c, t, d, (-.78, DY + .62, .30), (A.x + .02, A.y - .03, .19), (.05, -.05, 0), .006)
    return u
def s13a():
    L = Lorong(0, bulan=1.3); n = deni(); s = senter_(70); isi((-.8, DY + 2.2, 1.9), (DX, DY + .3, .5), 13, BM, .6); c = Cam(34); m = max(.35, W('s13a', 'jatuh', .74) - .30); P1 = V((-.52, DY + 1.25, .034)); F1 = V((1, .18, .05))
    def u(t, d):
        ambruk(n, t, DX, DY, pi, m); n.ekspresi(takut=.9 * (1 - ease((t - m - .7) / .5)), kaget=.5 * (t < m + .6), kedip=ease((t - m - .8) / .4)); n.rambut(t, .1)
        if t < m + .05: bawa_senter(n, s, t, maju=.28, turun=.26); u.p0 = None
        else:
            siap(n, .3, DX, DY, pi) if 0 else None; p0 = V((DX - .22, DY + .30, 1.12)); q = klem((t - m - .05) / .36); r = ease((t - m - .41) / 1.1); z = p0.z + (.034 - p0.z) * q * q; p = V((p0.x + (-.10) * q, p0.y + .22 * q, z)).lerp(P1, r) if q >= 1 else V((p0.x - .10 * q, p0.y + .22 * q, z)); a = pi + (-pi * .5 - .18 + 2 * pi) * 0; f = V((0, 1, -.3)).lerp(V((-.3, 1, 0)), q); an = math.atan2(f.y, f.x) + (math.atan2(F1.y, F1.x) - math.atan2(1, -.3) - 2 * pi) * r; f = V((cos(an), sin(an), -.02)); s.e.matrix_world = arah_benda(p, f) @ Matrix.Rotation(9 * r, 4, 'Y')
        kam(c, t, d, (-.62, DY + 3.35, 1.02), (.14, DY + .30, .62), (.05, -.05, -.10), .005)
    return u
# ---------- s14-s17 bayangan, berlutut
def _sorot(kuat=90): s = senter_(kuat); s.e.matrix_world = arah_benda((-.62, DY + 1.2, .034), (1, .05, .30)); s.l.data.spot_size = math.radians(74); return s
def s14a():
    L = Lorong(0, bulan=1.0); s = _sorot(80); isi((-.9, DY + 2.3, .6), (-.6, DY + 1.2, .05), 1.6, BM, .3); c = Cam(40)
    def u(t, d): r = .22 * sin(t * 6) * math.exp(-t * 2.2); s.e.matrix_world = arah_benda((-.62 + .02 * r, DY + 1.2, .034), (1, .05 + .25 * r, .22 + .08 * ease(t / 1.2))); kam(c, t, d, (-1.02, DY + .22, .36), (.18, DY + 1.34, .36), (.05, .06, .02), .003)
    return u
def s14b():
    L = Lorong(0, bulan=.55); s = _sorot(120); g = ngesot(); [setattr(o, 'visible_camera', False) for o in bpy.data.objects if o.name.startswith('ngesot') or 'gaun' in o.name or 'kuku' in o.name or 'topi_s' in o.name]; c = Cam(33); m = W('s14b', 'bayangannya', 1.32)
    for e in [o for o in bpy.data.objects if o.parent and o.parent.name.startswith(('topi_s', 'kuku'))]: e.visible_camera = False
    def u(t, d): q = ease((t - m + .15) / 1.3); g.r.rotation_euler.z = pi * .5 + .25; berlutut(g, t, (.52, DY + 1.30), tegak=.06 + .94 * q, bungkuk=8); g.rambut(t, 0); kam(c, t, d, (-.95, DY + 1.05, 1.15), (1.35, DY + 1.45, .98 + .22 * q), (.05, .0, .08), .003)
    return u
GY = 16.5; CY = 19.6
def _hadap_belakang(v, k, t):
    """Vina tetap di pijakan, badannya berbalik melihat ke lorong gelap."""
    siap(v, t * .8, XK, CY - .62, 0); v.r.location.z += .15; upd(); [tgn(v, q, k.titik(-s * .245, .36, .93), (0, -.0 + 1, -.2), -UP, siku=(s * .9, .3, -.3)) for q, s in (('l', 1), ('r', -1))]; [v.jari(q, 55, 30) for q in 'lr']
def _sosok(lens, **kw):
    L = Lorong(0, bulan=1.25); k, a, v = rombongan(); k.di_(XK, CY, 180, 0); g = ngesot(); n = deni(); rebah(n, 0, .50, 14.9, pi); n.ekspresi(kedip=1); n.rambut(0, 0); isi((-.9, GY + 1.9, 1.7), (0, GY, .7), 15, BM, .6); isi((.9, CY + .9, 2.3), (XK, CY - .6, 1.3), 3.5, BM, .5); isi((.9, GY - 1.6, 1.6), (0, GY, .9), 7, BU, .5); return L, k, a, v, g, Cam(lens)
def s15a():
    L, k, a, v, g, c = _sosok(42)
    def u(t, d): _hadap_belakang(v, k, t); v.kepala(x=6); v.rambut(t, 0); nenek_k(a, k, t, 4); a.rambut(t, 0); g.r.rotation_euler.z = pi; berlutut(g, t, (.10, GY), tegak=.08 + .25 * ease(t / d), bungkuk=10); g.rambut(t, 0); kam(c, t, d, (.30, CY + .78, 1.72), (-.02, GY, .78), (.0, -.16, 0), .005)
    return u
def s15b():
    L, k, a, v, g, c = _sosok(50); m = W('s15b', 'berlutut', .96)
    def u(t, d): _hadap_belakang(v, k, t + 2); v.kepala(x=4); v.rambut(t, 0); nenek_k(a, k, t, 4); a.rambut(t, 0); g.r.rotation_euler.z = pi; berlutut(g, t + 2, (.10, GY), tegak=.33 + .67 * ease((t - m + .55) / .9), bungkuk=8); g.rambut(t, 0); kam(c, t, d, (.32, CY + .66, 1.70), (.0, GY, .80), (.0, -.25, 0), .005)
    return u
def _lutut(lens, t1, a_, tj, dor):
    L = Lorong(0, bulan=1.3); g = ngesot(); isi((-.9, GY + 1.3, .8), (0, GY + .1, .1), 4, BM, .4); isi((.9, GY + .8, .5), (0, GY, .1), 1.6, PG, .3); isi((.3, GY - 1.6, 2.5), (.05, GY, 1.1), 7, BU, .5); c = Cam(lens)
    def u(t, d): berlutut(g, t + t1, (.05, GY - .30), (.05, GY + 9), laju=.19, bungkuk=8, langkah=17); g.rambut(t, 0); kam(c, t, d, a_, tj, dor, .003)
    return u
def s16a(): return _lutut(44, .0, (-.72, GY + 1.02, .22), (.04, GY - .10, .20), (.03, .04, 0))
def s16b(): return _lutut(33, 1.6, (.60, GY + 2.05, .34), (.03, GY + .12, .52), (-.02, .10, .03))
def s17a():
    L = Lorong(0, bulan=1.4); k, a, v = rombongan(); k.di_(XK, CY, 180, 0); isi((.5, CY - 2.1, 1.9), (XK, CY - .62, 1.5), 6, BM, .5); isi((-.9, CY - 1.7, 1.4), (XK, CY - .62, 1.4), 2.2, PG, .35); c = Cam(56)
    def u(t, d): _hadap_belakang(v, k, t); b = sin(t * 7.5); v.putar('spine_02', 2.0 * b); tatap(v, (.10, GY, 1.0), 1, badan=.1); v.ekspresi(takut=.8, kaget=.35, teriak=.10 + .06 * b, kedip=0); v.rambut(t, .05); nenek_k(a, k, t, 4); a.rambut(t, 0); h = kepala_(v, 0); kam(c, t, d, (.42, CY - 2.02, 1.58), (h.x, h.y, h.z - .06), (-.04, .10, 0), .006)
    return u
# ---------- s18-s19 menyala
def s18a():
    L, k, a, v, c = _lr(33, 1); n = deni(); rebah(n, 0, .34, 13.5, pi); n.ekspresi(kedip=1); n.rambut(0, 0); k.di_(XK, 18.9, 180, 0); s = senter_(20); s.e.matrix_world = arah_benda((-.55, 14.9, .034), (1, .1, 0)); m = W('s18a', 'nyala', .57)
    def u(t, d): w = t - m + .1; b = 0 if w < 0 else .6 if w < .07 else .15 if w < .14 else 1; L.nyala([b * (1 if i % 2 == 0 or w > .3 else .2) for i in range(7)] + [b * kelip(t, 6), b * kelip(t * 1.3, 8)]); menumpang(v, k, t, .2, 1, True, -50); v.kepala(z=-30, x=8); v.ekspresi(takut=.5, kedip=kd(t)); v.rambut(t, 0); nenek_k(a, k, t); a.rambut(t, 0); kam(c, t, d, (-.52, 10.4, 1.62), (.06, 15.8, .74), (.05, .30, 0), .005)
    return u
def s18b():
    L = Lorong(1); c = Cam(38)
    def u(t, d): L.nyala([1, 1, 1, 1, 1, 1, 1, kelip(t, 6), kelip(t * 1.5, 8)]); L.tanda(kelip(t * 1.2, 9)); kam(c, t, d, (.22, 21.9, 1.50), (0, 26.9, 1.95), (-.02, .5, .02), .004)
    return u
def _balik(t1):
    L = Lorong(1); n = deni(); rebah(n, 0, .16, 13.1, pi); n.ekspresi(kedip=1); n.rambut(0, 0); isi((0, 2.2, 2.4), (0, 0, 1.2), 34, (1, .96, .86), .9); m = mat('kaca_terang', (.5, .5, .45), .4, emit=(1, .93, .76), power=1.5, fog=False); [o.__setitem__('tempel', 1) for o in balok_([(x, .012, z, .26, .006, .40) for x in (-.53, -.20, .20, .53) for z in (1.36, 1.80)], m, 'kaca_t')]; c = Cam(36)
    def u(t, d): T_ = t + t1; L.nyala([1, 1, 1, 1, kelip(T_, 2), 1, 1, 1, 1]); kam(c, T_, 4.2, (.0, 16.7, 1.34), (0, 4.0, .34), (0, -.55, 0), .003)
    return u
def s19a(): return _balik(0)
def s19b(): return _balik(DUR('s19a', 1.9))
def s19c():
    L = Lorong(1); c = Cam(34)
    def u(t, d): L.nyala([1, 1, 1, 1, 1, kelip(t, 3), 1, kelip(t * 1.1, 6), kelip(t * 1.4, 8)]); L.tanda(kelip(t, 9)); kam(c, t, d, (0, 15.2, 1.32), (0, 27, 1.18), (0, 1.1, 0), .003)
    return u
# ---------- sampul
def s90c():
    L, k, a, v, c = _lr(33, 0, bulan=1.3); g = ngesot(); isi((.5, 17.9, 1.9), (XK, 15.8, 1.1), 10, PG, .5); isi((-.9, 17.4, 1.2), (XK, 15.8, .9), 5, BM, .5); isi((1.1, 15.6, 1.3), (.60, 14.3, .2), 14, BM, .4)
    def u(t, d): k.di_(XK, 16.0, 180, 0); menumpang(v, k, 1); v.ekspresi(takut=.8, kaget=.5, kedip=0); v.kepala(z=-16, x=4); lirik(v, -.0011, 0); v.rambut(0, 0); nenek_k(a, k, 0, 4); a.ekspresi(takut=.8, kaget=.4); a.rambut(0, 0); merayap(g, .9, (.66, 13.95), (.55, 20), dongak=10); g.rambut(0, 0); c.at((.52, 18.75, 1.12), (.20, 14.8, .93))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
