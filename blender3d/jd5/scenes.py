"""Jangan Dihitung Part 5 (tamat). Memakai jd1-jd4. Baru di sini: anak duduk berjajar di hutan, Lala berubah, lengan melingkar, bambu menutup, Tari kedua (jd5/tokoh.blend = model Tari yang sama, lengan pendek di bawah kemeja yang dipotong)."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(_D), 'jd1'))
from dasar import *; from dasar import _muat, _kaku, _ikut_kepala
_muat('jd1_s', 'jd1'); from jd1_s import *; from jd1_s import _malam
_muat('jd2_s', 'jd2'); from jd2_s import pegang_senter, pegang_benda, sandal_g
_muat('jd3_s', 'jd3'); J4 = _muat('jd4_s', 'jd4'); from jd4_s import *; from jd4_s import G4, _JR
muat(_D); DUR = rencana('jd5'); LIMA = ('gilang', 'nia', 'wahyu', 'putri', 'danu')
def hutan5(kuat=1.0, **k): H = Hutan('malam', seed=9, **k); isi((0, 1.2, 3.2), (0, 3.6, .4), 34 * kuat, BU, 1.2); return H
def senter_(kt=1.0): s = PR.senter(kuat=1, sudut=40); s.kt = kt; return s
def tari_dua(loc=(0, 0, 0), rz=0, f=.42):
    """Tari kedua: model yang sama, lengan kemejanya kependekan."""
    n = orang('tari_k', loc, rz, berkas=_D); H = n.m; tb = _D + '/tokoh.blend'
    with bpy.data.libraries.load(tb) as (a, b): b.objects = [o for o in a.objects if o == 'tari_p.baju']
    src = b.objects[0]; o = n.o['baju']; me = src.data; ms = list(o.data.materials); o.data = me; me.materials.clear(); [me.materials.append(m) for m in ms]; bpy.data.objects.remove(src); potong_lengan(n, f)
    e = empty('ikat2'); e['tempel'] = 1; m = mat('ikat_t', (.014, .012, .011), .42, color2=(.034, .027, .022), nscale=80, stretch=(1, 1, .1), bump=.5, bscale=200); y = H['cy'] + H['b'] * 1.10; z = H['ez'] + .045; torus(.013, .0055, mat('karet_t', (.10, .16, .24), .7), e, (0, y + .004, z), 'Y', 20, 8); ball((0, y + .018, z - .012), (.019, .016, .022), m, e, 3); return _ikut_kepala(n, [e])
# ---------- s01-s04
def s01a():
    H = hutan5(1.2); n = tari(); m = karso(); sn = senter_(.35); tp = Teplok(kuat=1.1); isi((1.3, .3, 2.0), (0, 2.8, 1.2), 12, BR, .7); c = Cam(30); T = max(3.0, DUR('s01a') + .3)
    def u(t, d): jalan(n, 'walk-female', (-.18, 4.3), (-.12, 2.2), t, detik=T); n.kepala(z=22 * sin(t * 1.6), x=2); n.ekspresi(takut=.3, kedip=kd(t)); pegang_senter(n, sn, (.10 * sin(t * 1.7), -1, -.16)); n.rambut(t, .2); jalan(m, 'walk', (.30, 5.35), (.30, 3.2), t, detik=T, mulai=.4); bawa_teplok(m, tp, t, 'r', .34, .06); m.kepala(z=-16 * sin(t * 1.3), x=4); m.ekspresi(sedih=.3, kedip=kd(t, 2)); m.rambut(t, .1); kam(c, t, d, (.35, -1.5, 1.50), (0, 3.7, 1.22), (-.05, .20, 0), .006)
    return u
def s02a():
    H = hutan5(); n = tari((.05, 2.6, 0), 0); muka(n, 8, (.55, -.35, -.2), KN, .3); muka(n, 6, (-.6, .3, .5), BU, .4); c = Cam(58)
    def u(t, d): q = sin(t * 1.4 + .4); siap(n, t * 1.4, .05, 2.6, .25 * q); n.kepala(z=-14 + 20 * q, x=2); lirik(n, .0014 * q, 0); n.ekspresi(takut=.35, kedip=kd(t)); n.rambut(t, .25); h = kepala_(n, .02); kam(c, t, d, (h.x + 1.24, h.y - .60, h.z + .02), tuple(h - UP * .03), (-.06, .06, 0), .006)
    return u
def s02b():
    H = hutan5(1.2); n = tari(); m = karso(); sn = senter_(.6); tp = Teplok(kuat=.9); isi((-1.0, 1.8, 2.0), (0, 3.0, 1.3), 9, BR, .6); c = Cam(38); T = max(2.4, DUR('s02b') + .2)
    def u(t, d): q = ease((t - .5) / .45) * (1 - ease((t - 1.7) / .45)); jalan(n, 'walk-female', (-.12, 2.7), (-.10, 3.7), t, detik=T); n.putar('spine_03', 0, 0, -30 * q); n.kepala(z=-72 * q, x=2); n.ekspresi(sedih=.2, takut=.2, kedip=kd(t)); pegang_senter(n, sn, (.05, 1, -.10), 'l'); n.rambut(t, .2); jalan(m, 'walk', (.42, .95), (.42, 1.75), t, detik=T); bawa_teplok(m, tp, t, 'r', .34, .10); m.kepala(x=3); m.rambut(t, .1); a, b = shake(t, .006); y = m.r.location.y; c.at((-.06 + a, y - 1.45, 1.66 + b), (.05, y + 2.0, 1.32))
    return u
def s03a():
    H = hutan5(1.2); n = tari(); sn = senter_(.9); isi((1.0, .2, 2.0), (0, 2.6, 1.4), 12, BR, .6); c = Cam(42); T = max(2.8, DUR('s03a') + .3)
    def u(t, d): jalan(n, 'walk-female', (-.05, 3.4), (-.05, 2.3), t, detik=T); q = ease((t - .2) / .8); n.kepala(z=18 * sin(t * 1.5), x=-6); pegang_senter(n, sn, (.25 * sin(t * 1.6), -1, -.05 - .22 * q), 'r', .24, .26 - .52 * q, .10); n.ekspresi(takut=.25, kedip=kd(t)); n.rambut(t, .25); a, b = shake(t, .006); y = n.r.location.y; c.at((-.62 + a, y - 2.25, 1.42 + b), (-.02, y, 1.42))
    return u
def s03b():
    H = hutan5(); n = tari((0, 2.4, 0), 0); s = sandal_g(); isi((.8, 1.5, 1.6), (.2, 2.1, 1.0), 6, KN, .35); isi((-.8, 1.6, 1.5), (.1, 2.1, 1.0), 4, BU, .4); c = Cam(54)
    def u(t, d): siap(n, t * 1.2, 0, 2.4, .1); g = .5 + .5 * sin(t * 2.2); p = Vector((.13, 2.06, 1.02 + .012 * sin(t * 4.4))); pegang_benda(n, 'l', s, p, (-.75, -.45, .1), (0, -.35, 1), (.35, 0, .9), siku=(.7, .3, -.9), jari=(40 + 10 * g, 26)); n.rambut(t, .1); kam(c, t, d, (.62, 1.18, 1.42), (.08, 2.08, 1.04), (-.05, .08, -.03), .004)
    return u
def s04a():
    H = hutan5(1.1); n = tari((0, 3.0, 0), 0); sn = senter_(.6); muka(n, 8, (.6, -.6, .1), KN); isi((-.9, 2.0, 1.8), (0, 3.0, 1.4), 8, BU, .5); c = Cam(48)
    def u(t, d): q = sin(t * 1.25); siap(n, t, 0, 3.0, .30 * q); n.putar('spine_03', -5 * abs(sin(t * 2.4))); n.kepala(z=34 * q, x=-6); ucap(n, 's04a', t, teriak=.0, takut=.45); pegang_senter(n, sn, (.4 * q, -1, -.05), 'r', .30, .14); n.rambut(t, .35); h = kepala_(n, 0); kam(c, t, d, (h.x - 1.02, h.y - 1.42, h.z + .02), (h.x, h.y, h.z - .12), (.06, .10, 0), .006)
    return u
def s04b():
    H = hutan5(1.3); n = tari((0, 2.4, 0), pi); sn = senter_(1.3); isi((.9, 1.2, 2.0), (0, 2.4, 1.2), 10, BR, .6); c = Cam(36)
    def u(t, d): q = sin(t * 1.5 + .4); siap(n, t, 0, 2.4, pi + .25 * q); n.kepala(z=26 * q, x=-4); ucap(n, 's04b', t, takut=.4); pegang_senter(n, sn, (-.35 * q, 1, -.05), 'r', .30, .10); n.rambut(t, .35); kam(c, t, d, (-.62, .15, 1.62), (.12, 3.6, 1.22), (.0, .22, 0), .007)
    return u
def s04c():
    H = hutan5(); n = tari((-.10, 2.75, 0), 0); s = sandal_g(); s2 = sandal_g(); s2.scale = (-1, 1, 1); s2.location = (.13, 2.22, .012); s2.rotation_euler = (0, 0, .5); isi((.6, 1.6, 1.8), (.05, 2.3, .3), 11, KN, .35); isi((-.9, 1.7, 1.6), (0, 2.3, .3), 6, BU, .5); c = Cam(44)
    def u(t, d): siap(n, t * .4, -.10, 2.85, 0); n.putar('spine_01', 18); n.putar('spine_02', 12); n.kepala(x=30); q = ease((t - .3) / 1.1); p = Vector((-.10, 2.36, .86 - .10 * q)); pegang_benda(n, 'l', s, p, (-.75, -.45, 0), (0, -.25, 1), (.3, 0, .9), siku=(.7, .4, -.9)); n.rambut(t, .1); kam(c, t, d, (.02, 1.95, 2.18), (.04, 2.32, .05), (.02, .02, -.18), .003)
    return u
# ---------- s05-s07
XD = dict(gilang=-1.10, nia=-.55, wahyu=0, putri=.56, danu=1.12); YD = 4.6
class Berjajar:
    """Lima anak duduk rapi di sebatang bambu tebal; semak rendah di depan kaki."""
    def __init__(s, kk=LIMA, rambut=.8, semak=True):
        K = Rakit(empty('batang_d')); m = bahan('kulit', (.16, .155, .075)); [K.p(m, [(-1.65, YD + .04 + d, z), (1.65, YD + .04 + d, z)], .072, .072, 14, False) for d, z in ((-.075, .072), (.075, .072), (0, .205))]; [K.p(bahan('kulit', (.24, .23, .14)), [(x - .01, YD + .04, .205), (x + .01, YD + .04, .205)], .078, .078, 14, False) for x in (-1.25, -.80, -.28, .30, .84, 1.36)]; K.jadi('batang_d'); s.A = {k: ANAK[k]((XD[k], YD, 0), 0, rambut=rambut) for k in kk}
        if semak: a = P.pohon(-.95, YD - .74, 0, gaya='semak', seed=6, tinggi=.60); [P.salin(a, x, y, 0, r_, q) for x, y, r_, q in ((-.40, YD - .78, 80, .95), (.15, YD - .72, 190, 1.0), (.70, YD - .78, 30, .95), (1.20, YD - .73, 250, 1.0), (-1.45, YD - .7, 300, .9), (1.65, YD - .6, 130, .9))]
    def duduk(s, k, t, q=0):
        n = s.A[k]
        if q <= 0: sikap(n, 'duduk', t, di=(XD[k], YD), z=.30, rz=0)
        elif q >= 1: siap(n, t, XD[k], YD - .34, 0)
        else: sikap(n, 'duduk', t, di=(XD[k], YD), z=.30, rz=0, lanjut=('berdiri', q, dict()))
        upd()
def s05a():
    H = hutan5(1.1, lebar=1.75); B_ = Berjajar(rambut=.7); sn = light('SPOT', (.35, .3, 1.35), 1500, KN, .04, angle=34, blend=.8, gl=False); sn.rotation_mode = 'QUATERNION'; isi((0, 2.4, 2.4), (0, 4.6, .8), 14, BU, 1.0); c = Cam(26)
    def u(t, d): q = ease((t - .15) / 1.3); sn.rotation_quaternion = Vector((-.62 * (1 - q) - .08, 1, -.13)).to_track_quat('-Z', 'Y'); [(B_.duduk(k, i), n.kepala(x=0), n.ekspresi(kedip=0), n.rambut(t, .1)) for i, (k, n) in enumerate(B_.A.items())]; kam(c, t, d, (.42, .35, 1.52), (.02, 4.6, .82), (-.10, .30, 0), .005)
    return u
def s05b():
    H = hutan5(1.0, lebar=1.75); B_ = Berjajar(('gilang', 'nia')); n = B_.A['gilang']; isi((-.4, 3.5, 1.1), (-1.1, 4.5, .95), 6, KN, .35); isi((-2.0, 3.7, 1.5), (-1.1, 4.5, .95), 4, BU, .4); c = Cam(60)
    def u(t, d): [(B_.duduk(k, i), a.kepala(x=0), a.ekspresi(kedip=0), a.rambut(t, .15)) for i, (k, a) in enumerate(B_.A.items())]; h = kepala_(n, .02); kam(c, t, d, (h.x + .72, h.y - 1.12, h.z + .04), tuple(h - UP * .03), (-.10, .16, 0), .003)
    return u
def s06a():
    H = hutan5(1.1, lebar=2.5); B_ = Berjajar(('nia', 'wahyu', 'putri'), semak=False); n = tari((.02, 3.25, 0), pi); isi((-1.0, 2.8, 1.8), (0, 4.4, .9), 13, KN, .6); isi((1.4, 3.0, 2.0), (0, 4.0, .9), 9, BU, .6); a1 = P.pohon(-.36, YD - .60, 0, gaya='semak', seed=6, tinggi=.34); P.salin(a1, .42, YD - .62, 0, 100, 1); c = Cam(29); T = {'nia': .7, 'putri': 1.5}
    def u(t, d):
        sikap(n, 'berlutut', t, di=(.05, 3.05), rz=pi); n.kepala(z=24 - 46 * ease((t - 1.2) / .4), x=-4); n.ekspresi(senyum=.2, kedip=kd(t)); tgn(n, 'r', titik(n, 'upperarm_r', False) + Vector((.12, .30, -.26)), (0, 1, .1), (-.4, 0, 1), siku=(.7, -.3, -.7)); n.rambut(t, .1)
        for k, a in B_.A.items(): z = T.get(k, 99); B_.duduk(k, t, ease((t - z - .35) / .9)); a.kepala(z=0 if t < z else 10 * (1 if k == 'nia' else -1) * ease((t - z) / .4), x=-4 * ease((t - z) / .4)); a.ekspresi(kedip=1 if z < t < z + .14 or z + .24 < t < z + .34 else 0); a.rambut(t, .1)
        kam(c, t, d, (2.45, 1.75, 1.55), (.02, 4.0, .86), (-.06, .06, 0), .004)
    return u
def s06b():
    H = hutan5(1.0, lebar=1.75); n = gilang((-1.10, 4.26, 0), 0); m = nia((-.60, 4.35, 0), 0); isi((-.3, 3.2, 1.6), (-1.1, 4.2, 1.1), 8, KN, .4); isi((-2.1, 3.5, 1.7), (-1.1, 4.2, 1.1), 5, BU, .4); c = Cam(56)
    def u(t, d): siap(n, t * .3, -1.10, 4.26, .30); n.kepala(z=10, x=-14, y=8 * sin(t * 1.6)); ucap_tokoh(n, 'GILANG', 's06b', t, senyum=.40); n.rambut(t, .1); siap(m, t * .3, -.60, 4.45, .1); m.kepala(z=-14); m.ekspresi(senyum=.2, kedip=kd(t)); m.rambut(t, .1); h = kepala_(n, .0); kam(c, t, d, (h.x - .42, h.y - 1.38, h.z + .10), tuple(h - UP * .05), (.05, .10, 0), .004)
    return u
def rombongan(n, A, m, tp, t, y, detik, jarak, dx=.21, dy=.50, x0=.42):
    L = barisan(n, A, t, y, detik, x0=x0, dy=dy, dx=dx, jarak=jarak); i = len(L); jalan(m, 'walk', (x0 - dx * i + .10, y + dy * i + .35), (x0 - dx * i + .10, y + dy * i + .35 - jarak), t, detik=detik); bawa_teplok(m, tp, t, 'r', .34, .04); m.kepala(z=12 * sin(t * 1.7), x=3); return L
def s07a():
    H = hutan5(1.5, lebar=2.0); n = tari(); A = rnt(LIMA, .6); m = karso(); tp = Teplok(kuat=1.6); isi((1.2, .4, 2.2), (0, 3.4, 1.0), 26, BR, .9); isi((-1.1, 3.0, 2.4), (-.2, 5.0, .9), 16, BU, .8); c = Cam(27); T = max(2.8, DUR('s07a') + .3)
    def u(t, d): rombongan(n, A, m, tp, t, 3.2, T, 1.0); n.ekspresi(takut=.3, kedip=kd(t)); n.rambut(t, .3); [(a.ekspresi(takut=.15, kedip=kd(t, i)), a.rambut(t, .2)) for i, a in enumerate(A.values())]; m.rambut(t, .1); kam(c, t, d, (-1.35, .0, 1.80), (.35, 4.2, .88), (0, .05, 0), .006)
    return u
def s07b():
    H = hutan5(.8); s = siluet(-1.6, 7.6, 0, 4.4); light('AREA', (0, 12.5, 4.0), 700, BU, 3.0, target=(0, 9.0, 3.4), gl=False); light('AREA', (-3, 11.5, 5.0), 420, BU, 2.4, target=(-1, 8.5, 3.6), gl=False); c = Cam(30); T = max(2.6, DUR('s07b'))
    def u(t, d): x = -1.55 + 1.9 * t / T; s.location = (x, 7.6, 0); s.rotation_euler = (.03 * sin(t * 2), .05 * sin(t * 3.1), .1); kam(c, t, d, (.10, 1.6, .55), (-.15, 7.6, 3.15), (.08, .10, 0), .005)
    return u
# ---------- s08-s12
def s08a():
    H = hutan5(); m = karso((.1, 3.2, 0), 0); tp = Teplok(kuat=.55); muka(m, 5, (-.5, -.6, .2), BU); isi((.9, 2.4, 1.5), (.1, 3.2, 1.4), 5, KN, .4); c = Cam(58)
    def u(t, d): siap(m, t * .3, .1, 3.2, .35); bawa_teplok(m, tp, t, 'l', .32, .20, .08); q = ease((t - .3) / .5) * (1 - ease((t - 1.4) / .5)); m.kepala(z=8 - 56 * q, x=2); lirik(m, -.0016 * q, 0); ucap_tokoh(m, 'PAK KARSO', 's08a', t, takut=.40, sedih=.25); m.rambut(t, .1); h = kepala_(m, .02); kam(c, t, d, (h.x - .62, h.y - 1.22, h.z + .02), tuple(h - UP * .04), (.05, .10, 0), .004)
    return u
def s08b():
    H = hutan5(); n = tari((-.10, 2.6, 0), 0); m = karso((.35, 1.72, 0), 0); tp = Teplok(kuat=.5); isi((.8, 1.5, 1.5), (-.1, 2.6, 1.4), 6, KN, .4); isi((-1.0, 2.0, 1.8), (-.1, 2.6, 1.4), 4, BU, .4); c = Cam(50)
    def u(t, d): siap(m, t * .3, .42, 1.80, pi - .45); m.kepala(z=0, x=2); m.rambut(t, .1); siap(n, t * .3 + 1, -.10, 2.6, .35); tatap(n, (.42, 1.8, 1.45), .9); n.ekspresi(takut=.42, kedip=1 if .7 < t < .84 else 0); n.rambut(t, .1); h = kepala_(n, .0); kam(c, t, d, (.10, .72, 1.52), (h.x + .13, h.y, h.z - .08), (-.03, .10, 0), .004)
    return u
def tepi(kuat=1.0, celah=True, **k):
    """Halaman malam di mulut jalan setapak hutan (x -7.4, y 5.8)."""
    H = _malam(rumput=.7, **k); isi((-4.4, 3.4, 3.0), (-6.4, 5.7, .8), 46 * kuat, BU, 1.2); return H
def s09a():
    H = tepi(1.0); c = Cam(32); isi((-6.4, 3.6, 3.4), (-8.6, 6.0, 1.0), 60, BU, 1.2)
    def u(t, d): H.angin(t, .35); kam(c, t, d, (-2.7, 4.7, 1.55), (-9.0, 6.0, 1.75), (-.75, .12, 0), .005)
    return u
TK = (-5.45, 5.20)      # Tari di pinggir hutan
def _antre(A, t, L, tuju=(-5.45, 5.2, 1.4)):
    for i, (k, (x, y, q)) in enumerate(L.items()): a = A[k]; jalan(a, 'walk-relaxed', (x - .20, y), (x, y), min(t, q), detik=max(.6, q)) if q and t < q else siap(a, t * .3 + i, x, y, pi / 2); tatap(a, tuju, .8); a.ekspresi(kedip=kd(t, i)); a.rambut(t, .15)
def _sentuh(n, a, k='r', q=1.0, angkat=.20):
    """Telapak Tari di puncak kepala anak."""
    upd(); h = a.r.matrix_world @ a.r.pose.bones['head'].matrix @ a.r.pose.bones['head'].bone.matrix_local.inverted() @ Vector((0, a.m['cy'], a.m['top'])); p = h + UP * (.030 + angkat * (1 - q)); s_ = titik(n, 'upperarm_' + k, False); f = (h - s_); f.z = 0; f.normalize(); tgn(n, k, p - f * .02, f - UP * .15, -UP, siku=arah(n, (-.8 if k == 'r' else .8, .2, -.5))); n.jari(k, 14, 8)
def _hitung(cam, tj, urut, posisi, lens, geser=0):
    H = tepi(1.1); n = tari(); A = {k: ANAK[k]((0, 0, 0), pi / 2) for k in posisi}; tp = Teplok((-6.2, 4.55, .01), kuat=1.6); isi((-4.9, 3.9, 1.9), (-5.9, 5.4, 1.1), 16, KN, .7); c = Cam(lens)
    def u(t, d):
        H.angin(t, .3); tp.api(t); _antre(A, t, posisi); x = _u(t, [(a, posisi[k][0]) for k, a in urut]); y = _u(t, [(a, posisi[k][1]) for k, a in urut]); siap(n, t * .3, x + .20, y + .42, -.10); n.putar('spine_02', 6); n.kepala(x=20, z=-10); n.ekspresi(takut=.25, kedip=kd(t)); i = max([j for j, (k, a) in enumerate(urut) if t >= a - .22] or [0]); q = ease((t - urut[i][1] + .22) / .20); _sentuh(n, A[urut[i][0]], 'r', q); n.rambut(t, .15); e = ease(t / d); a, b = shake(t, .004); c.at((cam[0] + geser * e + a, cam[1], cam[2] + b), (tj[0] + geser * e, tj[1], tj[2]))
    return u
def _u(t, L):
    x = L[0][1]
    for a, b in zip(L, L[1:]): x += (b[1] - a[1]) * ease((t - b[0] + .30) / .30)
    return x
def s10a(): return _hitung((-5.35, 3.35, 1.52), (-6.28, 5.5, 1.10), [('gilang', W('s10a', 'Satu', 2.0) if 0 else 1.9)], dict(gilang=(-6.05, 5.45, .8), nia=(-6.55, 5.72, 0), wahyu=(-7.05, 5.95, 0)), 34)
def s10b(): return _hitung((-5.55, 3.55, 1.50), (-6.45, 5.6, 1.12), [('nia', W('s10b', 'Dua', .1)), ('wahyu', W('s10b', 'Tiga', .8))], dict(nia=(-6.30, 5.50, 0), wahyu=(-6.78, 5.62, 0)), 42)
def s10c(): return _hitung((-5.55, 3.55, 1.50), (-6.45, 5.6, 1.15), [('putri', W('s10c', 'Empat', .1)), ('danu', W('s10c', 'Lima', .9))], dict(putri=(-6.30, 5.50, 0), danu=(-6.78, 5.62, 0)), 42)
def s11a():
    H = tepi(1.0); L = lala((0, 0, 0), pi / 2, 5); isi((-5.6, 4.6, 1.2), (-6.9, 5.8, .2), 10, KN, .5); isi((-6.4, 7.0, 1.4), (-7.0, 5.8, .2), 7, BU, .5); c = Cam(128); T = max(2.2, DUR('s11a') * .85)
    def u(t, d): H.angin(t, 0); jalan(L, 'walk-relaxed', (-8.35, 5.95), (-7.30, 5.80), t, detik=T); L.rambut(t, .1); kam(c, t, d, (-5.05, 5.0, .62), (-7.42, 5.84, .09), (-.10, .05, 0), .003)
    return u
LL = (-6.02, 5.42)
def pegang_lala(n, L, t):
    """Tangan kanan Lala menggenggam tangan kiri Tari."""
    upd(); a, b = titik(L, 'upperarm_l', False), titik(n, 'upperarm_l', False); m = a.lerp(b, .5); m.z = .82; d = (b - a); d.z = 0; d.normalize(); tgn(L, 'l', m - d * .012 - UP * .006, d * .75 - UP * .4, Vector((d.y, -d.x, 0)) * -.8 + UP * .3, siku=(-.3, .4, -1)); L.jari('l', 62, 48); tgn(n, 'l', m + d * .018 + UP * .012, -d * .3 - UP * .9, Vector((d.y, -d.x, 0)) * .8, siku=(.3, .4, -1)); n.jari('l', 20, 14)
def s12a():
    H = tepi(1.0); L = lala((*LL, 0), 0, 5); n = tari((*TK, 0), 0); tp = Teplok((-6.5, 4.5, .01), kuat=1.2); isi((-5.4, 4.2, 1.6), (*LL, 1.1), 9, KN, .5); c = Cam(46); r = yaw((*LL, 0), (*TK, 0))
    def u(t, d): H.angin(t, 0); tp.api(t); siap(L, t * .3, *LL, r - .25); L.kepala(z=16, x=-16, y=7 * sin(t * 1.8)); ucap_tokoh(L, 'LALA', 's12a', t, senyum=.75); siap(n, t * .3, TK[0] + .02, TK[1] - .01, r + pi + .35); n.kepala(x=18, z=6); n.ekspresi(takut=.5, kaget=.3); pegang_lala(n, L, t); L.rambut(t, .1); n.rambut(t, .1); h = kepala_(L, 0); kam(c, t, d, (h.x - .28, h.y - 1.95, h.z + .16), (h.x + .20, h.y, h.z - .12), (.04, .12, 0), .004)
    return u
def s12b():
    H = tepi(1.0); L = lala((*LL, 0), 0, 5); n = tari((*TK, 0), 0); isi((-5.6, 4.3, 1.4), (-5.75, 5.3, .95), 8, KN, .4); isi((-6.6, 4.4, 1.5), (-5.8, 5.3, 1.0), 4, BU, .4); c = Cam(44); r = yaw((*LL, 0), (*TK, 0))
    def u(t, d): H.angin(t, 0); siap(L, t * .3, *LL, r - .25); L.kepala(z=16, x=-10); L.ekspresi(senyum=.7); siap(n, t * .3, TK[0] + .02, TK[1] - .01, r + pi + .35); pegang_lala(n, L, t); L.rambut(t, .1); n.rambut(t, .1); q = ease(t / d); kam(c, t, d, (-5.92, 4.02, 1.02), (-5.76, 5.32, .82 + .20 * q), (.0, .08, .10), .003)
    return u
# ---------- s13-s17 menjemput
KJ, LJ = (-5.55, 5.35), (-6.55, 5.75)
def berhadapan(L, m, t, lutut=1.0):
    r = yaw((*KJ, 0), (*LJ, 0)); L and siap(L, t * .3, *LJ, r + pi); 
    if lutut >= 1: sikap(m, 'berlutut', t, di=KJ, rz=r)
    else: sikap(m, 'berdiri', t, di=KJ, rz=r, lanjut=('berlutut', lutut, dict()))
    upd(); return r
def s13a():
    H = tepi(1.1); L = lala((*LJ, 0), 0, 5); m = karso(); tp = Teplok(kuat=1.6); isi((-5.4, 3.7, 2.0), (-6.0, 5.5, .9), 15, KN, .8); c = Cam(33); a = max(.9, W('s13a', 'berlutut', 1.6) - .25); r = yaw((*KJ, 0), (*LJ, 0)); PL = Vector((-5.95, 4.95, .012))
    def u(t, d):
        if getattr(tp, 'p0', None) is None and t > a + .09: tp.p0 = 0; u(a + .09, d); tp.p0 = Vector(tp.e.location)   # potongan render bisa mulai di tengah shot: hitung dulu tempat lampu sebelum dilepas
        H.angin(t, .15); q = ease((t - a) / 1.0)
        if t < .8: jalan(m, 'walk', (-4.75, 5.05), KJ, t, detik=.85)
        else: berhadapan(None, m, t, q)
        siap(L, t * .3, *LJ, r + pi); L.kepala(x=-6 + 6 * q); L.ekspresi(senyum=.65, kedip=kd(t)); L.rambut(t, .1); g = ease((t - a - .1) / .7); m.kepala(x=8 * g, z=0); bawa_teplok(m, tp, t, 'r', .36, .22) if g <= 0 else None
        if g > 0: tp.taruh(Vector(tp.p0).lerp(PL, g)); tp.api(t); g < 1 and tgn(m, 'r', Vector(tp.e.location) + Vector((.06, 0, .06)), (-.6, -.5, -.3), (-.5, 0, -.5), siku=(.6, .4, -.6))
        m.ekspresi(sedih=.6, kedip=.2); m.rambut(t, .1); kam(c, t, d, (-6.05, 2.55, 1.42), (-6.05, 5.5, .86), (0, .15, 0), .004)
    return u
def s14a():
    H = tepi(.9); m = karso(); tp = Teplok((-5.95, 4.95, .012), kuat=.9); isi((-6.5, 4.6, .9), (-5.6, 5.3, 1.0), 6, KN, .4); isi((-5.4, 4.2, 1.9), (-5.6, 5.3, 1.0), 4, BU, .4); am = mat('air_mata', (.62, .66, .68), .03, coat=1); h0 = m.m; E = [ball((q * .031, h0['cy'] - h0['b'] * .900, h0['ez'] - .030), (.0030, .0022, .0085), am, None, 3) for q in (-1, 1)]; es = empty('am'); [setattr(o, 'parent', es) for o in E]; es['tempel'] = 1; _ikut_kepala(m, [es]); isi((-6.7, 4.9, 1.3), (-5.6, 5.3, 1.1), 6, KN, .5); c = Cam(58)
    def u(t, d): H.angin(t, .1); tp.api(t); berhadapan(None, m, t); q = ease((t - .6) / 1.6); m.kepala(x=6 - 14 * q, z=0); m.ekspresi(sedih=.72, kedip=1 if 1.3 < t < 1.46 else .12); m.rambut(t, .1); h = kepala_(m, .02); kam(c, t, d, (h.x - 1.24, h.y - .28, h.z + .02), tuple(h - UP * .03), (.05, .10, 0), .003)
    return u
def s14b():
    H = tepi(1.0); L = lala((*LJ, 0), 0, 5); m = karso(); tp = Teplok((-5.95, 4.95, .012), kuat=1.5); isi((-6.4, 4.4, 1.7), (-5.6, 5.3, 1.0), 11, KN, .5); c = Cam(44); f = (Vector((*LJ, 0)) - Vector((*KJ, 0))).normalized(); s_ = Vector((-f.y, f.x, 0))
    def u(t, d):
        H.angin(t, .1); tp.api(t); r = berhadapan(L, m, t); L.kepala(x=6); L.rambut(t, .1); q = ease((t - .1) / 1.0); m.kepala(x=-8, z=0); ucap_tokoh(m, 'PAK KARSO', 's14b', t, sedih=.55, senyum=.12)
        for k in 'lr': b = titik(m, 'upperarm_' + k, False); o = 1 if (b - Vector((*KJ, b.z))).dot(s_) > 0 else -1; tgn(m, k, b + f * .34 + s_ * o * (.05 + .24 * q) - UP * (.30 - .12 * q), f * .8 + s_ * o * .5, UP * .6 - s_ * o * .8, siku=s_ * o - UP * .7)
        m.rambut(t, .1); p = Vector((*LJ, 0)) + f * .95 - s_ * .52; kam(c, t, d, (p.x, p.y, 1.42), (KJ[0] - .05, KJ[1] + .08, .92), (-f.x * .15, -f.y * .15, 0), .004)
    return u
def putihkan(n):
    """Rambut berubah putih dari akar ke ujung: kembalikan fungsi(q 0..1)."""
    F = []; seen = set()
    for m in [h['ob'].data.materials[0] for h in n.hr] + [m for m in bpy.data.materials if m.name.startswith('kepang_')]:
        if m.name in seen: continue
        seen.add(m.name); nt = m.node_tree; N, L_ = nt.nodes, nt.links; b = next((x for x in N if x.type in ('BSDF_PRINCIPLED', 'BSDF_HAIR_PRINCIPLED')), None)
        if not b: continue
        i = b.inputs.get('Base Color') or b.inputs.get('Color'); src = i.links[0].from_socket if i.links else None; x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; (L_.new(src, x.inputs[6]) if src else x.inputs[6].__setattr__('default_value', tuple(i.default_value))); x.inputs[7].default_value = (.52, .52, .49, 1); mr = N.new('ShaderNodeMapRange'); mr.inputs[3].default_value = 1; mr.inputs[4].default_value = 0
        if m.name.startswith('kepang'): v = N.new('ShaderNodeValue'); L_.new(v.outputs[0], x.inputs[0]); F.append(('v', v))
        else: hi = N.new('ShaderNodeHairInfo'); L_.new(hi.outputs['Intercept'], mr.inputs[0]); L_.new(mr.outputs[0], x.inputs[0]); F.append(('m', mr))
        L_.new(x.outputs[2], i)
    def f(q):
        for j, o in F:
            if j == 'v': o.outputs[0].default_value = ease((q - .55) / .45)
            else: o.inputs[1].default_value = q * 1.5 - .5; o.inputs[2].default_value = q * 1.5 + .001
    return f
def s15a():
    H = tepi(.9); L = lala((*LJ, 0), 0, 5); pt = putihkan(L); isi((-5.7, 4.7, 1.1), (*LJ, 1.2), 5.5, KN, .4); isi((-7.4, 5.0, 1.7), (*LJ, 1.2), 5, BU, .4); r = yaw((*LJ, 0), (*KJ, 0)); c = Cam(60)
    def u(t, d): H.angin(t, 0); q = ease((t - .25) / .7); pt(max(0, min(1, (t - .4) / max(.8, d - .9)))); siap(L, t * .3, *LJ, r); L.kepala(x=2 + 6 * q, z=0); L.ekspresi(senyum=.70 * (1 - q), marah=.15 * q, kedip=0); L.rambut(t, .1 + .3 * q); h = kepala_(L, .02); kam(c, t, d, (h.x - .02, h.y - 1.42, h.z + .02), tuple(h - UP * .03), (.03, .14, 0), .003)
    return u
def s15b():
    H = tepi(1.4); w = Wewe(); m = karso(); tp = Teplok((-5.95, 4.95, .012), kuat=1.8); isi((-5.0, 3.8, 1.4), (-6.5, 5.7, 1.8), 40, BR, 1.0); isi((-7.6, 4.2, 2.4), (-6.6, 5.7, 2.6), 40, BU, 1.2); r = yaw((*LJ, 0), (*KJ, 0)); c = Cam(24)
    def u(t, d): H.angin(t, .2); tp.api(t); berhadapan(None, m, t); q = min(1, max(0, t - .1) / max(1.6, d - .7)); q = q * q * (3 - 2 * q); m.kepala(x=-8 - 30 * q); m.ekspresi(sedih=.5, takut=.2); m.rambut(t, .2); h = 1.45 + 3.75 * q; w.ukuran(h); w.pose(t, LJ[0] - .55 * q, LJ[1] + .22 * q, r, .25 + .35 * q); w.seret(t, .30 + .12 * (1 - q), .30); w.rambut(t, .4); kam(c, t, d, (-5.05, 3.25, .62), (-6.35, 5.6, 1.15 + 1.35 * q), (.05, -.35, 0), .005)
    return u
class Lilit(Lengan):
    """Lengan yang melingkari badan: putaran bertambah (q 0..1)."""
    def lilit(s, pusat, z0, z1, jari_, putaran, awal, pangkal, q):
        n_ = max(.15, putaran * q); T = []; K_ = max(6, int(n_ * 9))
        for i in range(K_ + 1): u = i / K_; a = awal + 2 * pi * n_ * u; z = z0 + (z1 - z0) * u * n_ / putaran; T.append(Vector((pusat[0] + jari_[0] * cos(a), pusat[1] + jari_[1] * sin(a), z)))
        a = awal + 2 * pi * n_; tg = Vector((-sin(a), cos(a), .06)).normalized(); keluar = Vector((cos(a), sin(a), 0)); s.curl(24, 14); tl(s, T[-1] + tg * .10 - keluar * .005, tg, -keluar, T[::-1][1:] + [Vector(p) for p in pangkal])
def s16a():
    H = tepi(1.2); m = karso(); w = Wewe(lengan=False); topeng_kulit(w.n, _JR['l'] + _JR['r'] + ('lowerarm_l', 'lowerarm_r')); L1 = Lilit('r', nk=300, kuku_=.05, besar=1.45, jari=1.5, tebal=.040); L2 = Lilit('l', nk=160, kuku_=.05, besar=1.45, jari=1.5, tebal=.040); tp = Teplok((-5.95, 4.95, .012), kuat=1.5); isi((-5.6, 3.8, 1.6), (-5.6, 5.3, 1.0), 14, KN, .6); isi((-4.3, 4.6, 2.2), (-5.5, 5.3, 1.0), 16, BU, .7); r = yaw((*KJ, 0), (*LJ, 0)); c = Cam(37)
    def u(t, d):
        H.angin(t, .15); tp.api(t); berhadapan(None, m, t); m.kepala(x=-6, z=0); m.ekspresi(sedih=.4, kedip=.35); f = arah(m, (0, -1, 0)).normalized(); l_ = arah(m, (1, 0, 0)).normalized(); [tgn(m, k, titik(m, 'upperarm_' + k, False) - UP * .46 + l_ * q * .03 + f * .06, -UP + f * .3, -l_ * q, siku=-f + l_ * q * .2) for k, q in (('l', 1), ('r', -1))]; m.rambut(t, .1); w.pose(t, LJ[0] - .30, LJ[1] + .12, r + pi, .62, (0, 6)); w.rambut(t, .2); upd(); ch = titik(m, 'spine_02', False); q = ease(t / max(1.6, d - .5)); a0 = math.atan2(LJ[1] - KJ[1], LJ[0] - KJ[0]); 
        e1, e2 = titik(w.n, 'lowerarm_r', False), titik(w.n, 'lowerarm_l', False); L1.lilit((ch.x, ch.y), ch.z - .22, ch.z + .24, (.295, .265), 3.0, a0 + .5, [Vector((ch.x, ch.y, 0)) + f * .75 + UP * (ch.z + .05), e1 - UP * .10, e1], q); kam(c, t, d, (-5.42, 2.95, 1.28), (-5.78, 5.4, .98), (-.05, .15, 0), .004); L2.lilit((ch.x, ch.y), ch.z + .16, ch.z - .10, (.35, .32), .62, a0 - .4, [Vector((ch.x, ch.y, 0)) + f * .85 + UP * (ch.z + .30), e2 - UP * .08, e2], ease((t - .3) / 1.4))
    return u
def s16b():
    H = tepi(1.0); m = karso(); w = Wewe(); isi((-5.6, 4.0, 1.5), (-5.6, 5.3, 1.1), 7, KN, .5); isi((-4.6, 5.0, 1.8), (-5.6, 5.3, 1.1), 5, BU, .4); c = Cam(56); r = yaw((*KJ, 0), (*LJ, 0)); f = (Vector((*LJ, 0)) - Vector((*KJ, 0))).normalized(); s_ = Vector((-f.y, f.x, 0)); WP = Vector((*KJ, 0)) + f * .60
    def u(t, d):
        H.angin(t, .1); berhadapan(None, m, t); q = ease((t - .15) / 1.1); w.pose(t * .5, WP.x, WP.y, r + pi, .30); m.putar('spine_01', 8 * q); m.kepala(x=2, z=34 * q); m.ekspresi(sedih=.15 * (1 - q), senyum=.22 * q, kedip=q)
        for k in 'lr': b = titik(m, 'upperarm_' + k, False); o = 1 if (b - Vector((*KJ, b.z))).dot(s_) > 0 else -1; tgn(m, k, b + f * (.30 + .10 * q) + s_ * o * (.10 - .02 * q) - UP * .04, f * .55 - s_ * o * .8 * q, -s_ * o * .8 - f * .3, siku=s_ * o - UP * .4)
        [w.tangan(k, Vector((*KJ, 0)) - f * .17 + s_ * q_ * .06 + UP * (.92 + .12 * (q_ > 0)), -s_ * q_, f, [Vector((*KJ, 0)) - f * .10 + s_ * q_ * .34 + UP * 1.0, Vector((*KJ, 0)) + f * .28 + s_ * q_ * .44 + UP * 1.18]) for k, q_ in (('r', 1), ('l', -1))]; m.rambut(t, 0); w.rambut(t, .1); h = kepala_(m, 0); kam(c, t, d, (h.x + .55, h.y - 1.45, h.z + .10), (h.x - .10, h.y, h.z - .06), (-.04, .10, 0), .003)
    return u
def s17a():
    H = tepi(1.2); n = tari(); A = {k: ANAK[k]((0, 0, 0), 0, rambut=.6) for k in LIMA}; w = Wewe(rambut=.6); m = karso(); tp = Teplok((-6.35, 5.05, .012), kuat=1.6); isi((-5.2, 3.6, 2.6), (-7.0, 5.8, 1.2), 40, BU, 1.2); c = Cam(27); g = random.Random(4); a = W('s17a', 'nutup', .9) - .25; K = []; M_ = [bahan('kulit', q) for q in ((.100, .125, .045), (.130, .130, .060), (.075, .100, .040))]
    for i in range(46): y = 4.35 + i * .068 + g.uniform(-.03, .03); e = empty('btg', (0, 0, 0)); e['tempel'] = 1; R_ = Rakit(e); r_ = g.uniform(.028, .044); R_.p(M_[i % 3], [(0, 0, -.05), (0, 0, 3.4), (g.uniform(-.3, .3), g.uniform(-.2, .2), 7)], r_, r_ * .7, 9); [R_.p(bahan('kulit', (.19, .18, .11)), [(0, 0, z - .009), (0, 0, z + .009)], r_ * 1.16, r_ * 1.16, 9, False) for z in np.arange(.3 + g.uniform(0, .2), 3.4, .38)]; R_.jadi('btg'); s_ = -1 if i % 2 else 1; K.append((e, g.uniform(-7.35, -6.95), y, s_ * g.uniform(1.8, 3.4), g.uniform(0, .45)))
    dn = bahan('daun', (.09, .14, .04)); D = [(balok_([(0, 0, 0, .10, .016, .002)], dn, 'daun_t')[0], g.uniform(-7.4, -5.2), g.uniform(4.2, 7.0), g.uniform(.4, 3.2), g.uniform(0, 6.3)) for _ in range(60)]; [o.__setitem__('tempel', 1) for o, *_ in D]
    P_ = {k: (.442 * a_ + .897 * b_, .897 * a_ - .442 * b_) for k, a_, b_ in (('gilang', -.36, .10), ('wahyu', -.68, -.02), ('nia', .36, .10), ('putri', .68, -.02), ('danu', .0, .42))}; T0 = Vector((-4.85, 4.85, 0))
    def u(t, d):
        H.angin(t, 1.2 * (1 - ease((t - a - .8) / .8)) + .2); tp.api(t); q = ease((t - a) / .75); r = yaw((-7.6, 5.75, 0), (-7.1, 5.6, 0)); w.pose(t, -8.0, 5.75, pi / 2, .5); w.seret(t, .5, .3); w.rambut(t, .3); sikap(m, 'berlutut', t, di=(-7.60, 5.70), rz=-pi / 2); m.rambut(t, 0); hid = bool(t > a + .85); w.sembunyi(hid); m.r.location.z += -9 if hid else 0
        for e, x, y, dx, lag in K: k = ease((t - a - lag * .5) / .55); e.location = (x, y + dx * (1 - k), 0); e.rotation_euler = (.10 * (1 - k) * (1 if dx > 0 else -1), .02 * sin(t * 3 + y * 9) * (1 + 2 * k * (1 - k)), 0)
        for o, x, y, z, f in D: k = max(0, t - a); o.location = (x + .9 * k * (.4 + .3 * sin(f)), y + .3 * sin(k * 3 + f), max(.02, z + .5 * k * sin(f * 3) - .45 * k * k)); o.rotation_euler = (k * 5 + f, k * 4 + f * 2, f); o.hide_render = bool(k <= 0)
        siap(n, t * .3, T0.x, T0.y, -pi / 2 - .30); n.kepala(x=4); n.rambut(t, .5 * q + .1)
        for i, (k_, (dx, dy)) in enumerate(P_.items()): x, y = T0.x + dx, T0.y + dy; siap(A[k_], t * .3 + i, x, y, yaw((x, y, 0), (T0.x, T0.y, 0))); A[k_].kepala(x=10); A[k_].rambut(t, .3)
        kam(c, t, d, (-2.55, 3.75, 1.85), (-6.2, 5.55, 1.22), (-.12, .06, 0), .004 + .006 * q)
    return u
def s17b():
    H = tepi(.8); tp = Teplok((-6.2, 5.05, .012), kuat=.42); g = random.Random(2); dn = bahan('daun', (.09, .14, .04)); [setattr(o, 'location', (-6.2 + g.uniform(-.8, .8), 5.05 + g.uniform(-.8, .8), .016)) or setattr(o, 'rotation_euler', (0, 0, g.uniform(0, 6))) for o in [balok_([(0, 0, 0, .10, .016, .002)], dn, 'daun_t')[0] for _ in range(34)]]; f = [balok_([(0, 0, 0, .10, .016, .002)], dn, 'daun_j')[0] for _ in range(4)]; c = Cam(56)
    def u(t, d): H.angin(t, .1); tp.api(t); [(setattr(o, 'location', (-6.35 + .12 * i + .10 * sin(t * 2.2 + i), 5.15 - .1 * i + .06 * cos(t * 2 + i), max(.02, 1.0 + .3 * i - .42 * t))), setattr(o, 'rotation_euler', (.5 * sin(t * 3 + i), .6 * cos(t * 2.4 + i), t + i))) for i, o in enumerate(f)]; kam(c, t, d, (-6.12, 4.30, 2.45), (-6.2, 5.05, .06), (-.03, .10, .35), .002)
    return u
# ---------- s18-s22 paginya
GB = (.0, -3.6)
def s18a():
    H = Halaman('siang'); m = ibu_g(); g = gilang((0, 0, 0), 0); isi((-1.0, -5.4, 2.0), (0, -3.9, 1.0), 18, PG, .8); c = Cam(42)
    def u(t, d):
        H.angin(t, .8); sikap(m, 'berlutut', t, di=(-.30, -4.05), rz=pi / 2 - .1) if 0 else siap(m, t * .3, -.26, -4.10, pi / 2 - .25); m.putar('spine_01', 8); m.putar('spine_02', 9); m.kepala(x=16, z=14 + 3 * sin(t)); m.ekspresi(sedih=.35, senyum=.30, kedip=1 if t > .5 else kd(t)); siap(g, t * .3, .125, -4.10, -pi / 2 - .1); g.kepala(z=-34, x=0); g.ekspresi(senyum=.45, kedip=kd(t)); upd(); b = titik(g, 'spine_02', False); [(tgn(m, k, b + Vector((.135, q * .03, .06 + .10 * (q > 0))), (.15, q * .95, 0), (-1, 0, 0), siku=(-.2, -q * 1.0, -.4)), m.jari(k, 14, 10)) for k, q in (('l', 1), ('r', -1))]; [(tgn(g, k, titik(m, 'pelvis', False) + Vector((.14, q * .17, .12)), (-1, 0, .1), (0, -q, 0), siku=(.4, q, -.6))) for k, q in (('l', -1), ('r', 1))]; m.rambut(t, .2); g.rambut(t, .2); kam(c, t, d, (.62, -6.35, 1.38), (-.08, -4.05, 1.02), (-.05, .12, 0))
    return u
def s18b():
    H = Halaman('siang'); m = ibu_g((-.62, -3.95, 0), pi); A = {k: ANAK[k]((0, 0, 0), pi, rambut=.7) for k in ('gilang', 'nia', 'putri')}; c = Cam(30); T = max(2.8, DUR('s18b') + .3); X = dict(gilang=(.10, -2.6), nia=(.62, -1.5), putri=(-.30, -.7))
    def u(t, d): H.angin(t, .8); siap(m, t * .3, -.62, -3.95, pi - .25); b = titik(m, 'upperarm_r', False); tgn(m, 'r', b + Vector((.05, .22, -.02)), (-.7, .3, .3), (0, 1, 0), siku=(.7, -.2, -1)) if 0 else None; m.kepala(x=2); m.rambut(t, .25); [(jalan(a, 'walk-relaxed', X[k], (X[k][0], X[k][1] + 2.4), t, detik=T, mulai=.3 * i), a.kepala(z=6 * sin(t * 2 + i)), a.rambut(t, .2)) for i, (k, a) in enumerate(A.items())]; kam(c, t, d, (.95, -7.5, 1.72), (-.05, 2.0, 1.32), (-.05, .15, 0))
    return u
def s19a():
    K = Kelas('siang'); n = tari((1.58, 5.16, 0), pi); b = Absen(5); b.e.location = (*BA, .748); b.e.rotation_euler = (0, 0, .06); isi((.5, 5.3, 1.9), (*BA, .75), 5, PG, .5); c = Cam(50)
    def u(t, d): siap(n, t * .3, 1.56, 5.16, pi + .15); n.putar('spine_02', 16); n.putar('spine_01', 16); n.kepala(x=24); q = ease((t - .5) / max(1.2, d - 1.6)); telunjuk(n, b.di(.56, .27 + .66 * q, .012)); n.rambut(t, 0); kam(c, t, d, (1.20, 5.08, 1.46), (1.325, 5.56, .75), (.01, .04, -.16), .002)
    return u
def anak5_(K, r=.7): return K.anak(*LIMA, rambut=r)
def s20a():
    K = Kelas('siang', isian=1.25); A = anak5_(K, .6); n = tari((0, 5.72, 0), 0); c = Cam(23); JJ = [(1.0 + .42 * i, x) for i, x in enumerate((-30, -18, 14, -8, 8))]
    def u(t, d): anak_duduk(K, A, t, (0, 5.7, 1.45)); siap(n, t * .3, .0, 5.72, 0); n.kepala(z=-22 + 40 * ease(t / d), x=8); n.rambut(t, .05); kam(c, t, d, (-.02, 6.86, 2.78), (-.02, 4.15, .72), (0, -.10, -.03))
    return u
def s20b():
    K = Kelas('siang', isian=1.2); n = tari((.10, 5.85, 0), 0); b = Absen(5); b2 = Absen(tutup=True); muka(n, 6, (.55, -.7, .25), PG); isi((-.9, 4.7, 1.9), (.1, 5.8, 1.3), 8, PG, .6); c = Cam(44); a = max(.6, W('s20b', 'Akhirnya', 1.6) - .1)
    def u(t, d):
        siap(n, t * .3, .10, 5.85, .05); q_ = ease((t - a + .3) / .8); n.kepala(x=8, z=10 * sin(t * .9)); n.ekspresi(senyum=.15 + .65 * q_, kedip=1 if a < t < a + .13 else 0); q, y, z = pegang_buku(n, b.e, .30, 1.12, .55, .02); tp = t > a; [setattr(o, 'hide_render', bool(tp)) for o in b.e.children_recursive]; [setattr(o, 'hide_render', not tp) for o in b2.e.children_recursive]; M = b.e.matrix_world.copy(); M.translation = q + z * .016; b2.e.matrix_world = M; w = ease((t - a + .6) / .6); x_ = y.cross(z); tgn(n, 'r', q + z * (.10 * (1 - w) + .050) - x_ * (.10 * (1 - w)) - y * .02, (y * .3 + x_ * .9), -z, siku=arah(n, (-.8, .2, -.8))); n.jari('r', 8, 6); n.rambut(t, .05); kam(c, t, d, (.95, 4.45, 1.48), (.06, 5.80, 1.22), (-.06, .10, 0), .003)
    return u
def _danu(lens, s=None):
    K = Kelas('siang'); A = K.anak('danu'); n = A['danu']; isi((.2, 3.2, 1.5), (-.8, 1.7, 1.0), 6, PG, .5); isi((-1.7, 3.0, 1.5), (-.8, 1.7, 1.0), 3, BU, .5); return K, n, Cam(lens)
def s21a():
    K, n, c = _danu(50)
    def u(t, d): K.duduk(n, 'danu', t * .4); q = ease((t - .3) / .8); tatap(n, (.10 - .55 * ease((t - 1.0) / .6), 6.6, 1.55), 1); tangan_meja(n, K, 'danu'); acung_q(n, 'r', q, K, 'danu', .22); n.ekspresi(kaget=.22 * q, takut=.15 * q, kedip=kd(t, 3)); n.rambut(t, 0); h = kepala_(n, 0); kam(c, t, d, (h.x + .42, h.y + 1.62, h.z + .06), (h.x, h.y, h.z - .06), (-.03, -.14, 0), .003)
    return u
def s22a():
    K, n, c = _danu(60)
    def u(t, d): K.duduk(n, 'danu', t * .4); tatap(n, (-.45, 6.6, 1.55), 1); tangan_meja(n, K, 'danu'); acung_q(n, 'r', 1 - .35 * ease((t - .8) / .8), K, 'danu', .20); ucap_tokoh(n, 'DANU', 's22a', t, takut=.22, kaget=.18); n.rambut(t, 0); h = kepala_(n, .01); kam(c, t, d, (h.x + .30, h.y + 1.36, h.z + .04), tuple(h - UP * .05), (-.03, -.10, 0), .003)
    return u
def s22b():
    K = Kelas('siang'); A = K.anak('danu', 'nia', 'gilang', rambut=.8); A.update(K.anak('wahyu', 'putri', rambut=.5)); n = tari((.28, 5.65, 0), 0); w = tari_dua((-.72, 6.62, 0), 0); b2 = Absen(tutup=True); isi((-1.3, 5.0, 2.2), (-.5, 6.5, 1.3), 13, PG, .6); c = Cam(36)
    def u(t, d):
        anak_duduk(K, A, t, (-.35, 6.4, 1.45), kedip=False); siap(n, t * .3, .28, 5.65, .05); q = ease((t - 1.3) / 1.0); n.kepala(z=-6 - 30 * q, x=6); n.ekspresi(senyum=.5 * (1 - q), takut=.45 * q, kedip=kd(t)); upd(); f = arah(n, (0, -1, 0)); p = Vector((.28, 5.65, 1.05)) + f * .20; b2.e.location = p; b2.e.rotation_euler = (1.35, 0, 0); [(tgn(n, k, p + Vector((s_ * .10, .0, -.02)), (-s_ * .8, .1, .3), (-s_ * .2, 1, 0), siku=(s_, .4, -.8)), n.jari(k, 24, 14)) for k, s_ in (('l', 1), ('r', -1))]; n.rambut(t, .05)
        siap(w, t * .22, -.72, 6.62, .12); w.kepala(z=4, x=4, y=9 * ease((t - .5) / 1.4)); w.ekspresi(senyum=.35 + .55 * ease((t - .8) / 1.4), kedip=0); w.rambut(t, 0); e = ease(t / d); kam(c, t, d, (-.10, 2.55, 1.42), (-.20, 6.0, 1.30), (-.06, .55, .02), .003)
    return u
def s90c():
    H = tepi(1.2); n = tari(); A = {k: ANAK[k]((0, 0, 0), 0) for k in LIMA}; A['lala'] = lala((0, 0, 0), 0, 5); s = siluet(-8.6, 6.3, pi / 2, 3.05); light('AREA', (-11.8, 5.0, 3.0), 560, BU, 2.2, target=(-11.0, 7.2, 2.4), gl=False); light('AREA', (-10.2, 9.4, 4.0), 420, BU, 2.0, target=(-10.6, 6.6, 2.2), gl=False); L1 = Lengan('r', besar=1.7, tebal=.055); L2 = Lengan('l', besar=1.7, tebal=.055); isi((-3.6, 3.2, 2.2), (-5.4, 5.2, 1.0), 40, BR, 1.0); c = Cam(33); X = dict(gilang=(-6.62, 6.95), nia=(-6.42, 6.50), wahyu=(-6.24, 6.02), putri=(-6.05, 5.54), danu=(-5.86, 5.06), lala=(-5.66, 4.58)); TT = (-5.28, 3.92)
    def u(t, d):
        H.angin(t, .1)
        for i, (k, a) in enumerate(A.items()): siap(a, i, *X[k], yaw((*X[k], 0), (*TT, 0)) + .12); a.kepala(x=-6); a.ekspresi(senyum=.7 if k == 'lala' else 0)
        r = yaw((*TT, 0), (*X['lala'], 0)); siap(n, 0, *TT, r - .35); n.kepala(z=-10, x=8); n.ekspresi(takut=.6); La = A['lala']; upd(); a_, b_ = titik(La, 'upperarm_r', False), titik(n, 'upperarm_r', False); m = a_.lerp(b_, .5); m.z = .82; d_ = (b_ - a_); d_.z = 0; d_.normalize(); tgn(La, 'r', m - d_ * .012, d_ * .75 - UP * .4, (0, 1, .2)); La.jari('r', 46, 36); tgn(n, 'r', m + d_ * .018 + UP * .012, -d_ * .3 - UP * .9, (0, -1, 0)); n.jari('r', 22, 14); [a.rambut(t, .1) for a in A.values()]; n.rambut(t, .1)
        for L_, q in ((L1, 1), (L2, -1)): p = Vector((-7.45, 6.1 + q * .95, .10)); tl(L_, p, (1, q * .1, -.08), (0, 0, -1), [p + Vector((-.45, 0, .12)), p + Vector((-.80, -q * .25, .9)), Vector((-8.60, 6.3 + q * .32, 1.95)), Vector((-8.95, 6.3 + q * .10, 2.42))])
        c.at((-1.75, 3.05, 1.52), (-6.40, 5.55, 1.42))
    return u
def _bungkus(f):
    def g(): G4[0] = .55; return f()
    return g
SHOTS = {n: _bungkus(f) for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
