"""Syal Ibu Mertua Part 1. Semua tokoh, tempat, dan kuyang ada di sim1/dasar.py. Kuyang di sini selalu muka=False (wajah tertutup rambut)."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); _B = os.path.dirname(_D)
import importlib.util as _iu
def _muat_(nm, f):
    if nm not in sys.modules: q = _iu.spec_from_file_location(nm, f); m = _iu.module_from_spec(q); sys.modules[nm] = m; q.loader.exec_module(m)
    return sys.modules[nm]
DS = _muat_('dasar_sim', _B + '/sim1/dasar.py'); from dasar_sim import *; import dasar_sim as DS
muat(_D); DUR = rencana('sim1')
MT = 'BU MARNI'
# ---------- s01-s02 Bu Marni
def kencang(m, t, q=1.0):
    """Dua tangan mengencangkan syal di depan leher."""
    H = m.m; upd(); M = m.r.matrix_world @ m.r.pose.bones['neck_01'].matrix @ m.r.data.bones['neck_01'].matrix_local.inverted(); z0 = m.r.data.bones['neck_01'].head_local.z; p = M @ Vector((.028, H['leher'][2] - H['leher'][1] * 1.55 - .045, z0 - .004)); f, l = arah(m, (0, -1, 0)), arah(m, (1, 0, 0)); s = .5 + .5 * sin(t * 2.6 - .8); w = .006 + .020 * s
    for k, g in (('l', 1), ('r', -1)): F = (-l * g * .72 + UP * .45 - f * .35).normalized(); a = p + l * g * w + UP * (.004 - .018 * s) + f * .012; tgn(m, k, a - F * .018 + f * .006, F, (-f * .75 - l * g * .4), siku=l * g * .9 - UP * .75 + f * .1); m.tekuk(k, 'index', 42, 46, 24); m.tekuk(k, 'middle', 50, 50, 26); m.tekuk(k, 'ring', 58, 54, 28); m.tekuk(k, 'pinky', 62, 54, 28); m.jempol(k, 42, 18)
def s01a():
    S = Rumah('sore', isian=.7); [setattr(o, 'hide_render', True) for o in S.L2.e.children_recursive]; m = marni(); isi((-.6, 1.2, 1.7), (-.2, 2.6, 1.25), 4, PG, .4); c = Cam(66)
    def u(t, d): S.api(t); siap(m, t * .5, -.2, 2.6, .15); m.kepala(x=4 - 4 * ease(t / d), z=-6); kencang(m, t); lirik(m, -.0009, 0); m.ekspresi(marah=.12, kedip=kd(t)); m.rambut(t, 0); dekat(c, t, d, m, .26, -1.42, -.08, .06, -.175)
    return u
class Uap:
    def __init__(s, p, n=9): g = random.Random(3); M = HT.bahan('kain', 'putih') if 0 else __import__('prop').kabut_bahan(.10); s.p = Vector(p); s.L = [(ball((0, 0, -9), 1, M, None, 3), g.uniform(0, 1), g.uniform(-.05, .05), g.uniform(0, 6)) for _ in range(n)]; [(o.__setitem__('tempel', 1), setattr(o, 'visible_shadow', False)) for o, *_ in s.L]
    def update(s, t):
        for o, a, x, f in s.L: u = (t * .45 + a) % 1; r = .05 + .13 * u; o.location = (s.p.x + x + .05 * sin(t + f), s.p.y + .04 * cos(t * .8 + f), s.p.z + .02 + .55 * u); k = r * (1 if u < .75 else (1 - u) / .25 + .01); o.scale = (k, k, k * 1.25)
def _masak(S):
    m = marni(); sd = empty('sendok'); K = Rakit(sd); K.p(bahan('kayu', (.22, .13, .07)), [(0, 0, 0), (0, 0, .40)], .0085, n=10, halus=False); K.i(bahan('kayu', (.20, .12, .06)), (0, 0, -.02), (.055, .022, .075), .8, .8, 20); K.jadi('sendok'); sd['tempel'] = 1; [o.__setitem__('tempel', 1) for o in sd.children]; up = Uap(S.panci + Vector((0, 0, .15))); C = S.panci
    def pose(t):
        up.update(t); siap(m, t * .5, -1.13, 3.12, -pi / 2 - .1); m.putar('spine_01', 5); m.putar('spine_02', 6); upd(); a = t * 2.2; b = C + Vector((.065 * cos(a), .055 * sin(a), .075)); h = Vector((C.x + .26 + .03 * cos(a), C.y - .06 + .02 * sin(a), C.z + .40)); d = (h - b).normalized(); sd.location = b; sd.rotation_mode = 'QUATERNION'; sd.rotation_quaternion = d.to_track_quat('Z', 'Y'); g = b + d * .36; F = Vector((-.75, -.15, -.30)); F = (F - d * F.dot(d)).normalized(); tgn(m, 'r', g - F * .080 + Vector((0, 0, .0)), F, d.cross(F), siku=(.2, .8, -.8)); m.jari('r', 60, 34); b_ = titik(m, 'upperarm_l', False); tgn(m, 'l', b_ + Vector((-.16, -.05, -.36)), (-.8, .2, -.3), (0, .1, -1), siku=(.4, -.6, -.4)); m.jari('l', 24, 18); m.kepala(x=14, z=0)
    return m, pose
def s02a():
    S = Rumah('sore', isian=.8); m, ps = _masak(S); isi((-.2, 1.7, 2.1), (-1.3, 3.1, 1.1), 11, PG, .6); c = Cam(37)
    def u(t, d): S.api(t); ps(t); m.ekspresi(kedip=kd(t)); m.rambut(t, 0); kam(c, t, d, (.42, 1.55, 1.52), (-1.32, 3.12, 1.02), (-.08, .10, -.02))
    return u
def s02b():
    S = Rumah('sore', isian=.8); m, ps = _masak(S); isi((-1.7, 2.1, 1.7), (-1.15, 3.0, 1.3), 5, PG, .4); isi((-.3, 2.0, 1.6), (-1.15, 3.0, 1.3), 3, KG, .4); c = Cam(60)
    def u(t, d): S.api(t); ps(t + 2.5); q = ease((t - .5) / .35); lirik(m, .0017 * q, 0); m.kepala(x=8, z=10 * q); m.ekspresi(marah=.22 * q, kedip=0 if q > .1 else kd(t)); m.rambut(t, 0); dekat(c, t, d, m, -.62, -1.30, .06, .06, -.05)
    return u
# ---------- s03 datang
def tas_kain(warna=(.16, .10, .06)):
    e = empty('tas_k'); K = Rakit(e); m = bahan('kain', warna); K.i(m, (0, 0, -.40), (.36, .16, .26), .45, .5, 40); [K.p(bahan('kain', tuple(q * .7 for q in warna)), [(-.10, q * .04, -.29), (-.05, q * .02, -.10), (0, 0, 0), (.05, q * .02, -.10), (.10, q * .04, -.29)], .009, n=8) for q in (-1, 1)]; K.jadi('tas_k'); e['tempel'] = 1; [o.__setitem__('tempel', 1) for o in e.children]; return e
def jinjing(n, e, t, k='r', pj=.40):
    upd(); q = 1 if k == 'l' else -1; b = titik(n, 'upperarm_' + k, False); p = b + arah(n, (q * .10, -.02 + .02 * sin(t * 4), -.42)); tgn(n, k, p, arah(n, (0, -.1, -1)), arah(n, (-q, 0, 0)), siku=arah(n, (q * .5, .8, -.2))); n.jari(k, 66, 36); T = n.telapak(k).translation; e.location = T + arah(n, (0, -.01, -.055)); e.rotation_euler = (0, .05 * sin(t * 4), n.r.rotation_euler.z + pi / 2); upd()
def s03a():
    H = Halaman('sore', buka_p=0); n = nadia(); ts = tas_kain(); isi((-3.0, -1.0, 3.2), (0, 3, 1.1), 40, (1, .74, .48), 1.4); c = Cam(29)
    def u(t, d): H.angin(t, 1); sikap(n, 'jalan', t, dari=(.15, 1.6), ke=(-.40, 5.8), detik=max(d + 1.2, 4)); jinjing(n, ts, t); n.kepala(x=-4, z=4 * sin(t)); n.rambut(t, .4); kam(c, t, d, (1.25, -1.75, 1.62), (-.15, 7.2, 1.70), (-.10, .45, .02))
    return u
def pegang_perut(n, t, tangan='lr'):
    """Tangan Rena di perut besarnya."""
    upd(); p = titik(n, 'spine_01', False); f = arah(n, (0, -1, 0)); l = arah(n, (1, 0, 0)); w = .012 * sin(t * 1.8)
    for k, g, dz, mj in (('l', 1, .10, .245), ('r', -1, -.02, .215)):
        if k in tangan: tgn(n, k, p + f * (mj + .012) + l * g * (.125 + w) + UP * (dz + w), -l * g * .92 + f * .30 - UP * .1, -f * .92 - l * g * .35, siku=l * g * .85 - UP * .6 - f * .1); n.jari(k, 8, 8)
def s03b():
    H = Halaman('sore', buka_p=95, rumput=1200); r = rena(); n = nadia(); isi((-1.6, 5.4, 2.4), (-.55, 8.1, 1.5), 24, (1, .80, .58), .8); isi((.6, 5.6, 2.0), (-.55, 8.1, 1.4), 10, PG, .6); c = Cam(43)
    def u(t, d): siap(r, t * .5, -.55, 8.08, .10); r.r.location.z += .45; pegang_perut(r, t); r.kepala(z=-6, x=6, y=5); r.ekspresi(senyum=.85, kedip=kd(t)); r.rambut(t, .15); siap(n, t * .5, -.98, 6.15, pi - .2); n.rambut(t, .2); kam(c, t, d, (-.30, 4.75, 1.60), (-.52, 8.0, 1.62), (-.05, .14, 0))
    return u
# ---------- s04 meja makan
def piring_nasi(S): return [P.piring(*S.mj.di(x, 0)[:2], S.mj.atas, isi='nasi') for x in (-.42, .42)]
def _makan(n, S, t, k=None, w=1.0):
    """Duduk di kursi, tangan kanan menyuap pelan."""
    k = k or S.k1; sikap(n, 'duduk', t * .5, kursi=k); upd(); f = arah(n, (0, -1, 0)); l = arah(n, (1, 0, 0)); b = titik(n, 'upperarm_r', False); s = .5 - .5 * cos(t * 1.7); p0 = b + f * .30 - UP * .20 + l * .06; h = kepala_(n, 0) + f * .19 - UP * .10; p = p0.lerp(h, .55 * s * w); tgn(n, 'r', p, (f * .7 + l * .45 + UP * (.1 + .5 * s)), (l * .5 - UP * .7 - f * .2), siku=-l * .8 - UP * .6); n.jari('r', 34, 30); b = titik(n, 'upperarm_l', False); tgn(n, 'l', b + f * .29 - UP * .275 - l * .02, f * .8 - l * .5, -UP, siku=l * .8 - UP * .5); n.jari('l', 12, 10)
def s04a():
    S = Rumah('sore'); r, m, n = rena(), marni(), nadia(); piring_nasi(S); isi((-.9, -.4, 2.2), (0, 1.8, .9), 18, PG, .9); c = Cam(25)
    def u(t, d): S.api(t); _makan(r, S, t); r.kepala(x=12); r.rambut(t, 0); _makan(m, S, t + 1.3, S.k2, .4); m.kepala(x=2); m.rambut(t, 0); siap(n, t * .5, .02, -.28, pi); n.rambut(t, 0); kam(c, t, d, (-.20, -2.05, 1.74), (.12, 1.9, 1.0), (.04, .14, -.03))
    return u
def s04b():
    S = Rumah('sore'); r, m = rena(), marni(); piring_nasi(S); isi((-.3, .3, 1.9), (-.6, 1.7, 1.0), 10, PG, .6); isi((.8, .5, 1.8), (.6, 1.8, 1.0), 5, KG, .5); c = Cam(31)
    def u(t, d): S.api(t); _makan(r, S, t + 1.5, None, .7); r.kepala(x=16, z=-10); r.ekspresi(sedih=.25, kedip=kd(t)); r.rambut(t, 0); _makan(m, S, t, S.k2, .3); m.ekspresi(marah=.12); m.rambut(t, 0); kam(c, t, d, (-1.98, 1.05, 1.42), (.62, 1.70, .98), (.10, .02, 0))
    return u
def s04c():
    S = Rumah('sore'); m = marni(); piring_nasi(S); isi((.1, .9, 1.7), (1.1, 1.75, 1.15), 5, PG, .4); isi((.2, 2.7, 1.6), (1.1, 1.75, 1.15), 3, KG, .4); c = Cam(56)
    def u(t, d): S.api(t); _makan(m, S, t * .4, S.k2, .1); m.kepala(x=-2 - 3 * ease(t / d), z=6); lirik(m, .0005, 0); m.ekspresi(marah=.15, kedip=0); m.rambut(t, 0); dekat(c, t, d, m, -1.20, -.72, .04, .06, -.09)
    return u
# ---------- s05 kamar Rena
TX = .90 - .525 + .17
def duduk_tepi_k(n, t, K, y, x=None, maju=4): PO.duduk_tepi(n, 'sitting-idle', t * .5, TX if x is None else x, y, K.ks.atas + .030, -pi / 2, tepi=.17, sela=.10); n.putar('spine_02', maju); upd()
def _genggam_rn(r, n, t):
    p = titik(r, 'pelvis', False).lerp(titik(n, 'pelvis', False), .62) + Vector((-.40, 0, .22 + .010 * sin(t * 2))); tgn(r, 'l' if r.r.location.y > n.r.location.y else 'r', p + Vector((.055, .05, .030)), (-.55, -.75, -.1), (0, .1, -1), siku=(.5, .5, -.7)); g = 'l' if r.r.location.y > n.r.location.y else 'r'; r.jari(g, 30, 26); h = 'r' if g == 'l' else 'l'; tgn(n, h, p + Vector((.05, -.055, -.012)), (-.60, .70, .05), (0, 0, 1), siku=(.5, -.5, -.7)); n.jari(h, 24, 26)
def s05a():
    K = Kamar('rena', hari='siang', tanpa=('depan', 'kiri')); r, n = rena(), nadia(); isi((-1.1, 1.2, 1.9), (.4, 2.2, 1.0), 13, PG, .6); c = Cam(37)
    def u(t, d): duduk_tepi_k(r, t, K, 2.52); duduk_tepi_k(n, t + 1, K, 1.88); [q.putar('spine_03', 0, 0, z) for q, z in ((r, 16), (n, -16))]; upd(); _genggam_rn(r, n, t); pegang_perut(r, t, 'r'); tatap(r, tuple(kepala_(n, 0)), .8); ucap_tokoh(r, 'RENA', 's05a', t, senyum=.45); r.rambut(t, 0); tatap(n, tuple(kepala_(r, 0)), .8); n.ekspresi(senyum=.5, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-1.80, 2.42, 1.34), (.34, 2.18, .92), (.08, -.04, 0))
    return u
def s05b():
    K = Kamar('rena', hari='siang', tanpa=('depan', 'kiri')); r, n = rena(), nadia(); isi((-.7, 1.5, 1.7), (.4, 2.5, 1.2), 7, PG, .5); isi((-.6, 2.95, 1.5), (.4, 2.5, 1.1), 3, KG, .4); c = Cam(50)
    def u(t, d): duduk_tepi_k(r, t + 2, K, 2.52); duduk_tepi_k(n, t + 3, K, 1.88); [q.putar('spine_03', 0, 0, z) for q, z in ((r, 16), (n, -16))]; upd(); _genggam_rn(r, n, t); pegang_perut(r, t, 'r'); tatap(r, tuple(kepala_(n, 0)), .7); r.kepala(z=30, x=6, y=-5); ucap_tokoh(r, 'RENA', 's05b', t, sedih=.55, takut=.2); r.rambut(t, 0); n.rambut(t, 0); dekat(c, t, d, r, -1.22, -.95, .03, .06, -.10)
    return u
# ---------- s06 cuka
def _tuang(r, S, t, mk):
    """Rena menuang cuka dari botol ke mangkuk."""
    pass
def s06a():
    S = Rumah('siang', kosong=2, penuh=3); r = rena(); mk = P.piring(*S.mj.di(-.34, -.02)[:2], S.mj.atas, gaya='mangkuk', ukuran=.17); C = Vector((*S.mj.di(-.34, -.02)[:2], S.mj.atas)); bt = botol(0, 0, 0, .55); isi_ = mat('cuka2', (.36, .35, .26), .05, coat=1); al = tube([(0, 0, 0), (0, 0, 1)], .0045, isi_, None, 8); ck = ball((C.x, C.y, C.z + .028), (.060, .060, .004), isi_, None, 3); [o.__setitem__('tempel', 1) for o in (al, ck)]; isi((-.1, .6, 1.6), (-.3, 1.7, .9), 7, PG, .5); isi((-.7, .8, 1.5), (-.3, 1.7, .9), 3.5, KG, .4); c = Cam(52)
    def u(t, d):
        S.api(t); sikap(r, 'duduk', t * .4, kursi=S.k1); upd(); q = ease((t - .1) / .5); a = math.radians(78 + 26 * q); tp = C + Vector((-.030, .0, .150)); ax = Vector((sin(a), 0, cos(a))); bt.rotation_mode = 'QUATERNION'; bt.rotation_quaternion = ax.to_track_quat('Z', 'Y'); bt.location = tp - ax * .245; g = bt.location + ax * .085; F = Vector((ax.z * 0, .95, -.12)); F = (F - ax * F.dot(ax)).normalized(); tgn(r, 'r', g - F * .070 - F.cross(ax) * -.040, F, ax.cross(F) * -1, siku=(-.5, -.8, -.4)); r.jari('r', 46, 40); b = titik(r, 'upperarm_l', False); tgn(r, 'l', Vector((C.x - .13, C.y + .15, C.z + .030)), (.75, -.65, -.05), (.1, -.5, -.8), siku=(-.2, .9, -.6)); r.jari('l', 30, 26); al.hide_render = bool(q < .55); al.location = (C.x - .010, C.y, C.z + .030); al.scale = (1 + .15 * sin(t * 30), 1, .108); ck.scale = tuple(v * (.75 + .35 * min(1, t / d)) for v in ((.060, .060, .004) if 0 else (1, 1, 1))) if 0 else ck.scale; r.kepala(x=20, z=-6); r.ekspresi(senyum=.3, kedip=kd(t)); r.rambut(t, 0); kam(c, t, d, (.10, .68, 1.20), (-.30, 1.72, .86), (-.04, .06, -.02), .003)
    return u
def s06b():
    S = Rumah('siang', kosong=2, penuh=3); n, r = nadia(), rena(); [botol(-.12 + .16 * i, 1.52 + .03 * (i % 2), S.mj.atas, 0, putar=.3 * i) for i in range(3)]; P.piring(*S.mj.di(-.44, .05)[:2], S.mj.atas, gaya='mangkuk', ukuran=.17); isi((-.5, .4, 2.0), (.1, 2.2, 1.1), 14, PG, .7); isi((1.0, .7, 1.8), (.1, 2.2, 1.1), 7, KG, .5); c = Cam(33)
    def u(t, d): S.api(t); siap(n, t * .6, .26, 2.42, .05); g = abs(sin(t * 6)) * ease((t - .5) / .4); n.putar('spine_03', 3 * g); n.kepala(x=16 - 5 * g, z=-8 + 8 * sin(t)); n.ekspresi(senyum=.6, tertawa=.30 * g, kedip=max(kd(t), .25 * g)); b = titik(n, 'upperarm_r', False); tgn(n, 'r', b + Vector((-.02, -.33, -.36)), (.25, -.9, -.35), (0, 0, -1), siku=(-.7, .3, -.5), gaya='tunjuk'); n.rambut(t, 0); sikap(r, 'duduk', t * .5, kursi=S.k1); upd(); pegang_perut(r, t, 'l'); b = titik(r, 'upperarm_r', False); tgn(r, 'r', b + Vector((.30, .05, -.28)), (.8, .3, -.1), (0, 0, -1), siku=(-.3, -.8, -.6)); tatap(r, tuple(kepala_(n, 0)), .7); r.ekspresi(senyum=.75, kedip=kd(t, 1)); r.rambut(t, 0); kam(c, t, d, (.36, -.55, 1.46), (-.16, 2.0, 1.00), (-.05, .12, 0))
    return u
# ---------- s07 dipandangi
def s07a():
    S = Rumah('sore', lampu=1.0); r, m = rena(), marni(); k3 = P.kursi(.12, .98, 0, 180, gaya='kayu', warna=(.105, .066, .040)); P.piring(*S.mj.di(0, -.12)[:2], S.mj.atas, isi='nasi'); isi((.8, 2.6, 2.2), (.05, 4.3, 1.1), 9, KG, .5); isi((-1.2, .2, 2.0), (.1, 1.1, 1.0), 6, PG, .6); c = Cam(35)
    def u(t, d): S.api(t); _makan(r, S, t, k3, .7); r.kepala(x=14); r.rambut(t, 0); siap(m, t * .25, -.10, 4.05, .06); lepas_tangan(m, t); tatap(m, tuple(kepala_(r, 0)), .8); m.ekspresi(marah=.18, kedip=0); m.rambut(t, 0); kam(c, t, d, (.72, -.62, 1.58), (-.02, 3.9, 1.05), (-.06, .22, 0), .003)
    return u
def lepas_tangan(m, t):
    """Dua tangan bertaut di depan perut."""
    upd(); p = titik(m, 'spine_01', False) + arah(m, (0, -.20, .03)); l = arah(m, (1, 0, 0)); f = arah(m, (0, -1, 0)); [(tgn(m, k, p + l * g * .055 + f * (.012 if g > 0 else -.008), -l * g * .85 + f * .25 - UP * .25, -f * .8 - UP * .3, siku=l * g * .8 - UP * .6), m.jari(k, 26, 22)) for k, g in (('l', 1), ('r', -1))]
def s07b():
    S = Rumah('sore', lampu=1.0, isian=.8); [setattr(o, 'hide_render', True) for o in S.L2.e.children_recursive]; m = marni(); isi((.6, 3.0, 1.7), (-.1, 4.05, 1.3), 5, KG, .4); isi((-.9, 3.0, 1.7), (-.1, 4.05, 1.3), 3, BH, .4); c = Cam(60)
    def u(t, d): S.api(t); siap(m, t * .2, -.10, 4.05, -.12); m.kepala(x=5, z=-4); lirik(m, .0004, -.0006); m.ekspresi(marah=.18, kedip=0); m.rambut(t, 0); dekat(c, t, d, m, .40, -1.42, .02, .13, -.07, .002)
    return u
# ---------- s08-s09 dikunci
def memutar(m, S, kc, t, a, lens=0):
    """Bu Marni memutar kunci di pintu Rena. a = sudut putar (derajat)."""
    p = S.kc + Vector((0, -.040, 0)); r_ = math.radians(a); pegang_kunci(m, 'r', kc, p, (0, 1, 0), (sin(r_), 0, cos(r_)), siku=(-.6, -.3, -.8))
def s08a():
    S = Rumah(); m = marni(); kc = Kunci(skala=1.25); isi((-.65, 8.0, 1.6), (-.3, 8.9, 1.0), 9.0, KG, .3); isi((-.7, 8.3, .8), (-.3, 8.9, 1.0), 4.0, BH, .3); c = Cam(44); tk = W('s08a', 'ngunci', 1.2)
    def u(t, d): S.api(t); siap(m, t * .4, -.02, 8.55, pi - .05); m.kepala(x=16, z=-12); memutar(m, S, kc, t, -80 * ease((t - tk + .15) / .55)); m.rambut(t, 0); kam(c, t, d, (-.74, 8.22, 1.24), (-.24, 8.88, 1.00), (.03, .06, -.02), .002)
    return u
def s08b():
    S = Rumah(lorong=1.2); m, n = marni(), nadia(); kc = Kunci(skala=1.25); isi((.3, 7.0, 2.2), (0, 8.2, 1.1), 7, KG, .5); isi((-.5, 3.4, 2.0), (.4, 4.7, 1.2), 5, BH, .6); c = Cam(33)
    def u(t, d):
        S.api(t); siap(m, t * .6, -.05, 7.95, .10); q = ease((t - .5) / .8); b = titik(m, 'pelvis', False); p = (b + Vector((-.16, -.32, .25))).lerp(b + Vector((-.205, -.10, .02)), q); pegang_kunci(m, 'r', kc, p, (.25 - .2 * q, -.2, -.6 - .4 * q), (0, -1, 0), siku=(-.8, .5, -.4)); [setattr(o, 'hide_render', bool(q > .93)) for o in kc.e.children]; m.kepala(x=12 * (1 - q) - 2, z=0); m.ekspresi(marah=.12, kedip=kd(t)); m.rambut(t, 0); siap(n, t * .5, .42, 4.75, pi + .12); n.rambut(t, 0); kam(c, t, d, (-.18, 2.75, 1.58), (.02, 7.6, 1.08), (.04, .20, -.02))
    return u
def s09a():
    S = Rumah(lorong=1.2, tanpa=()); n = nadia(); isi((-.4, 6.9, 1.8), (.1, 5.7, 1.2), 6, KG, .4); isi((.5, 6.8, 1.6), (.1, 5.7, 1.2), 4, BH, .4); c = Cam(43)
    def u(t, d): S.api(t); siap(n, t * .6, .05, 5.70, pi - .10); tatap(n, (-.1, 7.9, 1.32), .6); n.kepala(z=8, x=0, y=8 * ease(t / .5)); ucap(n, 's09a', t, takut=.2, kaget=.12); n.rambut(t, 0); kam(c, t, d, (-.48, 7.55, 1.44), (.06, 5.75, 1.18), (.05, -.08, 0))
    return u
def s09b():
    S = Rumah(lorong=1.2, dalam=False, tanpa=()); m, n = marni(), nadia(); isi((-.5, 8.7, 1.7), (.05, 7.6, 1.35), 5, KG, .4); isi((.6, 8.6, 1.6), (.05, 7.6, 1.35), 3.4, BH, .4); c = Cam(52)
    def u(t, d): S.api(t); siap(m, t * .3, .10, 7.55, pi + .10); m.kepala(x=6, z=-5); lirik(m, .0012, -.0003); ucap_tokoh(m, MT, 's09b', t, marah=.12); m.rambut(t, 0); siap(n, t * .5, -.36, 5.75, pi); n.ekspresi(takut=.25); n.rambut(t, 0); h = kepala_(m, 0); x, z = shake(t, .003); c.at((h.x - .44 + x, h.y + 1.36 - .08 * ease(t / d), h.z + .03 + z), (h.x - .03, h.y, h.z - .08))
    return u
# ---------- s10 garam
class Garam:
    """Garam kasar dan pecahan kaca berjajar di tanah di bawah jendela Rena. celah = (x0, x1) bagian yang tersibak bersih."""
    def __init__(s, x0=1.35, x1=2.95, y=7.42, celah=None, z=-.004, seed=4, N=2600):
        g = np.random.default_rng(seed); x = g.uniform(x0, x1, N); yy = y + .050 * np.sin(x * 5) + g.normal(0, .042, N); k = np.ones(N, bool)
        if celah: k = (x < celah[0]) | (x > celah[1]); pinggir = np.abs(x - np.mean(celah)) < (celah[1] - celah[0]) * .5 + .05; yy = np.where(k & pinggir, yy + g.normal(0, .03, N), yy)
        x, yy = x[k], yy[k]; r = g.uniform(.0020, .0052, len(x)); D = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]]); V = np.stack([x, yy, z + r * g.uniform(.6, 2.2, len(x))], 1)[:, None] + D[None] * (r[:, None, None] * g.uniform(.7, 1.3, (len(x), 6, 1))); F0 = np.array([[0, 2, 4], [2, 1, 4], [1, 3, 4], [3, 0, 4], [2, 0, 5], [1, 2, 5], [3, 1, 5], [0, 3, 5]]); mesh('garam', V.reshape(-1, 3), (np.arange(len(x))[:, None, None] * 6 + F0[None]).reshape(-1, 3), mat('garam_m', (.62, .62, .58), .5, coat=.3), None, False)['tempel'] = 1
        K = Rakit(empty('beling')); m = mat('beling_m', (.10, .22, .17), .05, coat=1); G = random.Random(seed)
        for i in range(46):
            a = G.uniform(x0, x1)
            if celah and celah[0] - .02 < a < celah[1] + .02: continue
            b = y + .05 * sin(a * 5) + G.gauss(0, .035); w = G.uniform(.014, .036); q = G.uniform(0, 6.28); P_ = [(a + w * cos(q + j * 2.1) * G.uniform(.6, 1.1), b + w * sin(q + j * 2.1) * G.uniform(.6, 1.1), z + .004 + (G.uniform(.010, .034) if j == 0 else 0)) for j in range(3)]; K.m(m, P_ + [(u, v, h + .0025) for u, v, h in P_], [[0, 1, 2], [5, 4, 3], [0, 3, 4, 1], [1, 4, 5, 2], [2, 5, 3, 0]])
        [o.__setitem__('tempel', 1) for o in K.jadi('beling')]
class Jatuh:
    """Butiran garam yang jatuh dari tangan: update(t, p)."""
    def __init__(s, N=70): g = random.Random(6); m = mat('garam_m', (.62, .62, .58), .5, coat=.3); s.L = [(ball((0, 0, -9), (g.uniform(.0022, .0046),) * 3, m, None, 1), g.uniform(0, 1), g.uniform(-.045, .045), g.uniform(-.035, .035)) for _ in range(N)]; [o.__setitem__('tempel', 1) for o, *_ in s.L]
    def update(s, t, p, z=0, k=1):
        for o, a, x, y in s.L: u = ((t * 2.1 + a) % 1); h = max(.05, p[2] - z); T = math.sqrt(2 * h / 9.8); w = u * .42; o.location = (p[0] + x * (1 + u), p[1] + y * (1 + u), max(z + .004, p[2] - .5 * 9.8 * min(w, T) ** 2)); o.hide_render = bool(k <= 0)
def _tabur(m, t, jt):
    """Bu Marni membungkuk menyamping, menabur garam sepanjang bawah jendela."""
    x = 1.42 + .08 * t; sikap(m, 'membungkuk', t, di=(x, 7.22), rz=pi / 2 + .12, kuat=1.0); upd(); p = Vector((x + .46 + .13 * sin(t * 1.9), 7.40, .47)); tgn(m, 'r', p + Vector((-.17, .0, .05)), (.80, .1, -.55), (-.2, .1, -1), siku=(-.3, -.7, .2)); m.jari('r', 26 + 12 * sin(t * 9), 26); jt.update(t, p, 0); return p
def s10a():
    H = Halaman('malam', kuat=1.0); Garam(x0=1.2, x1=2.15); jt = Jatuh(); m = marni(); isi((2.6, 6.4, 1.6), (1.9, 7.4, .2), 22, KG, .4); isi((3.2, 7.0, 1.8), (1.9, 7.3, .2), 20, BH, .5); c = Cam(38)
    def u(t, d): p = _tabur(m, t, jt); m.rambut(t, 0); kam(c, t, d, (2.75, 6.62, 1.62), (1.82, 7.36, .16), (-.05, .02, -.10), .003)
    return u
def s10b():
    H = Halaman('malam', kuat=1.15); Garam(x0=1.2, x1=2.2); jt = Jatuh(); m = marni(); lp = LampuM((2.75, 6.9, 0), 1.6); isi((.9, 4.6, 2.4), (2.1, 7.0, 1.0), 17, BH, .8); c = Cam(33)
    def u(t, d): H.angin(t, .8); lp.api(t); _tabur(m, t + 1.5, jt); m.kepala(x=-10, z=6 * sin(t)); m.rambut(t, .1); kam(c, t, d, (.55, 2.65, 1.45), (1.95, 7.7, 1.12), (.08, .22, -.02))
    return u
# ---------- s11-s13 bunyi di atap
def _baring_n(n, K, t, z=0, x=0): sikap(n, 'tidur', t * .3, kasur=K.ks); upd(); n.kepala(z=z, x=x)
def selimut_n(n, K, y1=.28, w=(.055, .095, .100), w2=(.17, .20, .16)): return Selimut_([n], K.XK - .52, K.XK + .52, K.YK - 1.0, K.YK + y1, K.ks.atas - .02, w, w2)
def s11a():
    K = Kamar('nadia', tanpa=('depan', 'plafon'), isian=1.5, bulan=1.3); n = nadia(); _baring_n(n, K, 0); selimut_n(n, K); isi((-.3, 1.2, 2.3), (.9, 2.5, .6), 9, BU, .7); isi((1.3, 1.4, 2.2), (.9, 2.6, .6), 4, KG, .5); c = Cam(37)
    def u(t, d): _baring_n(n, K, t, 0, 0); q = ease((t - .55) / .18); n.kepala(z=10 * ease((t - 1.2) / .7)); n.ekspresi(kedip=1 - q, kaget=.22 * q); lirik(n, .0010 * ease((t - 1.3) / .4), 0); n.rambut(t, 0); kam(c, t, d, (.66, 1.95, 2.46), (.88, 2.58, .55), (.02, .05, -.10), .002)
    return u
def s11b():
    K = Kamar('nadia', tanpa=('depan',), isian=1.5, bulan=1.4); n = nadia(); _baring_n(n, K, 0); selimut_n(n, K); isi((-.1, 1.9, 1.7), (.8, 2.7, .7), 6, BU, .5); isi((.9, 1.6, 1.6), (.9, 2.7, .7), 2.6, KG, .4); c = Cam(43)
    def u(t, d): _baring_n(n, K, t); q = ease((t - .35) / .7); n.kepala(z=-38 * q, x=6 * q); lirik(n, -.0010 * q, 0); n.ekspresi(takut=.28 * q, kaget=.12, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-.42, 1.55, 1.35), (.78, 2.72, .66), (.06, .08, -.03), .003)
    return u
def s12a():
    K = Kamar('nadia', tanpa=('depan', 'plafon'), isian=1.4, bulan=1.3); n = nadia(); _baring_n(n, K, 0); selimut_n(n, K); isi((.2, 2.1, 1.9), (.9, 2.85, .6), 4.4, BU, .4); isi((1.3, 2.0, 1.8), (.9, 2.85, .6), 1.8, KG, .4); c = Cam(62)
    def u(t, d): _baring_n(n, K, t); a = -1 + 2 * ease((t - .3) / (d - .5)); lirik(n, .0017 * a, .0006); n.kepala(z=9 * a, x=-3); n.ekspresi(takut=.45, kaget=.40, kedip=0); n.rambut(t, 0); h = kepala_(n, 0); x, z = shake(t, .002); c.at((h.x - .30 + x, h.y - .62, h.z + 1.06 + z), (h.x, h.y - .01, h.z + .04))
    return u
class DebuPlafon:
    """Debu jatuh dari sela papan plafon mengikuti titik yang bergerak: x(t)."""
    def __init__(s, x, y=1.75, z=2.52, N=150, lama=3.2):
        g = random.Random(8); m = mat('debu_p', (.45, .40, .32), 1, emit=(.55, .50, .42), power=.40); s.x, s.y, s.z = x, y, z; s.L = [(ball((0, 0, -9), (g.uniform(.0022, .0056),) * 3, m, None, 1), g.uniform(0, lama), g.gauss(0, .07), g.gauss(0, .16), g.uniform(.35, .8), g.uniform(0, 6)) for _ in range(N)]; [o.__setitem__('tempel', 1) for o, *_ in s.L]
    def update(s, t):
        for o, a, dx, dy, v, f in s.L: q = t - a; o.hide_render = bool(q <= 0); q = max(0, q); o.location = (s.x(a) + dx + .02 * sin(q * 3 + f), s.y + dy, max(.02, s.z - v * .4 * q - .5 * q * q * v))
def s12b():
    K = Kamar('nadia', tanpa=('depan',), isian=1.6, bulan=1.6); gx = lambda t: -1.0 + .62 * t; db = DebuPlafon(gx); L = light('AREA', (-.2, .6, .9), 60, BU, .7, target=(.1, 2.0, 2.5), gl=False); c = Cam(30)
    pp = [o for o in bpy.context.scene.objects if o.type == 'MESH' and 'plafon' in o.name]
    def u(t, d): db.update(t); [setattr(o.location, 'z', .0035 * sin(t * 13) * (.5 + .5 * sin(t * 2.2))) for o in pp]; kam(c, t, d, (-.35 + .10 * t, .15, .62), (-.35 + .22 * t, 2.05, 2.42), (0, .05, .02), .004)
    return u
def s13a():
    K = Kamar('nadia', tanpa=('depan', 'kanan'), isian=1.2, bulan=1.0, gorden=0); n = nadia(); L = light('AREA', (-.62, 3.10, 1.62), 0, BU, .22, target=(-.55, 2.5, 1.3), gl=False); isi((.5, 1.9, 1.6), (-.5, 2.7, 1.3), 4, BH, .4); c = Cam(43)
    def u(t, d): q = ease((t - .15) / .6); K.j.sibak(.30 * q); L.data.energy = 9 * q; siap(n, t * .4, -.52, 2.66, pi + .10); n.putar('spine_02', 6); n.kepala(x=2, z=4); p = Vector((-.62 + .10, 2.99, 1.36)); tgn(n, 'r', p + Vector((.075 + .05 * (1 - q), -.075, 0)), (-.45, .80, .35), (-.75, -.5, 0), siku=(.8, -.2, -.6)); n.jari('r', 34, 30); n.ekspresi(takut=.40, kaget=.2, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (.66, 1.72, 1.42), (-.44, 2.72, 1.26), (-.05, .04, 0), .003)
    return u
def s13b():
    H = Halaman('malam', kuat=1.0, nyala=.0, rumput=600, buka_n=0); [setattr(o, 'hide_render', True) for e, s in H.r.jn.daun for o in e.children if 'kaca' in ' '.join(m.name for m in o.data.materials)] if hasattr(H.r.jn, 'daun') else 0; n = nadia(); isi((-3.4, 6.2, 2.6), (-2.35, 8.4, 1.75), 9, BU, .5); isi((-1.5, 6.4, 2.2), (-2.35, 8.4, 1.75), 3, KG, .4); c = Cam(52); g = P.gorden(-2.35, 8.10, H.r.z + .88, 180, 1.16, 1.32, WK['nadia'][2]); g.buka(.36)
    def u(t, d): siap(n, t * .4, -2.33, 8.42, 0); n.r.location.z += .46; n.kepala(x=-14 - 6 * ease(t / d), z=-4 + 12 * ease((t - .3) / .9)); lirik(n, .0006, .0008); n.ekspresi(takut=.55, kaget=.55 * ease((t - .3) / .5), kedip=0); n.rambut(t, 0); kam(c, t, d, (-2.02, 5.95, 1.62), (-2.34, 8.3, 1.78), (-.03, .16, 0), .003)
    return u
# ---------- s14-s16 kuyang
def terbang(k, t, a, b, T, rz, tinggi=.06, tunduk=0):
    """Melayang lurus dari a ke b selama T detik, naik turun pelan."""
    a, b = Vector(a), Vector(b); v = (b - a) / T; p = a + v * t + Vector((0, 0, tinggi * sin(t * 1.6))); k.di(t, p, rz, tunduk, 4 * sin(t * 1.1), tuple(v))
def s14a():
    H = Halaman('malam', kuat=.8, bulan=(-9, 46, 21), rumput=1500); H.bln.scale = tuple(q * 1.75 for q in H.bln.scale); k = Kuyang(gelap=1); c = Cam(52); C = Vector((-1.2, 0.2, 1.7)); M = (Vector((-9, 46, 21)) - C).normalized(); P0 = C + M * 9.5
    def u(t, d): H.angin(t, 1); terbang(k, t, P0 + Vector((-1.35, -.2, -.05)), P0 + Vector((1.0, .2, .15)), 2.2, pi / 2, .05); k.rambut(t, 1.0); kam(c, t, d, tuple(C), tuple(C + M * 10 + Vector((0, 0, -1.25))), (.0, .10, .02), .006)
    return u
def s14b():
    H = Halaman('malam', kuat=1.0, rumput=600, bulan=(-9, 46, 21)); k = Kuyang(); isi((-3.2, 2.2, 6.4), (-1.6, 6.0, 5.0), 78, BU, 1.0); isi((.4, 3.0, 4.4), (-1.6, 6.0, 5.0), 27, BH, .8); c = Cam(46)
    def u(t, d): H.angin(t, 1); terbang(k, t, (-2.05, 6.0, 5.15), (.15, 6.2, 5.25), 3.4, pi / 2 - .25, .04); k.rambut(t, 1.3); p = k.s if 0 else k.p; x, z = shake(t, .006); c.at((-1.35 + .40 * t + x, 3.15, 4.55 + z), (p.x - .25, p.y, p.z - .42))
    return u
def s15a():
    H = Halaman('malam', kuat=1.0, rumput=600); k = Kuyang(); isi((-2.0, 3.4, 5.4), (-.4, 7.0, 4.6), 78, BU, .9); isi((1.6, 3.8, 4.4), (-.4, 7.0, 4.6), 36, BH, .8); c = Cam(43)
    def u(t, d): H.angin(t, 1); terbang(k, t, (-.55, 7.0, 4.70), (-.05, 6.8, 4.68), 3.0, .10 + .25 * sin(t * .8), .05); k.rambut(t, .9); kam(c, t, d, (-.15, 3.55, 4.12), (-.32, 7.0, 4.36), (.0, .25, .02), .006)
    return u
def s15b():
    H = Halaman('malam', kuat=1.0, rumput=600, bulan=None); k = Kuyang(); isi((-2.0, 4.6, 3.2), (-.2, 6.6, 4.3), 60, BU, .8); isi((1.4, 5.0, 3.0), (-.2, 6.6, 4.2), 42, BH, .8); c = Cam(37)
    def u(t, d): H.angin(t, 1); terbang(k, t, (-.45, 6.6, 4.75), (.05, 6.5, 4.72), 3.0, .2, .05); k.rambut(t, .9); kam(c, t, d, (.05, 4.75, 2.75), (-.22, 6.6, 4.18), (.02, .10, .04), .006)
    return u
def s15c():
    H = Halaman('malam', kuat=1.15, rumput=900); k = Kuyang(); isi((-3.0, 3.0, 5.4), (.4, 7.0, 4.4), 120, BU, 1.1); isi((2.8, 3.6, 4.6), (.4, 7.0, 4.4), 54, BH, 1.0); c = Cam(34)
    def u(t, d): H.angin(t, 1); terbang(k, t, (-.35, 6.9, 4.55), (1.9, 7.2, 4.85), 3.6, pi / 2 - .7, .08); k.rambut(t, 1.1); kam(c, t, d, (-.10 + .35 * t, 2.4, 2.2), (.10 + .55 * t, 7.0, 3.95), (.0, .2, .03), .006)
    return u
AT = (8.0, 7.55)
def s16a():
    H = Halaman('malam', kuat=1.15, rumput=1500, bulan=(34, 60, 30)); k = Kuyang(); isi((6.0, 3.4, 6.0), (8.4, 9.0, 4.4), 180, BU, 1.2); c = Cam(33)
    def u(t, d): H.angin(t, 1); q = 1 - math.exp(-t * 1.5); k.di(t, (6.5 + 1.55 * q, 7.3, 4.20 + .06 * sin(t * 1.6)), .5 - .3 * q, 0, 3 * sin(t), (1.55 * 1.5 * math.exp(-t * 1.5), 0, 0)); k.rambut(t, .9); kam(c, t, d, (6.1, 1.0, 1.65), (8.2, 9.0, 3.05), (.08, .30, .02), .005)
    return u
def s16b():
    H = Halaman('malam', kuat=1.15, rumput=900, bulan=(34, 60, 30)); k = Kuyang(); isi((6.4, 4.6, 5.0), (8.3, 8.4, 4.2), 120, BU, 1.0); c = Cam(43)
    def u(t, d): H.angin(t, 1); k.di(t, (8.05, 7.3, 4.22 - .20 * ease(t / d) + .04 * sin(t * 1.6)), .2, 12 * ease(t / d), 4 * sin(t * .9), (0, 0, -.12)); k.rambut(t, .8); kam(c, t, d, (7.0, 2.4, 1.75), (8.20, 8.0, 3.35), (.05, .35, .05), .005)
    return u
# ---------- s17-s19 kamar Bu Marni
def s17a():
    S = Rumah(lorong=.9, pintu_m=40, tanpa=()); n = nadia(); isi((.3, 7.8, 2.0), (0, 6.0, 1.1), 7, BH, .5); isi((-.3, 4.6, 2.2), (0, 5.8, 1.2), 5, KG, .5); c = Cam(33)
    def u(t, d): S.api(t); sikap(n, 'jalan', t + .3, dari=(-.30, 4.5), ke=(.02, 7.0), detik=2.0); n.ekspresi(takut=.55, kaget=.25, kedip=kd(t)); n.rambut(t, .5); kam(c, t, d, (-.18, 8.55, 1.42), (.0, 6.0, 1.05), (0, -.05, 0), .009)
    return u
def s17b():
    S = Rumah(lorong=1.0, pintu_m=24); n = nadia(); light('AREA', (1.55, 7.35, 1.5), 9, BU, .5, target=(1.0, 7.0, .8), gl=False); isi((-.5, 6.3, 1.8), (.85, 7.1, 1.2), 9, KG, .4); isi((-.6, 7.6, 1.6), (.85, 7.1, 1.2), 3, BH, .4); c = Cam(36)
    def u(t, d): S.api(t); S.pt['m'].buka(36 + 12 * ease((t - .7) / 1.2)); siap(n, t * .4, -.36, 6.15, 2.45); b = titik(n, 'upperarm_l', False); q = ease((t - .3) / .7); tgn(n, 'l', b + Vector((.12 + .14 * q, .22 + .10 * q, -.12)), (.7, .7, .2), (.7, -.2, -.5), siku=(.3, -.6, -.8)); n.jari('l', 12, 10); n.rambut(t, 0); kam(c, t, d, (-.40, 4.75, 1.50), (.62, 7.15, 1.12), (.06, .16, 0), .004)
    return u
def gumpal(K):
    """Guling dan bantal di bawah selimut: dari jauh seperti orang tidur."""
    x, y, z = K.XK, K.YK, K.ks.atas; m = bahan('kain', 'krem'); o = organic([('c', (x - .02, y - .75, z + .09), (x + .05, y - .30, z + .10), .095, .10), ('c', (x + .02, y - .32, z + .10), (x - .03, y + .22, z + .13), .13, .14), ('c', (x - .10, y + .05, z + .10), (x + .10, y + .42, z + .12), .11, .12)], .02, m, None, 6); o['tempel'] = 1
    class G: pass
    g = G(); g.o = {'kulit': o}; return g
def syal_lipat(p, putar=0):
    """Syal cadangan tergulung longgar di atas bantal."""
    e = empty('syal_l', p); e.rotation_euler.z = putar; w = (.115, .058, .026); m = mat('syal_marni', w, .95, color2=tuple(q * .5 for q in w), nscale=60, stretch=(1, 1, 5), bump=.9, bscale=170); g = random.Random(2)
    for i, (r, z) in enumerate(((.105, .020), (.088, .046), (.060, .066))): T_ = [(r * (1.25 + .10 * sin(3 * a + i)) * cos(a), r * (1 + .10 * cos(2 * a + i)) * sin(a), z + .006 * sin(2 * a + i)) for a in np.linspace(0, 2 * pi, 40)]; tube(T_, .021, m, e, 12)
    k = Kain(w, 'ujung_l', 24, 9, .005); k.o.data.materials[0] = m; k.set([(.10, .02, .030), (.18, -.02, .022), (.25, -.09, .010), (.29, -.19, .006)], (0, 1, .1), .075, 0, rapat=([0, 1], [.8, 1])); k.o.parent = e; [o.__setitem__('tempel', 1) for o in e.children]; return e
def s18a():
    K = Kamar('marni', tanpa=('depan',), isian=1.3, bulan=1.4); g = gumpal(K); Selimut_([g], K.XK - .52, K.XK + .52, K.YK - 1.0, K.YK + .50, K.ks.atas - .02, (.085, .050, .030), (.20, .14, .08)); syal_lipat((K.XK - .02, K.YK + .73, K.ks.atas + .085), .4); n = nadia(); isi((-.2, .9, 2.0), (.8, 2.2, .6), 9, BU, .7); isi((1.3, .3, 1.9), (.8, 2.0, .6), 5, KG, .5); c = Cam(31)
    def u(t, d): siap(n, t * .5, .62 - .10 * ease(t / d), .22 + .25 * ease(t / d), pi - .1); n.putar('spine_02', 6); n.rambut(t, 0); kam(c, t, d, (-.30, -.85, 1.60), (.72, 2.2, .62), (.10, .28, -.04), .004)
    return u
def s18b():
    K = Kamar('marni', tanpa=('depan', 'plafon'), isian=1.4, bulan=1.4); g = gumpal(K); Selimut_([g], K.XK - .52, K.XK + .52, K.YK - 1.0, K.YK + .50, K.ks.atas - .02, (.085, .050, .030), (.20, .14, .08)); syal_lipat((K.XK - .02, K.YK + .73, K.ks.atas + .085), .4); isi((.1, 2.0, 1.9), (.9, 2.8, .55), 6, BU, .5); isi((1.3, 2.0, 1.8), (.9, 2.8, .55), 3, KG, .4); c = Cam(42); n = nadia()
    def u(t, d): siap(n, 0, .27, 2.36, pi - 1.0); n.putar('spine_01', 12); n.putar('spine_02', 14); upd(); q = ease((t - .2) / .7); p = Vector((K.XK - .28, K.YK + .30, K.ks.atas + .16)); tgn(n, 'r' if 0 else 'l', p + Vector((-.10 * (1 - q), -.12 * (1 - q), .10 * (1 - q))), (.7, .6, -.3), (.1, .2, -1), siku=(-.6, -.2, .4)); n.jari('l', 10, 8); n.rambut(0, 0); kam(c, t, d, (.62, 2.02, 2.02), (.90, 2.76, .52), (.03, .08, -.20), .002)
    return u
def _muncul(sh, t0, lens, jauh):
    K = Kamar('marni', tanpa=(), isian=.75, bulan=1.0); n, m = nadia(), marni(); isi((-.95, 2.3, 1.7), (-.05, 1.45, 1.35), 4.2, BU, .4); isi((.5, 2.5, 1.5), (-.05, 1.45, 1.3), 1.6, KG, .3); L = light('AREA', (-.10, 2.05, 1.05), 0, KG, .25, target=(.34, 1.0, 1.35), gl=False); c = Cam(lens)
    def u(t, d):
        q = 1 if t0 else ease((t - .02) / .55); L.data.energy = 4.6 * q; siap(n, t * .15, -.10, 1.42, pi - .28); n.kepala(z=0, x=-2); lirik(n, -.0014 * ease((t - .5) / .4) if not t0 else -.0016, 0); n.ekspresi(kaget=.50, takut=.60, kedip=0); n.rambut(t, 0); siap(m, t * .3, .42 - .09 * q, .82 + .10 * q, pi - .22); m.putar('spine_02', 5); tatap(m, tuple(kepala_(n, .02)), .5); m.kepala(z=5, x=4); ucap_tokoh(m, MT, sh, t, marah=.10); m.rambut(t, 0); h, g = kepala_(n, 0), kepala_(m, 0); x, z = shake(t, .002); e = ease(t / d); w = jauh; C = h.lerp(g, w[2]); c.at((C.x - w[0] + x, C.y + w[1] - .08 * e, C.z + .05 + z), (C.x, C.y, C.z - .05))
    return u
def s19a(): return _muncul('s19a', 0, 46, (.46, 1.42, .35))
def s19b(): return _muncul('s19b', 1, 56, (.42, 1.62, .72))
# ---------- sampul
def s90c():
    H = Halaman('malam', kuat=1.15, bulan=(6.5, 46, 25), buka_n=0, nyala=.0); H.bln.scale = tuple(q * 1.8 for q in H.bln.scale); [setattr(o, 'hide_render', True) for e, s in H.r.jn.daun for o in e.children if 'kaca' in ' '.join(m.name for m in o.data.materials)]; k = Kuyang(); n = nadia(); light('POINT', (-2.2, 9.0, 2.2), 14, KG, .15, gl=False); isi((-3.6, 5.6, 2.8), (-2.15, 8.3, 1.8), 26, KG, .5); isi((-3.6, 3.0, 5.0), (-1.7, 6.2, 3.8), 130, BU, 1.0); isi((.4, 4.4, 3.6), (-1.7, 6.2, 3.8), 40, BH, .8); c = Cam(37)
    def u(t, d): k.di(1.2, (-1.80, 6.2, 3.92), .55, 0, 5, (.5, -.1, 0)); k.rambut(1.2, 1.2); siap(n, 0, -2.08, 8.36, .10); n.r.location.z += .46; n.kepala(x=-24, z=12); n.ekspresi(takut=.7, kaget=.7, kedip=0); n.rambut(0, 0); c.at((-1.75, 1.95, 2.0), (-1.98, 8.0, 3.28))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
