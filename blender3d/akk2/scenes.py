"""Angkat Kakimu Part 2. Memakai akk1. Baru di sini: jari yang mengukur telapak kaki (s13-s17, fungsi _ukur), bekas lima jari (bekas_jari), dan lilitan selimut (Lilit)."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); _B = os.path.dirname(_D)
import importlib.util as _iu
def _muat_(nm, f):
    if nm not in sys.modules: q = _iu.spec_from_file_location(nm, f); m = _iu.module_from_spec(q); sys.modules[nm] = m; q.loader.exec_module(m)
    return sys.modules[nm]
S1 = _muat_('akk1_s', _B + '/akk1/scenes.py'); from akk1_s import *; from dasar_akk import *; import dasar_akk as DS; from akk1_s import _takut, _jaga, _gelap_kolong; from dasar_akk import _baca_W, _tulis_W, _letak_W, _QX, _QY, _QZ, _sela
muat(_D); DUR = rencana('akk2')
SB_ = (-1.80, 4.98); RJ, BY = 2.545, 8.4      # ranjang Pak Tono sekarang (kanan, ujung)
# ---------- s01, s03 Pak Tono di ranjang
def _angkat(S, n, t, naik_, lemas=1.0):
    """Pak Tono telentang setinggi naik_ di atas kasur, dua betisnya terkulai."""
    k = S.ranjang['n2']; baring(n, t, k, 0, 0, naik_); W = _baca_W(n); P_ = W['pelvis'].copy(); I_ = P_.inverted(); q_ = klem(naik_ / .16) * lemas
    for q, s in (('l', 1), ('r', -1)): a = 34 * q_ + 3 * sin(t * 3 + s) * q_; W['thigh_' + q] = P_ @ _QX(-10 * q_) @ I_ @ W['thigh_' + q]; W['calf_' + q] = P_ @ _QX(a) @ I_ @ W['calf_' + q]; W['foot_' + q] = P_ @ _QX(a + 26 * q_) @ I_ @ W['foot_' + q]
    _tulis_W(n, W); upd()
def _rs(lens, perawat=True):
    S = Bangsal(1, meja=False); S.kursi['n2'].taruh(2.9, 6.9, 0, -90); n = tono(); A, B_ = (suster3(), suster2()) if perawat else (None, None); isi((.9, 9.6, 2.3), (RJ, BY, .9), 11, NE, .7); return S, n, A, B_, Cam(lens)
def _gotong(S, n, A, B_, t, z0, z1, d):
    q = ease(t / d); z = z0 + (z1 - z0) * q; _angkat(S, n, t, z); n.kepala(z=10, x=4); n.ekspresi(sedih=.45, takut=.3, kedip=kd(t)); n.rambut(t, 0); H = titik(n, 'spine_03', False); T_ = titik(n, 'calf_l', False)
    for p, x, a, b in ((A, 3.02, H.x + .10, H.x - .16), (B_, 2.12, T_.x + .26, T_.x + .03)):
        sikap(p, 'membungkuk', t, di=(x, 7.72), rz=pi, kuat=.60 + .22 * q); tatap(p, (x, 8.4, .75 + z), 1, badan=.1); upd()
        for k_, s, xx in (('l', -1, min(a, b)), ('r', 1, max(a, b))): zz = titik(n, 'pelvis', False).z - .165 + (.01 if p is A else .0); tgn(p, k_, (xx, 8.19, zz), (0, 1, .05), (0, .1, 1), siku=(-s * .5 * -1, -.6, -.7)); p.jari(k_, 14, 8)
        p.ekspresi(kedip=kd(t + x)); p.rambut(t, 0)
def s01a():
    S, n, A, B_, c = _rs(38)
    def u(t, d): _gotong(S, n, A, B_, t, .34, .17, d + .3); kam(c, t, d, (1.10, 9.95, 1.66), (2.72, 8.15, .98), (.05, -.10, 0), .005)
    return u
def s01b():
    S, n, A, B_, c = _rs(44)
    def u(t, d): _gotong(S, n, A, B_, t, .17, .02, d * .8); kam(c, t, d, (.98, 9.35, 1.22), (2.10, 8.28, .84), (.10, -.06, -.04), .004)
    return u
# ---------- s02 kolong
def _peluk(lens, terang=1, sdl=(SX, SY), **kw):
    S = Bangsal(terang, meja=False, **kw); n = vina(sandal=False); sd = sandal_(n); [setattr(o, 'hide_render', False) for q in 'lr' for o in sd[q].children]; taruh_sandal(sd, *sdl, pi); isi((-1.0, 5.6, 1.9), (VX, 4.5, 1.0), 7, NE, .5) if terang else isi((-1.1, 5.5, 1.9), (VX, 4.5, 1.05), 6.5, BM, .5); return S, n, S.kursi['k1'], Cam(lens)
def s02a():
    S, n, k, c = _peluk(54)
    def u(t, d): naik(n, t, k); q = ease((t - .1) / .5); tatap(n, (-2.1, 5.9, .25), q, badan=.2); lirik(n, 0, -.0008 * q); n.ekspresi(takut=.4, sedih=.25, kedip=kd(t)); n.rambut(t, 0); h = kepala_(n, 0); kam(c, t, d, (-1.10, 5.75, 1.22), (-2.26, h.y, h.z - .06), (-.05, -.06, 0), .003)
    return u
def s02b():
    S, n, k, c = _peluk(36); _gelap_kolong(-2.545 + .0, 5.7)
    def u(t, d): naik(n, t + 2, k); tatap(n, (-2.1, 5.9, .25), 1, badan=.2); lirik(n, 0, -.0008); n.ekspresi(takut=.4, sedih=.2, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-.55, 5.30, .95), (-2.20, 4.74, .62), (-.12, .0, -.08), .004)
    return u
def s02c():
    S, n, k, c = _peluk(40); naik(n, 0, k); n.rambut(0, 0); m = mat('kolong_gelap', (.004, .005, .007), .95); [o.__setitem__('tempel', 1) for o in balok_([(-3.50, 5.7, .22, .02, .95, .40), (-2.6, 6.16, .22, 1.9, .02, .40), (-2.5, 5.7, .405, 1.96, .93, .01)], m, 'kolong')]
    def u(t, d): kam(c, t, d, (-1.75, 4.62, .62), (-2.35, 5.60, .24), (-.06, .22, -.14), .004)
    return u
def _dokter(lens):
    S, n, _, _, c = _rs(lens, False); k = dokter(); return S, n, k, c
def _periksa(S, n, k, t, ketuk, geleng):
    _angkat(S, n, 0, 0, 0); n.kepala(z=16, x=8); n.ekspresi(sedih=.4, kedip=kd(t + 1)); n.rambut(0, 0); L = titik(n, 'calf_r' if titik(n, 'calf_r', False).y < titik(n, 'calf_l', False).y else 'calf_l', False); sikap(k, 'membungkuk', t, di=(L.x + .04, 7.72), rz=pi, kuat=.66 - .24 * geleng); tatap(k, (L.x, 8.3, .7) if geleng < .5 else (L.x + .5 * sin(t * 6.2) * geleng, 8.9, 1.15), 1, badan=.1); upd()
    for q, s, x in (('r', 1, .10), ('l', -1, -.11)): w = .035 * max(0, sin(t * 8)) * ketuk * (q == 'r'); tgn(k, q, (L.x + x, 8.19, L.z + .085 + w + .10 * geleng * 0), (-.25 * s, 1, -.25), (0, -.1, -1), siku=(s * .8, -.4, .2)); k.jari(q, 22, 14)
    k.ekspresi(sedih=.25 * geleng, kedip=kd(t)); k.rambut(t, 0)
def s03a():
    S, n, k, c = _dokter(34)
    def u(t, d): _periksa(S, n, k, t, 1, 0); kam(c, t, d, (.80, 9.85, 1.66), (2.50, 8.10, .94), (.06, -.10, 0), .004)
    return u
def s03b():
    S, n, k, c = _dokter(42)
    def u(t, d): g = ease((t - .9) / .6); _periksa(S, n, k, t + 1.5, 1 - g, g); kam(c, t, d, (1.05, 9.55, 1.42), (2.02, 7.95, 1.06), (.02, -.10, 0), .004)
    return u
# ---------- s04-s06 Nenek
def _sisi(lens, tegak=26, terang=1):
    S = Bangsal(terang, meja=False); v = vina(); a, r = nenek_baring(S, geser=.10, tegak=tegak); isi((-1.5, 6.6, 2.1), (-2.8, 5.4, .9), 8, NE, .6); return S, S.kursi['k1'], v, a, r, Cam(lens), tegak
def s04a():
    S, k, v, a, r, c, g = _sisi(38)
    def u(t, d): nenek_(a, r, t, .10, g); a.ekspresi(kedip=1); a.kepala(z=14); a.rambut(t, 0); duduk_t(v, t, k); q = ease((t - 1.0) / .9); v.kepala(z=-22 + 44 * (1 - q) * 1, x=8); v.rambut(t, 0); kam(c, t, d, (-1.55, 3.42, 1.62), (-2.50, 5.50, .78), (-.06, .16, -.03), .004)
    return u
def s04b():
    S, k, v, a, r, c, g = _sisi(46)
    def u(t, d): nenek_(a, r, t, .10, g); a.ekspresi(kedip=1); a.rambut(t, 0); duduk_t(v, t, k); v.rambut(t, 0); kam(c, t, d, (-.78, 6.42, 1.16), (-1.98, 5.72, .67), (-.14, -.08, -.03), .004)
    return u
def _tanya(v, t):
    sikap(v, 'membungkuk', t, di=(-2.68, 4.95), rz=pi + .22, kuat=.62); upd()
    for q, s in (('l', 1), ('r', -1)): tgn(v, q, (-2.68 - s * .16 + (.0), 5.30, .665), (-.1 * s * -1, 1, -.1), (0, 0, -1), siku=(-s * .8, -.5, .1)); v.jari(q, 12, 8)
def s05a():
    S, k, v, a, r, c, g = _sisi(42); k.taruh(-1.7, 4.3, 0, 150)
    def u(t, d): nenek_(a, r, t, .10, g); q = ease((t - .15) / .5); a.kepala(z=34 * q, x=4); a.ekspresi(kedip=max(1 - q, kd(t))); a.rambut(t, 0); _tanya(v, t); tatap(v, tuple(kepala_(a)), 1, badan=.1); ucap_tokoh(v, 'VINA', 's05a', t, sedih=.25, takut=.2); v.rambut(t, 0); kam(c, t, d, (-1.18, 6.45, 1.72), (-2.86, 5.52, 1.04), (-.09, -.06, 0), .003)
    return u
def s05b():
    S, k, v, a, r, c, g = _sisi(58); k.taruh(-1.7, 4.3, 0, 150)
    def u(t, d): nenek_(a, r, t, .10, g); a.kepala(z=34, x=4); a.rambut(t, 0); _tanya(v, t); tatap(v, tuple(kepala_(a)), 1, badan=.1); ucap_tokoh(v, 'VINA', 's05b', t, sedih=.2, takut=.35); v.rambut(t, 0); h = kepala_(v, 0); kam(c, t, d, (-2.42, 6.90, 1.36), (h.x, h.y, h.z - .03), (-.02, -.10, 0), .003)
    return u
def s06a():
    S, k, v, a, r, c, g = _sisi(58); isi((-2.3, 6.3, 1.9), (-3.0, 5.6, 1.0), 2.5, NE, .4)
    def u(t, d): nenek_(a, r, t, .10, g); q = ease((t - .7) / .8); a.kepala(z=26 * (1 - q), x=4 - 10 * q); lirik(a, 0, .0009 * q); ucap_tokoh(a, 'NENEK', 's06a', t, sedih=.35, takut=.35); a.rambut(t, 0); h = kepala_(a, 0); kam(c, t, d, (-2.10, 6.62, 1.42), (h.x + .05, h.y - .02, h.z - .03), (-.05, -.06, 0), .003)
    return u
def s06b():
    S, k, v, a, r, c, g = _sisi(64); isi((-2.3, 6.3, 1.9), (-3.0, 5.6, 1.0), 2.5, NE, .4)
    def u(t, d): nenek_(a, r, t, .10, g); a.kepala(z=3 * sin(t * .7), x=-7); lirik(a, 0, .0010); ucap_tokoh(a, 'NENEK', 's06b', t, sedih=.4, takut=.45); a.rambut(t, 0); h = kepala_(a, 0); kam(c, t, d, (-2.32, 6.28, 1.46), (h.x + .03, h.y, h.z - .02), (-.05, -.05, 0), .003)
    return u
# ---------- s07-s09 Suster Ratna dan bangsal lama
def s07a():
    S, r, k, c = _jaga(28); v = vina()
    def u(t, d): S.nyala([kelip(t, 3), 1, 1, 1]); naik(r, t, k, 'sila'); tatap(r, (-1.9, 2.9, 1.4), 1, badan=.15); r.ekspresi(kedip=kd(t)); r.rambut(t, 0); sikap(v, 'jalan', t + .2, dari=(-1.72, 4.1), ke=(-1.82, 2.55), detik=1.9); v.rambut(t, .1); kam(c, t, d, (.95, 4.55, 1.52), (-1.72, 1.85, .78), (-.10, -.12, 0), .005)
    return u
def s07b():
    S, r, k, c = _jaga(44); v = vina(); isi((-.7, 1.0, 2.0), (-1.9, 2.6, 1.2), 7, NE, .5)
    def u(t, d): naik(r, t, k, 'sila'); tatap(r, (-1.9, 2.9, 1.4), 1, badan=.15); r.rambut(t, 0); siap(v, t, -1.84, 2.52, .30); tatap(v, tuple(kepala_(r)), 1, badan=.1); v.ekspresi(takut=.3, sedih=.25, kedip=kd(t)); v.rambut(t, 0); kam(c, t, d, (-.86, .42, 1.42), (-1.78, 2.40, 1.13), (-.05, .08, 0), .004)
    return u
def s08a():
    S, r, k, c = _jaga(50); v = vina(); isi((-.5, 2.6, 2.0), (-1.45, 1.2, 1.0), 7, NE, .5)
    def u(t, d): naik(r, t, k, 'sila'); tatap(r, (-1.95, 2.9, 1.4), 1, badan=.2); ucap_tokoh(r, 'SUSTER RATNA', 's08a', t, sedih=.35); r.rambut(t, 0); siap(v, t * .6, -2.02, 2.62, -.25); v.kepala(x=5); v.rambut(t, 0); kam(c, t, d, (-1.98, 3.60, 1.46), (-1.52, 1.22, .98), (.05, -.12, 0), .003)
    return u
def s08b():
    L = Lorong([0, 0, 0, 0, 1, 1, .8, 1, 1], tanpa=('depan',), isi_=False); isi((-.3, 20.5, 1.7), (-1.3, 21.5, 1.05), 15, NE, .35); c = Cam(36)
    def u(t, d): L.nyala([0, 0, 0, 0, 0, 1, kelip(t, 2, .8), kelip(t, 3), 1]); kam(c, t, d, (.72, 20.82, 1.42), (-1.30, 21.55, 1.22), (-.28, .10, -.05), .004)
    return u
def s08c():
    S, r, k, c = _jaga(62); isi((-.5, 2.6, 2.0), (-1.45, 1.2, 1.0), 7, NE, .5)
    def u(t, d): naik(r, t + 3, k, 'sila'); q = ease((t - 1.2) / .7); tatap(r, (-1.95, 2.9, 1.4 - .6 * q), 1, badan=.2); ucap_tokoh(r, 'SUSTER RATNA', 's08c', t, sedih=.5); r.rambut(t, 0); h = kepala_(r, 0); kam(c, t, d, (-.95, 3.02, 1.30), (h.x, h.y, h.z - .05), (-.04, -.10, 0), .003)
    return u
def s09a():
    L = Lorong(1, tanpa=()); c = Cam(30)
    def u(t, d): L.nyala([1, 1, 1, kelip(t, 4), 1, 1, kelip(t * 1.2, 7), 1, 1]); kam(c, t, d, (.05, 2.6, .22), (.22, 14, .55), (.10, .9, 0), .004)
    return u
def s09b():
    L = Lorong(1, tanpa=()); isi((.2, 19.6, 2.2), (-.5, 21, .2), 5, NE, .6); c = Cam(32)
    def u(t, d): L.nyala([1, 1, 1, 1, 1, 1, kelip(t, 5), 1, 1]); kam(c, t, d, (.62, 17.2, .62), (-.66, 21.6, .66), (-.10, .8, -.02), .004)
    return u
# ---------- s10-s12 berjaga, tertidur
class Lilit:
    """Selimut yang dililitkan ke dua betis terlipat. di(n, q) q 0..1 = panjang yang sudah melilit; ujung() = titik ujung bebas."""
    def __init__(s, warna=(.20, .27, .245), warna2=(.32, .36, .33), putaran=2.35, N=120, M=12):
        s.N, s.M, s.pt = N, M, putaran; s.o = mesh('lilit', np.zeros((N * M, 3)), [(i * M + j, i * M + j + 1, (i + 1) * M + j + 1, (i + 1) * M + j) for i in range(N - 1) for j in range(M - 1)], bahan('kain', warna), None); s.o['tempel'] = 1; w = s.o.modifiers.new('t', 'SOLIDIFY'); w.thickness = .007; w.offset = 1
    def di(s, n, q, tarik=None):
        a = (n.mata_kaki['l'] + n.mata_kaki['r']) / 2 + UP * .05; b = (n.lutut_['l'] + n.lutut_['r']) / 2 - UP * .05; ax = (b - a).normalized(); X = arah(n, (1, 0, 0)); Y = ax.cross(X).normalized(); V_ = []; rx = (n.lutut_['l'] - n.lutut_['r']).length / 2 + .085; lb = .26 * (b - a).length; E = None
        for i in range(s.N):
            f = i / (s.N - 1); g = min(f, q); th = -pi * .5 + 2 * pi * s.pt * g; h = .24 + .50 * g; c_ = a.lerp(b, h); r = 1 + .035 * g * s.pt + .03 * sin(th * 3 + 1); p = c_ + X * (rx * r * cos(th)) + Y * (.082 * r * sin(th)); lebih = max(0, f - q)
            if lebih > 0 and tarik is not None: E0 = E; w = lebih / max(1e-6, 1 - q); p = E0.lerp(tarik, min(1, w * 1.0)) - UP * .10 * sin(pi * min(1, w))
            else: E = p
            k = 1 if lebih == 0 else 1 - .55 * min(1, lebih / max(1e-6, 1 - q)); [V_.append(tuple(p + ax * ((j / (s.M - 1) - .5) * 2 * lb * k) + (p - c_).normalized() * .006 * sin(j * 1.9 + th * 2))) for j in range(s.M)]
        tulis(s.o, np.array(V_)); return E
def s10a():
    S, n, k, c = _peluk(42, lepas='k1'); sl = Lilit()
    def u(t, d): naik(n, t, k, tangan=None); h = arah(n, (-.30, -.34, .10)) + titik(n, 'spine_03', False); E = sl.di(n, .12 + .25 * ease(t / d), h); tgn(n, 'r', h + UP * .02, arah(n, (.7, -.5, -.3)), arah(n, (0, .3, -1)), siku=arah(n, (-.9, .2, -.4))); n.jari('r', 56, 34); p = E.lerp(n.lutut_['l'], .5); tgn(n, 'l', n.lutut_['l'] + arah(n, (.03, -.045, -.10)), arah(n, (-.8, -.2, -.6)), arah(n, (-.2, 1, 0)), siku=arah(n, (.9, .1, -.5))); tatap(n, tuple(n.lutut_['r']), .8, badan=.1); n.ekspresi(takut=.3, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-1.00, 6.00, 1.30), (-2.26, 4.62, .84), (-.05, -.06, 0), .004)
    return u
def s10b():
    S, n, k, c = _peluk(44, lepas='k1'); sl = Lilit()
    def u(t, d):
        naik(n, t + 1.9, k, tangan=None); q = .37 + .63 * ease((t - .1) / 1.9); th = -pi * .5 + 2 * pi * 2.35 * q; m = (n.lutut_['l'] + n.lutut_['r']) / 2; h = m + arah(n, (.26 * cos(th), -.14 - .05 * sin(th), -.06 + .05 * sin(th))); sl.di(n, q, h)
        for q_, s in (('l', 1), ('r', -1)): w = h if (cos(th) * s > 0) else n.lutut_[q_] + arah(n, (.02 * s, -.05, -.07)); tgn(n, q_, w, arah(n, (-.8 * s, -.3, -.4)), arah(n, (-.2 * s, 1, -.1)), siku=arah(n, (.9 * s, .1, -.5))); n.jari(q_, 42, 26)
        n.kepala(x=18); n.ekspresi(takut=.3, marah=.12, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-1.28, 5.90, .98), (-2.27, 4.66, .74), (-.06, -.05, -.02), .004)
    return u
def gundukan(p=(-2.22, 5.02)):
    """Selimut yang merosot: menumpuk di lantai depan kursi dan masih tersangkut di tepi dudukan."""
    U, V_ = 46, 40; X = np.linspace(-.30, .30, U); Y = np.linspace(0, 1, V_); A, C = np.meshgrid(X, Y, indexing='ij'); y = np.where(C < .30, -.14 + C / .30 * .30, .16 + (C - .30) * .42); z = np.where(C < .28, .492, np.where(C < .62, .492 - ease_np((C - .28) / .34) * .455, .037 + .028 * np.sin((C - .62) * 26) ** 2)); z += .014 * np.sin(A * 34 + C * 9) * np.clip((C - .2) * 3, 0, 1) + .010 * np.sin(C * 40 + A * 11) * np.clip((C - .6) * 4, 0, 1); z = np.maximum(z, .012); A2 = A * (1 + .28 * np.clip(C - .55, 0, 1)) + .03 * np.sin(C * 12); P_ = np.stack([VX + A2 + .06, 4.66 + y, z], -1).reshape(-1, 3); o = mesh('gundukan', P_, [(i * V_ + j, (i + 1) * V_ + j, (i + 1) * V_ + j + 1, i * V_ + j + 1) for i in range(U - 1) for j in range(V_ - 1)], bahan('kain', (.20, .27, .245), ('kotak', (.32, .36, .33), .11)), None); o['tempel'] = 1; q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .009; return o
def ease_np(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def _tidur(n, t, k, u=0, tarik=0, mata=1.0):
    terjulur(n, t, k, 'l', u); tangan_lemas(n); n.kepala(z=-16 + 1.5 * sin(t * 1.1), x=20 + 2 * sin(t * 1.1)); n.ekspresi(kedip=mata)
def s11a():
    S, n, k, c = _peluk(34, sdl=SB_); a, r = nenek_baring(S, geser=.1, tegak=26); nenek_(a, r, 0, .1, 26); a.ekspresi(kedip=1); a.rambut(0, 0); gundukan()
    def u(t, d): S.nyala([1, kelip(t, 2), 1, 1]); _tidur(n, t, k, 0); n.rambut(t, 0); kam(c, t, d, (-.45, 6.75, 1.45), (-2.38, 4.95, .74), (-.10, -.10, 0), .004)
    return u
def s11b():
    S, n, k, c = _peluk(40, lepas='k1', sdl=SB_); gundukan(); m = W('s11b', 'ketiduran', .34)
    def u(t, d): _tidur(n, t + 1, k, klem((t - .35) / 2.3)); n.rambut(t, 0); kam(c, t, d, (-1.28, 5.95, .72), (-2.34, 4.86, .46), (-.08, -.06, 0), .003)
    return u
def _gelap(lens, **kw): S, n, k, c = _peluk(lens, 0, **dict(dict(bulan=1.25), **kw)); return S, n, k, c
def s12a():
    S, n, k, c = _gelap(60)
    def u(t, d): terjulur(n, 1, k); tangan_lemas(n); q = ease((t - max(.3, W('s12a', 'kebangun', .42))) / .28); n.kepala(z=-16, x=20); n.ekspresi(kedip=1 - q, kaget=.35 * q, takut=.4 * q); lirik(n, .0008 * ease((t - 1.3) / .3), 0); n.rambut(0, 0); h = kepala_(n, 0); kam(c, t, d, (-1.28, 5.62, 1.12), (-2.30, h.y, h.z - .03), (-.06, -.06, 0), .002)
    return u
def s12b():
    S, n, k, c = _gelap(26, sdl=SB_); gundukan()
    def u(t, d): terjulur(n, 1, k); tangan_lemas(n); n.kepala(z=-16, x=14); n.ekspresi(takut=.6, kaget=.3, kedip=0); n.rambut(0, 0); kam(c, t, d, (.15, 7.35, 1.18), (-1.95, 4.55, 1.16), (-.14, -.22, 0), .003)
    return u
# ---------- s13-s17 jari yang mengukur (kunci seri)
def _ukur(lens, hand=True, jauh=.60):
    """Kaki kiri Vina terjulur dari kursi, telapak ke arah kolong ranjang; kamera dari kolong, ranjangnya dibuka."""
    S = Bangsal(0, lepas='k1', meja=False, bulan=1.15); k = S.kursi['k1']; n = vina(sandal=False); terjulur(n, 1, k); tangan_lemas(n); n.kepala(z=-16, x=14); n.ekspresi(takut=.6, kedip=0); n.rambut(0, 0); h = TanganP('r') if hand else None; isi((-1.75, 5.95, .95), (-2.40, 5.02, .45), 3.6, BM, .4); isi((-3.0, 5.7, .5), (-2.40, 5.02, .45), 1.5, PG, .3); return S, n, k, h, Cam(lens)
NJ = V((0, -1, -.1))
def _jalur_u(c): return [c + V((-.05, .12, -.15)), c + V((-.10, .28, -.34)), c + V((-.12, .62, -.43))]
def _jalur_j(c): return [c + V((-.17, .06, -.06)), c + V((-.30, .20, -.26)), c + V((-.34, .58, -.43))]
def _telunjuk(h, n, u_, t, lepas=0., tekan=0.):
    h.jari(46, 32); h.L.h.tekuk('r', 'index', 10 + 6 * tekan, 16 - 4 * tekan, 10); p = sol_(n, 'l', u_, .15 * u_) + V((.0, .0065 + .30 * lepas, -.16 * lepas)); return h.ujung('index', p, (.10, -.38, 1), NJ, _jalur_u, 3)
def s13a():
    S, n, k, h, c = _ukur(56); m = max(.5, W('s13a', 'jari', .42) + .25)
    def u(t, d): _telunjuk(h, n, .07, t, 1 - ease((t - .1) / m), ease((t - m - .1) / .3) + .15 * sin(t * 5)); q = ease((t - m - .05) / .15) - ease((t - m - .3) / .5); kam(c, t, d, (-2.20, 5.74, .47), (-2.395, 5.0, .415 + .002 * q), (-.02, -.10, -.01), .002)
    return u
def s14a():
    S, n, k, h, c = _ukur(50)
    def u(t, d): q = ease((t - .15) / max(1.2, d - .3)); w = t * 2.3; _telunjuk(h, n, .07 + .80 * (q * .86 + .14 * (.5 - .5 * cos(pi * klem(t / d)))), t, .0, .3 + .5 * sin(w * 2)); kam(c, t, d, (-2.18, 5.74, .24), (-2.395, 5.0, .46), (-.02, -.05, .03), .002)
    return u
def s14b():
    S, n, k, c = _gelap(62, lepas='k1'); am = air_mata(n); isi((-1.7, 5.3, 1.5), (-2.3, 4.5, 1.1), 1.6, PG, .25)
    def u(t, d): terjulur(n, 1, k); tangan_lemas(n); n.kepala(z=-8, x=10); w = .02 * sin(t * 20); n.ekspresi(takut=.9, kaget=.45, sedih=.35 + w, kedip=0); lirik(n, .0002 * sin(t * 2), -.0012); n.rambut(0, 0); am(ease((t - .25) / 2.2)); h = kepala_(n, 0); kam(c, t, d, (-1.42, 5.50, 1.16), (-2.30, h.y, h.z - .04), (-.05, -.07, 0), .002)
    return u
def _jengkal_(h, n, t, q, buka=1.0):
    a, b = sol_(n, 'l', .05, .0), sol_(n, 'l', .96, .45); g = V((0, .009 + .16 * (1 - q), -.05 * (1 - q))); return h.jengkal(a + g, b + g, NJ, _jalur_j)
def s15a():
    S, n, k, h, c = _ukur(50)
    def u(t, d): _jengkal_(h, n, t, .15 + .50 * ease(t / d)); kam(c, t, d, (-2.16, 5.80, .44), (-2.40, 5.0, .45), (-.02, -.05, 0), .002)
    return u
def s15b():
    S, n, k, h, c = _ukur(54); m = W('s15b', 'jengkal', .45)
    def u(t, d): _jengkal_(h, n, t, .65 + .35 * ease((t - .05) / max(.35, m + .15))); kam(c, t, d, (-2.19, 5.78, .46), (-2.40, 5.0, .45), (-.03, -.14, 0), .002)
    return u
def _mendongak(g, t, q, p=(-2.20, 6.06)):
    """Suster ngesot bertumpu di lantai, kepalanya terangkat q 0..1 sampai memandang Vina."""
    merayap(g, 1.0, p, (-2.24, 3), dongak=-6 + 40 * q); W0 = _baca_W(g); tatap(g, (-2.28, 4.55, 1.12), 1, badan=0, maks=40); W1 = _baca_W(g); W_ = {b: W0[b].slerp(W1[b], q) if b in ('neck_01', 'head') else W0[b] for b in W0}; W_['head'] = _QY(5 * sin(t * .7) * q) @ W_['head']; _tulis_W(g, W_); upd()
def s16a():
    S = Bangsal(0, lepas='k1', meja=False, bulan=1.1); n = vina(sandal=False); terjulur(n, 1, S.kursi['k1']); n.rambut(0, 0); g = ngesot(tutup=False); isi((-1.55, 4.9, 1.6), (-2.2, 5.5, .35), 5, BM, .4); c = Cam(36); m = W('s16a', 'ngangkat', .68)
    def u(t, d): q = ease((t - m) / .9); _mendongak(g, t, q); g.ekspresi(senyum=.10 * q, kedip=.55 * (1 - q)); g.rambut(0, 0); kam(c, t, d, (-2.06, 4.66, 1.42), (-2.17, 5.52, .22), (-.02, .05, -.06), .003)
    return u
def s16b():
    S = Bangsal(0, lepas='k1', meja=False, bulan=1.1); g = ngesot(tutup=False); isi((-1.55, 4.9, 1.6), (-2.2, 5.5, .35), 5, BM, .4); isi((-2.7, 4.8, 1.0), (-2.2, 5.5, .35), 1.2, PG, .3); c = Cam(50)
    def u(t, d): _mendongak(g, t + 2, 1); g.ekspresi(senyum=.10 + .35 * ease((t - 1.6) / 1.2), kaget=.10, kedip=0); g.rambut(0, 0); h = kepala_(g, 0); kam(c, t, d, (-2.02, 4.72, 1.26), (h.x, h.y - .02, h.z + .01), (-.06, .16, -.16), .003)
    return u
def s17a():
    S = Bangsal(0, lepas='k1', meja=False, bulan=1.1); g = ngesot(tutup=False); isi((-1.7, 4.9, 1.2), (-2.2, 5.5, .35), 2.3, BM, .35); isi((-2.7, 4.8, .8), (-2.2, 5.5, .35), .9, PG, .3); c = Cam(60); asli_ = g.ekspresi; g.ekspresi = lambda **k: asli_(**{**k, 'kedip': 0})
    def u(t, d): _mendongak(g, t + 5, 1); ucap_tokoh(g, 'SUSTER NGESOT BISIK', 's17a', t, senyum=.62 + .25 * ease((t - 2.0) / 1.0)); g.rambut(0, 0); h = kepala_(g, 0); kam(c, t, d, (-2.05, 4.84, .92), (h.x, h.y - .03, h.z - .012), (-.05, .10, -.07), .003)
    return u
# ---------- s18-s20
def _tarik(n, t, k, q):
    terjulur(n, t, k, 'l', 1 - q) if q < .5 else naik(n, t, k, 'peluk', tangan=None)
def s18a():
    S, n, k, c = _gelap(40, lepas='k1', sdl=SB_); gundukan()
    def u(t, d):
        q = ease((t - .35) / .42); naik(n, t, k, 'peluk', tangan=None); W_ = _baca_W(n); z = n.r.scale.z; A = n.mata_kaki['l'].copy(); B_ = k.titik(.085, .08 - .60, .40); p = B_.lerp(A, q) + UP * .05 * sin(pi * q); kaki_W(n, W_, 'l', ke_badan(n, p), V((.16, -.1, 1)).lerp(V((.20, -.55, 1)), q), V((.10, -.22, 1)).lerp(V((.14, -1, 0)), q), V((0, 1, .25)).lerp(V((0, 0, 1)), q)); A2 = _baca_W(n); _tulis_W(n, W_); upd(); K_ = titik(n, 'calf_l', False)
        for q_, s in (('l', 1), ('r', -1)): r = K_.lerp(p, .30 if s > 0 else .48) + arah(n, (.03 * s - .02, -.05 * q, .07 - .05 * q)); tgn(n, q_, r, arah(n, (-.9 * s, -.2, -.2)), arah(n, (0, .8 * q + .1, -1 + .8 * q)), siku=arah(n, (.9 * s, .1, -.5))); n.jari(q_, 40, 24)
        tatap(n, (-2.25, 5.5, .25), 1, badan=.15); n.ekspresi(takut=1, teriak=.3 * sin(pi * klem(t / .9)), kaget=.4, kedip=0); n.rambut(t, .2); kam(c, t, d, (-1.22, 6.10, 1.06), (-2.28, 4.68, .80), (-.05, -.05, .02), .007)
    return u
def s18b():
    S, n, k, c = _gelap(38, sdl=SB_); gundukan(); m = W('s18b', 'nyala', .5)
    def u(t, d): w = t - m; S.nyala(0 if w < 0 else .6 if w < .07 else .1 if w < .14 else 1); naik(n, t, k); q = ease((t - m - .35) / .6); tatap(n, (-2.1, 5.9, .2), 1, badan=.15); n.kepala(z=0) if 0 else None; n.ekspresi(takut=.8 - .2 * q, kaget=.5, kedip=.8 * (0 < w < .3)); n.rambut(t, 0); kam(c, t, d, (-.92, 6.15, 1.10), (-2.26, 4.78, .70), (-.05, -.06, -.02), .005)
    return u
def bekas_jari(n, kuat=.80):
    """Lima bekas jari kebiruan di telapak kiri Vina (memar tipis, bukan luka): jempol di tumit, empat jari ke arah ujung."""
    D = DS._sol_data(n)['l']; y0, y1 = D['y0'], D['y1']; a = D['v']; Q = []
    for u_, v_, r, sx, sy in ((.13, .05, .0, .0115, .026), (.50, -.62, .55, .0085, .030), (.63, -.20, .30, .0085, .034), (.70, .22, .08, .0085, .034), (.69, .66, -.16, .0085, .030)):
        y = y0 + (y1 - y0) * u_; b = a[np.abs(a[:, 1] - y) < .012][:, 0]; x = (b.min() + b.max()) / 2 - v_ * (b.max() - b.min()) / 2 * .8; Q.append((x, y, r, sx, sy))
    def f(q, v):
        X = q.xyz(v); m = q.m; T_ = None
        for x, y, r, sx, sy in Q: dx, dy = m('SUBTRACT', X[0], x), m('SUBTRACT', X[1], y); e1 = m('DIVIDE', m('ADD', m('MULTIPLY', dx, cos(r)), m('MULTIPLY', dy, sin(r))), sx); e2 = m('DIVIDE', m('SUBTRACT', m('MULTIPLY', dy, cos(r)), m('MULTIPLY', dx, sin(r))), sy); g = m('MAXIMUM', m('SUBTRACT', 1, m('ADD', m('POWER', e1, 2), m('POWER', e2, 2))), 0); g = m('POWER', g, .6); T_ = g if T_ is None else m('MAXIMUM', T_, g)
        return m('MULTIPLY', m('MULTIPLY', T_, m('LESS_THAN', X[2], .032)), kuat)
    _sela(n.o['kulit'], (.045, .075, .195), f)
def _lihat_telapak(lens):
    S = Bangsal(1, lepas='k1', meja=False); k = S.kursi['k1']; n = vina(sandal=False); bekas_jari(n); isi((-1.8, 5.9, 1.2), (-2.40, 5.0, .55), 5, NE, .5); return S, n, k, Cam(lens)
def _pegang_kaki(n, k, t, q=1.0):
    terjulur(n, t, k, 'l', 1, tinggi=.50, jauh=.56); K_, A = titik(n, 'calf_l', False), titik(n, 'foot_l', False)
    for q_, s in (('l', 1), ('r', -1)): r = K_.lerp(A, .40 if s > 0 else .52) + arah(n, (.055 * s, .0, .055)); tgn(n, q_, r, arah(n, (-.25 * s, -1, .15)), arah(n, (-.8 * s, 0, -.6)), siku=arah(n, (.9 * s, .3, -.5))); n.jari(q_, 30, 20)
def s19a():
    S, n, k, c = _lihat_telapak(44)
    def u(t, d): _pegang_kaki(n, k, t); tatap(n, tuple(titik(n, 'foot_l', False)), 1, badan=.1); n.ekspresi(takut=.6, kaget=.4, sedih=.3, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-2.02, 5.98, .66), (-2.38, 4.95, .62), (-.02, -.12, 0), .003)
    return u
def s19b():
    S, n, k, c = _lihat_telapak(60)
    def u(t, d): _pegang_kaki(n, k, t + 2); n.kepala(x=20); n.rambut(t, 0); p = sol_(n, 'l', .5); kam(c, t, d, (-2.16, 5.86, .60), (p.x + .0, p.y, p.z + .005), (-.04, -.16, .01), .002)
    return u
def _keluar():
    L = Lorong(1); c = Cam(34)
    def u(t, d): kk = [1, 1, 1, 1, 1, kelip(t, 3), 1, kelip(t * 1.1, 6), kelip(t * 1.4, 8)]; L.nyala(kk); L.tanda(kelip(t, 9)); kam(c, t, d, (0, 11.5, 1.35), (0, 27, 1.16), (0, 1.3, 0), .003)
    return u
def s20a(): return _keluar()
def s20b():
    f = _keluar(); D0 = DUR('s20a', 2.1)
    def u(t, d): f(t + D0, D0 * 1.9 if D0 else d)
    return u
def s20c():
    S = Bangsal(1, meja=False); a, r = nenek_baring(S, geser=.1, tegak=26); nenek_(a, r, 0, .1, 26); a.ekspresi(kedip=1); a.rambut(0, 0); gundukan(); sd = DS.acuan_sandal(); [setattr(o, 'hide_render', False) for q in 'lr' for o in sd[q].children]; taruh_sandal(sd, -1.80, 4.98, pi * .9); isi((-1.0, 5.8, 1.9), (VX, 4.6, .6), 6, NE, .5); c = Cam(36)
    def u(t, d): S.nyala([1, kelip(t, 2), kelip(t, 5), 1]); kam(c, t, d, (-.78, 6.35, 1.42), (-2.30, 4.38, .70), (-.10, -.11, -.03), .003)
    return u
# ---------- sampul
def s90c():
    S, n, k, h, c = _ukur(54); isi((-1.9, 5.7, .8), (-2.40, 5.02, .45), 1.4, PG, .3)
    def u(t, d): _jengkal_(h, n, 0, 1.0); c.at((-2.17, 5.92, .46), (-2.415, 5.0, .535))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
