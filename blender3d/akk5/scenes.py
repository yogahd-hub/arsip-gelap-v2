"""Angkat Kakimu Part 5 (tamat). Memakai akk1-akk4: lorong, kursi roda, ruang genset, suster berjalan."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); _B = os.path.dirname(_D)
import importlib.util as _iu
def _muat_(nm, f):
    if nm not in sys.modules: q = _iu.spec_from_file_location(nm, f); m = _iu.module_from_spec(q); sys.modules[nm] = m; q.loader.exec_module(m)
    return sys.modules[nm]
S1 = _muat_('akk1_s', _B + '/akk1/scenes.py'); S2 = _muat_('akk2_s', _B + '/akk2/scenes.py'); from akk1_s import *; from dasar_akk import *; import dasar_akk as DS; from dasar_akk import _baca_W, _tulis_W, _letak_W, _QX, _QY, _QZ
BU_ = _muat_('akk4_baru', _B + '/akk4/baru.py'); from akk4_baru import *; from akk2_s import bekas_jari
muat(_D); DUR = rencana('akk5')
_isi1 = isi
def isi(p, tgt, k, *a): return _isi1(p, tgt, k * 1.6, *a)
KX = .0; VV = .62      # kursi roda di tengah lorong, kecepatannya (m/detik)
# ---------- s01-s05 lorong
def _lorong(lens, y, hantu=True, hp_=True, bulan=2.9):
    L = Lorong(0, bulan=bulan); L.nyala(0); L.tanda(.5); k = roda(0, 0); v = vina(); g = ngesot() if hantu else None; c = Cam(lens); h = P.hp(0, 0, 0, 0, kuat=.8) if hp_ else None; L.lm = isi((KX - .22, y + .75, 1.20), (KX, y, 1.15), 1.9, (.55, .74, 1.0), .25); L.ly = .75; isi((-.9, y - 1.2, 2.2), (KX, y, .9), 13, BM, .7); isi((.9, y + 2.2, 2.2), (KX, y - .6, .9), 11, BU, .7); return L, k, v, g, c, h
def _maju(L, k, v, h, t, t0, y0, V_=VV, condong=8):
    y = dorong_sendiri(v, k, t + t0, KX, y0, V_, 1, condong)
    if hasattr(L.lm, 'location'): L.lm.location.y = y + L.ly
    if h: h.taruh(KX + .02, y + .20, k.duduk + .115, 180)
    return y
def s01a():
    L, k, v, g, c, h = _lorong(34, 15.6, False)
    def u(t, d): y = _maju(L, k, v, h, t, 0, 15.0); tatap(v, (-1.6, y + 3.2, .7), .8, badan=.05); v.ekspresi(takut=.55, marah=.1, kedip=kd(t)); v.rambut(t, .1); kam(c, t, d, (.86, y + 2.75, .92), (-.02, y + .1, .78), (-.05, -.15, 0), .005)
    return u
def s01b():
    L, k, v, g, c, h = _lorong(30, 16.6, False)
    def u(t, d): y = _maju(L, k, v, h, t, .5, 16.0); tatap(v, (0, y + 4, .7), .8, badan=.05); v.ekspresi(takut=.55, kedip=kd(t)); v.rambut(t, .1); kam(c, t, d, (-1.0, y + 1.55, 1.40), (.02, y + .18, .52), (.05, .05, 0), .005)
    return u
def _muka5(lens, t0, a_, tj, dor, hantu=True, jauh=4.0, ke_=(0, 5, 1.1)):
    L, k, v, g, c, h = _lorong(lens, 17.6, hantu); [ball((x, y_, z), (.0035, .0035, .0045), mat('keringat', (.85, .9, .95), .05, spec=.9), None, 2) for x, y_, z in ()]
    def u(t, d):
        y = _maju(L, k, v, h, t, t0, 17.0); tatap(v, (ke_[0], y + ke_[1], ke_[2]), .8, badan=.05); v.ekspresi(takut=.65, sedih=.1, kedip=kd(t)); lirik(v, .0009 * sin((t + t0) * 2), 0); v.rambut(t, .1)
        if g: timpang(g, t + t0, (.12, y - jauh - .1), (.12, y + 20), .0, detik=(20 + jauh) / .34); g.rambut(t, .05)
        kam(c, t, d, (a_[0], y + a_[1], a_[2]), (tj[0], y + tj[1], tj[2]), dor, .005)
    return u
def s02a(): return _muka5(50, 0, (.55, 1.40, 1.28), (0, .04, 1.10), (-.04, -.07, 0), ke_=(-1.5, 3.4, .95))
def s02b(): return _muka5(44, 1.3, (-.52, 1.52, 1.24), (.02, .0, 1.05), (.03, -.07, 0), ke_=(1.5, 3.4, .95))
def s02c(): return _muka5(33, 2.8, (-.46, 1.55, 1.42), (.10, -1.2, .98), (.02, -.05, 0), jauh=2.9, ke_=(1.5, 3.4, .95))
def _langkah5(lens, t0, sembuh, a_, tj, dor, v_=.42, kecil=False):
    L = Lorong(0, bulan=2.9); L.nyala(0); L.tanda(.4); g = ngesot(); y0 = 12.0; isi((-.8, y0 + 4.6, 2.2), (0, y0 + 3.0, .8), 12, BM, .7); isi((.9, y0 + 5.4, 1.9), (0, y0 + 3.6, .9), 8, BU, .6); isi((-.9, y0 + 2.6, 1.2), (0, y0 + .6, .3), 6, BM, .5); isi((.95, y0 + 1.6, 1.7), (0, y0 + .4, .9), 5, BU, .5); isi((-.5, y0 - 1.6, 2.2), (0, y0, .9), 6, BM, .5); c = Cam(lens)
    def u(t, d): s = sembuh(t, d) if callable(sembuh) else sembuh; y = y0 + v_ * (t + t0); timpang(g, t + t0, (.05, y0), (.05, y0 + 20), s, detik=20 / v_); g.rambut(t, .05); kam(c, t, d, (a_[0], a_[1] + y, a_[2]), (tj[0], tj[1] + y, tj[2]), dor, .004)
    return u
def s03a(): return _langkah5(40, 0, 0., (-.72, 1.35, .17), (.04, .06, .20), (.02, -.03, 0))
def s03b(): return _langkah5(44, 1.6, .2, (.62, 1.50, .20), (.04, .08, .17), (-.02, -.03, 0))
def s03c(): return _langkah5(36, 3.0, .8, (-.42, 3.25, 1.18), (.05, .0, .90), (.03, -.25, 0), .62)
def _telapak(lens, t0, sisi, a_, tj, dor):
    L, k, v, g, c, h = _lorong(lens, 19.0, False); isi((sisi * 1.0, 19.4, .95), (sisi * -.3, 19.0, .6), 3.0, BM, .3)
    def u(t, d): y = _maju(L, k, v, h, t, t0, 18.6, VV * 1.1, 12); tatap(v, (0, y + 4, .8), .8, badan=.05); v.ekspresi(takut=.6, marah=.25, kedip=kd(t)); v.rambut(t, .1); kam(c, t, d, (a_[0], y + a_[1], a_[2]), (tj[0], y + tj[1], tj[2]), dor, .005)
    return u
def s04a(): return _telapak(46, 0, -1, (-.98, .82, .84), (-.27, .02, .58), (.03, -.03, 0))
def s04b(): return _telapak(42, 1.4, 1, (.98, .98, .92), (.20, .04, .68), (-.05, -.05, 0))
def _kejar(lens, t0, jauh, a_, tj, dor, vg=1.75, vk=1.0):
    L, k, v, g, c, h = _lorong(lens, 20.4); isi((-.6, 19.4, 2.3), (.1, 18.2, .9), 7, BM, .6)
    def u(t, d): y = _maju(L, k, v, h, t * 1.5, t0, 19.6, vk / 1.5, 14); tatap(v, (1.3 if a_[0] < 0 else -1.3, y + 3, .75), .8, badan=.05); v.ekspresi(takut=.9, kaget=.3, kedip=kd(t)); v.rambut(t, .25); y1 = y - jauh + (vg - vk) * t; sikap(g, 'jalan', (t + t0) * 1.55, dari=(.10, y1 - 1.13 * 1.55 * (t + t0)), ke=(.10, y1 + 30), detik=(30 + 1.13 * 1.55 * (t + t0)) / 1.13, gaya='perempuan'); g.r.location.y = y1; g.rambut(t, .25); kam(c, t, d, (a_[0], y + a_[1], a_[2]), (tj[0], y + tj[1], tj[2]), dor, .008)
    return u
def s05a(): return _kejar(29, 0, 3.6, (-.62, 2.15, 1.42), (.06, -.6, .86), (.05, -.10, 0), 1.3)
def s05b(): return _kejar(34, 1.9, 2.9, (.52, 2.25, 1.20), (.02, -.6, .92), (-.05, -.12, 0), 1.75)
# ---------- s06-s12 ruang genset
RX5, RY5 = .74, .66; MSN = (-.38, 1.78)
def ruang(terang=0., kursi=True, tanpa=(), bulan=3.6, buka=0, x=RX5, y=RY5, rem=True):
    """Ruang genset gelap; kursi roda menghadap ke dalam, punggungnya menempel pintu besi."""
    S = RGenset(terang, tanpa, bulan, buka); k = roda(0, 0) if kursi else None; k and k.di_(x, y, 180, 0); return S, k
def _cahaya5(x, y, z=1.1, k=5): isi((.1, y + 1.9, 2.1), (x, y, z), k * 1.5, BM, .5); isi((1.25, y + 1.3, 1.5), (x, y, z), k * .45, PG, .35)
def s06a():
    S, k = ruang(buka=0); v = vina(); _cahaya5(.72, .9, 1.0, 7); c = Cam(27); m = .15
    def u(t, d): q = ease((t + .25) / 1.25); y = -1.05 + 2.05 * q; S.pt.buka(96); k.di_(.72, y, 180, 2.05 * q); sila_roda(v, t, k, 12); putar_roda(v, k, t * 1.3 + .1); tatap(v, (.3, 4, .9), .8, badan=.05); v.ekspresi(takut=.75, kedip=kd(t)); v.rambut(t, .2); kam(c, t, d, (.30, 3.30, 1.55), (.66, .50, .88), (.03, -.10, 0), .008)
    return u
def s06b():
    S, k = ruang(buka=0); v = vina(); _cahaya5(.72, .7, .8, 9); c = Cam(36); m = W('s06b', 'kubanting', .1); g_ = W('s06b', 'kuganjal', .9)
    def u(t, d): q = ease((t - m) / .22); S.pt.buka(70 * (1 - q)); w = ease((t - g_ + .35) / .6); y = 1.25 - .59 * w; k.di_(.72, y, 180, -.59 * w); sila_roda(v, t, k, 2); putar_roda(v, k, .95 * (.55 - .5 * w)); tatap(v, (-.1, -.3, 1.1), .8, badan=.25); v.ekspresi(takut=.6, kedip=kd(t)); v.rambut(t, .1); kam(c, t, d, (.42, 3.22, 1.42), (.68, .35, .84), (.03, -.12, 0), .006)
    return u
def _duduk5(v, k, t, condong=4, tangan=True):
    sila_roda(v, t, k, condong); upd()
    if tangan: [tgn(v, q, k.titik(s * .262, -.10, .705), k.arah(-.1 * s, -1, -.25), k.arah(0, .1, -1), siku=arah(v, (.8 * s, .6, -.2))) for q, s in (('l', 1), ('r', -1))]; [v.jari(q, 34, 20) for q in 'lr']
GT = V((1.385, .98, 1.60))
def s07a():
    S, k = ruang(); v = vina(); isi((-.2, 1.6, 2.2), (1.4, .98, 1.6), 4.5, BM, .4); _cahaya5(.74, .7, 1.1, 3); c = Cam(30)
    def u(t, d): _duduk5(v, k, t); tatap(v, tuple(GT), 1, badan=.25); v.ekspresi(takut=.35, kaget=.3, kedip=kd(t)); v.rambut(t, 0); kam(c, t, d, (.52, 2.55, .55), (1.06, .90, 1.22), (.05, -.08, .02), .004)
    return u
def s07b():
    S, k = ruang(); v = vina(); isi((-.1, 1.9, 2.1), (1.38, .98, 1.7), 5, BM, .4); c = Cam(52)
    def u(t, d): _duduk5(v, k, t); v.rambut(t, 0); kam(c, t, d, (.28, 2.05, 1.18), (1.38, .98, 1.60), (.06, -.05, .02), .004)
    return u
def s07c():
    S, k = ruang(); v = vina(); isi((-.2, 1.7, 2.1), (1.2, .9, 1.5), 5.5, BM, .4); _cahaya5(.74, .7, 1.1, 3); c = Cam(38)
    def u(t, d): _duduk5(v, k, t, 6); tatap(v, tuple(GT + V((0, 0, .1))), 1, badan=.3); upd(); q = ease(t / .6); b = titik(v, 'upperarm_l', False); g_ = S.PV + V((-.05, 0, S.LT)); e = b + (g_ - b).normalized() * (.38 + .15 * q + .012 * sin(t * 9) * q); tgn(v, 'l', e, (g_ - b), (.3, -.2, -1), siku=(.1, .9, -.5)); v.jari('l', 10 - 6 * q, 6); v.ekspresi(takut=.4, marah=.3, kedip=kd(t)); v.rambut(t, 0); kam(c, t, d, (.02, 1.98, 1.24), (1.04, .84, 1.30), (.08, -.05, 0), .005)
    return u
def _mata5(lens, t0, a_, tj, dor, turun):
    S, k = ruang(); v = vina(); isi((.1, 2.0, 1.5), (.74, .72, 1.2), 3.4, BM, .35); _cahaya5(.74, .7, 1.1, 2.5); c = Cam(lens)
    def u(t, d): q = ease((t - turun) / .7); _duduk5(v, k, t + t0, 6 + 5 * q); w = (GT + V((0, 0, .1))).lerp(V((.62, 1.55, .0)), q); tatap(v, tuple(w), 1, badan=.1); lirik(v, .0005 * (1 - q), .0008 - .0016 * q); v.ekspresi(takut=.5 + .2 * q, sedih=.15, kedip=kd(t + t0)); v.rambut(t, 0); kam(c, t, d, a_, tj, dor, .004)
    return u
def s08a(): return _mata5(56, 0, (.34, 1.88, 1.28), (.76, .72, 1.12), (.03, -.05, 0), .7)
def s08b():
    S, k = ruang(); v = vina(); isi((-.3, 1.9, 1.1), (.8, 1.2, .1), 4, BM, .4); _cahaya5(.74, .7, .6, 5); isi((1.0, 2.9, 1.9), (.7, 1.5, 0), 7, BM, .5); c = Cam(33)
    def u(t, d): _duduk5(v, k, t + 2, 12); tatap(v, (.62, 1.6, 0), 1, badan=.1); v.ekspresi(takut=.7, kedip=kd(t)); v.rambut(t, 0); kam(c, t, d, (.70, 1.06, 1.34), (.70, 1.42, .0), (.0, .03, -.05), .004)
    return u
def _sunyi(lens, a_, tj, dor, t0=0):
    S, k = ruang(bulan=4.2); v = vina(); _cahaya5(.74, .7, 1.0, 5.5); isi((-1.1, .5, .8), (.5, 0, .05), 2, BM, .4); c = Cam(lens)
    def u(t, d): _duduk5(v, k, t + t0, 3); q = ease((t + t0 - .3) / .6) * (1 - ease((t + t0 - 2.6) / .7)); tatap(v, (.3 - .5 * q, 2.6 - 2.9 * q, .9), .9, badan=.15); v.ekspresi(takut=.5 - .2 * ease((t + t0 - 2.6) / .8), kedip=kd(t)); v.rambut(t, 0); kam(c, t, d, a_, tj, dor, .003)
    return u
def s09a(): return _sunyi(24, (.42, 3.38, 1.66), (.66, .50, .72), (.02, -.10, 0))
def s09b(): return _sunyi(34, (.62, 2.75, .26), (.70, .30, .36), (.05, -.06, .0), 2.1)
KL = (.80, 1.10)      # tempat kedua telapak Vina menapak
def _kaki5(lens, a_, tj, dor, mulai, t0=0, tangan=None):
    S, k = ruang(); v = vina(); isi((.5, 2.7, 1.3), (.78, .9, .4), 7, BM, .5); isi((1.3, 1.9, .6), (.78, 1.1, .1), 2, PG, .3); c = Cam(lens); d_ = DS.Benda_(k)
    def u(t, d):
        q = ease((t + t0 - mulai) / 1.1); W_ = DS._badan_duduk(v, t + t0, d_, None, 0, (-4, 2, 8, 10, 6, 6)); H = v.gerak_siap['kepala']['foot_l'][2] * v.r.scale.z + .004
        for s_, (k_, s) in enumerate((('l', 1), ('r', -1))): q_ = ease((t + t0 - mulai - .18 * s_) / 1.0); kaki_W(v, W_, k_, ke_badan(v, V((RX5 - .085 * s, RY5 + .44 - .06 * (1 - q_), H + .20 * (1 - q_)))), (.05 * s, -1, .1 + .2 * (1 - q_)), (.06 * s, -1, .0 - .30 * (1 - q_)), (0, 0, 1))
        _tulis_W(v, W_); upd(); [tgn(v, x, k.titik(s * .262, -.10, .705), k.arah(-.1 * s, -1, -.25), k.arah(0, .1, -1), siku=arah(v, (.8 * s, .6, -.2))) for x, s in (('l', 1), ('r', -1))]; [v.jari(x, 34, 20) for x in 'lr']; tatap(v, (.74, 1.3, 0), .9, badan=.1); v.ekspresi(takut=.6, kedip=kd(t)); v.rambut(t, 0); kam(c, t, d, a_, tj, dor, .003)
    return u
def s10a(): return _kaki5(34, (1.22, 2.50, .80), (.74, .92, .60), (.05, -.06, 0), 1.35)
def s10b(): return _kaki5(42, (1.18, 2.00, .18), (.74, 1.06, .17), (.03, -.05, 0), .15)
BV = (1.02, 1.14)      # Vina berdiri di depan kursi roda
def berdiri5(v, t, S, q, jinjit=1.0, turun=0.):
    """Vina berdiri di depan kursi roda, tangan kirinya ke tuas. q = tangan sampai ke gagang, turun = menarik ke bawah."""
    siap(v, t, *BV, pi, ); W_ = _baca_W(v)
    for x, a in (('spine_01', .4), ('spine_02', .7), ('spine_03', 1), ('neck_01', 1), ('head', 1)): W_[x] = _QX(18 * turun * a) @ W_[x]
    _tulis_W(v, W_); upd(); p = S.tarik(ease(turun)); b = titik(v, 'upperarm_r', False); tatap(v, tuple(p), 1, badan=.15, maks=60); upd(); m = k_ = 'r' if titik(v, 'upperarm_r', False).x > titik(v, 'upperarm_l', False).x else 'l'; b = titik(v, 'upperarm_' + m, False); a_ = b + V((.10, .18, -.05)); raih_tuas(v, a_.lerp(p, ease(q)), q, m, klem(q * 1.5 - .5)); o = 'l' if m == 'r' else 'r'; return m, o, p
def s11a():
    S, k = ruang(); v = vina(); isi((.2, 2.1, 2.1), (1.38, 1.0, 1.7), 5.5, BM, .4); c = Cam(44)
    def u(t, d): m, o, p = berdiri5(v, t, S, klem(t / .5)); v.ekspresi(takut=.4, marah=.3, kedip=kd(t)); v.rambut(t, 0); kam(c, t, d, (.42, 1.62, 1.92), (1.30, 1.00, 1.66), (.05, -.04, -.02), .005)
    return u
def _cengkeram(lens, a_, tj, dor, mulai, t0=0):
    S, k = ruang(); v = vina(); h1 = TanganP('l'); h2 = TanganP('r'); isi((-.1, 3.0, .9), (.6, 1.3, .1), 5, BM, .4); isi((1.3, 2.3, .7), (.8, 1.15, .1), 3, PG, .35); c = Cam(lens); berdiri5(v, 0, S, 1); F = {s: titik(v, 'foot_' + s, False).copy() for s in 'lr'}; L_ = sorted(F.values(), key=lambda p: p.y * 0 + p.x)
    def u(t, d):
        berdiri5(v, t, S, 1); v.rambut(t, 0)
        for h, f, s, j in ((h1, L_[0], 1, 0), (h2, L_[1], -1, .12)):
            q = ease((t + t0 - mulai - j) / .55); r = ease((t + t0 - mulai - j - .40) / .35); N = V((.30, -s, 0)).normalized(); F = V((1, .25 * s, .06)).normalized(); L0 = L_[0] + V((0, 0, .025 + .045 * (s < 0))); w = V((-.34, .26 * s, -.03)) * (1 - q); p = L0 - N * (.040 + .05 * (1 - q)) - F * .050 + w; h.jari(14 + 58 * r, 8 + 40 * r); h.di(p, F, N, [p + V((-.17, .05 * s, -.01)), p + V((-.40, .12 + .08 * s, .0)), V((-.14, 1.60 + .10 * s, .12))])
        kam(c, t, d, a_, tj, dor, .003)
    return u
def s11b(): return _cengkeram(36, (1.22, 2.28, .44), (.84, 1.20, .15), (-.03, -.06, 0), .25)
def s12a():
    S, k = ruang(); v = vina(); g = ngesot(tutup=False); asli_ = g.ekspresi; g.ekspresi = lambda **q: asli_(**{**q, 'kedip': 0}); isi((1.25, 2.2, .50), (.52, 1.70, .18), 4.2, BM, .25); isi((1.2, 1.2, .30), (.52, 1.70, .18), 1.1, PG, .2); isi((.98, 1.36, .42), (.46, 1.76, .18), 1.5, BM, .2); c = Cam(56); berdiri5(v, 0, S, 1); v.rambut(0, 0)
    def u(t, d):      # badannya tertutup lantai di luar bingkai: yang terlihat hanya wajah rendah di ujung kolong mesin
        q = ease((t + .1) / 1.0); x, y = .36 + .10 * q, 1.80 - .05 * q; berlutut(g, 1 + t * .3, (x, y), tegak=1, bungkuk=14); g.r.rotation_euler.z = .80; upd(); h = kepala_(g, 0); g.r.location.z += .155 - h.z; g.r.location.x += x - h.x; g.r.location.y += y - h.y; upd(); tatap(g, (1.05, 1.36, .12), 1, badan=0, maks=50); W_ = _baca_W(g); W_['head'] = _QY(13 + 2 * sin(t)) @ W_['head']; _tulis_W(g, W_); upd(); ucap_tokoh(g, 'SUSTER NGESOT BISIK', 's12a', t, senyum=.45); lirik(g, 0, -.0006); g.rambut(0, 0); kam(c, t, d, (1.28, 1.62, .20), (.445, 1.765, .165), (-.04, .0, 0), .003)
    return u
def s13a():
    S, k = ruang(); v = vina(); isi((.2, 2.1, 2.3), (1.1, 1.05, 1.2), 11, BM, .5); isi((-.2, 1.0, 2.5), (1.0, 1.0, .9), 7, PG, .5); c = Cam(27); m = W('s13a', 'kutarik', .9)
    def u(t, d): q = ease((t - m + .1) / .38); berdiri5(v, t, S, 1, turun=q); v.ekspresi(takut=.5, marah=.6, kedip=.8 * q); v.rambut(t, .15); kam(c, t, d, (.10, 2.10, 2.50), (1.08, 1.05, 1.12), (.03, -.04, -.03), .008)
    return u
def s13b():
    L = Lorong(1); c = Cam(26); n = len(L.R.lampu)
    def u(t, d): L.nyala([kelip((t - .10 - .17 * i) * 2, i + 1, .8) if 0 < t - .10 - .17 * i < .35 else float(t > .10 + .17 * i) for i in range(n)]); kam(c, t, d, (.42, 23.6, 1.55), (-.05, 4, 1.25), (-.05, -.5, 0), .004)
    return u
# ---------- s14-s15 terang
def _kosong(lens, a_, tj, dor):
    S, k = ruang(1.0); e = seragam_kosong(.28, 2.66, .5); isi((.9, 3.3, 1.9), (.3, 2.7, 0), 3.2, NE, .5); c = Cam(lens)
    def u(t, d): S.getar(t, 1); S.tarik(1); kam(c, t, d, a_, tj, dor, .003)
    return u
def s14a(): return _kosong(30, (1.25, 2.02, 1.50), (.22, 2.62, .12), (-.06, .04, 0))
def s14b(): return _kosong(38, (1.05, 2.15, .92), (.26, 2.68, .04), (-.10, .06, -.05))
VD = (.74, 1.52, 2.2)      # Vina duduk di lantai bersandar ke ban kursi roda
def duduk5(v, t, tekan=0., cond=0.):
    """Vina duduk di lantai, kaki lurus lemas ke dalam ruangan."""
    x, y = .80, 1.16; W_ = DS._badan_duduk(v, t, dudukan(x, 1.60, 180, .012, .9, .0) if not hasattr(v, 'd5') else v.d5, None, 0, (-8 + cond, -2 + cond * .5, 4 + cond, 6, 4, 2)); H = v.gerak_siap['kepala']['foot_l'][2] * v.r.scale.z
    for k_, s in (('l', 1), ('r', -1)): kaki_W(v, W_, k_, ke_badan(v, V((x - (.10 + .05 * (s > 0)) * s, y + .88 - .05 * (s > 0), .075))), (.25 * s, -.1, 1), (.50 * s, -.35, 1), (0, 1, .2))
    _tulis_W(v, W_); upd()
def _vina5(lens, t0, a_, tj, dor, muka, lihat, tekan=False, sandal=False, terangnya=1.0):
    S, k = ruang(terangnya); v = vina(sandal=False); v.d5 = dudukan(.80, 1.60, 180, .012, .9, .0); isi((.1, 2.7, 1.9), (.8, 1.2, .7), 7, NE, .5); isi((.3, 1.5, 2.6), (.8, 1.6, 0), 9, NE, .7); c = Cam(lens); S.tarik(1)
    def u(t, d):
        S.getar(t, 1); tt = t + t0; z = .5 * sin(tt * 3.1) * ease((tt - .4) / .5) if tekan else 0; duduk5(v, tt, cond=6 * z + (4 if tekan else 0)); q = 1
        for m, s in (('l', 1), ('r', -1)): b = titik(v, 'upperarm_' + m, False); tgn(v, m, V((.80 - s * (.27 if tekan else .24), 1.22, .035)) if tekan else titik(v, 'thigh_' + m, False).lerp(titik(v, 'calf_' + m, False), .6) + V((0, 0, .075)), (-.2 * s, 1, -.1), (0, 0, -1), siku=(-.6 * s, -.7, .1)); v.jari(m, 10, 6)
        muka(v, tt); lihat and tatap(v, lihat(tt), 1, badan=.15); v.rambut(t, 0); kam(c, t, d, a_, tj, dor, .004)
    return u
AP = (.72, .1, 1.35)
def s15a(): return _vina5(42, 0, (.46, 2.95, 1.02), (.82, 1.16, .74), (.04, -.06, 0), lambda v, t: v.ekspresi(takut=.25, sedih=.1, kaget=.2, kedip=kd(t)), lambda t: (-.4 - .5 * ease((t - .8) / .6), 2.6 - 1.2 * ease((t - .8) / .6), 1.0))
def s15b(): return _vina5(50, 2.4, (.48, 2.55, .98), (.82, 1.14, .78), (.03, -.05, 0), lambda v, t: v.ekspresi(senyum=1.0 * ease((t - 2.7) / .7), kedip=kd(t)), lambda t: (-.7, 1.75, 1.05))
# ---------- s16-s18
def s16a():
    S = Bangsal(1); BX, BY = .15, 6.2; a = tono(); b = deni(); isi((-.6, 4.2, 2.3), (BX, BY, 1.1), 7, NE, .6); c = Cam(33)
    def u(t, d):
        siap(a, t, BX + .20, BY + .05, -pi * .5 + .5, ); siap(b, t + 1, BX - .23, BY - .06, pi * .5 + .35); upd()
        for n, o, sx in ((a, b, 1), (b, a, -1)):
            h = {q: titik(o, 'spine_03', False) for q in 'lr'}; f = (h['l'] - titik(n, 'spine_03', False)); f.z = 0; f.normalize(); r = V((f.y, -f.x, 0))
            for q, s in (('l', -1), ('r', 1)): tgn(n, q, h[q] + f * .11 + r * s * .10 + V((0, 0, .10 - .16 * (q == 'l') + .03 * max(0, sin(t * 9)) * (n is a and q == 'r'))), f * .5 - r * s + V((0, 0, .1)), -f, siku=r * s + V((0, 0, -.5)))
        a.ekspresi(senyum=.8, sedih=.1, kedip=kd(t)); b.ekspresi(senyum=.9, kedip=kd(t + 1)); a.kepala(z=-12, x=3); b.kepala(z=-10, x=2); a.rambut(t, 0); b.rambut(t, 0); kam(c, t, d, (-.85, 3.55, 1.45), (BX - .02, BY, 1.10), (.15, .15, 0), .006)
    return u
def _ratna_lari(lens, t0, a_, tj, dor):
    L = Lorong(1); r = ratna(); c = Cam(lens); isi((-.7, 19, 2.3), (0, 16.5, 1.3), 6, NE, .6); v_ = 2.1
    def u(t, d): y = 14.0 + v_ * (t + t0); sikap(r, 'jalan', (t + t0) * 1.6, dari=(.0, 14), ke=(.0, 44), detik=30 / 1.31, gaya='perempuan'); r.r.location.y = y; tatap(r, (1.7 if a_[0] < 0 else -1.5, y + 3.6, 1.3), .8, badan=.1); r.ekspresi(senyum=.95, kaget=.1, kedip=kd(t)); r.rambut(t, .2); kam(c, t, d, (a_[0], y + a_[1], a_[2]), (tj[0], y + tj[1], tj[2]), dor, .010)
    return u
def s16b(): return _ratna_lari(38, 0, (-.45, 3.0, 1.38), (.0, 0, 1.12), (.02, -.10, 0))
def s16c(): return _ratna_lari(50, 1.1, (.38, 2.45, 1.50), (.0, 0, 1.34), (-.02, -.06, 0))
def _nenek_jalan(lens, t0, a_, tj, dor, ikut=1.0):
    L = Lorong(1); a = nenek(); c = Cam(lens); x = .86; y0 = 20.0; isi((-.6, 24, 2.2), (x, 21, 1.1), 7, NE, .6); v_ = .30
    def u(t, d):
        sikap(a, 'jalan', t + t0, dari=(x, y0), ke=(x, y0 + 12), detik=12 / v_, gaya='hati-hati', tangan=False) if 1 else 0; upd(); y = titik(a, 'pelvis', False).y; z = .02 * sin((t + t0) * 2.2); m = 'l' if titik(a, 'upperarm_l', False).x > titik(a, 'upperarm_r', False).x else 'r'; o = 'r' if m == 'l' else 'l'; tgn(a, m, (1.275, y + .22 + z, 1.10), (.25, .75, .65), (1, 0, 0), siku=(.3, -.5, -1)); a.jari(m, 6, 4); b = titik(a, 'upperarm_' + o, False); tgn(a, o, b + V((.06, .26, -.16 + z)), (.5, .5, .6), (.6, -.7, 0), siku=(-.6, .1, -1)); tatap(a, (.9, y + 3, 1.0), .7, badan=.1); a.ekspresi(tertawa=.55 + .1 * sin(t * 6), senyum=.5, sedih=.12, kedip=kd(t + t0)); a.rambut(t, 0); kam(c, t, d, (a_[0], y * ikut + a_[1], a_[2]), (tj[0], y * ikut + tj[1], tj[2]), dor, .004)
    return u, a
def _airmata(f):
    u, a = f; tm = air_mata(a) if 0 else None; return u
def s17a(): return _airmata(_nenek_jalan(44, 0, (.12, 1.55, .18), (.88, .05, .17), (.03, -.05, 0)))
def s17b(): return _airmata(_nenek_jalan(33, 3.0, (-.40, 2.75, 1.34), (.90, .0, .88), (.05, -.10, 0)))
def s17c(): return _airmata(_nenek_jalan(48, 4.6, (.10, 2.15, 1.40), (.88, .02, 1.22), (.03, -.08, 0)))
def _nenek5(lens, sh, a_, tj, dor, t0=0, tanya=False, mul=True):
    """Nenek di ambang pintu ruang genset yang terang, berbicara kepada Vina di lantai."""
    S = RGenset(1.0, (), 1.0, 0, luar=True); S.pt.buka(100); S.tarik(1); k = roda(0, 0); k.di_(-1.02, .98, 130, 0); a = nenek(); NX, NY = .70, .12; isi((-.3, 2.1, 1.9), (NX, NY + .1, 1.35), 11, NE, .5); pl = P.kotak if 0 else None; light('AREA', (.5, -1.0, 2.5), 13, NE, .8, target=(.7, -2.55, 1.2), gl=False); L2 = light('AREA', (.7, -1.4, 2.3), 10, NE, .8, target=(.7, 0, 1.0), gl=False); dd = P_R.Ruang if 0 else None; w_ = mat('dinding_lorong', (.235, .225, .19), .8); box((.7, -2.55, 1.4), (4, .05, 2.8), w_, None, 0); box((.7, -2.515, .55), (4, .02, 1.1), mat('dinding_bawah', (.075, .13, .11), .8), None, 0); box((.7, -1.3, -.006), (4, 2.5, .01), mat('lantai_lorong', (.20, .19, .17), .35), None, 0); c = Cam(lens)
    def u(t, d):
        tt = t + t0; siap(a, tt, NX, NY, pi); q = ease((tt - 1.0) / .9) if tanya else 0; tatap(a, (.80, 1.5 + .45 * q, .80 - .75 * q), 1, badan=.2); upd(); m = 'l' if titik(a, 'upperarm_l', False).x > titik(a, 'upperarm_r', False).x else 'r'; o = 'r' if m == 'l' else 'l'; z = .02 * sin(tt * 4); tgn(a, m, (1.165, .17, 1.16), (.1, .3, 1), (1, -.1, 0), siku=(.6, -.2, -1)); b = titik(a, 'upperarm_' + o, False); tgn(a, o, b + V((.10, .22, -.16 + z)), (.7, .3, .5), (.3, -1, 0), siku=(-.7, .1, -1)); kw = dict(senyum=.95 * (1 - q), sedih=.05 + .35 * q, takut=.4 * q) if tanya else dict(senyum=.95, sedih=.08); ucap_tokoh(a, 'NENEK', sh, t, **kw); a.rambut(t, 0); kam(c, t, d, a_, tj, dor, .004)
    return u
def s18a(): return _nenek5(38, 's18a', (.38, 2.42, 1.28), (.72, .10, 1.10), (.02, -.08, 0))
def s18b(): return _nenek5(56, 's18b', (.52, 1.95, 1.38), (.72, .10, 1.26), (.01, -.08, 0), 2)
def _tawa(v, t): v.ekspresi(tertawa=.75 + .15 * sin(t * 7), senyum=.4, sedih=.15, kedip=max(kd(t), .18 + .12 * sin(t * 2.3)))
def s19a(): return _vina5(48, 0, (.50, 2.50, 1.00), (.82, 1.14, .76), (.02, -.05, 0), _tawa, lambda t: (-.75, 2.2, 1.15))
def s19b(): return _vina5(33, 1.2, (.44, 2.32, 1.02), (.84, 1.20, .60), (.05, -.06, 0), _tawa, lambda t: (-.6, 2.3, 1.15 - .7 * ease((t - 3.2) / .5)), tekan=True)
def s20a():
    f = _vina5(40, 0, (.60, 3.02, .42), (.80, 2.02, .09), (.03, -.10, -.02), lambda v, t: v.ekspresi(takut=.3), None, tekan=True); return f
def s21a(): return _nenek5(52, 's21a', (.50, 2.05, 1.36), (.72, .10, 1.20), (.01, -.12, 0), 0, True)
def s21b():
    return gerbang(Cam(54))
def gerbang(c):
    """D: pagi di gerbang rumah sakit. Kaki pucat bersandal kuning dari lutut ke bawah, berjalan keluar."""
    FOG['k'] = .010; FOG['c'] = (.55, .60, .66); g = ngesot(); di = pasang_sandal(g); w = bpy.context.scene.world; pg = mat('langit_pagi', (.62, .68, .74), 1, emit=(.60, .68, .78), power=1.1, fog=False); q = box((0, -7, 2.5), (30, .05, 16), pg, None, 0); q['tempel'] = 1; box((0, -1, -.02), (16, 14, .04), mat('aspal', (.14, .14, .14), .85), None, 0); box((0, -4.6, .02), (16, 5, .05), mat('conblok', (.27, .25, .23), .8), None, 0); tb = mat('tembok_gerbang', (.42, .43, .38), .85); tb2 = mat('tembok_gerbang2', (.14, .22, .19), .8)
    for s in (-1, 1): box((s * 1.62, -2.2, .95), (.34, .34, 1.9), tb, None, .01); box((s * 1.62, -2.2, 1.95), (.42, .42, .10), tb2, None, .01); box((s * 3.6, -2.2, .65), (3.6, .18, 1.3), tb, None, .01); box((s * 3.6, -2.2, .18), (3.62, .20, .36), tb2, None, .005)
    K = Rakit(empty('pagar_g')); b = bahan('besi', (.05, .10, .085), metal=.3)
    for s in (-1, 1):
        a = V((s * 1.42, -2.2, 0)); e = V((s * 1.20, -3.5, 0)); [K.p(b, [tuple(a + UP * z), tuple(e + UP * z)], .020, halus=False) for z in (.10, .75, 1.55)]; [K.p(b, [tuple(a.lerp(e, i / 9) + UP * .08), tuple(a.lerp(e, i / 9) + UP * 1.62)], .011, halus=False) for i in range(10)]
    K.jadi('pagar_g'); gd = mat('gedung', (.48, .50, .47), .85); box((0, -6.6, 2.0), (12, .2, 4.0), gd, None, 0); [box((x, -6.48, 1.5), (.9, .03, 1.1), mat('kaca_g', (.10, .13, .15), .3), None, 0) for x in (-3.6, -2.0, 2.0, 3.6)]; box((0, -6.48, 1.05), (1.5, .03, 2.1), mat('pintu_g', (.20, .25, .24), .5), None, 0)
    light('AREA', (3.5, 2.5, 4.5), 260, (1, .86, .68), 2.0, target=(0, -1, .2), gl=False); light('AREA', (-4, 1, 4.5), 150, (.70, .82, 1.0), 3.0, target=(0, -1, .2), gl=False)
    def u(t, d): y = -2.5 + .78 * t; sikap(g, 'jalan', t, dari=(0, -2.5), ke=(0, 20), detik=22.5 / .78, gaya='perempuan'); g.r.location.z += g.sol_s; upd(); di(); g.rambut(t, 0); p = titik(g, 'pelvis', False); kam(c, t, d, (-.52, p.y + 1.62, .20), (.0, p.y + .02, .205), (.02, .0, 0), .002)
    return u
# ---------- sampul
def s90c():
    L, k, v, g, c, h = _lorong(33, 17.0, bulan=2.4); isi((-.7, 18.6, 1.9), (0, 17.1, 1.0), 3, PG, .5); isi((.5, 17.0, 2.3), (.25, 15.7, 1.3), 9, BU, .5); v.ekspresi(takut=.9, kaget=.5)
    def u(t, d): y = _maju(L, k, v, h, 0, .28, 16.9); tatap(v, (-1.2, y + 3.2, .9), .8, badan=.05); v.ekspresi(takut=1.0, kaget=.45, kedip=0); v.rambut(0, .2); berdiri_miring(g, 1.0, (.66, y - .95), pi * 1.0, kuat=1.1); g.rambut(0, .05); c.at((.72, y + 2.55, 1.12), (.17, y - .1, 1.10))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
