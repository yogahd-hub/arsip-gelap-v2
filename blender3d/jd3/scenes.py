"""Jangan Dihitung Part 3. Kelas malam hari dengan tikar. Anak: 5 (Lala, Nia, Wahyu, Putri, Danu), sesudah lampu menyala tanpa Nia; Danu di pojok, Lala di meja guru."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(_D), 'jd1'))
from dasar import *; from dasar import _muat, _kaku
_muat('jd1_s', 'jd1'); from jd1_s import *; from jd1_s import _isi, _muka
muat(_D); DUR = rencana('jd3'); PT3 = 3; ANAK5 = ('lala', 'nia', 'wahyu', 'putri', 'danu')
TX = dict(lala=-1.24, nia=-.62, wahyu=0, putri=.62, danu=1.25); YT = 2.78; ZT = .022      # tempat tidur di tikar: kepala ke -y (y ~2), kaki ke papan tulis
TD = (2.02, 2.50); RT = pi + .08; HP_ = Vector((1.70, 2.40, .150))      # Tari bersandar di tembok kanan; titik genggaman tangan
SL = dict(lala=((.10, .16, .15), (.05, .08, .08)), nia=((.26, .10, .11), (.38, .26, .20)), wahyu=((.08, .12, .22), (.17, .22, .30)), putri=((.20, .16, .07), (.10, .07, .03)), danu=((.12, .17, .10), (.24, .28, .17)))
class KelasM(Kelas):
    """Kelas malam: tikar di tengah, bangku didorong ke pinggir. nyala(k) lampu; gelap = lampu padam, tinggal bulan."""
    def __init__(s, nyala=1.0, tanpa=(), buka=0, bulan=1.0, meja_jendela=True, bangku=True):
        super().__init__('malam', lampu=.62, tanpa=tanpa, bangku=False, buka=buka, isian=.5); s.bl.data.energy = 34 * bulan; s.b2 = light('AREA', (-2.1, 4.9, 2.4), 30 * bulan, BU, 1.0, target=(.6, 5.4, .8), gl=False); s.b3 = light('AREA', (.2, 3.0, 2.9), 7 * bulan, BU, 2.0, target=(.2, 3.0, 0), gl=False); s.c0 = s.R.cahaya.data.energy; s.B0 = [s.bl.data.energy, s.b2.data.energy, s.b3.data.energy]
        P.alas(0, YT - .02, 0, gaya='tikar', warna=(.34, .25, .11), ukuran=(3.35, 2.25))
        if bangku: [P.meja(x, y, 0, r, gaya='belajar', warna='jati', ukuran=(.86, .40, .60)) for x, y, r in ((-.55, .28, 0), (.36, .28, 0), (-2.12, 2.42, 90))]; [P.kursi(x, y, 0, r, gaya='makan', warna='jati', ukuran=(.38, .36, .34)) for x, y, r in ((-.62, .80, 0), (.30, .82, 0), (2.15, 4.35, 90), (2.15, 4.85, 90))]
        if meja_jendela: s.mj = P.meja(-2.12, 3.78, 0, 90, gaya='belajar', warna='jati', ukuran=(.98, .42, .92))
        s.nyala(nyala)
    def nyala(s, k): s.R.nyala(k); s.R.cahaya.data.energy = s.c0 * (.10 + .90 * k); [setattr(l.data, 'energy', e * (1.0 - .45 * k)) for l, e in zip((s.bl, s.b2, s.b3), s.B0)]
    def luar(s, ml):
        TP._tanah(-22, -2.5, -2, 14, rumput=900, benih=3, dekat=12); a = P.pohon(-9.0, 9.4, gaya='bambu', seed=11, tinggi=8); [P.salin(a, x, y, 0, r) for x, y, r in ((-9.4, 3.0, 40), (-11, 10.6, 100), (-11.6, 1.8, 200), (-8.6, 11.8, 20), (-17, 9.4, 80), (-17.5, 3.2, 10), (-20, 6.5, 50))]; light('AREA', (-6, 3, 6), 150, BU, 2.5, target=(-8, 6.5, 1), gl=False)
        PR.rumah_luar(-14.0, 6.6, 0, 90, warna='cokelat muda', ukuran=(3.4, 3.0, 2.5), cahaya='sore', seed=3); l_ = light('POINT', (-11.9, 6.3, 1.9), 60, KN, .15, gl=False); bl = ball((-11.95, 6.3, 1.95), .075, mat('bohlam_k', (1, .7, .35), 1, emit=(1, .66, .30), power=14, fog=False), None, 3); bl['tempel'] = 1
def tidurkan(n, k, t=0, miring=0): sikap(n, 'tidur', t * .4, di=(TX[k], YT), rz=pi, z=ZT, miring=miring); upd()
def selimuti(A): return {k: Selimut_([n], TX[k] - .27, TX[k] + .27, 2.34, 3.55, ZT - .006, *SL[k]) for k, n in A.items()}
def bantal_(k): return P.bantal(TX[k], 1.92, .012, warna='putih tulang') if hasattr(P, 'bantal') else None
def anak(k, r=.8): return lala((0, 0, 0), pi, PT3, rambut=r) if k == 'lala' else ANAK[k]((0, 0, 0), pi, rambut=r)
def duduk_tikar(n, k, t, rz=pi, y=None, tuju=None): sikap(n, 'duduk lantai', t, di=(TX[k], YT + .15 if y is None else y), rz=rz); n.r.location.z += .014; upd(); tuju and (tatap(n, tuju, 1), upd())
def tari_sandar(n, t, tangan=True, tegak_=0, kanan=True):
    """Tari duduk di lantai, punggung di tembok kanan, muka ke -x. Tangan kirinya (ke arah -y) di pangkuan, tangan kanan (ke +y)... tangan kiri memegang tangan di tikar."""
    sikap(n, 'duduk lantai', t * .5, di=TD, rz=RT); upd()
    if tangan: tgn(n, 'l', HP_ + Vector((.030, -.022, .034)), (-.60, .50, -.30), (-.20, .05, -1), siku=(-.2, -.9, .1)); n.jari('l', 34, 26)
def tangan_danu(n):
    """Tangan kanan Danu terulur di tikar ke titik genggaman."""
    tgn(n, 'r', HP_ + Vector((-.042, .012, -.026)), (.95, -.25, .05), (0, .1, 1), siku=(-.1, .8, -.6)); n.jari('r', 34, 24)
def jalur_kelas(): return [Vector(p) for p in ((1.32, 2.50, .080), (1.10, 2.60, .062), (.98, 2.80, .058), (.97, 3.10, .058), (.92, 3.72, .058), (.40, 4.02, .058), (-.35, 4.16, .058), (-.62, 4.66, .058), (-.10, 5.04, .060), (.62, 4.98, .075), (1.02, 5.06, .30))]
def pucat_genggam(L, t=0, rapat=1.0, jalur=None, maju=0):
    """Tangan pucat di tempat tangan Danu: telapak ke atas, jarinya melingkari tangan Tari."""
    L.curl(26 + 40 * rapat, 20 + 22 * rapat); tl(L, HP_ + Vector((-.044 + .9 * maju, .012 - .3 * maju, -.046)), (.95, -.25, .05), (0, .05, 1), jalur or jalur_kelas())
_JRR = tuple(f'{j}_{i}_r' for j in ('thumb', 'index', 'middle', 'ring', 'pinky') for i in ('01', '02', '03')) + ('lowerarm_r', 'hand_r')
def lala_meja(putus=True, kaki=True):
    """Lala duduk di atas meja guru menghadap ke kelas; lengan kanannya (sisi -x) menyambung ke lengan pucat panjang."""
    n = lala((1.30, 5.6, 0), 0, PT3); putus and topeng_kulit(n, _JRR); return n
def lala_di_meja(n, K, t, tuju=(1.9, 2.7, 1.0)):
    z = K.mg.atas; sikap(n, 'duduk', t * .4, di=(1.30, 5.62), z=z + .02, rz=0); upd(); tatap(n, tuju, 1); upd(); [n.putar('calf_' + k, (22 * sin(t * 3.0 + (0 if k == 'l' else pi)) + 26)) for k in ()]; b = titik(n, 'upperarm_r', False); tgn(n, 'r', b + Vector((-.10, -.30, -.26)), (-.2, -.8, -.5), (0, .4, -.9), siku=(-.5, .5, -.6)); p = Vector((1.55, 5.52, z + .03)); tgn(n, 'l', p, (.2, -1, 0), (0, 0, -1), siku=(.8, .5, 0)); upd(); a, e = titik(n, 'upperarm_r', False), titik(n, 'lowerarm_r', False); f = (titik(n, 'hand_r', False) - e).normalized(); return [e + f * .10, e + f * .02, e.lerp(a, .35)]
def lengan_lala(L, n, K, t, rapat=1.0, tarik=0):
    U = lala_di_meja(n, K, t); J = jalur_kelas()[:-1]; J = [Vector((p.x + .012 * sin(t * 1.3 + i), p.y + .012 * cos(t * 1.1 + i), p.z)) for i, p in enumerate(J)]; J += [Vector((U[0].x - .08, U[0].y - .16, .55))] + U
    if not tarik: pucat_genggam(L, t, rapat, J); return
    q = tarik * (len(J) - 6); i = int(q); f = q - i; p = J[i].lerp(J[i + 1], f); d = (J[i] - J[i + 1]).normalized(); L.curl(16, 10); tl(L, p + UP * .022 + d * .2, d, (0, 0, -1), J[i + 1:])
def kaki_selimut(A, y0=3.00, y1=3.92, dx=.31):
    """Anak yang duduk di tikar: kakinya tertutup selimut sampai lantai."""
    return {k: Selimut_([n], n.r.location.x - dx, n.r.location.x + dx, y0, y1, ZT - .006, *SL[k], atas=.56) for k, n in A.items()}
# ---------- s01-s03
def s01a():
    K = KelasM(); A = {k: anak(k, .6) for k in ANAK5}; [duduk_tikar(a, k, i) for i, (k, a) in enumerate(A.items())]; kaki_selimut(A); n = tari((-1.0, 4.75, 0), 0); c = Cam(21)
    def u(t, d):
        for i, (k, a) in enumerate(A.items()): duduk_tikar(a, k, t + i, tuju=(-1.0, 4.75, 1.45)); a.ekspresi(kedip=kd(t, i)); a.rambut(t, 0)
        siap(n, t * .3, -1.0, 4.75, .45); n.kepala(z=-16 + 34 * ease(t / d), x=14); n.ekspresi(takut=.25, kedip=kd(t, 3)); n.rambut(t, .05); kam(c, t, d, (1.62, 6.80, 2.62), (-.22, 3.30, .52), (-.10, -.16, -.06))
    return u
def s02a():
    K = KelasM(); n = tari((-.10, 5.25, 0), 0); muka(n, 6, (.6, -.5, .3), KN); isi((-.9, 4.6, 1.9), (-.1, 5.2, 1.4), 7, BU, .5); c = Cam(62)
    def u(t, d): x = _urut_(t, [(0, -.0026), (.9, -.0012), (1.6, .0002), (2.3, .0014), (3.0, .0026)]); siap(n, t * .3, -.10, 5.25, -.35); n.kepala(z=x * 5200, x=14); lirik(n, x, -.0006); n.ekspresi(takut=.28, kedip=1 if 1.9 < t < 2.0 else 0); n.rambut(t, .05); h = kepala_(n, .03); kam(c, t, d, (h.x + .95, h.y - 1.05, h.z + .0), tuple(h - UP * .03), (-.06, .08, 0), .003)
    return u
def _urut_(t, L):
    x = L[0][1]
    for a, b in zip(L, L[1:]): x += (b[1] - a[1]) * ease((t - b[0] + .12) / .30)
    return x
def s02b():
    K = KelasM(); A = {k: anak(k, .7) for k in ANAK5}; [duduk_tikar(a, k, .3 + i) for i, (k, a) in enumerate(A.items())]; kaki_selimut(A); c = Cam(24)
    def u(t, d):
        for i, (k, a) in enumerate(A.items()): duduk_tikar(a, k, .3 + i, tuju=(-.45, 5.6, 1.4)); a.ekspresi(senyum=.3 if k == 'lala' else 0); a.rambut(t, 0)
        kam(c, t, d, (.10, 6.55, 1.72), (0, 2.9, .52), (0, -.30, -.05), .003)
    return u
def s03a():
    K = KelasM(); n = tari((-1.86, 6.60, 0), 0); g = Vector(K.p.gagang('depan')); kc = empty('kunci'); kc['tempel'] = 1; m = mat('kunci_m', (.42, .36, .22), .3, metal=.9); torus(.014, .0032, m, kc, (0, 0, 0), 'Y', 24, 8); tube([(0, 0, -.012) if 0 else (.012, 0, 0), (.055, 0, 0)], .0036, m, kc, 8); [ball((.048, 0, -.007 * i), (.004, .002, .004), m, kc, 2) for i in (1,)]; ik = Vector((g.x - .035, g.y, g.z - .115)); balok_([(ik.x - .012, ik.y, ik.z + .03, .006, .052, .20)], bahan('besi', 'besi'), 'pelat'); isi((-1.35, 6.75, 1.75), tuple(ik), 12, KN, .4); c = Cam(50)
    def u(t, d): q = ease((t - .7) / .6); siap(n, t * .3, -2.05, 6.14, -pi / 2 - .15); n.putar('spine_01', 10); n.putar('spine_02', 10); n.kepala(x=26, z=-10); a = -1.5 * q; kc.location = ik + Vector((.050, 0, 0)); kc.rotation_euler = (a, 0, pi); tgn(n, 'r', ik + Vector((.105, -.010, -.004)), (-1, .06, -.06), (0, cos(a) * .3 - sin(a), -.2 + -cos(a) * .6), siku=(.8, .2, -.8)); n.pegang_kunci('r') if hasattr(n, 'pegang_kunci') else n.jari('r', 50, 40); n.rambut(t, 0); kam(c, t, d, (-1.66, 6.88, 1.58), (ik.x + .09, ik.y - .02, ik.z + .04), (-.05, -.04, -.06), .003)
    return u
def s03b():
    K = KelasM(meja_jendela=False); mj = P.meja(-1.5, 3.78, 0, 90, gaya='belajar', warna='jati', ukuran=(.98, .42, .92)); n = tari((-.9, 3.78, 0), -pi / 2); A = {k: anak(k, .7) for k in ('lala', 'nia')}; [duduk_tikar(a, k, i) for i, (k, a) in enumerate(A.items())]; kaki_selimut(A, y1=3.70); isi((-.6, 5.2, 2.2), (-1.6, 3.8, 1.0), 14, KN, .6); c = Cam(34); T = max(1.6, DUR('s03b') - .9)
    def u(t, d):
        q = min(1, t / T); q = q * q * (3 - 2 * q); x = -1.36 - .76 * q; mj.e.location.x = x; jalan(n, 'walk', (-.72, 3.78), (-1.48, 3.78), t, detik=T); n.putar('spine_01', 12); n.putar('spine_02', 10); n.kepala(x=8); upd(); [tgn(n, k, (x + .235, 3.78 + s_ * .20, .885), (-1, 0, .35), (-.4, 0, -1), siku=(.3, s_ * .9, -.5)) for k, s_ in (('l', -1), ('r', 1))]; n.rambut(t, .1)
        for i, (k, a) in enumerate(A.items()): duduk_tikar(a, k, t + i, tuju=(-1.6, 3.8, 1.1)); a.rambut(t, 0)
        kam(c, t, d, (.62, 5.62, 1.66), (-1.52, 3.55, .92), (-.08, -.08, 0))
    return u
# ---------- s04-s05 berbaring
def _rebah(kk, r=.8, mir=None):
    A = {k: anak(k, r) for k in kk}; [tidurkan(n, k) for k, n in A.items()]; [bantal_(k) for k in kk]; S = selimuti(A); return A, S
def _napas(A, t, melek=('danu',)):
    for i, (k, n) in enumerate(A.items()): tidurkan(n, k, t + i); n.ekspresi(kedip=0 if k in melek else 1); n.rambut(t, 0)
def s04a():
    K = KelasM(); A, S = _rebah(('nia', 'wahyu')); n = tari((-.31, 4.05, 0), 0); isi((.9, 2.6, 1.7), (-.3, 3.4, .5), 8, KN, .5); c = Cam(34)
    def u(t, d):
        _napas(A, t, ()); A['nia'].ekspresi(kedip=ease((t - .5) / .4)); A['nia'].rambut(t, 0); sikap(n, 'berlutut', t, di=(-.31, 4.05), rz=0); n.putar('spine_01', 20); n.putar('spine_02', 16); n.kepala(x=22, z=12); w = .035 * sin(t * 4)
        for q, k, x in (('r', 'nia', -.50), ('l', 'wahyu', -.12)): y = 3.52 + w; tgn(n, q, (x, y, S[k].z(x, 3.50) + .24 + w), (0, -1, -.05), (0, 0, -1), siku=(-.8 if q == 'r' else .8, .2, .1))
        n.rambut(t, .05); kam(c, t, d, (1.75, 1.02, 1.92), (-.22, 2.92, .30), (-.06, -.08, 0))
    return u
def s04b():
    K = KelasM(); A, S = _rebah(('putri', 'danu')); isi((1.9, 1.6, 1.4), (.95, 2.0, .2), 5, KN, .5); c = Cam(44)
    def u(t, d): _napas(A, t); A['putri'].ekspresi(kedip=ease((t - .4) / .6)); A['putri'].rambut(t, 0); e = ease(t / d); a, b = shake(t, .003); c.at((.72 + .38 * e + a, 3.02, 1.18 + b), (.68 + .42 * e, 2.08, .16))
    return u
def s04c():
    K = KelasM(tanpa=('plafon',)); [setattr(o, 'hide_render', True) for l in K.R.lampu for o in l.e.children_recursive if o.type == 'MESH']; A, S = _rebah(ANAK5, .6); c = Cam(26)
    def u(t, d): _napas(A, t); kam(c, t, d, (0, 1.78, 4.35), (0, 2.66, 0), (0, .06, -.35), .003)
    return u
def s05a():
    K = KelasM(); A, S = _rebah(('danu', 'putri')); n = tari((0, 1.3, 0), 0); isi((.3, 3.4, 1.8), (1.4, 2.3, .5), 9, KN, .6); c = Cam(33)
    def u(t, d): _napas(A, t); tari_sandar(n, t, False); n.kepala(z=52, x=20); lirik(n, .0008, -.0006); n.ekspresi(marah=.20, takut=.12, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (.02, 3.75, 1.12), (1.62, 2.30, .46), (.08, -.08, 0))
    return u
def s05b():
    K = KelasM(); A, S = _rebah(('danu',)); n = A['danu']; isi((.6, 2.7, 1.0), (1.2, 2.0, .2), 2.6, KN, .3); isi((1.9, 2.8, 1.0), (1.2, 2.0, .2), 1.8, BU, .3); c = Cam(64)
    def u(t, d): _napas(A, t); n.kepala(x=26, z=0); lirik(n, .0004, -.0012); n.ekspresi(kaget=.30, takut=.10); n.rambut(t, 0); h = kepala_(n, 0); kam(c, t, d, (h.x - .52, h.y + .92, h.z + .52), (h.x, h.y, h.z + .04), (.05, -.10, -.03), .002)
    return u
# ---------- s06 Lala
def _lala_duduk(L_, t, tuju): duduk_tikar(L_, 'lala', t, rz=pi - .55, y=2.55, tuju=tuju)
def s06a():
    K = KelasM(); n = anak('lala', 1); _lala_duduk(n, 0, None); Selimut_([n], -1.62, -.42, 2.60, 3.62, ZT - .006, *SL['lala'], atas=.62); A, S = _rebah(('nia',)); isi((-.4, 4.2, 1.5), (-1.2, 2.6, .8), 8, KN, .5); c = Cam(48)
    def u(t, d): _napas(A, t, ()); _lala_duduk(n, t, (.6, 4.3, 1.4)); n.ekspresi(); n.kepala(z=-14, x=-10, y=5 * sin(t * 2)); ucap_tokoh(n, 'LALA', 's06a', t, senyum=.62); n.rambut(t, 0); h = kepala_(n, 0); kam(c, t, d, (h.x + .18, h.y + 1.72, h.z + .16), (h.x + .06, h.y, h.z - .16), (-.05, -.10, 0))
    return u
def s06b():
    K = KelasM(); n = anak('lala', 1); _lala_duduk(n, .5, None); Selimut_([n], -1.62, -.42, 2.60, 3.62, ZT - .006, *SL['lala'], atas=.62); isi((-.5, 3.7, 1.2), (-1.2, 2.6, .5), 5, KN, .4); c = Cam(56)
    def u(t, d):
        _lala_duduk(n, .5, (.6, 4.3, .8)); f = arah(n, (0, -1, 0)).normalized(); l_ = arah(n, (1, 0, 0)).normalized(); b = titik(n, 'upperarm_l', False); H_ = b + f * .30 - l_ * .02 - UP * .20; tgn(n, 'l', H_, f * .8 - l_ * .6 + UP * .1, -UP, siku=l_ * .7 - UP * .7); upd(); e_ = titik(n, 'lowerarm_l', False); q = .5 + .5 * sin(t * 5.5); p = e_ + (titik(n, 'hand_l', False) - e_).normalized() * (.015 + .035 * q); tgn(n, 'r', p + f * .075 - l_ * .05 + UP * .015, l_ * .95 + UP * .15, -f, siku=-l_ * .7 - UP * .7 + f * .3); n.jari('r', 46, 36); n.rambut(t, 0); kam(c, t, d, (e_.x + .20, e_.y + .98, e_.z + .34), (e_.x - .02, e_.y + .06, e_.z + .0), (-.03, -.06, 0), .002)
    return u
# ---------- s07-s08 memegang tangan Danu
def s07a():
    K = KelasM(); A, S = _rebah(ANAK5, .6); n = tari((0, 0, 0), 0); c = Cam(28); T = DUR('s07a')
    def u(t, d): _napas(A, t); q = ease(t / 1.1); tari_sandar(n, t, False); n.r.location.z += .16 * (1 - q); n.putar('spine_01', 16 * (1 - q)); n.kepala(z=30, x=16); n.rambut(t, .1); kam(c, t, d, (-1.72, 4.72, 2.12), (1.02, 2.46, .42), (.12, -.10, -.06))
    return u
def _genggam_set(kunci_=KN, lens=54):
    K = KelasM(); A, S = _rebah(('danu',)); n = tari((0, 0, 0), 0); isi((1.25, 3.4, 1.3), tuple(HP_), 4.5, kunci_, .4); return K, A['danu'], S, n, Cam(lens)
def s07b():
    K, a, S, n, c = _genggam_set()
    def u(t, d): q = ease((t - .15) / .8); tidurkan(a, 'danu', t); tangan_danu(a); a.rambut(t, 0); tari_sandar(n, t, False); tgn(n, 'l', HP_ + Vector((.030 + .03 * (1 - q), -.022 - .05 * (1 - q), .034 + .16 * (1 - q))), (-.60, .50, -.30), (-.20, .05, -1), siku=(-.2, -.9, .1)); n.jari('l', 34 * q + 6, 26 * q); n.rambut(t, 0); kam(c, t, d, (1.28, 3.28, .88), (1.66, 2.40, .15), (.03, -.08, -.04), .002)
    return u
def _kantuk(n, t, a, b): return min(1, .15 + .45 * ease((t - a) / b) + .10 * sin(t * 2.1)) 
def s08a():
    K, a, S, n, c = _genggam_set(lens=50); muka(n, 4, (-.7, .5, .2), KN)
    def u(t, d): tidurkan(a, 'danu', t); tangan_danu(a); a.rambut(t, 0); tari_sandar(n, t); n.kepala(z=18, x=8 + 6 * ease(t / 2)); n.ekspresi(kedip=max(0, .30 * ease((t - .4) / 1.2)), marah=.08); n.rambut(t, 0); kam(c, t, d, (.62, 4.10, 1.06), (1.90, 2.48, .52), (.06, -.10, 0), .003)
    return u
def s08b():
    K, a, S, n, c = _genggam_set(lens=54); muka(n, 4, (-.7, .5, .2), KN)
    def u(t, d): tidurkan(a, 'danu', t); tangan_danu(a); a.rambut(t, 0); tari_sandar(n, t); q = ease((t - .4) / 1.6); n.kepala(z=-4, x=10 + 16 * q); n.ekspresi(kedip=.25 + .75 * ease((t - .9) / 1.2)); n.rambut(t, 0); kam(c, t, d, (.95, 3.30, .92), (1.98, 2.35, .74), (.06, -.05, 0), .003)
    return u
# ---------- s09-s13 gelap
def s09a():
    K = KelasM(); A, S = _rebah(ANAK5, .5); n = tari((0, 0, 0), 0); c = Cam(25); a = W('s09a', 'mati', 1.4)
    def u(t, d):
        k = 1 if t < a - .55 else (.25 + .75 * (int(t * 17) % 3 > 0)) if t < a + .1 else 0; K.nyala(k); _napas(A, t); tari_sandar(n, t); n.kepala(z=0, x=26); n.ekspresi(kedip=1); n.rambut(t, 0); kam(c, t, d, (-1.55, 5.35, 2.35), (.55, 2.55, .62), (.06, -.10, -.03))
    return u
def _gelap(lens=60, rambut_=1):
    K = KelasM(0, bulan=1.25); n = tari((0, 0, 0), 0); return K, n, Cam(lens)
def s09b():
    K, n, c = _gelap(58); muka(n, 5, (-.8, .3, .2), BU); a = W('s09b', 'ngetuk', .7)
    def u(t, d): tari_sandar(n, t); q = ease((t - a) / .18); w = ease((t - a - .5) / .5); n.kepala(z=34 * q - 44 * w, x=20 - 18 * q); lirik(n, .0014 * q - .003 * w, 0); n.ekspresi(kedip=1 - q, kaget=.65 * q, takut=.35 * q); n.rambut(t, .1); h = kepala_(n, .02); kam(c, t, d, (h.x - 1.10, h.y + .72, h.z + .05), tuple(h - UP * .03), (.08, -.04, 0), .003)
    return u
def s10a():
    K = KelasM(0, bulan=1.3); c = Cam(36)
    def u(t, d): kam(c, t, d, (.55, 3.55, 1.12), (-.10, 6.98, 1.52), (-.03, .35, .03), .004)
    return u
def s10b():
    K = KelasM(0, bulan=1.0); L = Lengan('r', kuku_=.034, besar=1.15); isi((-1.1, 5.9, 2.3), (-.25, 6.9, 1.6), 7, BU, .5); c = Cam(50); a = W('s10b', 'papan', 1.3) - .04
    def u(t, d): q = ease((t - .2) / .8); w = ease((t - a + .14) / .14) * (1 - .35 * ease((t - a - .1) / .4)); L.curl(20 + 8 * q, 14); y = 6.795 + .035 * w - .05 * (1 - q); tl(L, (-.22, y, 1.60), (.15, .82, .32 - .30 * w), (.05, .35, -1), [Vector((-.24, y - .30, 1.44)), Vector((-.10, 6.15, 1.02)), Vector((.45, 5.65, .55)), Vector((1.2, 5.0, .10)), Vector((2.0, 4.2, .06))]); kam(c, t, d, (-1.06, 6.18, 1.70), (-.20, 6.88, 1.58), (.10, .05, 0), .002)
    return u
def s11a():
    K, n, c = _gelap(46); muka(n, 4, (-.8, .2, -.1), BU)
    def u(t, d): tari_sandar(n, 0); n.putar('spine_03', -3 * ease(t / .6)); q = ease((t - 1.6) / 1.2); n.kepala(z=4 - 4 * q, x=-4); lirik(n, .0004, .0002); n.ekspresi(takut=.55, kaget=.25 * (1 - q)); n.rambut(t, .05); h = kepala_(n, 0); kam(c, t, d, (h.x - .98, h.y + 1.05, .36), (h.x, h.y, h.z - .06), (.07, -.06, .02), .002)
    return u
def s12a():
    K, n, c = _gelap(52); L = Lengan('r'); muka(n, 4.5, (-.8, .3, .1), BU)
    def u(t, d): tari_sandar(n, t); pucat_genggam(L, t, .35); n.kepala(z=6 + 4 * sin(t), x=2); ucap_tokoh(n, 'TARI BISIK', 's12a', t, takut=.45); n.rambut(t, .05); h = kepala_(n, 0); kam(c, t, d, (h.x - 1.28, h.y + .74, h.z + .10), (h.x - .05, h.y, h.z - .10), (.08, -.04, 0), .003)
    return u
def s12b():
    K, n, c = _gelap(60); muka(n, 5, (-.3, .8, .1), BU)
    def u(t, d): tari_sandar(n, t); n.kepala(z=-6, x=2); lirik(n, .0024 * ease((t - .2) / .5), -.0014); n.ekspresi(takut=.5, kedip=0); n.rambut(t, .05); h = kepala_(n, .02); kam(c, t, d, (h.x - .62, h.y + 1.12, h.z + .02), tuple(h - UP * .03), (.06, .03, 0), .003)
    return u
def _tangan_pucat(lens, kuat=1.0, terang_=0):
    K = KelasM(terang_, bulan=1.0); n = tari((0, 0, 0), 0); L = Lengan('r'); isi((1.25, 3.4, 1.2), tuple(HP_), 5.0 * kuat, BU if not terang_ else KN, .35); return K, n, L, Cam(lens)
def s12c():
    K, n, L, c = _tangan_pucat(54, .8)
    def u(t, d): tari_sandar(n, 0); q = ease((t - .55) / .9); pucat_genggam(L, t, .1 + .9 * q); n.rambut(t, 0); kam(c, t, d, (1.28, 3.24, .84), (1.65, 2.40, .15), (.03, -.08, -.04), .002)
    return u
def s13a():
    K, n, L, c = _tangan_pucat(56, 1.0)
    def u(t, d): tari_sandar(n, 0); q = ease((t - 1.2) / 1.2); pucat_genggam(L, t, .9 + .22 * q, None, .040); n.rambut(t, 0); kam(c, t, d, (1.46, 2.78, 1.20), (1.66, 2.38, .14), (.0, -.02, -.20), .002)
    return u
# ---------- s14-s15 lampu menyala
PJ = (-1.92, .62)
def danu_pojok(n, t): sikap(n, 'meringkuk', t, di=PJ, rz=pi - .62); upd()
def s14a():
    K = KelasM(0); n = danu((0, 0, 0), 0); isi((-.9, 1.8, 2.2), (*PJ, .5), 9, NE, .6); c = Cam(40); a = max(.35, W('s14a', 'nyala', .66) - .10)
    def u(t, d): K.nyala(0 if t < a else .5 if t < a + .10 else .15 if t < a + .20 else 1); danu_pojok(n, t); n.ekspresi(menangis=.0, sedih=.7, takut=.3) if 0 else n.ekspresi(sedih=.7, takut=.3); n.rambut(t, 0); kam(c, t, d, (.05, 2.55, 1.12), (-1.62, .78, .52), (-.16, -.16, -.02))
    return u
def s14b():
    K = KelasM(1); n = tari((0, 0, 0), 0); muka(n, 5, (-.8, .3, .2), KN); c = Cam(58)
    def u(t, d): tari_sandar(n, 0); n.putar('spine_03', 0, 0, 22); n.kepala(z=48, x=4); lirik(n, .0016, 0); q = ease((t - .3) / .6); n.ekspresi(kaget=.55 * q + .1, takut=.45, kedip=0); n.rambut(t, 0); h = kepala_(n, .02); kam(c, t, d, (h.x - .55, h.y + 1.18, h.z + .04), tuple(h - UP * .03), (.04, -.12, 0), .002)
    return u
def s15a():
    K, n, L, c = _tangan_pucat(52, .8, 1)
    def u(t, d): tari_sandar(n, 0); pucat_genggam(L, t, 1.05 + .05 * sin(t * 2)); n.rambut(t, 0); kam(c, t, d, (1.18, 3.30, .90), (1.62, 2.41, .15), (.03, -.10, -.05), .002)
    return u
# ---------- s16-s18 lengan panjang
def _set_lengan(kk=('wahyu', 'putri'), r=.7, tanpa=()):
    K = KelasM(1, tanpa=tanpa); A, S = _rebah(kk, r); S['nia'] = nia_kosong(); bantal_('nia'); bantal_('danu'); l_ = lala_meja(); L = Lengan('r'); return K, A, S, l_, L
def nia_kosong():
    """Selimut Nia kempis: tidak ada siapa-siapa di bawahnya."""
    return Selimut_([], TX['nia'] - .27, TX['nia'] + .27, 2.34, 3.55, ZT - .006, *SL['nia'])
def s16a():
    K, A, S, l_, L = _set_lengan(('putri',)); n = tari((0, 0, 0), 0); isi((.4, 3.9, 1.6), (1.0, 3.0, .1), 8, KN, .6); c = Cam(42)
    def u(t, d): _napas(A, t, ()); tari_sandar(n, 0); lengan_lala(L, l_, K, t); n.rambut(t, 0); l_.rambut(t, 0); e = ease(t / d); a, b = shake(t, .002); p = Vector((1.40, 2.45, .12)).lerp(Vector((.96, 3.20, .10)), min(1, e * 1.6)).lerp(Vector((.45, 3.95, .08)), max(0, e * 1.6 - .6) / 1.0); c.at((p.x - .42 + a, p.y + 1.30, 1.08 + b), tuple(p))
    return u
def s16b():
    K, A, S, l_, L = _set_lengan(tanpa=('plafon',)); [setattr(o, 'hide_render', True) for l in K.R.lampu for o in l.e.children_recursive if o.type == 'MESH']; n = tari((0, 0, 0), 0); c = Cam(27)
    def u(t, d): _napas(A, t, ()); tari_sandar(n, 0); lengan_lala(L, l_, K, t); n.kepala(z=10, x=6); n.rambut(t, 0); l_.rambut(t, 0); kam(c, t, d, (.42, 2.55, 4.75), (.42, 3.72, 0), (0, .45, 0), .003)
    return u
def s17a():
    K, A, S, l_, L = _set_lengan(()); isi((.3, 4.6, 1.5), (1.1, 5.4, .95), 7, KN, .5); c = Cam(50)
    def u(t, d): lengan_lala(L, l_, K, t); l_.rambut(t, 0); e_ = titik(l_, 'lowerarm_r', False); kam(c, t, d, (e_.x - .62, e_.y - .95, e_.z + .22 - .0), (e_.x + .01, e_.y, e_.z - .02), (.05, .06, .05), .002)
    return u
def _kaki_ayun(n, t):
    for k, f in (('l', 0), ('r', pi)): b = n.r.pose.bones['calf_' + k]; b.rotation_quaternion = b.rotation_quaternion @ Quaternion((1, 0, 0), math.radians(13 * sin(t * 3.2 + f)))
from mathutils import Quaternion
def s17b():
    K, A, S, l_, L = _set_lengan(()); isi((.6, 4.2, 2.2), (1.2, 5.5, 1.0), 9, KN, .6); c = Cam(34)
    def u(t, d): lengan_lala(L, l_, K, t); _kaki_ayun(l_, t); l_.ekspresi(senyum=.75, kedip=kd(t)); l_.rambut(t, .1); kam(c, t, d, (.15, 3.05, 1.66), (.98, 5.45, .80), (.06, .18, 0))
    return u
def s18a():
    K, A, S, l_, L = _set_lengan(()); muka_l = isi((.7, 4.6, 1.7), (1.25, 5.55, 1.2), 8, KN, .5); c = Cam(42)
    def u(t, d): lengan_lala(L, l_, K, t, 1, .12 + .80 * min(1, t / d)); _kaki_ayun(l_, t); l_.kepala(z=-12, x=-6, y=9 * sin(t * 1.6)); ucap_tokoh(l_, 'LALA', 's18a', t, senyum=.70); l_.rambut(t, .1); kam(c, t, d, (.35, 3.90, 1.74), (1.12, 5.5, 1.00), (.05, .10, 0))
    return u
# ---------- s19-s20
def s19a():
    K = KelasM(1, tanpa=('plafon',)); [setattr(o, 'hide_render', True) for l in K.R.lampu for o in l.e.children_recursive if o.type == 'MESH']; A = {k: anak(k, .8) for k in ('wahyu', 'putri')}; [bantal_(k) for k in ('nia', 'wahyu', 'putri')]; [tidurkan(n, k) for k, n in A.items()]; S = selimuti(A); S['nia'] = nia_kosong(); c = Cam(36)
    def u(t, d): 
        for i, (k, n) in enumerate(A.items()): tidurkan(n, k, t + i); q = ease((t - .5 - .5 * i) / .5); n.kepala(x=18 * q, z=(20 if k == 'wahyu' else 26) * q); n.ekspresi(kedip=1 - q, takut=.2 * q); n.rambut(t, 0)
        kam(c, t, d, (-.02, 2.05, 3.55), (-.02, 2.72, 0), (-.12, 0, -.35), .003)
    return u
def s19b():
    K = KelasM(1); n = tari((0, 0, 0), 0); S = nia_kosong(); bantal_('nia'); isi((-.1, 3.3, 1.3), (-.6, 2.7, .1), 6, KN, .4); c = Cam(56); a = W('s19b', 'nia', 1.1)
    def u(t, d): sikap(n, 'berlutut', t, di=(.10, 2.62), rz=-pi / 2); n.r.location.z -= .34; n.putar('spine_01', 30); n.putar('spine_02', 24); q = ease((t - .35) / .6); w = .02 * sin(max(0, t - 1.1) * 7) * ease((t - 1.1) / .3); [tgn(n, k, (-.50 - .06 * (k == 'l') + w, 2.62 + s_ * .13, .055 + .16 * (1 - q)), (-1, s_ * -.1, -.05), (0, 0, -1), siku=(.4, s_ * .8, .1)) or n.jari(k, 8, 4) for k, s_ in (('l', -1), ('r', 1))]; n.kepala(x=26); n.rambut(t, .05); kam(c, t, d, (-1.05, 3.30, .82), (-.50, 2.63, .08), (.04, -.06, -.04), .003)
    return u
def s20a():
    K = KelasM(1); n = tari((0, 5.0, 0), 0); muka(n, 5.5, (-.5, -.7, .2), KN); isi((.9, 4.4, 1.8), (0, 5, 1.3), 7, BU, .5); c = Cam(48)
    def u(t, d): q = ease((t - .15) / .6); w = ease((t - 1.1) / .5); siap(n, t * .3, 0, 5.0, .05); n.kepala(z=-40 * q + 70 * w, x=2); lirik(n, -.0014 * q + .0026 * w, 0); n.ekspresi(takut=.45, kedip=kd(t)); n.rambut(t, .1); h = kepala_(n, 0); kam(c, t, d, (h.x + .30, h.y - 1.75, h.z + .04), tuple(h - UP * .08), (-.03, .10, 0))
    return u
def s20b():
    K = KelasM(1, buka=95); K.nyala(.45); c = Cam(36)
    def u(t, d): kam(c, t, d, (.95, 5.95, 1.42), (-2.4, 6.05, 1.22), (-.40, .01, 0), .004)
    return u
def s20c():
    K = KelasM(1); K.nyala(.7); pg = P.pintu(1.30, -.02, 0, 180, gaya='tua', warna=(.17, .115, .065), ukuran=(.66, 1.62)); isi((.6, 2.0, 1.9), (1.3, .1, .9), 9, KN, .5); g = Vector(pg.gagang('depan')); c = Cam(44)
    def u(t, d): kam(c, t, d, (g.x - .10, 2.75, 1.12), (g.x, 0, g.z + .06), (.04, -.42, 0), .003)
    return u
def s90c():
    K, n, L, c = _tangan_pucat(40, 2.6); K.bl.data.energy *= 1.3; muka(n, 7, (-.7, .6, .1), BU); isi((.2, 4.2, 1.8), (1.0, 2.8, .1), 16, BU, .8)
    def u(t, d): tari_sandar(n, 0); J = [Vector(p) for p in ((1.34, 2.52, .085), (1.02, 2.78, .06), (.78, 3.25, .06), (.30, 3.42, .06), (-.40, 3.05, .06), (-1.3, 2.2, .06), (-2.1, 1.0, .06))]; pucat_genggam(L, 0, 1.0, J); n.kepala(z=26, x=24); lirik(n, .0006, -.0012); n.ekspresi(takut=.5, kaget=.35); n.rambut(t, 0); c.at((.42, 4.62, 1.10), (1.52, 2.62, .74))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
