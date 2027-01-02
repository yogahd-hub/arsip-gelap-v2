"""Jangan Dihitung Part 1. Set dan tokoh di dasar.py. Jumlah anak di kelas = 6 (Gilang, Nia, Wahyu, Putri, Danu, Lala)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dasar import *; from dasar import _kaku
muat(DJ); DUR = rencana('jd1'); _W0 = W
def W(s, k, d=1.0): return _W0(s, k.lower().replace('-', ''), d)
_isi, _muka = isi, muka; GL = .55
def isi(p, tgt, k, w=BR, sz=.7): return _isi(p, tgt, k * GL, w, sz)
def muka(n, k, d, w=BR, sz=.4): return _muka(n, k * GL, d, w, sz)
def kam(c, t, d, a, tj, dorong=(0, 0, 0), g=.004): x, y = shake(t, g); e = ease(t / d); c.at((a[0] + x + dorong[0] * e, a[1] + dorong[1] * e, a[2] + y + dorong[2] * e), tj)
def anak_duduk(K, A, t, tuju, kedip=True, q=1.0, meja=True):
    for i, (k, n) in enumerate(A.items()): K.duduk(n, k, t + i * .7); tatap(n, tuju, q); meja and tangan_meja(n, K, k); n.ekspresi(kedip=kd(t, i + 2) if kedip else 0); n.rambut(t, 0)
def pegang_buku(n, e, maju=.30, naik=1.10, miring=.62, sisi=0):
    """Buku absen terbuka di telapak kiri, halaman menghadap wajahnya."""
    upd(); f = arah(n, (0, -1, 0)); r = arah(n, (-1, 0, 0)); f, r = f.normalized(), r.normalized(); s_ = n.r.scale.z; p = n.r.location; q = Vector((p.x, p.y, 0)) + f * maju + r * sisi + UP * naik * s_ * n.S / .9; y = (f * cos(miring) + UP * sin(miring)).normalized(); z = (UP * cos(miring) - f * sin(miring)).normalized(); m = Matrix((y.cross(z), y, z)).transposed().to_4x4(); m.translation = q; e.matrix_world = m; tgn(n, 'l', q - z * .030 - y * .02 - r * .07, y * .8 + r * .5, z, siku=arah(n, (.7, .1, -.9))); return q, y, z
# ---------- s01-s02
def s01a():
    K = Kelas('siang'); m = karso((-.62, 5.55, 0), pi / 2); n = tari((.16, 5.55, 0), -pi / 2); b = Absen(tutup=True); isi((-.2, 4.7, 1.9), (-.2, 5.5, 1.1), 9, PG, .5); c = Cam(52)
    def u(t, d):
        q = ease((t - .25) / 1.3); siap(m, t * .3, -.62, 5.55, pi / 2); siap(n, t * .3, .16, 5.55, -pi / 2); x = -.285 + .125 * q; p = Vector((x, 5.50, 1.08 + .015 * sin(q * pi))); b.e.location = p; b.e.rotation_euler = (.42, 0, 0); tgn(m, 'l', p + Vector((-.112, -.03, -.068)), (1, .15, .05), (0, -.41, .91), siku=(-.4, -.6, -.9)); m.jari('l', 0, 4); tgn(m, 'r', p + Vector((-.112, .085, -.020)), (1, -.1, .05), (0, -.41, .91), siku=(-.4, .6, -.9)); m.jari('r', 0, 4)
        w = ease((t - .5) / .7); o = Vector((.16 * (1 - w), 0, -.08 * (1 - w))); tgn(n, 'r', p + o + Vector((.112, -.03, -.068)), (-1, .1, .05), (0, -.41, .91), siku=(.4, -.6, -.9)); n.jari('r', 0, 4); tgn(n, 'l', p + o + Vector((.112, .085, -.020)), (-1, -.1, .05), (0, -.41, .91), siku=(.4, .6, -.9)); n.jari('l', 0, 4); m.rambut(t, 0); n.rambut(t, 0); kam(c, t, d, (-.34, 4.60, 1.56), (-.23, 5.50, 1.05), (.06, .06, -.02))
    return u
def s01b():
    K = Kelas('siang'); A = K.anak(*NM6, rambut=.6); c = Cam(25)
    def u(t, d): anak_duduk(K, A, t, (1.15, 6.2, 1.42), q=ease((t - .1) / .8)); kam(c, t, d, (-.12, 6.80, 2.32), (0, 2.85, .74), (0, -.22, -.06))
    return u
NM6 = ('gilang', 'nia', 'wahyu', 'putri', 'danu', 'lala')
def s02a():
    K = Kelas('siang', buka=95); m = karso((-2.28, 6.02, 0), pi / 2); sp = PR.sapu(gaya='ijuk'); isi((-.9, 5.3, 2.1), (-2.2, 6.0, 1.3), 16, PG, .7); c = Cam(44)
    def u(t, d):
        q = ease((t - .5) / .9); siap(m, t * .3, -2.24, 6.02, pi / 2 - .15); m.kepala(z=-22 + 30 * q, x=6); m.ekspresi(sedih=.18, kedip=kd(t, 3)); p = Vector((-1.93, 5.80, .004)); sp.e.location = p; sp.e.rotation_euler = (0, .03 * sin(t * 2), 0); tgn(m, 'r', p + Vector((-.028, .0, 1.06)), (.55, .75, 0), (1, -.2, 0), siku=(-.2, -.8, -.7), gaya='genggam_gagang'); m.rambut(t, .1); kam(c, t, d, (-.35, 4.95, 1.50), (-2.12, 5.98, 1.13), (-.16, .10, 0))
    return u
# ---------- s03 halaman pagi
def s03a():
    H = Halaman('siang'); n = tari((0, -3.4, 0), pi); ts = PR.tas(warna='cokelat', tokoh=n); c = Cam(27); T = max(3.2, DUR('s03a') + .3)
    def u(t, d): H.angin(t, 1.2); jalan(n, 'walk-female', (.05, -4.3), (.10, -1.7), t, detik=T); n.kepala(x=-4, z=8 * sin(t)); n.rambut(t, .3); ts.ikut(); kam(c, t, d, (1.25, -8.6, 1.75), (-.1, 6.5, 2.75), (-.1, .45, .1))
    return u
def s03b():
    H = Halaman('siang'); n = tari((.15, 1.2, 0), pi); ts = PR.tas(warna='cokelat', tokoh=n); isi((1.4, -.4, 2.2), (-.3, 1, 1.4), 16, PG, .8); c = Cam(34)
    def u(t, d): H.angin(t * 1.35, 2.4); siap(n, t * .3, .15, 1.2, pi - .25); q = ease((t - .2) / .9); n.kepala(z=16 * q - 4, x=-12 * q); n.ekspresi(kaget=.15, kedip=kd(t)); n.rambut(t, .7); ts.ikut(); kam(c, t, d, (.75, -1.15, 1.20), (-.10, 5.5, 2.72), (-.10, .16, .02))
    return u
# ---------- s04
def s04a():
    K = Kelas('siang', tanpa=('plafon',)); n = tari((1.12, 5.15, 0), pi); ts = PR.tas(warna='cokelat', ukuran=.82); [setattr(o, 'hide_render', True) for l in K.R.lampu for o in l.e.children_recursive if o.type == 'MESH']; c = Cam(33)
    def u(t, d): q = ease((t - .3) / 1.1); siap(n, t * .3, 1.12, 5.15, pi); n.putar('spine_01', 8 + 6 * q); n.putar('spine_02', 8 + 6 * q); n.kepala(x=22, z=-6); p = Vector((1.22, 5.40 + .18 * q, .745 + .20 * (1 - q) ** 1.3 + .03 * sin(q * pi))); ts.e.location = p; ts.e.rotation_euler.z = pi + .2; tgn(n, 'r', p + Vector((.145, -.02, .20)), (.1, 1, -.25), (-1, 0, 0), siku=(.9, -.4, -.4)); tgn(n, 'l', p + Vector((-.145, -.02, .22)), (-.1, 1, -.25), (1, 0, 0), siku=(-.9, -.4, -.4)); n.rambut(t, 0); kam(c, t, d, (-1.05, 5.25, 3.75), (.92, 5.42, .72), (.14, .04, -.12))
    return u
def kacamata_():
    e = empty('kacamata'); e['tempel'] = 1; m = mat('bingkai_km', (.030, .022, .018), .35, coat=.4); g = mat('lensa_km', (.20, .21, .20), .55); 
    for q in (-1, 1): torus(.021, .0018, m, e, (q * .027, 0, .021), 'Y', 32, 8); o = ball((q * .027, 0, .021), (.0195, .0008, .0195), g, e, 3); tube([(q * .048, 0, .030), (q * .052, .02, .030), (q * .030 , .062 , .006), (-q * .022, .068, .004)], .0014, m, e, 6)
    tube([(-.007, 0, .024), (0, -.001, .028), (.007, 0, .024)], .0014, m, e, 6); return e
def s04b():
    K = Kelas('siang'); n = tari((1.66, 5.02, 0), pi); kt = bahan('kayu', 'jati'); X, Y, Z = 1.30, 5.27, .585; balok_([(X, Y, Z, .46, .30, .014), (X - .23, Y, Z + .045, .014, .30, .10), (X + .23, Y, Z + .045, .014, .30, .10), (X, Y - .15, Z + .045, .50, .016, .12), (X, Y + .15, Z + .045, .46, .012, .10)], kt, 'laci'); balok_([(X - .13, Y + .03, Z + .012, .13, .19, .008)], bahan('kertas', (.36, .32, .22)), 'kertas_l'); k = kacamata_(); k.scale = (1.12,) * 3; k.location = (X + .02, Y - .015, Z + .010); k.rotation_euler = (-.10, 0, .35); g = random.Random(4); db = mat('debu_l', (.22, .20, .16), 1); [ball((X + g.uniform(-.2, .2), Y + g.uniform(-.12, .12), Z + .009), (g.uniform(.002, .005), g.uniform(.002, .005), .0012), db, None, 1) for _ in range(70)]; isi((.9, 4.9, 1.5), (X, Y, Z), 3.2, PG, .35); c = Cam(56)
    def u(t, d): q = ease((t - .3) / .9); siap(n, t * .3, 1.52, 5.00, pi + .1); n.putar('spine_01', 16); n.putar('spine_02', 16); n.kepala(x=24, z=10); telunjuk(n, (X - .035 + .05 * (1 - q), Y - .030, Z + .045 + .08 * (1 - q)), (.035, -.105, .060), 'l'); n.rambut(t, 0); kam(c, t, d, (1.02, 4.86, 1.13), (X + .01, Y - .01, Z + .02), (.05, .07, -.05), .002)
    return u
# ---------- s05 tanya jawab
KS5, TR5 = (-1.72, 5.72), (-.98, 5.28)
def s05a():
    K = Kelas('siang'); n = tari((*TR5, 0), 0); m = karso((*KS5, 0), 0); psi = yaw((*TR5, 0), (*KS5, 0)); muka(n, 6, (-.1, .75, .3), PG); isi((-.6, 6.4, 2.1), (*TR5, 1.4), 9, PG, .6); c = Cam(52)
    def u(t, d): siap(n, t * .3, *TR5, psi); n.kepala(z=0, x=-2, y=7 * ease(t / .5)); ucap(n, 's05a', t, senyum=.30, kaget=.10); n.rambut(t, .05); siap(m, t * .3, *KS5, yaw((*KS5, 0), (*TR5, 0))); m.kepala(x=6); m.rambut(t, 0); kam(c, t, d, (-1.60, 6.62, 1.50), (-1.06, 5.36, 1.34), (.03, -.08, 0))
    return u
def s05b():
    K = Kelas('siang'); m = karso((*KS5, 0), 0); psi = yaw((*KS5, 0), (*TR5, 0)); muka(m, 6, (.5, -.7, .3), PG); isi((-.3, 4.4, 1.8), (*KS5, 1.4), 7, PG, .5); c = Cam(62)
    def u(t, d): q = ease((t - .15) / .8); siap(m, t * .3, *KS5, psi - .35 * q); m.kepala(z=-34 * q, x=2); lirik(m, -.0022 * q, 0); ucap_tokoh(m, 'PAK KARSO', 's05b', t, sedih=.20, takut=.18); m.rambut(t, 0); h = kepala_(m, .05); kam(c, t, d, (h.x + .72, h.y - 1.02, h.z + .03), tuple(h - UP * .02), (-.04, .07, 0))
    return u
# ---------- s06 absen
def s06a():
    K = Kelas('siang'); n = tari((.62, 5.62, 0), 0); A = K.anak('gilang', 'nia', 'danu', 'wahyu', rambut=.7); b = Absen(1); isi((-.6, 6.7, 2.3), (-.4, 4.2, .9), 12, PG, .8); c = Cam(34)
    def u(t, d): siap(n, t * .3, .62, 5.62, -.10); n.kepala(x=22 * (1 - ease((t - .9) / .7)) + 4, z=-10); pegang_buku(n, b.e, .30, 1.13, .55, .02); n.rileks('r'); n.rambut(t, 0); anak_duduk(K, A, t, (.55, 5.6, 1.45)); kam(c, t, d, (.52, 6.90, 1.92), (-.14, 4.35, 1.04), (-.05, -.10, 0))
    return u
def s06b():
    K = Kelas('siang'); n = tari((.86, 5.75, 0), 0); A = K.anak('gilang', 'nia', 'danu', rambut=.8); isi((-1.0, 6.2, 2.3), (-.8, 4.0, .9), 12, PG, .8); c = Cam(38); T = {'gilang': W('s06b', 'Gilang', 1.0), 'nia': W('s06b', 'Nia', 1.6)}
    def u(t, d):
        anak_duduk(K, A, t, (.45, 5.8, 1.45))
        for k, a in T.items():
            q = ease((t - a + .15) / .35) - .0 * ease((t - a - .9) / .5)
            if q > 0: A[k].jari('r', 4, 4); acung_q(A[k], 'r', q, K, k); A[k].ekspresi(senyum=.4 * q, kedip=kd(t, 5)); A[k].rambut(t, 0)
        siap(n, t * .3, .86, 5.75, -.5); n.rambut(t, 0); kam(c, t, d, (.22, 6.35, 1.72), (-.86, 3.5, .98), (-.06, -.12, 0))
    return u
def acung_q(n, k, q, K, nm, tinggi=.30):
    """Dari atas meja ke teracung."""
    m = K.m[nm]; s_ = 1 if k == 'l' else -1; a = Vector(m.titik(0, 0, 0)) + Vector((-s_ * .115, -.115, m.atas + .024)); upd(); b = titik(n, 'upperarm_' + k, False) + arah(n, (.09 * s_, -.10, tinggi)); p = a.lerp(b, q) + Vector((0, .10 * sin(q * pi), 0)); F = Vector((s_ * .45, 1, 0)).lerp(Vector((0, .12, 1)), q); N = Vector((0, 0, -1)).lerp(Vector((0, 1, 0)), q); n.letak(k, p, F, N, siku=(-s_ * .9, .3, -.6)); n.rileks(k, .5)
def s06c():
    K = Kelas('siang'); A = K.anak('lala', 'danu', 'nia', 'wahyu', rambut=.8); isi((1.6, 5.9, 2.2), (.4, 3.4, .9), 14, PG, .8); c = Cam(33); a = W('s06c', 'Danu', 1.0); b = W('s06c', 'Lala', 1.6)
    def u(t, d):
        anak_duduk(K, A, t, (-.1, 5.9, 1.45)); acung_q(A['danu'], 'r', .82 * ease((t - a + .1) / .9), K, 'danu', .16); A['danu'].rambut(t, 0); q = ease((t - b + .2) / .28); acung_q(A['lala'], 'l', q, K, 'lala', .36); A['lala'].ekspresi(senyum=.75 * q + .2, kedip=kd(t)); A['lala'].rambut(t, 0); kam(c, t, d, (1.42, 6.02, 1.62), (.05, 3.25, .92), (-.05, -.10, 0))
    return u
# ---------- s07-s08 Lala
def s07a():
    K = Kelas('siang'); A = K.anak('gilang', 'nia', 'wahyu', 'putri', 'danu', rambut=.5); L = lala((0, 3.7, 0), pi); n = tari((.30, 6.12, 0), 0); c = Cam(28); T = max(2.8, DUR('s07a'))
    def u(t, d): anak_duduk(K, A, t, (.2, 5.9, 1.3)); siap(n, t * .3, .36, 6.12, -.15); n.kepala(x=10); n.ekspresi(senyum=.3); n.rambut(t, 0); jalan(L, 'walk-relaxed', (.02, 3.95), (.10, 5.15), t, detik=T); L.kepala(x=-8, y=5 * sin(t * 4)); L.ekspresi(senyum=.8, kedip=kd(t)); L.rambut(t, .5); kam(c, t, d, (-1.62, 6.72, 1.98), (.16, 4.3, .82), (.05, -.12, -.04))
    return u
def s07b():
    K = Kelas('siang'); L = lala((.08, 5.28, 0), pi); muka(L, 5, (-.55, .75, .35), PG); isi((.9, 6.3, 1.9), (.08, 5.28, 1.1), 6, PG, .5); c = Cam(60)
    def u(t, d): siap(L, t * .3, .08, 5.28, pi + .1); L.kepala(x=-15, z=-6, y=6 * sin(t * 2.2)); ucap_tokoh(L, 'LALA', 's07b', t, senyum=.60); L.rambut(t, .1); h = kepala_(L, .035); kam(c, t, d, (h.x - .98, h.y + 1.0, h.z + .08), tuple(h - UP * .05), (.05, -.05, 0))
    return u
def s08a():
    K = Kelas('siang'); A = K.anak('gilang', rambut=1); L = lala((-.05, 4.98, 0), -pi / 2); tp = PR.buku(warna='biru', jumlah=4, seed=6); bk_ = PR.buku(warna='merah', jumlah=1, seed=2); isi((-.9, 6.6, 2.0), (-.4, 4.9, .9), 13, PG, .7); c = Cam(44)
    def u(t, d):
        K.duduk(A['gilang'], 'gilang', t); q = ease((t - .3) / 1.1); tatap(A['gilang'], (-.35, 5.0, .75), 1); tangan_meja(A['gilang'], K, 'gilang', 'lr'); A['gilang'].rambut(t, 0); siap(L, t * .3, -.17, 5.02, -pi / 2 + .2); L.putar('spine_02', 10 * q); L.putar('spine_01', 8 * q); L.kepala(x=16, z=6); L.ekspresi(senyum=.55, kedip=kd(t)); P0 = Vector((-.28, 4.86, .90)); tp.e.location = P0; tp.e.rotation_euler = (0, 0, pi / 2); tgn(L, 'l', P0 + Vector((.02, .0, -.034)), (-1, .15, 0), (0, 0, 1), siku=(.5, -.9, -.7)); a = Vector((-.36, 5.18, .98)); z = Vector((-.62, 5.00, K.m['gilang'].atas + .010)); w = ease((t - 1.75) / .7); p = a.lerp(z, q) + UP * .05 * sin(q * pi); bk_.e.location = p; bk_.e.rotation_euler = (0, 0, pi / 2 + .2); hn = p + Vector((.075, .02, .046)); hn = hn.lerp(Vector((-.30, 5.22, .92)), w); tgn(L, 'r', hn, (-1, -.15, -.15), (0, 0, -1), siku=(.6, .9, -.3)); L.jari('r', 16, 8); L.rambut(t, .1); kam(c, t, d, (-1.12, 6.62, 1.34), (-.36, 4.98, .92), (.06, -.14, 0))
    return u
# ---------- s09 Danu
def s09a():
    K = Kelas('siang'); A = K.anak('danu'); n = A['danu']; K.duduk(n, 'danu', 0); isi((-1.7, 2.9, 1.5), (-.8, 1.7, 1.0), 7, PG, .5); isi((.2, 2.9, 1.3), (-.8, 1.7, 1.0), 2.5, BR, .5); c = Cam(60)
    def u(t, d): K.duduk(n, 'danu', t * .4); tatap(n, (.55, 6.2, 1.5), 1); tangan_meja(n, K, 'danu'); n.ekspresi(marah=.10); n.rambut(t, 0); h = kepala_(n, .04); kam(c, t, d, (h.x - .28, h.y + 1.34, h.z + .05), tuple(h - UP * .03), (.03, -.18, 0), .003)
    return u
def s09b():
    K = Kelas('siang'); A = K.anak('danu', 'nia', 'gilang', rambut=.8); A2 = K.anak('wahyu', 'lala', 'putri', rambut=.5); A.update(A2); n = tari((-.30, 6.52, 0), pi); isi((-.9, 5.2, 2.4), (-.3, 6.4, 1.3), 14, PG, .7); kp = balok_([(0, 0, 0, .010, .010, .055)], mat('kapur', (.62, .62, .58), .9), 'kapur')[0]; c = Cam(40); a = max(.35, W('s09b', 'ngelihatin', .8) - .35)
    def u(t, d):
        anak_duduk(K, A, t, (-.3, 6.5, 1.4)); q = ease((t - a) / .7); siap(n, t * .3, -.30, 6.57, pi - 1.75 * q); w = 1 - q; p = Vector((-.02 + .10 * min(t, a) + .03 * sin(t * 9) * w, 6.93, 1.60 + .02 * sin(t * 13) * w)); tgn(n, 'r', p + Vector((-.01, -.075, -.06)) + Vector((.02, -.12, -.38)) * q, (0, .55 - .3 * q, .8 - .5 * q), (-.2, 1, 0), siku=(.9, -.4, -.7)); n.jari('r', 40, 26); n.kepala(z=-46 * q, x=5 * q); n.ekspresi(kaget=.2 * q, kedip=kd(t)); n.rambut(t, .1); kam(c, t, d, (-1.12, .50, 1.36), (-.42, 5.8, 1.22), (.04, .10, 0))
    return u
# ---------- s10-s11 buku absen
BA = (1.22, 5.58)
def _meja_absen(part=1, lens=48):
    K = Kelas('siang'); n = tari((1.58, 5.16, 0), pi); b = Absen(part); b.e.location = (*BA, .748); b.e.rotation_euler = (0, 0, .06); isi((.5, 5.3, 1.9), (*BA, .75), 5, PG, .5); return K, n, b, Cam(lens)
def telunjuk(n, p, dari=(.055, -.105, .050), k='r'):
    """Ujung telunjuk di titik p (kira-kira), tangan datang dari arah badan."""
    v = Vector(dari); return tgn(n, k, Vector(p) + v, (-v * 1.0), Vector((0, .15, -1)), siku=arah(n, (-.8 if k == 'r' else .8, .5, -.2)), gaya='tunjuk')
def s10a():
    K, n, b, c = _meja_absen(1, 46)
    def u(t, d): siap(n, t * .3, 1.56, 5.16, pi + .15); n.putar('spine_02', 16); n.putar('spine_01', 16); n.kepala(x=24); q = ease((t - .1) / max(1.0, d - .3)); telunjuk(n, b.di(.50, .24 + .50 * q, .012)); n.rambut(t, 0); kam(c, t, d, (1.20, 5.10, 1.52), (1.33, 5.60, .75), (.0, .06, -.10), .002)
    return u
def s10b():
    K, n, b, c = _meja_absen(1, 60)
    def u(t, d): siap(n, t * .3, 1.58, 5.14, pi + .15); n.putar('spine_02', 16); n.putar('spine_01', 16); n.kepala(x=24); q = ease((t - .15) / .9); telunjuk(n, b.di(.30 + .56 * q, .945, .012), (.055, -.100, .055)); n.rambut(t, 0); kam(c, t, d, (1.24, 5.15, 1.16), (1.325, 5.495, .755), (.0, .05, -.05), .002)
    return u
def s11a():
    K = Kelas('siang'); n = tari((.10, 5.85, 0), 0); b = Absen(1); muka(n, 6, (-.55, -.7, .25), PG); isi((.9, 4.7, 1.9), (.1, 5.8, 1.3), 8, PG, .6); c = Cam(46); a = max(1.0, W('s11a', 'Kupikir', 1.9) - .2)
    def u(t, d): q = ease((t - a) / .7); siap(n, t * .3, .10, 5.85, .05); n.kepala(x=24 - 20 * q, z=-6 + 26 * q); n.ekspresi(marah=.22 * (1 - q) + .05, takut=.14, kaget=.12 * q, kedip=1 if a - .1 < t < a + .02 else 0); pegang_buku(n, b.e, .30, 1.12, .75, .03); telunjuk(n, b.di(.4, .92, .01), (-.045, .02, .10)) if 0 else n.rileks('r'); n.rambut(t, .05); kam(c, t, d, (-.92, 4.42, 1.50), (.06, 5.80, 1.27), (.06, .12, 0))
    return u
# ---------- s12-s15 baris sore
BR6 = dict(gilang=-1.55, nia=-.93, wahyu=-.31, putri=.31, danu=.93, lala=1.55); YB = 3.4
def baris(A, t, tuju=(0, 1.5, 1.4), nunduk=0, kecuali='lala', senyum=.6):
    for i, (k, n) in enumerate(A.items()):
        siap(n, t * .3 + i, BR6[k], YB, 0); q = nunduk if k != kecuali else 0
        if q < 1: tatap(n, tuju, 1 - q)
        if q > 0: n.kepala(x=44 * q, z=0); n.putar('spine_03', 9 * q)
        n.ekspresi(senyum=senyum if k == 'lala' else 0, takut=.25 * q, kedip=kd(t, i) if not q else q * .55); n.rambut(t, .15)
def semua(rambut=.7): return {k: (lala if k == 'lala' else ANAK[k])((BR6[k], YB, 0), 0, rambut=rambut) for k in NM6}
def s12a():
    H = Halaman('sore'); A = semua(.6); n = tari((-.75, 1.05, 0), pi); isi((.6, -.6, 2.6), (0, 3.2, 1.0), 60, SR, 1.2); c = Cam(27)
    def u(t, d): H.angin(t, 1.4); baris(A, t, (-.75, 1.05, 1.45)); siap(n, t * .3, -.75, 1.05, pi - .3 + .25 * sin(t * .8)); n.kepala(z=-14 + 22 * ease(t / d)); n.rambut(t, .3); kam(c, t, d, (1.25, -2.35, 1.98), (.02, 3.3, 1.12), (-.12, .22, -.05))
    return u
def _tunjuk_ke(n, t, x, y=YB, z=1.05, k='r', q=1.0):
    b = titik(n, 'upperarm_' + k, False); v = (Vector((x, y, z)) - b).normalized(); p = b + v * (.50 * q + .02); tgn(n, k, p, v, (-.55, 0, -1), siku=(.8, -.2, -.8), gaya='tunjuk')
def _telunjuk_ke(n, x, px, y=1.88, z=1.30):
    """Tangan menunjuk dilihat dari samping belakang: telapak di (px, y), telunjuk ke anak di x."""
    p = Vector((px, 1.80, 1.36)); tgn(n, 'r', p, (.10, .62, .78), (.10, .80, -.62), siku=(.35, -.3, -1), gaya='tunjuk')
def _urut(t, L):
    """Titik x yang ditunjuk: berpindah tepat di kata."""
    x = L[0][1]
    for a, b in zip(L, L[1:]): x += (b[1] - a[1]) * ease((t - b[0] + .12) / .30)
    return x
def s13a():
    H = Halaman('sore', rumput=.6); A = {k: ANAK[k]((BR6[k], YB, 0), 0) for k in ('gilang', 'nia', 'wahyu')}; n = tari((-1.50, 1.15, 0), pi); isi((-.4, .6, 2.2), (-.9, 3.3, 1.0), 30, SR, .9); c = Cam(27); a = W('s13a', 'Dua', .9)
    def u(t, d): H.angin(t, 1.2); baris(A, t, (-1.7, 1.6, 1.4)); x = _urut(t, [(0, BR6['gilang']), (a, BR6['nia'])]); siap(n, t * .3, -1.88 + .30 * (x + 1.55), 1.52, pi - .15); _telunjuk_ke(n, x, -1.32 + .52 * (x + 1.55)); n.kepala(z=6); n.rambut(t, .2); kam(c, t, d, (-1.02, .42, 1.52), (-.98, 3.2, 1.02), (.04, .08, 0))
    return u
def s13b():
    H = Halaman('sore', rumput=.6); A = {k: (lala if k == 'lala' else ANAK[k])((BR6[k], YB, 0), 0) for k in ('wahyu', 'putri', 'danu', 'lala')}; n = tari((.2, 1.75, 0), pi); isi((1.2, 1.0, 2.2), (.9, 3.3, 1.0), 26, SR, .9); c = Cam(40); J = [(0, BR6['wahyu'] + .1), (W('s13b', 'Empat', .8), BR6['putri']), (W('s13b', 'Lima', 1.5), BR6['danu']), (W('s13b', 'Enam', 2.3), BR6['lala'])]
    def u(t, d): H.angin(t, 1.2); x = _urut(t, J); baris(A, t, (x - .75, 1.5, 1.45), senyum=.35 + .5 * ease((t - J[-1][0]) / .4)); siap(n, t * .3, x - .52, 1.50, pi - .05); _telunjuk_ke(n, x, x - .10); n.rambut(t, .2); a, b = shake(t, .004); e = ease(t / d); c.at((x + .04 + a, .84 + .10 * e, 1.50 + b), (x + .02, YB, 1.06))
    return u
def s14a():
    H = Halaman('sore'); c = Cam(27); a = max(.5, W('s14a', 'berhenti', 1.4) - .05)
    def u(t, d): k = 1 - ease((t - a) / .28); H.angin(min(t, a + .28) * 1.4, 2.8 * k + .0); kam(c, t, d, (-1.2, -1.6, 1.55), (-1.6, 12.0, 4.35), (0, .35, 0), .004 * (.3 + .7 * k))
    return u
def s14b():
    H = Halaman('sore', rumput=.6); H.angin(0, 0); A = semua(.8); isi((-.6, .4, .9), (.2, 3.3, 1.0), 26, SR, 1.0); c = Cam(19); a = max(.25, W('s14b', 'langsung', .6) - .1)
    def u(t, d): baris(A, t, (-1.05, 1.0, 1.45), ease((t - a) / .45), senyum=.5); kam(c, t, d, (.30, -.30, .52), (.02, 3.4, 1.05), (-.05, .14, 0))
    return u
KS15 = (-.3, 8.1)
def _s15(sud, sebut, s, pilih):
    H = Halaman('sore', rumput=.5); m = karso((*KS15, .14), 0); tj = (.6, 6.9, 1.55); psi = yaw((*KS15, 0), tj); p = titik(m, 'head', False); light('AREA', (p.x + .5, p.y - .8, p.z + .35), 6.5, PG, .4, target=tuple(p), gl=False); c = Cam(60)
    def u(t, d): H.angin(0, 0); q = ease((t - .5) / .8) if pilih else 0; siap(m, t * .3, *KS15, psi - .3 * q); m.kepala(x=-4, z=-40 * q); lirik(m, -.0016 * q, 0); ucap_tokoh(m, 'PAK KARSO', s, t, takut=.42, sedih=.12); m.rambut(t, .1); h = kepala_(m, .04); a = psi + math.radians(sud); e = ease(t / d); x, y = shake(t, .004); c.at((h.x + sin(a) * (1.36 - .10 * e) + x, h.y - cos(a) * (1.36 - .10 * e), h.z + .02 + y), tuple(h - UP * .03))
    return u
def s15a(): return _s15(42, 0, 's15a', 0)
def s15b(): return _s15(-48, 0, 's15b', 1)
# ---------- s16-s18 kamar
def s16a():
    K = Kamar('malam', tanpa=('plafon',)); n = tari(); sikap(n, 'tidur', 0, kasur=K.ks); S = Selimut_([n], .42, 1.42, 1.40, 2.68, .425); muka(n, 2.2, (-.4, -.2, .8), BR, .5); c = Cam(40)
    def u(t, d): sikap(n, 'tidur', t * .5, kasur=K.ks); q = ease((t - .9) / .9); tatap(n, (30 * q, -2), 1) if 0 else n.kepala(z=-6 + 30 * q, x=0); n.ekspresi(takut=.22 * q, kedip=1 if .5 < t < .62 else 0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((.30 + a, 1.62 + .10 * e, 2.85 - .18 * e + b), (.86, 2.72, .5))
    return u
def duduk_kasur(n, t, K, y=1.75, rz=-pi / 2): sikap(n, 'duduk', t, di=(.52, y), z=K.ks.atas + .015, rz=rz); upd()
def s16b():
    K = Kamar('malam'); n = tari(); duduk_kasur(n, 0, K); muka(n, 2.2, (-.5, .6, .3), BU); isi((-.9, 1.0, 1.9), (.5, 1.8, 1.0), 6, BR, .6); c = Cam(36)
    def u(t, d): duduk_kasur(n, t * .4, K); q = ease((t - .35) / .8); w = ease((t - 1.9) / .7); [paha_(n, k) for k in 'lr']; n.putar('spine_02', -8 * (1 - q)); n.kepala(z=-62 * q, x=6 * (1 - q)); lirik(n, -.0014 * w, 0); n.ekspresi(takut=.30 * q, kaget=.16 * w, kedip=1 if 1.5 < t < 1.62 else 0); n.rambut(t, .05); kam(c, t, d, (-1.12, .78, 1.42), (.30, 1.98, .98), (.12, .08, 0))
    return u
def paha_(n, k): q = 1 if k == 'l' else -1; upd(); p = titik(n, 'calf_' + k, False).lerp(titik(n, 'thigh_' + k, False), .35) + UP * .105; tgn(n, k, p, arah(n, (-.25 * q, -1, -.08)), (0, 0, -1), siku=arah(n, (.9 * q, .3, -.4)))
def s17a():
    K = Kamar('malam'); n = tari(); duduk_kasur(n, 0, K); S = Selimut_([n], -.05, 1.35, 1.42, 2.08, .44); isi((-.6, 1.5, 1.6), (.1, 1.75, .8), 3.4, KN, .35); isi((-.3, 2.6, 1.5), (.1, 1.75, .8), 3.5, BU, .4); c = Cam(56); JJ = ('index', 'middle', 'ring', 'pinky')
    def u(t, d):
        duduk_kasur(n, t * .3, K); n.kepala(x=24, z=0); a0 = .25; dl = min(.5, max(.3, (W('s17a', 'lima', 3.0) - a0) / 5)); p = Vector((.10, 1.72, .84)); tgn(n, 'r', p, (-.25, .06, 1), (-1, -.10, -.2), siku=(.4, .75, -.7)); tgn(n, 'l', Vector((.06, 1.60, .70)), (-1, .2, 0), (0, 0, -1), siku=(.3, -.8, -.4))
        for i, j in enumerate(JJ): q = ease((t - a0 - i * dl) / .16); n.tekuk('r', j, 78 - 74 * q, 88 - 82 * q, 55 - 50 * q)
        q = ease((t - a0 - 4 * dl) / .18); n.jempol('r', 42 * (1 - q), 34 * (1 - q) + 2); n.rambut(t, 0); kam(c, t, d, (-.72, 1.98, 1.02), (.10, 1.72, .84), (.06, -.03, 0), .002)
    return u
def s18a():
    K = Kamar('malam'); n = tari((-.52, 2.86, 0), pi); isi((-.42, 3.32, 1.7), (-.5, 2.86, 1.4), 1.0, BU, .5); isi((.7, 2.2, 1.9), (-.5, 2.9, 1.4), 1.9, BR, .5); c = Cam(40)
    def u(t, d): q = ease((t - .35) / .7); K.j.sibak(.34 * q); siap(n, t * .3, -.50, 2.86, pi + .1); n.kepala(z=8, x=4, y=3 * q); lirik(n, 0, -.0006); n.ekspresi(takut=.34 * q, kedip=kd(t)); x = -.42 + .06 + .20 * q; tgn(n, 'r', Vector((x, 3.225, 1.40)), (-.15, .55, .8), (-.6, .7, 0), siku=(.9, -.3, -.7)); n.jari('r', 34, 24); n.rambut(t, 0); kam(c, t, d, (1.25, 2.86, 1.52), (-.42, 3.02, 1.44), (-.12, .0, 0))
    return u
def _malam(**a): return Halaman('malam', **a)
def s18b():
    H = _malam(); g = gilang((-2.4, 5.6, 0), -pi / 2); isi((-1.6, 3.4, 3.0), (-3.2, 5.6, .8), 26, BU, .9); c = Cam(34); T = max(3.2, DUR('s18b') + .3)
    def u(t, d): H.angin(t, .5); jalan(g, 'walk-relaxed', (-1.95, 5.55), (-3.35, 5.62), t, detik=T); upd(); b = titik(g, 'upperarm_l', False); tgn(g, 'l', b + Vector((-.30, -.10, -.03)), (-1, -.1, .12), (0, 0, -1), siku=(0, -.4, -1)); g.kepala(x=-3); g.rambut(t, .1); kam(c, t, d, (1.35, 3.55, 1.85), (-4.2, 5.95, 1.35), (-.25, .05, -.04))
    return u
# ---------- s19-s21 lengan
def gandeng(L, g, t, k='l', ujung=(-10.6, 6.3, 1.05), tinggi=.0, dorong=.0, tegang=1.0):
    """Tangan pucat menggandeng tangan kiri Gilang; lengannya melayang setinggi pinggang sampai ke hutan."""
    upd(); b = titik(g, 'upperarm_' + k, False); f = Vector((-1, 0, 0)); p = b + Vector((-.26, -.10, -.14 + tinggi)); tgn(g, k, p, (-1, -.05, -.15), (0, 1, 0), siku=(.1, -.3, -1)); g.jari(k, 38, 20); T = g.telapak(k); q = T.translation; r = Vector((-1, .06, .02)); tl(L, q + Vector((-.058, .046, .014)), (1, -.05, -.10), (0, -1, 0), [q + Vector((-.42, .05, .03)), q + Vector((-1.1, .12, -.03 * (2 - tegang) + .02 * sin(t * 1.3))), Vector((-5.4, 6.0, .62 + .03 * sin(t * 1.1))), Vector((-7.8, 6.1, .80)), Vector(ujung)]); L.curl(46, 40)
    tl(L, q + Vector((-.058, .046, .014)), (1, -.05, -.10), (0, -1, 0), [q + Vector((-.42, .05, .03)), q + Vector((-1.1, .12, -.03 * (2 - tegang) + .02 * sin(t * 1.3))), Vector((-5.4, 6.0, .62 + .03 * sin(t * 1.1))), Vector((-7.8, 6.1, .80)), Vector(ujung)])
def s19a():
    H = _malam(rumput=.5); g = gilang((-2.6, 5.6, 0), -pi / 2); L = Lengan('r'); isi((-2.9, 4.4, 1.6), (-2.9, 5.5, .75), 5.5, BR, .4); isi((-3.6, 6.6, 1.5), (-2.9, 5.5, .8), 5, BU, .5); c = Cam(54)
    def u(t, d): H.angin(t, .3); siap(g, t * .3, -2.6, 5.6, -pi / 2); gandeng(L, g, t); g.rambut(t, .1); q = g.telapak('l').translation; kam(c, t, d, (q.x - .10, q.y - .98, q.z + .22), (q.x - .06, q.y, q.z), (-.05, .12, 0), .003)
    return u
def s19b():
    H = _malam(); g = gilang((-1.9, 5.6, 0), -pi / 2); L = Lengan('r', tebal=.036); isi((-3.5, 2.6, 4.6), (-4.2, 5.8, .5), 120, BU, 1.6); c = Cam(30); T = max(3.0, DUR('s19b') + .2)
    def u(t, d): H.angin(t, .3); jalan(g, 'walk-relaxed', (-1.75, 5.6), (-2.25, 5.62), t, detik=T); gandeng(L, g, t); g.rambut(t, .1); kam(c, t, d, (-2.3, 1.35, 7.0), (-3.75, 6.05, .55), (-.45, .1, 0))
    return u
def _siluet_set(kuat=1.0, x=-10.15, y=6.25):
    s = siluet(x, y, pi / 2, 2.75); light('AREA', (-13.2, 5.2, 2.2), 260 * kuat, BU, 1.8, target=(-12.6, 7.2, 1.6), gl=False); light('AREA', (-11.4, 9.0, 3.2), 150 * kuat, BU, 1.6, target=(-11.8, 6.4, 1.4), gl=False); return s
def s20a():
    H = _malam(); g = gilang((-3.9, 5.6, 0), -pi / 2); L = Lengan('r', tebal=.036); s = _siluet_set(3.0); isi((-5.0, 3.4, 3.2), (-5.4, 5.8, .8), 50, BU, 1.2); c = Cam(23)
    def u(t, d): H.angin(t, .15); siap(g, t * .3, -3.95, 5.6, -pi / 2); gandeng(L, g, t, ujung=(-9.98, 6.22, 1.62)); g.kepala(x=-6); g.rambut(t, .1); s.rotation_euler.x = .02 * sin(t * 1.1); kam(c, t, d, (-6.5, -2.65, 1.72), (-6.75, 6.0, 1.75), (-.1, .45, 0), .003)
    return u
def s21a():
    H = _malam(rumput=.6); g = gilang((-3.0, 5.6, 0), -pi / 2); L = Lengan('r'); isi((-1.6, 4.4, 1.9), (-3.0, 5.5, 1.1), 8, BR, .5); muka(g, 3, (.7, -.6, .2), KN); c = Cam(46)
    def u(t, d): H.angin(t, .2); q = ease(t / .7); siap(g, t * .3, -3.0, 5.6, -pi / 2 + .55 * q); gandeng(L, g, t); g.kepala(z=58 * q, x=-6); ucap_tokoh(g, 'GILANG', 's21a', t, senyum=.62 * q); g.rambut(t, .1); h = kepala_(g, .0); kam(c, t, d, (h.x + 1.25, h.y - 1.42, h.z + .16), (h.x - .10, h.y, h.z - .17), (-.08, .10, 0))
    return u
def s21b():
    H = _malam(rumput=.7); g = gilang((-3.0, 5.6, 0), -pi / 2); L = Lengan('r', tebal=.036); isi((-2.2, 3.8, 2.6), (-3.6, 5.6, .9), 30, BU, .8); c = Cam(36); T = max(2.6, DUR('s21b') + .3)
    def u(t, d): H.angin(t, .2); jalan(g, 'walk-relaxed', (-3.0, 5.6), (-4.3, 5.7), t, detik=T); gandeng(L, g, t); q = 1 - ease((t - 1.1) / .8); g.kepala(z=66 * q, x=-4); g.ekspresi(senyum=.6); g.rambut(t, .15); kam(c, t, d, (-.35, 3.1, 1.55), (-4.6, 5.95, 1.05), (-.10, .05, 0))
    return u
def s90c():
    H = _malam(); g = gilang((-2.55, 5.45, 0), -pi / 2); L = Lengan('r', besar=1.35, tebal=.042); s = _siluet_set(2.6, -9.9, 6.3); isi((-1.3, 3.8, 2.4), (-2.8, 5.4, .9), 22, BR, .7); isi((-4.6, 4.0, 2.6), (-5.4, 5.8, .8), 40, BU, 1.0); c = Cam(33)
    def u(t, d): H.angin(t, .3); sikap(g, 'jalan', .32, di=(-2.55, 5.45), rz=-pi / 2) if 0 else gerak(g, 'walk-relaxed', .30); g.r.location.x, g.r.location.y = -2.55, 5.45; g.r.rotation_euler.z = -pi / 2; gandeng(L, g, t, ujung=(-9.75, 6.25, 1.62)); g.kepala(x=-8); g.rambut(t, .2); c.at((-.42, 3.62, 1.12), (-4.3, 5.9, 1.42))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
