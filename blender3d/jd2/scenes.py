"""Jangan Dihitung Part 2. Memakai set, tokoh, dan mesin jd1. Jumlah anak di kelas = 5 (tanpa Gilang)."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(_D), 'jd1'))
from dasar import *; from dasar import _muat, _kaku
J1 = _muat('jd1_s', 'jd1'); from jd1_s import *; from jd1_s import _malam, _siluet_set, _urut
muat(_D); DUR = rencana('jd2'); ANAK5 = ('nia', 'wahyu', 'putri', 'danu', 'lala'); PT2 = 2
def anak5(K, rambut=.7, tanpa=()): return K.anak(*[k for k in ANAK5 if k not in tanpa], rambut=rambut, part=PT2)
def sandal_g(): s = P.sandal(0, 0, 0, gaya='selop', warna=(.03, .12, .34), tali=(.02, .07, .20), letak='satu', ukuran=.20); return s.e
def pegang_benda(n, k, e, p, F, N, R=None, siku=None, jari=(40, 24)):
    """Benda kecil di telapak: e ditaruh di titik p."""
    tgn(n, k, p, F, N, siku=siku); n.jari(k, *jari); e.location = Vector(p) + Vector(N).normalized() * .030; e.rotation_euler = R or (0, 0, 0)
def pegang_senter(n, sn, arah_, k='r', maju=.34, turun=.26, luar=.02):
    upd(); q = 1 if k == 'l' else -1; b = titik(n, 'upperarm_' + k, False); f = arah(n, (0, -1, 0)).normalized(); s_ = arah(n, (q, 0, 0)).normalized(); a = Vector(arah_).normalized(); p = b + f * maju - UP * turun + s_ * luar; N = -s_; tgn(n, k, p, a, N, siku=arah(n, (.5 * q, .5, -1))); n.jari(k, 62, 40); T = n.telapak(k).translation; sn.e.location = T + N * .022 + a * .02; sn.e.rotation_mode = 'QUATERNION'; sn.e.rotation_quaternion = a.to_track_quat('-Y', 'Z')
    if not hasattr(sn, 'sp'): sn.sp = light('SPOT', (0, 0, 0), 1500 * getattr(sn, 'kt', 1), KN, .03, angle=36, blend=.6, gl=False)
    sn.sp.location = sn.e.location + a * .16; sn.sp.rotation_mode = 'QUATERNION'; sn.sp.rotation_quaternion = a.to_track_quat('-Z', 'Y')
# ---------- s01-s03 mengejar
def s01a():
    H = _malam(); n = tari((-1.0, 5.6, 0), -pi / 2); sn = PR.senter(kuat=1, sudut=44); sn.kt = .35; isi((-4.6, 4.2, 2.4), (-2.6, 5.6, 1.1), 26, BU, .8); isi((-3.4, 7.4, 2.0), (-2.4, 5.6, 1.1), 9, BR, .6); c = Cam(34); T = max(3.0, DUR('s01a') * .80)
    def u(t, d): H.angin(t, .8); jalan(n, 'walk', (-.6, 5.55), (-3.75, 5.65), t, detik=T); n.kepala(z=10 * sin(t * 2.3), x=3); n.ekspresi(takut=.35, kedip=kd(t)); pegang_senter(n, sn, (-1, .10 + .22 * sin(t * 2.6), -.22)); n.rambut(t, .8); x = n.r.location.x; kam(c, t, d, (-7.1, 4.75, 1.28), (-2.2, 5.62, 1.16), (.25, 0, .03), .009)
    return u
def _s02(sud, psi0, kiri):
    H = Hutan('malam', seed=9); n = tari((.05, 2.2, 0), 0); muka(n, 8, (.45 * kiri, -.55, -.30), KN, .25); muka(n, 5, (-.7 * kiri, .2, .5), BU, .4); c = Cam(56)
    def u(t, d): q = sin(t * 1.5 + psi0); siap(n, t * 1.6, .05, 2.2, .18 * q); n.putar('spine_03', -3 * sin(t * 5.2)); n.kepala(z=34 * q, x=2 + 4 * sin(t * 2.1)); lirik(n, .0014 * q, 0); n.ekspresi(takut=.42, kaget=.10, kedip=kd(t)); n.rambut(t, .3); h = kepala_(n, .03); a = math.radians(sud); e = ease(t / d); x, y = shake(t, .007); c.at((h.x + sin(a) * (1.34 - .10 * e) + x, h.y - cos(a) * (1.34 - .10 * e), h.z + .02 + y), tuple(h - UP * .03))
    return u
def s02a(): return _s02(42, .3, 1)
def s02b(): return _s02(-46, 2.2, -1)
def s03a():
    H = Hutan('malam', seed=9); n = tari((-.30, .9, 0), pi); sn = PR.senter(kuat=1, sudut=40); isi((-1.3, 1.9, 2.5), (-.3, .9, 1.5), 16, BU, .6); isi((1.2, .2, 2.2), (-.3, .9, 1.3), 6, BU, .6); c = Cam(32)
    def u(t, d): a = .62 * sin(t * 1.7 - .8); siap(n, t, -.30, .9, pi - .4 * a); n.kepala(z=-26 * a, x=2); pegang_senter(n, sn, (sin(a), cos(a), .02), 'r', .36, .20); n.rambut(t, .2); kam(c, t, d, (.42, -.95, 1.62), (.02, 4.2, 1.28), (0, .16, 0), .006)
    return u
def s03b():
    H = Hutan('malam', seed=9); n = tari((-.22, 1.42, 0), pi); s = sandal_g(); isi((.5, 1.4, 1.5), (0, 2.0, 0), 9, KN, .25); isi((-.9, 2.8, 1.5), (0, 2.0, 0), 5, BU, .5); c = Cam(42); a = min(1.5, DUR('s03b') * .42)
    def u(t, d):
        q = ease((t - .35) / (a - .35)); w = ease((t - a - .15) / 1.1); sikap(n, 'jongkok', t * .3, di=(-.22, 1.42), rz=pi, tangan=None); n.putar('neck_01', 14); s0 = Vector((.05, 1.84, .012)); p = s0 + Vector((.04, .03, .27)) * w; s.location = p; s.rotation_euler = (-.5 * w, .15 * w, .5); hp = Vector((.05, 1.79, .22)).lerp(s0 + Vector((.0, -.035, .055)), q) + (p - s0) * w; tgn(n, 'r', hp, (.12, 1, -.35), (0, -.15, -1), siku=(.8, -.4, .3)); n.jari('r', 14 + 26 * q, 10 + 18 * q); n.rambut(t, .1); kam(c, t, d, (1.02, 2.28, .92), (.06, 1.82, .17), (-.08, -.03, -.03), .003)
    return u
# ---------- s04-s08 kelas pagi
def s04a():
    K = Kelas('siang'); A = anak5(K, .6); n = tari((0, 5.72, 0), 0); c = Cam(23)
    def u(t, d): anak_duduk(K, A, t, (0, 5.7, 1.45)); siap(n, t * .3, .0, 5.72, 0); n.kepala(z=-22 + 40 * ease(t / d), x=8); n.rambut(t, .05); kam(c, t, d, (-.02, 6.86, 2.78), (-.02, 4.15, .72), (0, -.10, -.03))
    return u
def s04b():
    K = Kelas('siang'); n = tari((-.10, 5.75, 0), 0); s = sandal_g(); muka(n, 6, (.5, -.7, .3), PG); isi((-.9, 4.7, 1.7), (-.1, 5.7, 1.1), 10, PG, .6); c = Cam(42)
    def u(t, d): q = ease((t - .2) / .7); w = ease((t - 1.3) / .8); siap(n, t * .3, -.10, 5.75, .05); n.kepala(z=-26 * q + 56 * w, x=10); lirik(n, -.0008 * q + .002 * w, 0); n.ekspresi(takut=.22, kedip=kd(t)); pegang_benda(n, 'r', s, Vector((-.14, 5.42, 1.06)), (.8, -.35, .1), (.1, -.35, 1), (.45, 0, .5), siku=(-.7, .2, -.9)); n.rambut(t, .05); kam(c, t, d, (.98, 4.35, 1.46), (-.08, 5.68, 1.22), (-.08, .10, 0))
    return u
def s05a():
    K = Kelas('siang'); A = K.anak('lala', part=PT2); n = A['lala']; K.duduk(n, 'lala', 0); isi((1.6, 5.4, 1.7), (.8, 4.4, 1.0), 9, PG, .5); c = Cam(56)
    def u(t, d): K.duduk(n, 'lala', t * .4); tatap(n, (-.15, 5.9, 1.5), 1); q = ease((t - .15) / .7); n.kepala(z=26, x=-12, y=15 * q); tangan_meja(n, K, 'lala'); ucap_tokoh(n, 'LALA', 's05a', t, senyum=.32); n.rambut(t, 0); h = kepala_(n, .02); kam(c, t, d, (h.x + .16, h.y + 1.46, h.z + .10), tuple(h - UP * .06), (-.03, -.12, 0))
    return u
def s05b():
    K = Kelas('siang'); A = anak5(K, .7); n = tari((.98, 6.12, 0), 0); c = Cam(27)
    def u(t, d): anak_duduk(K, A, t, (.75, 6.0, 1.45), kedip=False); siap(n, t * .3, .98, 6.12, -.35); n.rambut(t, .05); kam(c, t, d, (.30, 6.80, 2.02), (-.05, 3.0, .86), (-.02, -.22, -.04), .003)
    return u
def _abs(lens):
    K = Kelas('siang'); n = tari((1.58, 5.16, 0), pi); b = Absen(2); b.e.location = (*BA, .748); b.e.rotation_euler = (0, 0, .06); isi((.5, 5.3, 1.9), (*BA, .75), 5, PG, .5); return K, n, b, Cam(lens)
def s06a():
    K, n, b, c = _abs(46)
    def u(t, d): siap(n, t * .3, 1.56, 5.16, pi + .15); n.putar('spine_02', 16); n.putar('spine_01', 16); n.kepala(x=24); q = ease((t - .5) / 1.3); telunjuk(n, b.di(.62 - .22 * q, .55 - .275 * q, .012)); n.rambut(t, 0); kam(c, t, d, (1.20, 5.10, 1.50), (1.33, 5.60, .75), (.02, .06, -.12), .002)
    return u
def s06b():
    K, n, b, c = _abs(64)
    def u(t, d): siap(n, t * .3, 1.56, 5.16, pi + .15); n.putar('spine_02', 16); n.putar('spine_01', 16); n.kepala(x=24); telunjuk(n, b.di(.36 + .10 * sin(t * 9), .235, .010), (.055, -.095, .05)); n.jari('r', 34, 4) if 0 else None; n.rambut(t, 0); kam(c, t, d, (1.25, 5.33, 1.14), (1.31, 5.67, .755), (.0, .03, -.04), .002)
    return u
def s07a():
    K = Kelas('siang'); n = tari((.10, 5.85, 0), 0); b = Absen(2); muka(n, 6, (-.55, -.7, .25), PG); isi((-.9, 4.7, 1.9), (.1, 5.8, 1.3), 7, PG, .6); c = Cam(50)
    def u(t, d): q = ease((t - .05) / .8); siap(n, t * .3, .10, 5.85, .05); n.kepala(x=18 - 4 * q, z=-4); pegang_buku(n, b.e, .30 - .03 * q, 1.12 + .13 * q, .75 + .15 * q, .03); n.ekspresi(kaget=.45 * q, takut=.25 * q); n.rambut(t, .05); kam(c, t, d, (-.95, 4.62, 1.54), (.05, 5.80, 1.33), (.06, .10, 0))
    return u
def s07b():
    K, n, b, c = _abs(60)
    def u(t, d): siap(n, t * .3, 1.60, 5.10, pi + .15); n.putar('spine_02', 14); n.putar('spine_01', 14); n.kepala(x=24); telunjuk(n, b.di(.97, .955 - .02 * ease(t), .012), (.060, -.085, .055)); n.rambut(t, 0); kam(c, t, d, (1.24, 5.15, 1.18), (1.325, 5.495, .755), (.0, .06, -.09), .002)
    return u
def s08a():
    K = Kelas('siang'); A = anak5(K, .7); c = Cam(26)
    def u(t, d): anak_duduk(K, A, t, (1.15, 6.2, 1.42), kedip=False); kam(c, t, d, (.35, 6.80, 2.25), (.02, 2.85, .76), (-.45, -.12, -.10), .003)
    return u
def s08b():
    K = Kelas('siang'); n = tari((.10, 5.85, 0), 0); b = Absen(2); b2 = Absen(tutup=True); muka(n, 6, (.55, -.7, .25), PG); isi((-.9, 4.7, 1.9), (.1, 5.8, 1.3), 8, PG, .6); c = Cam(44); a = .75
    def u(t, d):
        siap(n, t * .3, .10, 5.85, .05); n.kepala(x=7, z=8 * sin(t * .9)); lirik(n, .0010 * sin(t * 1.3), 0); n.ekspresi(takut=.32, kedip=0); q, y, z = pegang_buku(n, b.e, .30, 1.12, .55, .02); tp = t > a; [setattr(o, 'hide_render', bool(tp)) for o in b.e.children_recursive]; [setattr(o, 'hide_render', not tp) for o in b2.e.children_recursive]; M = b.e.matrix_world.copy(); M.translation = q + z * .016; b2.e.matrix_world = M @ Matrix.Rotation(-.0, 4, 'Z'); w = ease(t / a); x_ = y.cross(z); tgn(n, 'r', q + z * (.10 * (1 - w) + .050) - x_ * (.10 * (1 - w)) - y * .02, (y * .3 + x_ * .9), -z, siku=arah(n, (-.8, .2, -.8))); n.jari('r', 8, 6); n.rambut(t, .05); kam(c, t, d, (.95, 4.45, 1.48), (.06, 5.80, 1.22), (-.06, .10, 0), .003)
    return u
# ---------- s09-s10 jemuran
class Jemur:
    """Samping rumah Gilang: sudut tembok, jemuran bambu, seragam kecil."""
    def __init__(s):
        suasana('siang'); TP._bulan('siang', (0, 4, 0)).data.energy *= .42; TP._tanah(-10, 10, -6, 16, rumput=1500, bersih=lambda x, y: abs(x) < 2.6 and -2 < y < 5, benih=8, dekat=10); dn = bahan('tembok', (.36, .30, .20)); balok_([(1.6, 5.2, 1.4, 5.0, .14, 2.8), (4.1, 7.2, 1.4, .14, 4.0, 2.8)], dn, 'rumah_g'); balok_([(1.6, 5.12, .32, 5.0, .02, .64)], bahan('tembok', (.16, .10, .07)), 'lis_g'); balok_([(1.6, 4.75, 2.86, 5.6, 1.3, .07)], bahan('tembikar', (.130, .058, .040), ('garis', (.070, .032, .024), .22)), 'atap_g'); P.jendela(1.9, 5.2, 0, gaya='kotak', sengkang=1.0); P.pot(-.5, 4.75, 0, tanaman='puring', seed=4); PR.sapu(3.2, 4.95, 0, gaya='lidi', miring=8)
        a = P.pohon(-4.6, 9.5, gaya='bambu', seed=11, tinggi=8); [P.salin(a, x, y, 0, r) for x, y, r in ((-6, 8, 40), (-3.2, 11, 100), (-6.8, 11.5, 200), (-1.4, 12.5, 260))]; P.pohon(-3.6, 4.6, gaya='pisang', seed=5)
        s.j = PR.jemuran(.15, 2.35, 0, 0, panjang=3.9, tinggi=1.62, baju=0, seed=2); s.k = []; f = lambda x: 1.62 - .10 * (1 - (x / 1.95) ** 2); s.f = f
        for x, w, h, m, jn in ((-1.45, .60, .80, bahan('kain', (.24, .13, .12), ('kotak', (.40, .30, .20), .09)), 'k'), (-.12, .36, .40, bahan('kain', (.36, .355, .33)), 'b'), (.36, .27, .26, bahan('kain', (.30, .02, .022)), 'c'), (1.30, .56, .72, bahan('kain', (.10, .18, .16)), 'k')):
            e = empty('jemur', (.15 + x, 2.35, f(x))); K = Rakit(e); PB = dict(b=[(-.5, 0), (-.80, -.40), (-.62, -.52), (-.46, -.30), (-.46, -1), (.46, -1), (.46, -.30), (.62, -.52), (.80, -.40), (.5, 0), (.16, 0), (0, -.07), (-.16, 0)], c=[(-.5, 0), (-.56, -1), (-.06, -1), (0, -.42), (.06, -1), (.56, -1), (.5, 0)], k=[(-.5, 0), (-.5, -1), (.5, -1), (.5, 0)])[jn]
            K.m(m, [(a_ * w, .004 * sin(i * 2), b_ * h) for i, (a_, b_) in enumerate(PB)], [list(range(len(PB)))]); [K.k(bahan('plastik', 'merah' if q > 0 else 'kuning'), q * w * .38, 0, .004, .010, .016, .045) for q in (-1, 1)]; o = K.jadi('kain_j'); [q.__setitem__('tempel', 1) for q in o]; s.k.append(e)
        light('AREA', (-1.5, -.5, 3.4), 60, PG, 1.6, target=(.1, 2.4, 1.1), gl=False)
    def angin(s, t, k=1): [e.rotation_euler.__setitem__(0, k * (.10 * sin(t * 1.9 + i * 1.3) + .05 * sin(t * 3.3 + i))) for i, e in enumerate(s.k)]
IB = (.02, 2.86)
def ibu_jemur(n, t, H, naik=1.0, q=1.0): siap(n, t * .3, .06, 2.80, 0); z = H.f(-.1); tgn(n, 'l', Vector((.20, 2.44, z + .02 - .25 * (1 - naik))), (-.1, -.7, .6), (0, -1, -.3) if 0 else (-.3, -.6, -.5), siku=(.8, .2, -.6)); n.jari('l', 38, 30); tgn(n, 'r', Vector((-.12, 2.44, z + .02)), (.1, -.7, .6), (.3, -.6, -.5), siku=(-.8, .2, -.6)); n.jari('r', 38, 30)
def s09a():
    H = Jemur(); m = ibu_g((.06, 2.8, 0), 0); n = tari((-2.4, .6, 0), pi / 2 + .5); c = Cam(31); T = max(2.6, DUR('s09a') + .2)
    def u(t, d): H.angin(t); ibu_jemur(m, t, H, ease(t / .8)); m.kepala(x=-4, z=-6); m.ekspresi(kedip=kd(t, 3)); m.rambut(t, .2); jalan(n, 'walk-female', (-2.3, .1), (-1.15, 1.35), t, detik=T); n.kepala(z=-6, x=2); n.rambut(t, .25); kam(c, t, d, (.95, -2.15, 1.72), (-.35, 2.5, 1.05), (-.05, .16, 0))
    return u
def s09b():
    H = Jemur(); m = ibu_g((.06, 2.8, 0), 0); isi((-.6, 1.4, 1.9), (0, 2.35, 1.4), 7, PG, .5); c = Cam(52)
    def u(t, d): H.angin(t, 1.5); ibu_jemur(m, t if t < .9 else .9, H, 1); q = 1 - ease((t - .55) / .35); m.jari('l', 38 + 8 * q * sin(t * 12), 30); m.kepala(x=6); m.rambut(t, .2); kam(c, t, d, (-.62, .98, 1.44), (.10, 2.40, 1.36), (.08, .10, 0), .003)
    return u
def s10a():
    H = Jemur(); m = ibu_g((.06, 2.8, 0), 0); n = tari((.30, 1.12, 0), pi); isi((-1.2, 1.0, 2.0), (.05, 2.7, 1.3), 9, PG, .6); c = Cam(40)
    def u(t, d): H.angin(t, .7); siap(m, t * .3, -.58, 2.72, .15); tgn(m, 'l', Vector((-.32, 2.44, 1.30)), (.5, -.8, .2), (-.3, .4, 0), siku=(.6, .3, -.8)); m.jari('l', 30, 24); q = ease((t - .6) / 1.0); m.kepala(x=14 - 4 * q, z=26, y=8 * q); m.ekspresi(sedih=.25 * q, kedip=kd(t, 2)); m.rambut(t, .2); siap(n, t * .3, .30, 1.12, pi + .45); n.kepala(z=-8); n.rambut(t, .2); kam(c, t, d, (.62, -.62, 1.62), (-.42, 2.7, 1.28), (-.10, .14, 0))
    return u
def s10b():
    H = Jemur(); m = ibu_g((.06, 2.8, 0), 0); isi((-1.2, 1.7, 1.6), (-.58, 2.7, 1.45), 5, PG, .4); p = m.o['mata'].data.materials[0]; c = Cam(66); am = mat('air_mata', (.6, .65, .68), .03, coat=1); h0 = m.m; E = [ball((q * .031, h0['cy'] - h0['b'] * .985, h0['ez'] - .0125), (.0085, .0022, .0020), am, None, 3) for q in (-1, 1)]; es = empty('am'); [setattr(o, 'parent', es) for o in E]; es['tempel'] = 1
    def u(t, d): H.angin(t, .7); siap(m, t * .3, -.58, 2.78, .20); q = ease((t - .8) / 1.2); m.kepala(x=14 - 9 * q, z=30 - 12 * q); lirik(m, .001 - .002 * q, -.0008); m.ekspresi(sedih=.62 * ease(t / 1.6), kedip=1 if 2.3 < t < 2.42 else 0); m.rambut(t, .2); [setattr(o, 'hide_render', True) for o in E]; hh = kepala_(m, .03); kam(c, t, d, (hh.x - .42, hh.y - 1.30, hh.z - .20), tuple(hh - UP * .01), (.05, .08, 0), .003)
    return u
# ---------- s11-s14 Pak Karso
KS2, TR2 = (-1.45, 5.95), (-.72, 5.50)
def s11a():
    K = Kelas('siang'); m = karso((*KS2, 0), 0); n = tari((*TR2, 0), 0); s = sandal_g(); psi = yaw((*TR2, 0), (*KS2, 0)); muka(n, 5, (.1, .8, .3), PG); isi((-.4, 6.7, 2.1), (-1.0, 5.7, 1.3), 9, PG, .6); c = Cam(37)
    def u(t, d): q = ease((t - .05) / .5); siap(n, t * .3, *TR2, psi); f = Vector((sin(psi), -cos(psi), 0)); pegang_benda(n, 'r', s, Vector((*TR2, 0)) + f * (.30 + .10 * q) + Vector((.10, .12, 1.10 + .05 * q)), f + UP * .1, UP - f * .4, (.5, 0, psi), siku=(.3, .8, -.8)); n.kepala(x=2); ucap(n, 's11a', t, takut=.35, kaget=.10); n.rambut(t, .05); w = ease((t - 1.1) / .5); siap(m, t * .3, *KS2, yaw((*KS2, 0), (*TR2, 0)) + .25 * w); m.kepala(x=22 - 14 * w, z=30 * w); m.ekspresi(takut=.3, kedip=kd(t, 3)); m.rambut(t, 0); kam(c, t, d, (-.28, 7.0, 1.52) if 0 else (-.28, 6.92, 1.50), (-1.00, 5.70, 1.20), (-.05, -.08, 0))
    return u
def s11b():
    H = Halaman('siang', rumput=.4, bambu=.4); m = karso((-1.62, 8.02, .14), pi); A = {'nia': nia((-2.45, 10.05, .14), 0), 'danu': danu((-1.92, 10.12, .14), 0)}; isi((-1.9, 9.7, 2.5), (-2.2, 10.0, 1.2), 45, PG, .5); isi((-.4, 7.2, 2.4), (-1.9, 8.6, 1.2), 14, PG, .8); c = Cam(36)
    def u(t, d):
        q = ease((t - .15) / min(1.2, d - .4)); H.p.buka(62 * (1 - q)); upd(); g = Vector(H.p.gagang('depan')); siap(m, t * .3, g.x - .07, g.y - .46, pi + .20); m.kepala(x=8, z=6); tgn(m, 'l', g + Vector((.03, -.045, 0)), (-.75, .55, 0), (.45, .85, 0), siku=(-.2, -.6, -1), gaya='genggam_gagang'); m.rambut(t, .1)
        for k, a in A.items(): siap(a, t * .3, *a.r.location[:2], .05); a.kepala(x=-4); a.rambut(t, 0)
        kam(c, t, d, (-2.75, 5.35, 1.72), (-2.05, 8.9, 1.32), (.05, .12, 0), .004)
    return u
K13, T13 = (-.35, 8.10), (.52, 7.72)
def _teras(hari='siang'): H = Halaman(hari, rumput=.5, bambu=.7); light('AREA', (.3, 4.2, 3.6), 58, PG, 3.0, target=(0, 8.6, 1.2), gl=False); return H
def _karso_dekat(sud, s, lens=60, serong=0):
    H = _teras(); m = karso((*K13, .14), 0); n = tari((*T13, .14), 0); psi = yaw((*K13, 0), (*T13, 0)); p = titik(m, 'head', False); light('AREA', (p.x + .5, p.y - .8, p.z + .35), 1.8, PG, .4, target=tuple(p), gl=False); c = Cam(lens)
    def u(t, d): H.angin(t); siap(m, t * .3, *K13, psi - .55); q = ease((t - .5) / .7); m.kepala(x=12, z=-18 - 10 * q); lirik(m, -.0020, -.0008); ucap_tokoh(m, 'PAK KARSO', s, t, sedih=.40, takut=.15); m.rambut(t, .1); siap(n, t * .3, *T13, yaw((*T13, 0), (*K13, 0))); n.rambut(t, .1); h = kepala_(m, .03); a = psi - .55 + math.radians(sud); e = ease(t / d); x, y = shake(t, .004); r = 1.38 - .10 * e; c.at((h.x + sin(a) * r + x, h.y - cos(a) * r, h.z + .02 + y), tuple(h - UP * .03))
    return u
def s12a(): return _karso_dekat(-82, 's12a', 50)
def s12b(): return _karso_dekat(-42, 's12b')
def topi_(): e = empty('topi'); e['tempel'] = 1; m = bahan('kain', (.045, .040, .034)); ball((0, 0, 0), (.095, .070, .030), m, e, 4); torus(.080, .012, m, e, (0, 0, -.012), 'Z', 40, 10, .8); return e
def s13a():
    H = _teras(); m = karso((*K13, .14), 0); n = tari((*T13, .14), 0); tp = topi_(); isi((-.2, 6.2, 2.0), (0, 7.9, 1.2), 6, PG, .7); c = Cam(40); r1 = yaw((*K13, 0), (*T13, 0))
    def u(t, d): H.angin(t); siap(m, t * .3, *K13, r1 - .75); m.kepala(x=30, z=0); m.ekspresi(sedih=.5, kedip=.45); f = arah(m, (0, -1, 0)).normalized(); r = arah(m, (-1, 0, 0)).normalized(); p = Vector((*K13, 1.12)) + f * .30; w = .018 * sin(t * 5); tp.location = p; tp.rotation_euler = (.5, .25 * sin(t * 5), m.r.rotation_euler.z); [(tgn(m, k, p + r * (q * (.085 + w)) + UP * .012, -r * q * .8 + f * .4, -r * q * .5 - UP * .7, siku=r * q * .8 - UP), m.jari(k, 44, 30)) for k, q in (('r', 1), ('l', -1))]; m.rambut(t, .1); siap(n, t * .3, *T13, yaw((*T13, 0), (*K13, 0))); n.kepala(x=4, z=8 * ease((t - .4) / .8)); n.ekspresi(takut=.2, kedip=kd(t)); n.rambut(t, .15); kam(c, t, d, (-.30, 5.55, 1.52), (.08, 7.95, 1.32), (.08, .10, 0))
    return u
def s13b():
    H = _teras(); m = karso((*K13, .14), 0); n = tari((*T13, .14), 0); psi = yaw((*T13, 0), (*K13, 0)); muka(n, 4, (-.7, -.6, .2), PG); c = Cam(62)
    def u(t, d): H.angin(t); siap(m, t * .3, *K13, .6); m.kepala(x=26); m.rambut(t, .1); siap(n, t * .3, *T13, psi); q = ease((t - .4) / 1.0); n.kepala(x=6 - 4 * q, z=-4); n.ekspresi(marah=.24 * q, sedih=.22, kedip=1 if 1.0 < t < 1.12 else 0); n.rambut(t, .15); h = kepala_(n, .03); kam(c, t, d, (h.x - 1.16, h.y - .62, h.z + .03), tuple(h - UP * .03), (.10, .05, 0), .003)
    return u
def s14a():
    H = _teras(); m = karso((*K13, .14), 0); p = titik(m, 'head', False); light('AREA', (p.x - .1, p.y - 1.1, p.z - .3), 2.0, PG, .5, target=tuple(p), gl=False); c = Cam(42); a = W('s14a', 'hutan', 2.1) + .35
    def u(t, d): H.angin(t); q = ease((t - a) / .9); siap(m, t * .3, *K13, .25 + 1.05 * q); m.kepala(x=2, z=-12 + 58 * q); lirik(m, .0016 * q, 0); ucap_tokoh(m, 'PAK KARSO', 's14a', t, takut=.42, sedih=.20); m.rambut(t, .1); h = kepala_(m, 0); kam(c, t, d, (.42, 6.55, .98), (h.x + .05, h.y, h.z - .02), (-.05, .08, 0))
    return u
def s14b():
    H = _teras(); n = tari((*T13, .14), 0); muka(n, 3.5, (-.4, -.8, .2), PG); c = Cam(56); a = W('s14b', 'duduk', 1.0) - .15
    def u(t, d): H.angin(t, .4); q = ease((t - a) / 1.5); siap(n, t * .3, *T13, -.75 + 1.25 * q); n.kepala(z=10 + 30 * q, x=2); lirik(n, .0016 * q, 0); n.ekspresi(kaget=.25 * q, takut=.40 * q, kedip=1 if a - .15 < t < a - .03 else 0); n.rambut(t, .15); h = kepala_(n, .02); kam(c, t, d, (h.x + .20, h.y - 1.52, h.z + .02), tuple(h - UP * .04), (.03, .12, 0), .003)
    return u
# ---------- s15-s16 lima wajah di kaca
XJ = dict(nia=-.54, wahyu=-.28, putri=.14, danu=.36, lala=.58); ZJ = .36; YJ = dict(nia=9.52, wahyu=9.86, putri=9.50, danu=9.84, lala=9.48)
def _jendela_anak(dekat=False):
    H = _teras(); kc = bpy.data.materials.new('kaca_t'); kc.use_nodes = True; nt = kc.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); mx = nt.nodes.new('ShaderNodeMixShader'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); gl = nt.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .08; gl.inputs['Color'].default_value = (.55, .62, .64, 1); tr.inputs['Color'].default_value = (.80, .86, .86, 1); mx.inputs[0].default_value = .05; nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(gl.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
    for j in H.j[:1]:
        for q in j.e.children_recursive:
            if q.type == 'MESH':
                for i, m in enumerate(q.data.materials):
                    if m and 'kaca' in m.name: q.data.materials[i] = kc
    A = {k: (lala((.2 + XJ[k], YJ[k], ZJ), 0, PT2) if k == 'lala' else ANAK[k]((.2 + XJ[k], YJ[k], ZJ + .07 * (k == 'danu')), 0)) for k in ANAK5}; light('AREA', (.2, 9.16, 2.40), 20, PG, .9, target=(.2, 9.75, 1.2), gl=False); light('AREA', (.2, 7.7, 1.2), 16, PG, .7, target=(.2, 9.6, 1.45), gl=False); return H, A
def _di_jendela(A, t, tuju):
    for k, n in A.items(): siap(n, t * .25, .2 + XJ[k], YJ[k], 0); tatap(n, tuju, 1); n.ekspresi(senyum=.38 if k == 'lala' else 0); n.rambut(t, 0)
def s15a():
    H, A = _jendela_anak(); n = tari((-.95, 6.9, 0), 0); isi((-2.0, 5.6, 1.9), (-.95, 6.9, 1.4), 5, PG, .6); c = Cam(40)
    def u(t, d): q = ease((t - .35) / .9); _di_jendela(A, t, (-.95, 6.9, 1.5)); siap(n, t * .3, -.95, 6.9, .6 + 2.0 * q); n.kepala(z=8 + 30 * q, x=2); n.ekspresi(takut=.3, kedip=kd(t)); n.rambut(t, .2); kam(c, t, d, (-1.55, 4.75, 1.50), (-.50, 7.6, 1.42), (.04, .10, 0))
    return u
def s15b():
    H, A = _jendela_anak(); n = tari((-.62, 6.35, 0), pi); c = Cam(46)
    def u(t, d): _di_jendela(A, 0, (-.35, 6.3, 1.5)); siap(n, t * .3, -.68, 6.35, pi - .25); n.kepala(z=-6); n.rambut(t, .15); kam(c, t, d, (-.18, 5.05, 1.62), (.16, 9.2, 1.60), (.08, .25, 0), .003)
    return u
def s16a():
    H, A = _jendela_anak(); c = Cam(50)
    def u(t, d): _di_jendela(A, t, (-1.3, 7.0, 1.55)); e = ease(t / d) * .6 + .4 * min(1, t / d); x = -.36 + 1.10 * e; a, b = shake(t, .003); c.at((x + .10 + a, 7.72, 1.64 + b), (x, 9.5, 1.58))
    return u
# ---------- s17-s19 sore
def s17a():
    H = Halaman('sore'); n = danu((-6.75, 5.9, 0), -pi / 2); isi((-5.0, 4.0, 2.4), (-6.7, 5.9, 1.0), 26, SR, .9); c = Cam(33)
    def u(t, d): H.angin(t, 1.0); siap(n, t * .3, -6.75, 5.9, -pi / 2); n.kepala(z=4); q = ease((t - .9) / .6); b = titik(n, 'upperarm_r', False); w = .10 * sin((t - .9) * 5.5) * q; tgn(n, 'r', b + Vector((-.10 - .04 * q, .18 + w, -.30 + .58 * q)), (0, .15 + w * 3, 1 if q > .3 else -.4), (-1, 0, 0), siku=(0, 1, -.7)); n.rambut(t, .3); kam(c, t, d, (-3.35, 4.35, 1.42), (-7.4, 6.2, 1.42), (-.22, .10, 0))
    return u
def s17b():
    H = Halaman('sore'); n = tari((-1.65, 7.95, .14), -.5); isi((-2.8, 6.2, 2.0), (-1.65, 7.9, 1.4), 5, SR, .6); c = Cam(44); T = 1.0
    def u(t, d): H.angin(t, .8); q = ease((t - .35) / .8); siap(n, t * .3, -1.65 , 7.95, -.55 - .55 * q); n.kepala(z=-6 - 14 * q, x=3); n.ekspresi(kaget=.30 * q, takut=.2, kedip=kd(t)); n.rambut(t, .3); kam(c, t, d, (-3.35, 6.55, 1.52), (-1.72, 7.92, 1.42), (.08, .06, 0))
    return u
def _gelap_bambu(): H = Hutan('malam', seed=15, rapat=1.25, lebar=.42); return H
def s18a():
    H = _gelap_bambu(); isi((1.0, .6, 2.4), (0, 4.2, 1.2), 26, BU, .9); c = Cam(42)
    def u(t, d): [e.e.__class__ for e in H.a[:1]]; kam(c, t, d, (.10, -.55, 1.36), (.02, 5.0, 1.42), (0, .75, .02), .004)
    return u
def s18b():
    H = _gelap_bambu(); L = Lengan('r', besar=1.22, tebal=.034); isi((.7, 1.6, 2.0), (.0, 3.3, 1.5), 10, BR, .5); isi((-1.1, 3.0, 2.4), (.0, 3.4, 1.4), 8, BU, .5); c = Cam(50)
    def u(t, d): a = .42 * sin(t * 3.1); p = Vector((.04 + .16 * a, 3.25, 1.58)); F = Vector((sin(a), -.10, cos(a))); L.curl(9, 5); tl(L, p, F, (0, -1, -.1), [p - F * .34 + Vector((0, .02, -.02)), Vector((.05, 3.45, .95)), Vector((.30, 4.2, .80)), Vector((.55, 5.6, 1.05)), Vector((.6, 7.4, 1.3))]); kam(c, t, d, (-.12, 1.35, 1.48), (.04, 3.3, 1.44), (.03, .12, 0), .003)
    return u
def s19a():
    H = Halaman('sore'); n = tari((-3.9, 4.6, 0), 0); c = Cam(28); sun = ball((-9.5, 24.5, 8.2), .95, mat('matahari', (1, .36, .12), 1, emit=(1, .34, .10), power=2.4, fog=False), None, 4); sun['tempel'] = 1
    def u(t, d): H.angin(t, 1.0); sun.location.z = -.35 * t; siap(n, t * .3, -3.9, 4.6, pi + .30); n.kepala(x=-10, z=6); n.rambut(t, .4); kam(c, t, d, (-3.05, 2.35, .78), (-5.2, 9.4, 3.35), (0, .10, 0))
    return u
def s19b():
    H = Halaman('sore'); n = tari((-3.9, 4.6, 0), -pi / 2 - .6); muka(n, 7, (-.8, -.1, .1), SR); c = Cam(56)
    def u(t, d): H.angin(t, 1.0); H.bl.data.energy = 2600 * (1 - .55 * ease(t / d)); q = ease((t - .7) / .9); siap(n, t * .3, -3.9, 4.6, -pi / 2 - .55); n.kepala(x=-8 + 12 * q, z=-6 + 14 * q); n.ekspresi(takut=.36 * q + .08, kedip=1 if .55 < t < .67 else 0); n.rambut(t, .5); h = kepala_(n, .02); kam(c, t, d, (h.x - 1.28, h.y - .66, h.z + .02), tuple(h - UP * .04), (.10, .06, 0))
    return u
# ---------- s20 pilihan
def s20a():
    H = Halaman('sore'); H.bl.data.energy *= .5; n = tari((-1.55, 7.55, .14) if 0 else (-.9, 6.3, 0), 0); muka(n, 7, (-.5, -.7, .2), SR); isi((.6, 5.0, 2.0), (-.9, 6.3, 1.3), 9, BU, .6); c = Cam(48)
    def u(t, d): H.angin(t, .8); q = ease((t - .2) / .7); w = ease((t - 1.2) / .6); siap(n, t * .3, -.9, 6.3, .1); n.kepala(z=-34 * q + 62 * w, x=2); lirik(n, -.0014 * q + .0026 * w, 0); n.ekspresi(takut=.36, kedip=kd(t)); n.rambut(t, .3); h = kepala_(n, 0); kam(c, t, d, (h.x + .42, h.y - 1.75, h.z + .04), tuple(h - UP * .08), (-.03, .10, 0))
    return u
def s20b():
    H = Halaman('sore', rumput=.5); H.bl.data.energy *= .4; H.p.buka(82); A = {'lala': lala((-2.42, 8.93, .14), 0, PT2), 'putri': putri((-1.98, 9.0, .14), 0)}; light('AREA', (-2.2, 9.6, 2.7), 26, KN, .8, target=(-2.2, 9.9, .6), gl=False); balok_([(-2.2, 10.45, 1.5, 2.4, .04, 2.7)], bahan('tembok', (.40, .37, .28)), 'dalam_t'); isi((-1.4, 7.0, 2.2), (-2.2, 8.9, 1.2), 9, BR, .6); c = Cam(44)
    def u(t, d):
        H.angin(t, .5)
        for i, (k, n) in enumerate(A.items()): siap(n, t * .3 + i, *((-2.42, 8.93) if k == 'lala' else (-1.98, 9.0)), .08); tatap(n, (-1.1, 6.6, 1.5), .9); n.ekspresi(senyum=.5 if k == 'lala' else 0, kedip=kd(t, i)); n.rambut(t, .1)
        kam(c, t, d, (-2.02, 6.05, 1.62), (-2.18, 8.95, 1.36), (-.02, .14, 0), .003)
    return u
def s20c():
    H = Hutan('malam', seed=9); isi((0, 1.0, 3.2), (0, 4.5, .4), 80, BU, 1.0); isi((.2, 8.5, 2.4), (0, 7.0, .3), 45, BU, .8); c = Cam(27)
    def u(t, d): kam(c, t, d, (0, -2.4, 1.52), (0, 5.0, 1.42), (0, .55, 0), .004)
    return u
def s90c():
    K = Kelas('siang', isian=.8); A = K.anak(*ANAK5, part=PT2); c = Cam(25)
    def u(t, d): anak_duduk(K, A, 0, (1.05, 6.3, 1.42), kedip=False); [n.ekspresi(senyum=.35 if k == 'lala' else 0) for k, n in A.items()]; c.at((.10, 6.84, 1.95), (.04, 3.0, 1.10))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
