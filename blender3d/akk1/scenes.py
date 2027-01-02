"""Angkat Kakimu Part 1. Semua tokoh, tempat, dan gerakan suster ngesot ada di akk1/dasar.py."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); _B = os.path.dirname(_D)
import importlib.util as _iu
def _muat_(nm, f):
    if nm not in sys.modules: q = _iu.spec_from_file_location(nm, f); m = _iu.module_from_spec(q); sys.modules[nm] = m; q.loader.exec_module(m)
    return sys.modules[nm]
DS = _muat_('dasar_akk', _B + '/akk1/dasar.py'); from dasar_akk import *; import dasar_akk as DS; from dasar_akk import _baca_W, _tulis_W, _QX, _QY, _QZ
muat(_D); DUR = rencana('akk1')
VX, VY = -2.30, 4.50; TX, TY = 1.95, 4.64; SX, SY = -2.27, 5.03      # kursi Vina, kursi Pak Tono, sandal Vina
def kelip(t, s=0, dasar=1.0): r = noise1(t * 9, s) ; return dasar * (.35 if r > .42 else .8 if r > .25 else 1)
def muka_(n, x=0, y=-.02, dz=0):
    """Titik dunia di depan mulut n."""
    H = n.m; upd(); b = n.r.pose.bones['head']; M = n.r.matrix_world @ b.matrix @ b.bone.matrix_local.inverted(); return M @ V((x, H['cy'] - H['b'] + y, H['mz'] + dz)), M.to_3x3()
def nenek_baring(S, dada=.62, geser=.0, tegak=42):
    k = S.ranjang['k1']; sandaran(k, tegak); a = nenek(); baring(a, 0, k, tegak, geser); S.selimut('k1', [a], dada); return a, k
def nenek_(a, k, t, geser=0., tegak=42): baring(a, t, k, tegak, geser); [n_(a, q) for q in 'lr']
def n_(a, q):
    s = 1 if q == 'l' else -1; p = titik(a, 'pelvis', False) + V((.10, s * -.13 if 0 else 0, 0)); d = a.r.matrix_basis.to_3x3().normalized(); p = titik(a, 'pelvis', False) + d @ V((.15 * s, -.175, -.02)); tgn(a, q, p, d @ V((-.45 * s, -.1, -1)), d @ V((0, 1, -.1)), siku=d @ V((.9 * s, .2, 0)))
def tono_(n, t, k, kepala=(0, 0), goyang=1.0):
    """Pak Tono selonjor: dua kaki di lantai, agak ke depan."""
    duduk_t(n, t, k, tangan=None); W = _baca_W(n); z = n.r.scale.z; h = n.gerak_siap['kepala']['foot_l'][2] * z + n.m['sol'] * z
    for q, s in (('l', 1), ('r', -1)): w = .05 * sin(t * 2.4 + s) * goyang * (q == 'r'); kaki_W(n, W, q, ke_badan(n, k.titik(.135 * s, -.80 - .05 * (s > 0), h)), (.12 * s, -.5, 1), (.22 * s, -1, .04 + w), (0, 0, 1))
    _tulis_W(n, W); upd(); [tgn(n, q, titik(n, 'calf_' + q, False).lerp(titik(n, 'thigh_' + q, False), .36) + UP * .150 * z, arah(n, (-.25 * s, -1, -.12)), (0, 0, -1), siku=arah(n, (.9 * s, .3, -.4))) for q, s in (('l', 1), ('r', -1))]; n.kepala(z=kepala[0], x=kepala[1])
def semua(S, t=0):
    """Vina (kaki di atas), Nenek, Pak Tono (kaki di lantai), istrinya."""
    v = vina(sandal=False); sd = sandal_(v); [setattr(o, 'hide_render', False) for q in 'lr' for o in sd[q].children]; taruh_sandal(sd, SX, SY, pi, acak=.35); naik(v, .3, S.kursi['k1']); v.rambut(0, 0); a, k = nenek_baring(S); a.ekspresi(kedip=1); a.rambut(0, 0); n = tono(); tono_(n, .5, S.kursi['n1'], (4, 14)); n.ekspresi(kedip=.8); n.rambut(0, 0); S.pasien('n1'); return v, a, n
def sandal_lepas(n, acak=.35):
    sd = sandal_(n); [setattr(o, 'hide_render', False) for q in 'lr' for o in sd[q].children]; taruh_sandal(sd, SX, SY, pi, acak=acak); return sd
# ---------- s01-s02
def s01a():
    S = Bangsal(1, ramai='k0 k2 n0', pasien='k0 n0'); semua(S); c = Cam(25)
    def u(t, d): S.nyala([kelip(t, 1), 1, kelip(t + .4, 2), kelip(t * 1.3, 3)]); kam(c, t, d, (1.75, .70, 1.95), (-1.35, 7.2, .62), (-.10, .40, -.05), .004)
    return u
def s01b():
    S = Bangsal(1, meja=False, lepas='k1'); n = vina(); k = S.kursi['k1']; isi((-1.0, 5.4, 1.2), (VX, 4.9, .3), 6, NE, .5); c = Cam(40)
    def u(t, d): S.nyala(kelip(t, 4)); q = klem((t - max(.5, W('s01b', 'angkat', 1.3) - .25)) / .9); naik(n, t, k, angkat=q); n.ekspresi(takut=.3, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-.95, 5.75, .55), (VX + .02, 4.80, .42), (-.05, -.08, .05), .004)
    return u
def _jaga(lens): S = Bangsal(1); r = ratna(); return S, r, S.kursi['jaga'], Cam(lens)
def s02a():
    S, r, k, c = _jaga(42); isi((-.6, 3.0, 2.0), (-1.45, 1.2, 1.0), 8, NE, .5)
    def u(t, d): S.nyala(1); naik(r, t, k, 'sila'); tatap(r, (-1.9, 3.6, 1.45), ease((t - .1) / .7), badan=.2); r.ekspresi(marah=.18, kedip=kd(t)); r.rambut(t, 0); kam(c, t, d, (-.82, 3.55, 1.28), (-1.50, 1.20, .84), (-.04, -.25, 0), .004)
    return u
def s02b():
    S, r, k, c = _jaga(44); v = vina(); isi((-.5, 2.6, 2.0), (-1.45, 1.2, 1.0), 8, NE, .5)
    def u(t, d): S.nyala(1); naik(r, t + 1, k, 'sila'); tatap(r, (-1.95, 2.9, 1.4), 1, badan=.2); r.ekspresi(marah=.22, kedip=kd(t + 1)); r.rambut(t, 0); siap(v, t * .6, -1.98, 2.72, -.22); v.kepala(x=6 + 2 * sin(t * 2)); v.rambut(t, 0); kam(c, t, d, (-1.72, 3.78, 1.50), (-1.64, 1.25, 1.00), (.03, -.12, 0), .004)
    return u
# ---------- s03-s05 Vina dan Nenek
def mangkuk():
    K = Rakit(empty('mangkuk')); m = bahan('keramik', (.50, .50, .46)); K.b(m, [(.030, 0), (.034, .004), (.060, .030), (.072, .052), (.069, .052), (.056, .031), (.030, .010), (0, .009)], n=36); K.b(bahan('kain', (.50, .44, .30)), [(0, .040), (.061, .040), (.0, .0405)], n=30); K.jadi('mangkuk'); return K.e
def sendok():
    K = Rakit(empty('sendok')); m = bahan('krom', 'krom'); K.p(m, [(0, 0, 0), (0, -.06, .006), (0, -.115, .002)], .0032, n=6); K.o(m, (0, -.132, .0), (.014, .021, .005), 16); K.o(bahan('kain', (.50, .44, .30)), (0, -.132, .006), (.011, .016, .007), 12); K.jadi('sendok'); return K.e
def _suap(lens, tanpa=(), **kw):
    S = Bangsal(1, tanpa=tanpa, **kw); k = S.kursi['k1']; k.taruh(-2.66, 4.87, 0, -114); v = vina(); a, r = nenek_baring(S, geser=.16); isi((-1.5, 6.5, 2.1), (-2.8, 5.3, 1.0), 9, NE, .6); return S, k, v, a, r, Cam(lens)
def s03a():
    S, k, v, a, r, c = _suap(33); mg, sn = mangkuk(), sendok()
    def u(t, d):
        nenek_(a, r, t, .16); a.kepala(z=26, x=4); q = ease((t - .25) / 1.0); a.ekspresi(bicara=.35 * q * (1 - ease((t - 1.5) / .4)), kedip=kd(t + .7)); a.rambut(t, 0); m, _ = muka_(a, 0, -.03); duduk_t(v, t, k, maju=27, tangan=None); tatap(v, tuple(m), 1, badan=.5); upd(); p = titik(v, 'pelvis', False) + arah(v, (.04, -.36, .30)); tgn(v, 'l', p, arah(v, (-.5, -.8, .1)), UP, siku=arah(v, (.7, .3, -.6))); v.jari('l', 34, 20); mg.location = p + UP * .030
        g0 = p + UP * .14 + arah(v, (.02, -.03, 0)); dr = (m - g0).normalized(); ht = m - dr * .175; h = g0.lerp(ht, q) - dr * 0; tgn(v, 'r', h - dr * .045 - UP * .01, dr, arah(v, (.6, 0, -.7)), siku=arah(v, (-.8, .3, -.6))); v.jari('r', 48, 30); T = v.telapak('r').translation; sn.location = T + dr * .045 + UP * .004; sn.rotation_euler = (math.asin(max(-.9, min(.9, -dr.z))) * 1.0, 0, math.atan2(dr.x, -dr.y)); v.ekspresi(senyum=.25, kedip=kd(t)); v.rambut(t, 0); kam(c, t, d, (-.86, 6.40, 1.86), (-2.84, 5.52, .92), (-.10, -.08, 0), .004)
    return u
def s03b():
    S, k, v, a, r, c = _suap(46)
    def u(t, d):
        nenek_(a, r, t, .16); a.kepala(z=10); a.ekspresi(kedip=kd(t)); a.rambut(t, 0); duduk_t(v, t, k); v.kepala(z=10, x=10); v.ekspresi(sedih=.3, kedip=kd(t)); v.rambut(t, 0); kam(c, t, d, (-.62, 5.28, 1.34), (-1.98, 5.66, .66), (-.16, .05, -.05), .004)
    return u
def _pijat(v, S, t):
    """Vina berdiri membungkuk di sisi ujung ranjang, dua tangannya memijat kaki Nenek bergantian."""
    sikap(v, 'membungkuk', t, di=(-1.86, 5.02), rz=pi - .12, kuat=.74); upd(); Z = S.sel['k1']
    for q, s in (('l', 1), ('r', -1)): w = sin(t * 3.4 + (0 if s > 0 else pi)); x = -1.86 - .115 * s * 1 + .012 * w; y = 5.58 + .02 * s; tgn(v, q, (x, y, max(.70, Z.z(x, y)) + .034 + .008 * w), (-.10 * -s, 1, -.30), (0, -.25, -1), siku=(.8 * -s, -.5, .2)); v.jari(q, 30 + 14 * w, 22 + 8 * w)
def s04a():
    S, k, v, a, r, c = _suap(40); k.taruh(-2.9, 4.45, 0, 180)
    def u(t, d): nenek_(a, r, t, .16); a.ekspresi(kedip=kd(t)); a.kepala(x=8); a.rambut(t, 0); _pijat(v, S, t); v.kepala(x=6); v.rambut(t, 0); kam(c, t, d, (-.62, 4.52, 1.74), (-2.00, 5.42, .82), (-.10, .06, 0), .004)
    return u
def s04b():
    S, k, v, a, r, c = _suap(44); k.taruh(-2.9, 4.45, 0, 180)
    def u(t, d): nenek_(a, r, t, .16); a.ekspresi(kedip=kd(t)); a.rambut(t, 0); _pijat(v, S, t + 1.5); v.ekspresi(sedih=.35, kedip=kd(t)); v.kepala(x=4 + 3 * sin(t)); v.rambut(t, 0); kam(c, t, d, (-.72, 6.15, 1.38), (-1.92, 5.38, .84), (-.10, -.05, -.03), .004)
    return u
def _pegang_tangan(v, a, k, t):
    duduk_t(v, t, k, maju=18, tangan=None); tatap(v, tuple(kepala_(a)), 1, badan=.3); upd(); p = V((-2.66, 5.42, .87)); tgn(v, 'r', p, (-.55, .75, -.1), (0, .1, -1), siku=(.5, -.6, -.5)); v.jari('r', 30, 18); q = titik(v, 'calf_l', False).lerp(titik(v, 'thigh_l', False), .4) + UP * .11; tgn(v, 'l', q, arah(v, (-.3, -1, -.1)), (0, 0, -1)); tgn(a, 'r', p - UP * .040 + V((-.05, .03, 0)), (.75, -.45, .05), (0, .1, 1), siku=(-.4, -.6, -.5)); a.jari('r', 26, 22)
def s05a():
    S, k, v, a, r, c = _suap(44)
    def u(t, d): nenek_(a, r, t, .16); a.kepala(z=24, x=2); _pegang_tangan(v, a, k, t); ucap_tokoh(a, 'NENEK', 's05a', t, sedih=.30, takut=.15); a.rambut(t, 0); v.ekspresi(sedih=.2, kedip=kd(t + 1)); v.rambut(t, 0); kam(c, t, d, (-1.10, 6.20, 1.72), (-2.90, 5.66, 1.02), (-.09, -.06, 0), .003)
    return u
def s05b():
    S, k, v, a, r, c = _suap(60)
    def u(t, d): nenek_(a, r, t, .16); q = ease((t - .5) / .8); a.kepala(z=24 - 20 * q, x=2 - 6 * q); _pegang_tangan(v, a, k, t); ucap_tokoh(a, 'NENEK', 's05b', t, sedih=.32, takut=.30); lirik(a, -.0006 * q, .0006 * q); a.rambut(t, 0); v.rambut(t, 0); h = kepala_(a, 0); kam(c, t, d, (-2.02, 6.42, 1.34), (h.x + .05, h.y - .05, h.z - .03), (-.06, -.06, 0), .003)
    return u
# ---------- s06-s09 kaki semua orang
def s06a():
    S = Bangsal(1, ramai='k0 k2', pasien='k0 k2', meja=False); semua(S); isi((-.5, 5, 2.8), (-2.2, 4.4, .6), 10, NE, .8); c = Cam(24)
    def u(t, d): S.nyala(1); S.orang['k2'].kepala(x=10 + 4 * sin(t * 1.6)); S.orang['k2'].rambut(t, 0); kam(c, t, d, (-.35, 7.35, 3.05), (-2.02, 4.35, .35), (0, -.9, 0), .005)
    return u
def s06b():
    S = Bangsal(1, ramai='k0 k2 n0', pasien='k0 k2', meja=False); semua(S); c = Cam(31)
    def u(t, d): S.nyala(1); S.orang['k2'].kepala(z=10 * sin(t * 1.2), x=6); S.orang['k2'].rambut(t, 0); kam(c, t, d, (.10, 8.55, 1.20), (-2.05, 4.1, .58), (-.20, -.45, -.02), .005)
    return u
def s07a():
    S = Bangsal(1, ramai='k0 k2', pasien='k0', meja=False); semua(S); c = Cam(33)
    def u(t, d): S.nyala([1, kelip(t, 5), 1, 1]); kam(c, t, d, (-.95, 8.6, .15), (-1.98, 3.0, .32), (0, -.75, 0), .003)
    return u
def s07b():
    S = Bangsal(1, ramai='k0', pasien='k0', meja=False); semua(S); isi((-1.2, 6.2, 1.2), (SX, SY, .05), 5, NE, .5); c = Cam(38)
    def u(t, d): S.nyala([1, 1, kelip(t, 6), 1]); kam(c, t, d, (-1.38, 6.30, .17), (-2.22, 4.72, .24), (.22, -.12, 0), .003)
    return u
def _pt(lens, **kw): S = Bangsal(1, meja=False, **kw); S.pasien('n1'); n = tono(); isi((.3, 5.6, 2.2), (1.7, 4.6, .8), 10, NE, .6); return S, n, S.kursi['n1'], Cam(lens)
def s08a():
    S, n, k, c = _pt(34)
    def u(t, d): tono_(n, t, k, (-10 * ease(t / 1.2), 4)); n.ekspresi(senyum=.35, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-.55, 6.05, 1.20), (1.62, 4.66, .66), (.10, -.07, 0), .004)
    return u
def s08b():
    S, n, k, c = _pt(40)
    def u(t, d): tono_(n, t + 1.4, k, (12 * sin(t * .9), 8)); n.ekspresi(senyum=.2, kedip=.35 + .4 * (kd(t) > .5)); n.rambut(t, 0); kam(c, t, d, (-.42, 5.45, .55), (1.42, 4.66, .46), (.10, -.25, .03), .004)
    return u
def _ratna_tegur(r, t): siap(r, t * .8, .62, 3.92, math.atan2(1.33, -.72)); tatap(r, (1.85, 4.6, 1.15), 1, badan=.15)
def s09a():
    S, n, k, c = _pt(40); r = ratna(); isi((1.3, 3.2, 2.2), (.7, 4.0, 1.3), 7, NE, .5)
    def u(t, d): tono_(n, t, k, (-14, 0)); n.rambut(t, 0); _ratna_tegur(r, t); q = ease((t - .2) / .5); b = titik(r, 'upperarm_r', False); tgn(r, 'r', b + arah(r, (-.02, -.10 - .26 * q, -.44 + .16 * q)), arah(r, (.1, -.8 * q - .1, -.5)), arah(r, (1, 0, -.3)), siku=arah(r, (-.6, .4, -.8))); ucap_tokoh(r, 'SUSTER RATNA', 's09a', t, marah=.22); r.rambut(t, 0); kam(c, t, d, (2.62, 5.16, 1.50), (.78, 4.06, 1.16), (-.04, .0, 0), .004)
    return u
def _jawab(sh, lens, a, tj, dor):
    S, n, k, c = _pt(lens)
    def u(t, d): tono_(n, t, k, (0, 0), .6); tatap(n, (.62, 3.92, 1.45), 1, badan=.1); upd(); w = klem(t / .4) * (1 - ease((t - 1.9) / .5)) if sh == 's09b' else 0; b = titik(n, 'upperarm_r', False); p0 = titik(n, 'calf_r', False).lerp(titik(n, 'thigh_r', False), .36) + UP * .155; p = p0.lerp(b + arah(n, (.02 + .06 * sin(t * 9), -.38, .02)), ease(w)); tgn(n, 'r', p, arah(n, (.1 * sin(t * 9), -.35 - .6 * (1 - w), .9 * w - .1)), arah(n, (.1, -1 * w, -1 + w)), siku=arah(n, (-.8, .3, -.6))); ucap_tokoh(n, 'PAK TONO', sh, t, senyum=.28); n.rambut(t, 0); kam(c, t, d, a, tj, dor, .004)
    return u
def s09b(): return _jawab('s09b', 44, (.22, 5.02, 1.34), (1.84, 4.60, .92), (.06, -.02, 0))
def s09c(): return _jawab('s09c', 38, (.05, 5.62, .88), (1.60, 4.64, .62), (.10, -.07, -.03))
# ---------- s10-s17 gelap
def s10a():
    S = Bangsal(1, ramai='k0 k2 n0', pasien='k0 n0', bulan=1.25); semua(S); c = Cam(25); m = W('s10a', 'mati', 1.46)
    def u(t, d): S.nyala([0 if t > m - .34 + .24 * (3 - i) else kelip(t, i) if t > m - .7 else 1 for i in range(4)]); kam(c, t, d, (1.75, .85, 1.90), (-1.30, 7.2, .60), (-.05, .25, 0), .004)
    return u
def s10b():
    S = Bangsal(0, meja=False, bulan=1.35, lepas='k1'); n = vina(sandal=False); k = S.kursi['k1']; sandal_lepas(n); isi((-1.0, 5.6, 1.3), (VX, 4.9, .3), 7, BM, .5); isi((-2.0, 6.2, .7), (SX, SY, .0), 2.0, PG, .3); c = Cam(39)
    def u(t, d): S.nyala(0); q = klem((t - .12) / .75); naik(n, t, k, angkat=q); n.ekspresi(takut=.7, kaget=.3, kedip=0); n.rambut(t, .1); kam(c, t, d, (-1.05, 5.95, .58), (VX + .02, 4.80, .40), (-.04, -.06, -.04), .005)
    return u
def _takut(lens, sandal=True, bulan=1.2, **kw):
    S = Bangsal(0, meja=False, bulan=bulan, **kw); n = vina(sandal=False); sandal and sandal_lepas(n); isi((-1.1, 5.5, 1.9), (VX, 4.5, 1.05), 6.5, BM, .5); isi((-3.1, 5.6, 1.5), (VX, 4.5, 1.0), 2.2, PG, .4); return S, n, S.kursi['k1'], Cam(lens)
def s11a():
    S, n, k, c = _takut(48)
    def u(t, d): naik(n, t, k); w = W('s11a', 'ujung', .8); q = ease((t - .2) / .6); tatap(n, (-.9 + .5 * sin(t * .8), 9.5, .7), q, badan=.25); lirik(n, .0009 * q + .0007 * sin(t * 2.1), 0); n.ekspresi(takut=.6, kaget=.30 * ease((t - 1.8) / .3), kedip=0 if t > 1.6 else kd(t)); n.rambut(t, 0); kam(c, t, d, (-1.12, 6.0, 1.22), (-2.26, 4.48, .96), (-.05, -.09, 0), .004)
    return u
def s11b():
    S = Bangsal(0, meja=False, bulan=.72, pasien='k2'); g = ngesot(); c = Cam(33); j = W('s11b', 'berhenti', .98)
    def u(t, d): w = min(t, j - .1); merayap(g, w, (-.62, 9.15), (-.9, 7)); g.rambut(w, 0); kam(c, t, d, (.35, 6.15, 2.95), (-.90, 8.05, .05), (-.05, .10, 0), .004)
    return u
def s11c():
    S = Bangsal(0, meja=False, bulan=1.0, pasien='k2'); g = ngesot(); c = Cam(34)
    def u(t, d): merayap(g, t, (-.84, 9.05), (-1.15, 7), T=1.1); g.rambut(t, 0); kam(c, t, d, (.20, 6.05, 1.55), (-1.02, 7.95, .10), (-.05, .12, -.05), .004)
    return u
def s12a():
    S = Bangsal(0, meja=False, bulan=1.0); h = TanganP('r'); L = V((-1.523, 7.915, .235)); isi((-.8, 7.3, .9), tuple(L), 2.2, BM, .35); isi((-1.9, 7.2, .5), tuple(L), .8, PG, .25); c = Cam(52)
    def u(t, d):
        q = ease((t - max(.15, W('s12a', 'megang', .76) - .55)) / .5); g = ease((t - W('s12a', 'megang', .76)) / .35); N = V((.25, -1, 0)).normalized(); F = V((-1, -.25, .12)); p = L - N * (.034 + .10 * (1 - q)) - F.normalized() * (.045 - 0) + V((.22, .20, -.14)) * (1 - q); h.jari(16 + 58 * g, 8 + 40 * g); h.di(p, F, N, [p + V((.17, .12, -.08)), p + V((.34, .34, -.16)), V((-.62, 8.75, .10))]); kam(c, t, d, (-.98, 7.06, .40), (-1.47, 7.93, .235), (-.04, .07, -.02), .003)
    return u
def s12b():
    S = Bangsal(0, meja=False, bulan=1.15); g = ngesot(); isi((-.5, 7.2, .9), (-1.2, 8.3, .1), 4, BM, .5); c = Cam(32)
    def u(t, d): merayap(g, t, (-.58, 8.36), (-3.2, 8.42), T=1.05, L=.44, rendah=.85); g.rambut(t, 0); kam(c, t, d, (-.72, 6.72, .17), (-1.45, 8.35, .24), (-.20, .05, 0), .003)
    return u
def s13a():
    S, n, k, c = _takut(30, bulan=1.3); g = ngesot(); isi((-1.3, 4.0, 2.4), (VX, 4.6, 0), 5, BM, .6)
    def u(t, d): naik(n, t * .4, k, tangan='auto'); n.kepala(x=24); n.ekspresi(takut=.9, kaget=.4, kedip=0); n.rambut(t, 0); merayap(g, t, (VX, 2.95), (VX + .02, 9), T=1.1, L=.38, rendah=1.0); g.rambut(t, 0); kam(c, t, d, (-1.42, 4.55, 2.55), (-2.22, 4.52, .20), (0, .22, -.05), .003)
    return u
def _sdl(lens): S, n, k, c = _takut(lens, sandal=False, bulan=1.25, lepas='k1'); sd = sandal_(n); [setattr(o, 'hide_render', False) for q in 'lr' for o in sd[q].children]; naik(n, 0, k); n.rambut(0, 0); h = TanganP('r'); isi((-1.5, 5.9, .9), (SX, SY, 0), 2.6, BM, .35); isi((-2.9, 5.7, .6), (SX, SY, 0), 1.2, PG, .3); return S, sd, h, c
AK = dict(l=((SX - .085, SY + .045), .38), r=((SX + .075, SY - .03), -.22)); RP_ = dict(l=((SX - .055, SY), 0), r=((SX + .055, SY), 0))
def _jalur(p): return [p + V((-.01, -.14, .035)), p + V((-.02, -.34, .05)), p + V((-.03, -.75, .07))]
def s14a():
    S, sd, h, c = _sdl(50)
    def u(t, d):
        q = ease((t - .05) / .55); w = ease((t - max(.5, W('s14a', 'disentuh', .67))) / .3)
        for a, s in (('l', 1), ('r', -1)): (x, y), r = AK[a]; sd[a].location = (x, y + .012 * w * (a == 'r'), .001); sd[a].rotation_euler = (0, 0, pi + r - .10 * w * (a == 'r'))
        (x, y), r = AK['r']; p = V((x, y - .06 - .24 * (1 - q), .030 + .05 * (1 - q))); h.jari(18, 12); h.L.h.tekuk('r', 'index', 12, 20, 14); h.ujung('index', p, (.03, 1, -.34), (0, -.3, -1), _jalur, 2); kam(c, t, d, (-1.78, 5.92, .52), (SX + .01, SY - .03, .03), (-.02, -.05, -.02), .003)
    return u
def s14b():
    S, sd, h, c = _sdl(50); T_ = W('s14b', 'terus', 1.03), W('s14b', 'rapi', 2.27)
    def u(t, d):
        b = ease((t - .10) / .55); e = ease((t - T_[0]) / .75); f = ease((t - T_[1] + .25) / .40); z = ease((t - T_[1] - .55) / .7)
        (x0, y0), r0 = AK['r']; (x1, y1), r1 = RP_['r']; x, y, r = x0 + (x1 - x0) * e, y0 + (y1 - y0) * e, r0 + (r1 - r0) * e; rol = pi * b * (1 - e); na = .055 * sin(pi * b) * (1 - e) + .05 * sin(pi * e) + .030 * b * (1 - e); sd['r'].location = (x, y, .001 + na); sd['r'].rotation_euler = (0, rol, pi + r)
        (a0, b0), s0 = AK['l']; (a1, b1), s1 = RP_['l']; a, b_, s = a0 + (a1 - a0) * f, b0 + (b1 - b0) * f, s0 + (s1 - s0) * f; sd['l'].location = (a, b_, .001); sd['l'].rotation_euler = (0, 0, pi + s); g = ease((t - T_[0] - .78) / .38); P0 = V((x + .012, y - .125, .040 + na)); P1 = V((a + .010, b_ - .125, .040)); p = P0.lerp(P1, g) + UP * .05 * sin(pi * g); p = p + V((0, -.34 * z, .01 * z)); gr = 1 - .55 * g; h.jari(20 + 30 * gr * (1 - z), 10 + 26 * gr); h.di(p, V((.12 * sin(rol), 1, -.18)), V((sin(rol) * .55, -.2, -1)), _jalur(p)); kam(c, t, d, (-1.80, 5.86, .50), (SX + .01, SY - .03, .035), (-.03, -.09, -.02), .003)
    return u
def _tutup_mulut(n, t, q=1.0):
    p, M = muka_(n, 0, -.012, -.004)
    for k, s in (('r', -1), ('l', 1)): u_ = lambda v: M @ V(v); b = titik(n, 'upperarm_' + k, False) + arah(n, (.0, -.25, -.1)); w = p + u_((.020 * s, -.024 - (.022 if k == 'l' else 0), -.012)); tgn(n, k, b.lerp(w, q), u_((-.80 * s, -.05, .60)), u_((0, 1, .05)), siku=arah(n, (.7 * s, -.25, -.9))); n.jari(k, 9, 6)
def s15a():
    S, n, k, c = _takut(54)
    def u(t, d): naik(n, t, k, tangan=None); n.kepala(x=15, z=5 * sin(t * .8)); _tutup_mulut(n, t, ease(.5 + t / .5)); n.ekspresi(takut=1, kaget=.5, kedip=0 if t < 1.7 else kd(t)); lirik(n, .0003 * sin(t * 3), -.0013); n.rambut(t, 0); h = kepala_(n, 0); kam(c, t, d, (-1.30, 5.85, 1.14), (-2.27, h.y, h.z - .07), (-.03, -.06, 0), .004)
    return u
def s16a():
    S = Bangsal(0, meja=False, bulan=1.15); S.pasien('n1'); n = tono(); tono_(n, 0, S.kursi['n1'], (6, 20)); n.ekspresi(kedip=1); n.rambut(0, 0); g = ngesot(); isi((.2, 6.0, 2.4), (.9, 4.6, .2), 7, BM, .7); c = Cam(30)
    def u(t, d): merayap(g, t, (-.45, 5.42), (1.9, 4.7), T=1.0, L=.50, mulai=.3); g.rambut(t, 0); kam(c, t, d, (-1.75, 2.75, 1.75), (.85, 4.95, .34), (.15, .1, -.05), .005)
    return u
def _kaki_tono(lens):
    S = Bangsal(0, meja=False, bulan=1.1); n = tono(); k = S.kursi['n1']; h = TanganP('r'); tono_(n, 0, k, (6, 20), 0); n.ekspresi(kedip=1); n.rambut(0, 0); isi((.6, 5.7, .9), (1.15, 4.6, .1), 2.8, BM, .4); isi((.9, 3.9, .8), (1.15, 4.6, .1), 1.3, PG, .3); return S, n, k, h, Cam(lens), titik(n, 'foot_l', False)
def s16b():
    S, n, k, h, c, A = _kaki_tono(36)
    def u(t, d): q = ease((t - .15) / max(.8, d - .3)); p = V((A.x - .62 + .30 * q, A.y + .10 - .05 * q, .075 + .02 * sin(t * 5))); h.jari(26 - 12 * q + 5 * sin(t * 6), 14); h.di(p, V((1, -.15, .02)), V((.0, -.15, -1)), [p + V((-.16, .05, -.005)), p + V((-.36, .12, .0)), p + V((-.8, .30, .02))]); kam(c, t, d, (.22, 5.62, .24), (A.x - .16, A.y + .02, .15), (.06, -.05, 0), .003)
    return u
def s16c():
    S, n, k, h, c, A = _kaki_tono(46)
    def u(t, d): q = ease((t - .1) / .8); g = ease((t - 1.0) / .5); p = V((A.x - .32 + .135 * q + .03 * g, A.y + .05 + .012 * g, .100 + .008 * sin(t * 6) * (1 - g))); h.jari(14 + 8 * sin(t * 7) * (1 - g) + 30 * g, 8 + 26 * g); h.di(p, V((1, -.12, .05)), V((.05, -.2, -1)), [p + V((-.16, .05, -.02)), p + V((-.36, .12, -.04)), p + V((-.8, .30, -.06))]); kam(c, t, d, (.42, 5.34, .24), (A.x - .07, A.y + .02, .14), (.05, -.05, 0), .003)
    return u
def s17a():
    S, n, k, c = _takut(54)
    def u(t, d): naik(n, t, k); tatap(n, (1.9, 4.9, .9), 1, badan=.3); q = ease((t - .35) / .6); n.ekspresi(takut=.8, kaget=.5, teriak=.55 * q, kedip=0); n.rambut(t, 0); h = kepala_(n, 0); kam(c, t, d, (-1.05, 5.62, 1.24), (-2.26, h.y, h.z - .05), (-.05, -.05, 0), .005)
    return u
def s17b():
    S, n, k, c = _takut(54); m = W('s17b', 'nyala', .9)
    def u(t, d): w = t - m; S.nyala(0 if w < 0 else .5 if w < .07 else .1 if w < .13 else 1); naik(n, t + 1.5, k); q = ease(w / .3); tatap(n, (1.9, 4.9, .9), 1, badan=.3); n.ekspresi(takut=.8 - .3 * q, kaget=.5 + .2 * q, teriak=.55 * (1 - q), kedip=.7 * (0 < w < .35)); n.kepala(z=0, x=0) if 0 else None; n.rambut(t, 0); h = kepala_(n, 0); kam(c, t, d, (-1.10, 5.57, 1.24), (-2.26, h.y, h.z - .05), (-.05, -.05, 0), .004)
    return u
# ---------- s18-s19 lampu nyala
def s18a():
    S = Bangsal(1, ramai='k0', pasien='k0', meja=False); S.pasien('n1'); v = vina(sandal=False); sd = sandal_(v); [setattr(o, 'hide_render', False) for q in 'lr' for o in sd[q].children]; taruh_sandal(sd, SX, SY, pi); naik(v, 0, S.kursi['k1']); v.rambut(0, 0); n = tono(); k = S.kursi['n1']; c = Cam(33)
    def u(t, d): q = ease(t / .7); tono_(n, t, k, (0, 6 - 20 * q), .3); n.ekspresi(teriak=.55 * q, kedip=q); p, M = muka_(n, 0, -.06); tgn(n, 'r', titik(n, 'upperarm_r', False).lerp(p, .3 + .7 * q), M @ V((.75, -.05, .6)), M @ V((0, 1, 0)), siku=arah(n, (-.9, -.1, -.5))); n.rambut(t, 0); kam(c, t, d, (-.75, 8.25, 1.58), (1.32, 4.55, .62), (.12, -.15, 0), .004)
    return u
def s18b():
    S, n, k, c = _pt(36)
    def u(t, d):
        a = ease((t - .7) / .45) - ease((t - 1.35) / .4) * .8 + .6 * (ease((t - 1.9) / .35) - ease((t - 2.4) / .35)); tono_(n, t, k, (0, 6), 0); W_ = _baca_W(n); [W_.__setitem__(x, _QX(30 * a * u_) @ W_[x]) for x, u_ in [('spine_01', .5), ('spine_02', .8), ('spine_03', 1), ('neck_01', .8), ('head', .4), *((f'{b}_{q}', 1) for b in ('clavicle', 'upperarm', 'lowerarm', 'hand') for q in 'lr')]]; _tulis_W(n, W_); upd()
        for q, s in (('l', 1), ('r', -1)): tgn(n, q, titik(n, 'calf_' + q, False).lerp(titik(n, 'thigh_' + q, False), .24 + .12 * (1 - a)) + UP * .150, arah(n, (-.25 * s, -1, -.15)), (0, 0, -1), siku=arah(n, (.9 * s, .3, -.2)))
        n.ekspresi(kaget=.35 * a, sedih=.2, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-.30, 5.85, 1.10), (1.66, 4.66, .68), (.08, -.06, 0), .004)
    return u
def s19a():
    S, n, k, c = _pt(48); isi((.6, 5.4, 1.6), (1.9, 4.6, 1.1), 3, NE, .4)
    def u(t, d):
        tono_(n, t, k, (0, 0), 0); w = max(0, sin(t * 7.5)) * (t < 1.5); q = ease((t - .15) / .5); tatap(n, (-2.3, 4.0, 1.05), 1, badan=.1); n.kepala(z=-6, x=10 * (1 - q)) if 0 else None
        for k_, s in (('l', 1), ('r', -1)): tgn(n, k_, titik(n, 'calf_' + k_, False).lerp(titik(n, 'thigh_' + k_, False), .36) + UP * (.150 + .09 * (w if s < 0 else max(0, sin(t * 7.5 + 2)) * (t < 1.5))), arah(n, (-.25 * s, -1, -.15)), (0, 0, -1), siku=arah(n, (.9 * s, .3, -.3)))
        ucap_tokoh(n, 'PAK TONO', 's19a', t, kaget=.35, sedih=.3); n.rambut(t, 0); kam(c, t, d, (.38, 5.66, 1.26), (1.82, 4.66, .92), (.05, -.05, 0), .004)
    return u
def _kolong(g, t, p=(2.80, 5.76), ke=(1.2, 5.62)):
    """Suster ngesot diam di kolong ranjang, hanya kepalanya yang miring pelan."""
    merayap(g, 1.0, p, ke, rendah=1.0, dongak=14); g.r.location.z -= .03; upd(); return g
def s19b():
    S = Bangsal(.9, meja=False); S.nyala(.9); S.pasien('n1'); n = tono(); k = S.kursi['n1']; tono_(n, 0, k, (20, 0), 0); n.ekspresi(kaget=.3); n.rambut(0, 0); g = ngesot(tutup=False); c = Cam(46); lk = isi((1.45, 5.50, .16), (2.10, 5.72, .28), .95, BM, .16); _gelap_kolong(2.545, 5.7)
    def u(t, d): _kolong(g, t); tatap(g, (1.15, 4.95, .22), 1, badan=.0); q = ease((t - .25) / .9); W_ = _baca_W(g); W_['head'] = _QY(13 * q) @ W_['head']; _tulis_W(g, W_); g.ekspresi(senyum=.35 + .6 * q, kaget=.12, kedip=0); g.rambut(0, 0); kam(c, t, d, (.72, 5.42, .21), (2.15, 5.72, .25), (.20, .04, 0), .002)
    return u
def _gelap_kolong(x, y):
    """Tirai gelap di sekeliling kolong supaya tetap gelap walau neon menyala."""
    m = mat('kolong_gelap', (.004, .005, .007), .95); o = balok_([(x + .96, y, .22, .02, .95, .40), (x + .1, y + .47, .22, 1.9, .02, .40), (x, y, .424, 1.96, .93, .008)], m, 'kolong'); [q.__setitem__('tempel', 1) for q in o]; return o
# ---------- sampul
def s90c():
    S = Bangsal(0, meja=False, lepas='k1', bulan=1.25); k = S.kursi['k1']; n = vina(); duduk_t(n, 0, k); n.rambut(0, 0); h = TanganP('r'); m = mat('kolong_s', (.010, .013, .018), .9); balok_([(VX, 5.95, .44, 2.2, 1.1, .05)], m); bs = bahan('besi', (.47, .48, .46), metal=.3); K = Rakit(empty('kk')); [K.p(bs, [(VX + a, 5.42, 0), (VX + a, 5.42, .44)], .018, halus=False) for a in (-.52, .60)]; K.p(bs, [(VX - 1.1, 5.42, .40), (VX + 1.1, 5.42, .40)], .016, halus=False); K.jadi('kaki_r'); isi((VX + .5, 5.5, .36), (VX, 4.95, .05), 2.4, PG, .25); isi((VX - .7, 5.9, .30), (VX, 5.45, .10), 1.5, BM, .25); isi((VX + .5, 3.4, 1.0), (VX, 4.9, .1), 7, BM, .6); c = Cam(36)
    def u(t, d): p = V((VX + .05, 5.36, .100)); h.jari(13, 4); [h.L.h.tekuk('r', q, a, b, 10, w) for q, a, b, w in (('index', 4, 12, 12), ('middle', 8, 14, 3), ('ring', 12, 18, -7), ('pinky', 14, 20, -17))]; h.di(p, V((.42, -1, .16)), V((.12, .1, -1)), [p + V((-.07, .14, -.02)), p + V((-.17, .32, -.05)), p + V((-.34, .7, -.07))]); c.at((VX - .05, 6.20, .235), (VX + .0, 4.9, .235))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
