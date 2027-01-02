"""Angkat Kakimu Part 4. Memakai akk1-akk3 dan akk4/baru.py (gerakan berdiri, duduk di kasur, ruang genset)."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); _B = os.path.dirname(_D)
import importlib.util as _iu
def _muat_(nm, f):
    if nm not in sys.modules: q = _iu.spec_from_file_location(nm, f); m = _iu.module_from_spec(q); sys.modules[nm] = m; q.loader.exec_module(m)
    return sys.modules[nm]
S1 = _muat_('akk1_s', _B + '/akk1/scenes.py'); S3 = _muat_('akk3_s', _B + '/akk3/scenes.py'); from akk1_s import *; from dasar_akk import *; import dasar_akk as DS; from dasar_akk import _baca_W, _tulis_W, _letak_W, _QX, _QY, _QZ
BU_ = _muat_('akk4_baru', _B + '/akk4/baru.py'); from akk4_baru import *; from akk1_s import _takut
muat(_D); DUR = rencana('akk4')
_isi1 = isi
def isi(p, tgt, k, *a): return _isi1(p, tgt, k * 1.6, *a)
YB = 5.7; VK = (-2.785, 5.50); BL_ = 1.9      # kasur Nenek, duduknya Vina di kasur, terang bulan waktu listrik mati
def kosongkan(S, *K):
    """Kursi dipinggirkan supaya lantai di samping ranjang kosong."""
    for a in K or ('k0', 'k1', 'k2', 'n0', 'n1', 'n2'): k = S.kursi[a]; x = -3.28 if a[0] == 'k' else 3.28; k.taruh(x, KY_[int(a[1])] - 1.02, 0, 90 if a[0] == 'k' else -90)
def korban(S, siapa='n2 n0 n1'):
    """Yang lumpuh berbaring di kasur: Pak Tono n2, Deni n0, istri Pak Tono n1."""
    for a in siapa.split(): k = S.ranjang[a]; n = {'n2': tono, 'n0': deni, 'n1': istri}[a](); sikap(n, 'tidur', 0, kasur=k); n.kepala(z=-16); n.ekspresi(kedip=1, sedih=.3); n.rambut(0, 0); S.orang['p' + a] = n; S.selimut(a, [n])
def berdua(lens, korban_='', bulan=BL_, hp_=True, lepas='', selimut=True, **kw):
    """Gelap total: Vina dan Nenek di kasur k1, kaki di bawah selimut, HP menyala di kasur."""
    S = Bangsal(0, meja=True, bulan=bulan, lepas=lepas, **kw); S.nyala(0); kosongkan(S); korban_ and korban(S, korban_); k = S.ranjang['k1']; sandaran(k, 42); a = nenek(); baring(a, 0, k, 42, .20); v = vina(sandal=False); kd_ = dudukan(*VK, 90, .60); di_kasur(v, 0, kd_, .52)
    if selimut:
        S.sel['k1'] = DS.Selimut_([a, v], -2.52, -1.56, YB - .495, YB + .50, .60, (.205, .29, .285), (.32, .36, .33)); o = S.sel['k1'].o; w = V3(o); upd()
        for n in (a, v):
            for q in 'lr': p = titik(n, 'ball_' + q, False); w[:, 2] += .055 * np.exp(-((w[:, 0] - p.x) ** 2 + (w[:, 1] - p.y) ** 2) / .012)
        tulis(o, w)
    if hp_: h = P.hp(-2.44, 5.30, .735 if selimut else .607, 60, kuat=.45); S.hp = h; isi((-2.10, 5.16, .92), (-2.85, 5.55, 1.15), 1.1, (.55, .74, 1.0), .25)
    return S, v, a, k, kd_, Cam(lens)
def pose2(v, a, k, kd_, t, ke=None, q=1.0, badan=.2, peluk=True, ken=None):
    """Vina meringkuk memeluk Nenek. ke = yang dilihat Vina, ken = yang dilihat Nenek."""
    baring(a, t, k, 42, .20); di_kasur(v, t, kd_, .52); W = _baca_W(v); g = .5 * sin(t * 19)
    for x, u in (('spine_02', .5), ('spine_03', 1), ('neck_01', 1), ('head', 1)): W[x] = _QX(7 * u + g * u) @ W[x]
    _tulis_W(v, W); upd()
    if ke is not None: tatap(v, ke, q, badan=badan)
    if ken is not None: tatap(a, ken, 1, badan=.1)
    upd(); b = titik(a, 'upperarm_r', False)
    if peluk: tgn(v, 'l', b + V((.13, -.005, .050)), (.25, .9, -.35), (-.35, .2, -1), siku=(.3, -.1, -.9)); tgn(v, 'r', v.lutut_['r'].lerp(v.mata_kaki['r'], .22) + V((.075, .0, .05)), (.1, .9, -.3), (-1, .1, -.2), siku=(.1, -1, -.4))
    d = a.r.matrix_basis.to_3x3().normalized(); p = titik(a, 'pelvis', False)
    for q_, s in (('l', 1), ('r', -1)): tgn(a, q_, p + d @ V((.14 * s, -.185, .02)), d @ V((-.45 * s, -.1, -1)), d @ V((0, 1, -.1)), siku=d @ V((.9 * s, .2, 0)))
# ---------- s01-s02
def _seret(lens, v_=.42):
    S = Bangsal(1); S.pt.buka(100) if hasattr(S.pt, 'buka') else None; n = deni(); v = vina(); r = ratna(); isi((.9, 3.6, 2.3), (0, 1.6, .7), 4, NE, .6); return S, n, v, r, Cam(lens)
def _tarik_deni(n, v, r, t, y0, v_):
    y = y0 + v_ * (t + .12 * sin(t * 5)); sikap(n, 'tidur', .2, di=(0, y), z=.06, rz=0); W = _baca_W(n); P_ = W['pelvis'].copy(); I_ = P_.inverted()
    for x, u in (('spine_02', .5), ('spine_03', 1), ('neck_01', .9), ('head', .7), ('clavicle_l', 1), ('clavicle_r', 1)): W[x] = P_ @ _QX(14 * u) @ I_ @ W[x]
    _tulis_W(n, W); n.kepala(z=22 + 3 * sin(t * 5), x=-6); upd(); bh = titik(n, 'upperarm_l', False); H = {}
    for p, x, q, s in ((v, -.34, 'r', -1), (r, .36, 'l', 1)):
        sikap(p, 'mundur', t, dari=(x, y0 + 1.42), ke=(x, y0 + 1.42 + 20), detik=20 / v_, berhenti=False, tangan=False, kuat=0); p.putar('spine_01', 20); p.putar('spine_02', 18); p.putar('spine_03', 8); upd(); h = titik(p, 'upperarm_' + 'r', False).lerp(titik(p, 'upperarm_l', False), .5); m = V((x * .80, h.y - .24, .76)); H[x] = m
        for k_, s_ in (('l', 1), ('r', -1)): tgn(p, k_, m + V((s_ * .045, .0 + .02 * s_, .01 * s_)), (0, -.75, -.65), (-s_, 0, -.1), siku=(s_ * .6, .5, -.4)); p.jari(k_, 58, 34)
    for q, x in (('l', .36), ('r', -.34)):
        q = 'l' if titik(n, 'upperarm_l', False).x * x > 0 else 'r'; m = H[x]; b = titik(n, 'upperarm_' + q, False); tgn(n, q, b + (m - b).normalized() * .50, (m - b), (0, 1, 0), siku=(x, 0, -.3)); n.jari(q, 30, 16)
def s01a():
    S, n, v, r, c = _seret(30)
    def u(t, d): S.nyala([1, kelip(t, 2), 1, 1]); _tarik_deni(n, v, r, t, .75, .42); n.ekspresi(kedip=1); n.rambut(t, 0); tatap(v, (.0, 1.6, .5), .5); v.ekspresi(takut=.5, marah=.15, kedip=kd(t)); v.rambut(t, .1); r.ekspresi(takut=.3, marah=.15, kedip=kd(t + 1)); r.rambut(t, 0); kam(c, t, d, (-.10, 5.15, 2.18), (.0, 1.75, .56), (.05, .15, 0), .006)
    return u
def s01b():
    S = Bangsal(1, bulan=1.6); kosongkan(S); c = Cam(24); m = W('s01b', 'mati', .9)
    def u(t, d): S.nyala(0 if t > m else kelip(t * 2, 3, .95) if t > m - .3 else 1); kam(c, t, d, (.35, 1.0, .55), (-.05, 7.6, 2.55), (0, .3, 0), .004)
    return u
def _hp_muka(lens, t1, a_, tj, dor, arah_):
    S = Bangsal(0, meja=False, bulan=BL_); S.nyala(0); v = vina(); h = P.hp(0, 0, 0, kuat=.35); x, y = -.35, 5.0; isi((x + .05, y + .55, 1.30), (x, y, 1.46), .95, (.55, .74, 1.0), .22); c = Cam(lens)
    def u(t, d): T_ = t + t1; sikap(v, 'hp', T_, hp=h, di=(x, y), rz=pi, gaya='melihat'); tatap(v, arah_(T_), .9, badan=.05); v.ekspresi(takut=.65, sedih=.15, kedip=kd(T_)); lirik(v, .0009 * sin(T_ * 1.9), 0); v.rambut(T_, 0); kam(c, t, d, a_, tj, dor, .004)
    return u
def s02a(): return _hp_muka(54, 0, (.44, 6.20, 1.34), (-.33, 5.04, 1.27), (-.05, -.07, 0), lambda t: (-1.2, 8.6, 1.15))
def s02b(): return _hp_muka(50, 2.5, (-1.15, 6.05, 1.40), (-.34, 5.02, 1.25), (.06, -.05, 0), lambda t: (1.3, 8.2, .7 + .1 * sin(t)))
# ---------- s03-s05
def s03a():
    S, v, a, k, kd_, c = berdua(40)
    def u(t, d): pose2(v, a, k, kd_, t, (-.6, 8.2, .6), ease((t - .3) / .7), ken=(-1.2, 6.5, .9)); v.ekspresi(takut=.6, kedip=kd(t)); v.rambut(t, 0); a.ekspresi(takut=.45, sedih=.2, kedip=kd(t + .6)); a.rambut(t, 0); kam(c, t, d, (-.98, 4.25, 1.66), (-2.56, 5.58, .88), (-.10, .10, -.02), .004)
    return u
def s03b():
    S, v, a, k, kd_, c = berdua(46)
    def u(t, d): pose2(v, a, k, kd_, t + 2, (-.6, 8.2, .6), 1, ken=(-1.2, 6.5, .9)); v.ekspresi(takut=.6, kedip=kd(t)); v.rambut(t, 0); a.ekspresi(takut=.45, kedip=kd(t)); a.rambut(t, 0); kam(c, t, d, (-.72, 5.95, 1.14), (-2.22, 5.66, .97), (-.16, -.03, 0), .003)
    return u
MJ = (-2.36, 1.43)
def di_meja(lens, bulan=BL_, **kw):
    S = Bangsal(0, bulan=bulan, **kw); S.nyala(0); kosongkan(S); S.bk.taruh(-3.05, 1.62, .76, 20); r = ratna(); m = dudukan(*MJ, 180, .76, .24, .30); isi((-1.1, 2.9, 2.1), (-2.36, 1.4, 1.2), 5.5, BM, .5); return S, r, m, Cam(lens)
def s04a():
    S, r, m, c = di_meja(34)
    def u(t, d): naik(r, t, m, 'peluk', angkat=klem(.35 + t / 1.0)); tatap(r, (-.3, 6.0, .7), ease((t - 1) / .6), badan=.1); r.ekspresi(takut=.35, kedip=kd(t)); r.rambut(t, 0); kam(c, t, d, (.35, 4.75, 1.50), (-2.02, 1.50, .86), (-.18, -.20, 0), .005)
    return u
def s04b():
    S, r, m, c = di_meja(40)
    def u(t, d): naik(r, t + 1.5, m, 'peluk'); tatap(r, (-.3, 6.0, .7), 1, badan=.1); r.ekspresi(takut=.45, kedip=kd(t)); r.rambut(t, 0); kam(c, t, d, (-1.05, 3.20, 1.26), (-2.34, 1.44, 1.00), (-.06, -.12, 0), .004)
    return u
def s05a():
    S, v, a, k, kd_, c = berdua(58)
    def u(t, d): w = W('s05a', 'datang', 1.0); q = ease((t - w + .5) / .5); pose2(v, a, k, kd_, t, (-.2, 8.6 - .9 * max(0, t - w), .4), q, .3); lirik(v, .0010 * sin((t - w) * 2.4) * q, -.0003); v.ekspresi(takut=.6, kaget=.35 * q, kedip=0 if t > w - .3 else kd(t)); v.rambut(t, 0); a.rambut(t, 0); h = kepala_(v, 0); kam(c, t, d, (-1.45, 6.50, 1.42), (h.x, h.y, h.z - .05), (-.06, -.06, 0), .003)
    return u
def _lutut4(lens, t1, a_, tj, dor, T0=0):
    S = Bangsal(0, meja=False, bulan=BL_); S.nyala(0); kosongkan(S); g = ngesot(); rok_pendek(g, .92); isi((-.95, 6.4, .9), (0, 7.4, .2), 5, BM, .4); isi((.9, 6.8, .5), (0, 7.3, .15), 1.8, PG, .3); c = Cam(lens)
    def u(t, d): berlutut(g, t + t1, (.05, 8.05), (.05, 0), laju=.20, bungkuk=14, langkah=19); g.rambut(t, 0); kam(c, t, d, a_, tj, dor, .003)
    return u
def s05b(): return _lutut4(40, .1, (-.98, 6.35, .22), (.04, 7.70, .36), (.02, -.42, 0))
# ---------- s06-s07 mengecek kasur
def s06_(lens, t1, a_, tj, dor):
    S = Bangsal(0, meja=False, bulan=BL_); S.nyala(0); kosongkan(S); n = istri(); b = S.ranjang['n1']; sikap(n, 'tidur', 0, kasur=b); n.ekspresi(kedip=1); n.kepala(z=-14); n.rambut(0, 0); sl = S.selimut('n1', [n]); g = ngesot(); isi((.5, 6.9, 1.7), (1.5, 5.6, .7), 6.5, BM, .5); isi((.9, 4.4, 1.0), (1.6, 5.6, .7), 2.0, PG, .3); c = Cam(lens); v0 = V3(sl.o).copy(); xk = v0[:, 0].min(); kk = [titik(n, 'ball_' + q, False) for q in 'lr']; T_ = min(kk, key=lambda p: p.y)
    def u(t, d):
        tt = t + t1; q = ease((tt - .25) / 1.0); r = ease((tt - 1.35) / .6); w = .012 * sin(tt * 4.5) * r; U = np.clip(1 - (v0[:, 0] - xk) / .46, 0, 1); Y = np.clip(1 - (v0[:, 1] - v0[:, 1].min()) / .75, 0, 1); A_ = (U * (.35 + .65 * Y)) ** 1.2; v = v0.copy(); v[:, 2] += .33 * q * A_; v[:, 0] += .20 * q * A_ * U; tulis(sl.o, v); i = int(np.argmin((v0[:, 0] - xk) * 1.0 + np.abs(v0[:, 1] - 5.46))); e = V(v[i])
        g.r.rotation_euler.z = pi * .5; berlutut(g, tt, (1.07, 5.52), tegak=.94, bungkuk=16); g.kepala(x=12 * r); tgn(g, 'r' if titik(g, 'hand_r', False).y < titik(g, 'hand_l', False).y else 'l', e + V((-.012, 0, .012)), (1, .15, .15), (0, 0, -1), siku=(-.5, -.8, -.3)); k2 = 'l' if titik(g, 'upperarm_l', False).y > titik(g, 'upperarm_r', False).y else 'r'; f = V((.72 + .0, 5.80, .80)).lerp(T_ + V((-.060 + w, .02 + .035 * sin(tt * 3.1) * r, .060)), r) if 0 else V((1.22, 5.76, .84)).lerp(T_ + V((-.050 + w, .01, .075)), r); tgn(g, k2, f, (1, -.1, -.10), (0, 0, -1), siku=(-.4, .9, -.3)); [g.jari(x, 24, 12) for x in 'lr']; g.jari(k2, 16 + 14 * (.5 + .5 * sin(tt * 4.5)) * r, 12); g.rambut(tt, 0); kam(c, t, d, a_, tj, dor, .003)
    return u
def s06a(): return s06_(38, 0, (.30, 4.10, 1.30), (1.42, 5.56, .78), (.05, .08, 0))
def s06b(): return s06_(44, 1.6, (.62, 4.15, 1.34), (1.55, 5.58, .78), (.04, .07, 0))
def _dekat(sh, lens, A, B_, t1, mul=None, terang=7):
    S, v, a, k, kd_, c = berdua(lens, 'n2 n1' if A[1] > 7.6 else '', hp_=False); g = ngesot(); isi((A[0] - .9, A[1] - 1.5, 2.1), (A[0], A[1] - .2, .7), terang, BM, .6); isi((.9, A[1] + 1.4, 2.0), (A[0], A[1], .9), terang * .6, BU, .5)
    def u(t, d): pose2(v, a, k, kd_, t + t1, (B_[0], B_[1], .8), 1, .2); v.rambut(t, 0); a.rambut(t, 0); berlutut(g, t + t1, A, B_, laju=.24, bungkuk=12, langkah=17); g.rambut(t, 0); kam(c, t, d, (-3.24, 4.98, 1.52), (A[0] - .25, A[1] - .24 * (t1 + .6) - .06, .80), (.04, .03, 0), .004)
    return u
def s07a(): return _dekat('s07a', 31, (1.25, 7.55), (1.1, 2), 0)
def s07b(): return _dekat('s07b', 33, (.70, 6.95), (.5, 2), 1.3)
def s07c(): return _dekat('s07c', 34, (-.05, 7.0), (-.3, 2), 2.2, terang=8)
def s07d(): return _dekat('s07d', 34, (-.72, 6.40), (-.9, 2), 3.1, terang=8)
# ---------- s08-s12 Suster Ratna
def s08a():
    S, r, m, c = di_meja(46); isi((-1.5, 3.0, 1.5), (-2.36, 1.4, 1.3), 2.6, PG, .4)
    def u(t, d):
        naik(r, t, m, 'peluk', tangan=None); tatap(r, (-.5, 6.3, .8), 1, badan=.25); upd(); q = ease(t / .3); w = sin(t * 8) * (t < 1.8); p = titik(r, 'upperarm_r', False) + arah(r, (-.25 + .05 * w, -.27, .16)); tgn(r, 'r', r.lutut_['r'].lerp(p, q), arah(r, (.12 * w, -.3, 1)), arah(r, (.1, -1, -.1)), siku=arah(r, (-.8, .2, -.7))); tgn(r, 'l', r.lutut_['l'] + arah(r, (.02, -.05, .045)), arah(r, (-.5, -.7, -.3)), arah(r, (0, .5, -1)), siku=arah(r, (1, .1, -.3))); ucap_tokoh(r, 'SUSTER RATNA', 's08a', t, takut=.40, marah=.25); r.rambut(t, 0); kam(c, t, d, (-1.12, 2.98, 1.52), (-2.33, 1.42, 1.20), (-.04, -.08, 0), .004)
    return u
RX, RY = -2.15, 2.06
def s09a():
    S = Bangsal(0, bulan=BL_); S.nyala(0); kosongkan(S); r = ratna(); isi((-1.2, 3.1, .8), (RX, RY, .1), 4.5, BM, .4); isi((-2.9, 2.9, .6), (RX, RY, .1), 1.8, PG, .3); c = Cam(40); m = min(.75, W('s09a', 'meja', 1.1))
    def u(t, d):
        siap(r, .5, RX, RY, pi); z0 = r.r.location.z; a = ease((t - m + .15) / .45); b = ease((t - m - .25) / .45); W = _baca_W(r)
        for q, s, u_ in (('l', 1, a), ('r', -1, b)): W['thigh_' + q] = _QX(-26 * (1 - u_)) @ W['thigh_' + q]; W['calf_' + q] = _QX(20 * (1 - u_)) @ W['calf_' + q]; W['foot_' + q] = _QX(14 * (1 - u_)) @ W['foot_' + q]
        _tulis_W(r, W); r.r.location.z = z0 + .13 * (1 - b); upd(); r.rambut(0, 0); kam(c, t, d, (-1.52, 3.18, .24), (RX, RY + .02, .20), (-.05, -.12, 0), .003)
    return u
def s09b():
    S = Bangsal(0, bulan=BL_); S.nyala(0); kosongkan(S); r = ratna(); isi((-1.1, 3.3, 1.9), (RX, RY, 1.4), 5.5, BM, .5); isi((-2.9, 3.2, 1.5), (RX, RY, 1.4), 2.2, PG, .35); c = Cam(56)
    def u(t, d): siap(r, t, RX, RY, pi, ); w = .35 * sin(t * 21) + .2 * sin(t * 33); tatap(r, (-2.85, 5.5, 1.1), ease(t / .6), badan=.15); q = ease((t - .6) / .8); r.ekspresi(senyum=.75 * q + .05 * w, sedih=.28 * q, takut=.2, kedip=kd(t + .4)); r.rambut(t, 0); h = kepala_(r, 0); kam(c, t, d, (-1.28, 3.16, 1.48), (h.x, h.y, h.z - .05), (-.05, -.06, 0), .004)
    return u
def s10a():
    S, v, a, k, kd_, c = berdua(44); isi((-1.5, 4.4, 1.7), (-2.8, 5.5, 1.1), 3.0, PG, .4)
    def u(t, d):
        pose2(v, a, k, kd_, t, (-2.15, 2.3, 1.2), 1, .5, peluk=False, ken=(-2.1, 2.3, 1.2)); q = ease(t / .35); p = titik(v, 'upperarm_r', False) + V((.16, -.42, .02 + .015 * sin(t * 9))) * (.55 + .45 * q); tgn(v, 'r', p, (.25, -1, .12), (-.1, -.1, -1), siku=(.4, .2, -.9)); tgn(v, 'l', v.lutut_['l'] + V((.02, 0, .05)), (1, -.2, -.3), (0, 0, -1), siku=(-.2, .6, -.6)); ucap_tokoh(v, 'VINA', 's10a', t, takut=.75, kaget=.45); v.rambut(t, .1); a.ekspresi(takut=.5, kedip=kd(t)); a.rambut(t, 0); kam(c, t, d, (-1.28, 4.12, 1.34), (-2.72, 5.34, 1.06), (-.07, .06, 0), .006)
    return u
RT = (.05, 3.9)
def _tengah(lens, **kw): S = Bangsal(0, bulan=BL_ * 1.1, **kw); S.nyala(0); kosongkan(S); r = ratna(); isi((1.2, 2.6, 2.3), (RT[0], RT[1], .9), 8, BM, .6); return S, r, Cam(lens)
def s11a():
    S, r, c = _tengah(30)
    def u(t, d): siap(r, t, *RT, pi, 'gemetar' if 0 else 'biasa'); b = .8 * sin(t * 17); r.putar('spine_02', 0, 0, b * .5); tatap(r, (.1, 9, .4), 1, badan=.1); r.ekspresi(takut=.5, kedip=kd(t)); r.rambut(t, 0); kam(c, t, d, (-1.55, 7.1, 1.15), (.08, 3.8, .82), (.12, -.25, 0), .005)
    return u
def s11b():
    S, r, c = _tengah(31); g = ngesot(); isi((-.9, 6.8, 1.6), (.15, 7.0, .1), 6, BM, .6)
    def u(t, d): siap(r, t + 2, *RT, pi); tatap(r, (.1, 7, .2), 1, badan=.1); r.rambut(t, 0); merayap(g, t, (.10, 8.7), (.12, 2), T=.72, L=.50, rendah=.45); g.rambut(t, .1); kam(c, t, d, (-.85, 2.15, 1.62), (.22, 6.0, .48), (.05, .15, 0), .005)
    return u
def s12a():
    S, r, c = _tengah(33); m = max(.15, W('s12a', 'jatuh', .5) - .25); isi((-.8, 5.6, .9), (RT[0], RT[1] + .3, .3), 4, BM, .5)
    def u(t, d): ambruk(r, t, *RT, pi, m); r.r.location.z += .065 * ease((t - m) / .35); upd(); lo = min(titik(r, b + x, False).z - h for b, h in (('ball_', .045), ('foot_', .075), ('calf_', .065)) for x in 'lr'); r.r.location.z += max(0, -lo) * (t > m); upd(); r.ekspresi(takut=.7, kaget=.5 * (t < m + .5), kedip=ease((t - m - .9) / .4)); r.rambut(t, .1); kam(c, t, d, (-.80, 6.55, .30), (.02, 4.25, .52 - .18 * ease((t - m) / .7)), (.04, -.08, 0), .005)
    return u
GX, GY4 = .12, 5.05
def _rebah_ratna(r, t=0): rebah(r, t, RT[0], RT[1] - .25, 0 + .35); r.ekspresi(kedip=1); r.rambut(0, 0)
def _sosok4(lens, ratna_=True, **kw):
    S = Bangsal(0, bulan=BL_ * 1.1, meja=False, **kw); S.nyala(0); kosongkan(S); g = ngesot(); isi((-1.3, 7.0, 2.3), (GX, GY4, .9), 9, BM, .6); isi((1.5, 4.0, 2.2), (GX, GY4, 1.1), 7, BU, .5)
    if ratna_: r = ratna(); rebah(r, 0, .62, 3.75, .5); r.r.location.z += .055; upd(); r.ekspresi(kedip=1); r.rambut(0, 0)
    return S, g, Cam(lens)
def s12b():
    S, g, c = _sosok4(36)
    def u(t, d): bangkit(g, t, GX, GY4, pi * 1.05, klem((t - .35) / max(1.2, d - .9))); g.rambut(t, 0); kam(c, t, d, (-1.05, 7.35, 1.02), (GX + .08, GY4 - .1, .70 + .12 * ease(t / d)), (.08, -.12, 0), .004)
    return u
def _berdiri(lens, t1, a_, tj, dor, **kw):
    S, g, c = _sosok4(lens, **kw)
    def u(t, d): berdiri_miring(g, t + t1, (GX, GY4), pi * 1.05); g.rambut(t, .02); kam(c, t, d, a_, tj, dor, .004)
    return u
def s13a(): return _berdiri(40, 3.0, (-1.15, 8.45, 1.28), (GX + .02, GY4, .84), (.10, -.25, 0))
def s13b(): return _berdiri(40, 5.0, (-.70, 6.55, .30), (GX, GY4 + .02, .26), (.05, -.10, .0))
def s13c(): return _berdiri(48, 7.0, (-.92, 7.00, 1.36), (GX, GY4, 1.18), (.07, -.16, 0))
# ---------- s14-s15 di tepi kasur
def s14a():
    S, v, a, k, kd_, c = berdua(46)
    def u(t, d): pose2(v, a, k, kd_, t, (-.1, 5.1, 1.2), 1, .2, ken=(-.3, 5.2, 1.2)); v.ekspresi(takut=.8, kaget=.3, kedip=kd(t)); lirik(v, 0, -.0011 * ease((t - 1.3) / .3)); v.rambut(t, 0); a.ekspresi(takut=.6, kedip=kd(t + 1)); a.rambut(t, 0); kam(c, t, d, (-1.18, 4.50, 1.34), (-2.70, 5.56, 1.02), (-.07, .05, 0), .004)
    return u
def s14b():
    S, v, a, k, kd_, c = berdua(46)
    def u(t, d): pose2(v, a, k, kd_, t + 3, (-1.6, 5.3, .9), 1, .1); v.rambut(t, 0); a.rambut(t, 0); kam(c, t, d, (-.88, 6.30, 1.12), (-1.98, 5.58, .70), (-.14, -.06, 0), .003)
    return u
def _muka_tepi(lens, **kw):
    S, v, a, k, kd_, c = berdua(lens, hp_=False); pose2(v, a, k, kd_, 1); v.rambut(0, 0); a.rambut(0, 0); g = ngesot(tutup=False); isi((-2.35, 5.95, 1.35), (-2.05, 4.95, .80), 2.6, BM, .35); isi((-1.3, 5.75, 1.1), (-2.05, 4.95, .80), 1.3, PG, .3); asli_ = g.ekspresi; g.ekspresi = lambda **q: asli_(**{**q, 'kedip': 0}); return S, v, g, c
GE = (-2.02, 4.86)
def _di_tepi(g, t, q, ke=(-2.15, 5.55, .70), miring=0.):
    """Suster berdiri membungkuk di samping kasur: q 0 = masih di bawah tepi kasur, 1 = mukanya setinggi kasur."""
    berlutut(g, t, GE, tegak=1, bungkuk=14); g.r.rotation_euler.z = pi - .12; g.r.location.z += -.62 + .40 * q; upd(); tatap(g, ke, 1, badan=0, maks=50); W = _baca_W(g); W['head'] = _QY(miring + 1.5 * sin(t * .9)) @ W['head']; _tulis_W(g, W); upd()
def s14c():
    S, v, g, c = _muka_tepi(50); m = W('s14c', 'mukanya', .35)
    def u(t, d): q = ease((t - max(.05, m - .25)) / 1.25); _di_tepi(g, t, q, (-2.5, 5.6, .9), 6 * q); g.ekspresi(senyum=.10 + .15 * ease((t - 1.8) / .8), kaget=.15); g.rambut(0, 0); kam(c, t, d, (-2.42, 6.02, 1.10), (GE[0] - .02, GE[1] + .10, .80), (.02, -.10, -.03), .003)
    return u
def s15a():
    S, v, g, c = _muka_tepi(52)
    def u(t, d): _di_tepi(g, t + 4, 1.05, (-2.25, 5.50, .66), 16); ucap_tokoh(g, 'SUSTER NGESOT BISIK', 's15a', t, senyum=.18); lirik(g, .0008 * sin(t * 1.3), -.0008); g.rambut(0, 0); kam(c, t, d, (-2.10, 5.80, 1.06), (GE[0] - .01, GE[1] + .08, .80), (-.05, -.06, 0), .003)
    return u
def s15b():
    S, v, g, c = _muka_tepi(62)
    def u(t, d): q = ease(t / .6); _di_tepi(g, t + 7, 1.05, (-2.25 + .55 * q, 5.55, .66), 16 - 30 * q); ucap_tokoh(g, 'SUSTER NGESOT BISIK', 's15b', t, senyum=.22); lirik(g, -.0008 * q, -.0008); g.rambut(0, 0); h = kepala_(g, 0); kam(c, t, d, (-1.62, 5.70, .96), (GE[0], GE[1] + .08, .82), (-.03, -.05, 0), .003)
    return u
# ---------- s16-s17 jendela pecah
JX, JY = 3.6, 4.35
def jalan_masuk(S, k=1.0):
    """Cahaya lampu jalan dari jendela kanan yang tripleknya bolong: lubang terang, garis di lantai, pecahan kaca. nyala(q)."""
    m = mat('lubang_jalan', (1, .72, .40), .5, emit=(1, .70, .36), power=3.2, fog=False); g = random.Random(5); A = [(.0, 1.62)]; R = [(.17 + .15 * g.random()) for _ in range(11)]; P_ = [(3.548, JY + r * 1.0 * cos(a), 2.28 + r * 1.15 * sin(a)) for r, a in zip(R, np.linspace(0, 2 * pi, 12)[:-1])]; o = mesh('lubang', [(3.548, JY, 2.28)] + P_, [(0, i + 1, (i + 1) % 11 + 1) for i in range(11)], m); o['tempel'] = 1; l = light('SPOT', (3.50, JY, 2.30), 2600 * k, (1, .74, .44), .03, target=(-.9, 4.72, 0), gl=False); l.data.spot_size = math.radians(40); l.data.spot_blend = .25; B_ = []; d = (V((-.9, 4.72, 0)) - V((3.50, JY, 2.30))).normalized(); c = V((3.50, JY, 2.30)) + d * .26; lat = V((-d.y, d.x, 0)).normalized()
    for s in (-1, 1): q = box(tuple(c + lat * s * .215), (.40, .004, .60), mat('sekat', (0, 0, 0), 1), None, 0); q.rotation_euler = (0, 0, math.atan2(lat.y, lat.x)); q.visible_camera = False; q['tempel'] = 1; B_.append(q)
    K = Rakit(empty('beling')); mk = bahan('kaca', (.7, .8, .8), alpha=.5)
    for _ in range(26): x, y, a, r = 3.45 - g.random() ** 1.5 * 1.5, JY + g.uniform(-.7, .7), g.uniform(0, 6.28), g.uniform(.015, .05); K.m(mk, [(x + r * cos(a + b) * w, y + r * sin(a + b) * w, .003) for b, w in ((0, 1), (2.2, .6), (4.1, .8))], [[0, 1, 2]])
    bl = K.jadi('beling'); L2 = light('AREA', (2.9, JY, 2.1), 9 * k, (1, .74, .44), .5, target=(.3, 4.8, .2), gl=False); E = l.data.energy, L2.data.energy
    def nyala(q): l.data.energy = E[0] * q; L2.data.energy = E[1] * q; terang(m, 3.2 * q); o.hide_render = bool(not q > .01); [setattr(b, 'hide_render', bool(not q > .01)) for b in (bl if isinstance(bl, list) else [bl])]
    nyala(1); return nyala
def s16a():
    S, v, a, k, kd_, c = berdua(33, hp_=False); nl = jalan_masuk(S); gl = P.gelas(0, 0, 0, isi=None, gaya='bening') if 0 else P.gelas(0, 0, 0); g = ngesot(); berdiri_miring(g, 1, (-.75, 4.75), pi * .5); g.rambut(0, 0); isi((-2.0, 6.9, 2.0), (-2.9, 5.9, 1.1), 4, BM, .5); isi((-1.3, 5.9, 2.2), (-.75, 4.75, 1.1), 5, BM, .5); m0 = .55; m1 = W('s16a', 'jendela', 1.9) + .05; w_ = (-.75, 4.75, 1.2)
    def u(t, d):
        pose2(v, a, k, kd_, t, w_, 1); v.ekspresi(takut=.8); v.rambut(t, 0); tatap(a, (3.5, JY, 2.0), 1, badan=.3); upd(); b = titik(a, 'upperarm_l', False); q = ease(t / (m0 - .1)); r = ease((t - m0 + .1) / .22); p = b + V((.05, .10, .10)).lerp(V((-.16, .16, .30)), q).lerp(V((.42, -.05, .26)), r); tgn(a, 'l', p, (.5, -.1, .8) if r < .5 else (1, -.1, .1), (.3, -.9, 0), siku=(-.1, 1, -.2)); a.jari('l', 46 * (1 - r) + 8, 26 * (1 - r)); a.rambut(t, .1); A_ = b + V((.20, .0, .32)); f = klem((t - m0) / max(.35, m1 - m0)); B2 = V((3.50, JY, 2.28))
        x = (p + V((.03, -.035, .05)) if f <= 0 else A_.lerp(B2, f) + UP * .55 * sin(pi * f)); gl.e.location = tuple(x); gl.e.rotation_euler = (9 * f, 5 * f, 0); [setattr(o, 'hide_render', bool(f >= 1)) for o in gl.e.children_recursive if o.type == 'MESH']; nl(1 if f >= 1 else 0); kam(c, t, d, (-1.05, 7.35, 1.52), (-2.72, 5.86, 1.04), (.03, -.05, 0), .004)
    return u
def s16b():
    S = Bangsal(0, bulan=BL_ * .8, meja=False); S.nyala(0); kosongkan(S); nl = jalan_masuk(S, 1.25); m = .12; c = Cam(27)
    def u(t, d): w = t - m; nl(0 if w < 0 else .6 + .4 * ease(w / .3)); kam(c, t, d, (-2.0, 1.35, 1.95), (1.75, 4.95, .88), (.08, .22, -.04), .004)
    return u
def s17_(lens, t1, a_, tj, dor, k_=1):
    S = Bangsal(0, bulan=BL_, meja=False); S.nyala(0); kosongkan(S); jalan_masuk(S, 1.1); g = ngesot(); isi((-.9, 6.6, .9), (.2, 5.9, .15), 4, BM, .4); c = Cam(lens)
    def u(t, d): sikap(g, 'mundur', t + t1, dari=(.10, 5.12), ke=(.18, 9), detik=3.9 / .34, berhenti=False, tangan=False, kuat=.3); gemetar_kaki(g, t, .8); g.rambut(t, 0); dy = .34 * t * .75; kam(c, t, d, (a_[0], a_[1] + dy, a_[2]), (tj[0], tj[1] + dy, tj[2]), dor, .003)
    return u
def s17a(): return s17_(42, 0, (-1.02, 4.62, .30), (.08, 5.25, .17), (.02, .02, 0))
def s17b(): return s17_(31, 2.2, (-.95, 3.9, .62), (.12, 5.9, .78), (.06, .10, 0))
# ---------- s18-s19
def _pegang(lens, t1, sh, a_, tj, dor):
    S, v, a, k, kd_, c = berdua(lens, bulan=BL_ * .9); isi((-.9, 5.3, 1.0), (-2.8, 5.7, 1.0), 4.0, (1, .74, .44), .5)
    def u(t, d):
        pose2(v, a, k, kd_, t + t1, peluk=False); upd(); tatap(v, tuple(kepala_(a)), 1, badan=.3); tatap(a, tuple(kepala_(v)), .75, badan=.1); p = titik(a, 'upperarm_r', False).lerp(titik(v, 'upperarm_l', False), .42) + V((.27, 0, -.13 + .006 * sin(t * 3))); tgn(v, 'l', p, (.35, .8, .1), (0, .1, -1), siku=(.2, -.2, -.9)); tgn(a, 'r', p + V((.015, .03, -.045)), (.5, -.85, .05), (0, 0, 1), siku=(.1, .2, -1)); tgn(a, 'l', p + V((.01, .055, .045)), (.35, -.9, -.05), (0, 0, -1), siku=(.2, 1, -.3)); [n.jari(q, 30, 20) for n, q in ((v, 'l'), (a, 'r'), (a, 'l'))]; tgn(v, 'r', v.lutut_['r'] + V((.03, 0, .05)), (1, .2, -.3), (0, 0, -1), siku=(.1, -1, -.4)); ucap_tokoh(a, 'NENEK', sh, t, marah=.16, takut=.18); a.rambut(t, 0); v.ekspresi(takut=.45, sedih=.3, kedip=kd(t)); v.rambut(t, 0); kam(c, t, d, a_, tj, dor, .003)
    return u
def s18a(): return _pegang(44, 0, 's18a', (-1.30, 6.20, 1.62), (-2.86, 5.68, 1.06), (-.06, -.03, 0))
def s18b(): return _pegang(56, 2.5, 's18b', (-1.72, 5.98, 1.50), (-3.02, 5.82, 1.12), (-.05, -.03, 0))
def _ke_genset(t0):
    L = Lorong(0, bulan=1.6); isi((-.3, 22.6, 2.0), (1.33, 24.2, 1.1), 11, BM, .6); isi((-.9, 20.6, 2.3), (.4, 22.5, 0), 5, BM, .7); c = Cam(33)
    def u(t, d): L.nyala(0); L.tanda(.55); kam(c, t + t0, 4.4, (-.98, 18.9, 1.42), (1.30, 24.2, 1.06), (.16, .75, 0), .003)
    return u
def s19a(): return _ke_genset(0)
def s19b(): return _ke_genset(DUR('s19a', 1.9))
def s19c():
    S, v, a, k, kd_, c = berdua(34, bulan=BL_ * .9); jalan_masuk(S, 1.1); [n.ekspresi(takut=.4, kedip=0) for n in (v, a)]
    def u(t, d): pose2(v, a, k, kd_, t, (-.4, 7.5, .6), 1, ken=(-.5, 7.0, .7)); v.ekspresi(takut=.6, kedip=kd(t)); v.rambut(t, 0); a.ekspresi(takut=.4, kedip=kd(t)); a.rambut(t, 0); kam(c, t, d, (-.02, 3.35, 1.66), (-2.35, 5.52, .72), (-.14, .12, 0), .004)
    return u
# ---------- sampul
def tegak_miring(g, t, x, y, rz, k=1.0):
    siap(g, t, x, y, rz); W_ = _baca_W(g)
    for b, a in (('spine_01', 6), ('spine_02', 11), ('spine_03', 15), ('neck_01', 19), ('head', 26), *((f'{b}_{q}', 15) for b in ('clavicle', 'upperarm', 'lowerarm', 'hand') for q in 'lr')): W_[b] = _QY(a * k) @ W_[b]
    W_['thigh_l'] = _QX(-12) @ W_['thigh_l']; W_['calf_l'] = _QX(20) @ W_['calf_l']; _tulis_W(g, W_); upd()
def s90c():
    S, v, a, k, kd_, c = berdua(32, bulan=2.1, hp_=True); g = ngesot(); isi((-.9, 3.5, 2.1), (-1.72, 6.5, 1.1), 14, BM, .6); isi((.2, 5.2, 2.2), (-1.7, 6.5, 1.2), 7, BU, .5); isi((-2.2, 4.0, 1.9), (-2.8, 5.5, 1.1), 2.5, PG, .4)
    def u(t, d): pose2(v, a, k, kd_, 1, (-1.72, 6.5, 1.3), .8, .1, ken=(-1.72, 6.5, 1.3)); v.ekspresi(takut=.9, kaget=.5, kedip=0); v.rambut(0, 0); a.ekspresi(takut=.8, kaget=.3); a.rambut(0, 0); tegak_miring(g, 1.0, -1.20, 6.22, -.45); g.rambut(0, 0); c.at((.95, 3.25, 1.40), (-1.98, 5.92, 1.12))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
