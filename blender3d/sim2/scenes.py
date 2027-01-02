"""Syal Ibu Mertua Part 2. Memakai sim1. Baru di sini: celah papan (Celah), bekas luka di leher, bayi tetangga digendong, kaki berlumpur."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); _B = os.path.dirname(_D)
import importlib.util as _iu
def _muat_(nm, f):
    if nm not in sys.modules: q = _iu.spec_from_file_location(nm, f); m = _iu.module_from_spec(q); sys.modules[nm] = m; q.loader.exec_module(m)
    return sys.modules[nm]
S1 = _muat_('sim1_s', _B + '/sim1/scenes.py'); from sim1_s import *; from dasar_sim import *; import dasar_sim as DS
from jd1_dasar import cengkeram
muat(_D); DUR = rencana('sim2')
def air_mata(n, k=1.0):
    am = mat('air_mata_s', (.60, .66, .68), .04, coat=1); H = n.m; s = H['hS']; e = empty('airmata'); v = V3(n.o['kulit']); v = v[v[:, 1] < H['cy']]
    for q in (-1, 1):
        for x, z, r in ((.031, -.020, .0055), (.034, -.034, .0070), (.035, -.050, .0045)): p = v[np.argmin((v[:, 0] - q * x * s) ** 2 + (v[:, 2] - H['ez'] - z * s) ** 2 + .15 * (v[:, 1] - H['cy'] + H['b']) ** 2)]; ball((p[0], p[1] - .0002, p[2]), (.0015, .0012, r), am, e, 3)
    pasang(n, 'head', e); return e
def lumpur(n, tinggi=.115):
    """Kaki berlumpur sampai mata kaki."""
    def f(q, v): N, L = q.nt.nodes, q.nt.links; nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 24; L.new(v, nz.inputs['Vector']); return q.m('MULTIPLY', q.m('LESS_THAN', q.xyz(v)[2], q.m('ADD', tinggi - .045, q.m('MULTIPLY', nz.outputs[0], .09))), .94)
    DS._sela(n.o['kulit'], (.052, .031, .017), f); DS._sela(n.o['bawahan'], (.050, .031, .018), lambda q, v: q.m('MULTIPLY', q.m('LESS_THAN', q.xyz(v)[2], .20), .75))
def pegang_sapu(m, sp, t, k='r', luar=.20):
    upd(); q = 1 if k == 'l' else -1; b = titik(m, 'upperarm_' + k, False); p = b + arah(m, (q * (luar - .10), -.22, -.34)); sp.e.location = (p.x, p.y, 0); sp.e.rotation_euler = (0, 0, m.r.rotation_euler.z); f = arah(m, (0, -1, 0)); s_ = arah(m, (-q, 0, 0)); F = (f * .75 + s_ * .5).normalized(); tgn(m, k, p - F * .055 - f * .015, F, s_, siku=arah(m, (q * .7, .5, -.6))); m.jari(k, 62, 38)
# ---------- s01-s03 di kamar Bu Marni
NP, MP = (-.12, 1.55), (.80, .74)
def _berhadapan(n, m, t, sp=None): siap(n, t * .5, *NP, yaw((*NP, 0), (*MP, 0))); siap(m, t * .4, *MP, yaw((*MP, 0), (*NP, 0))); sp and pegang_sapu(m, sp, t)
def _set3(lens, isian=1.0): K = Kamar('marni', tanpa=(), isian=isian, bulan=1.1); return K, nadia(), marni(), PR.sapu(gaya='lidi'), Cam(lens)
def s01a():
    K, n, m, sp, c = _set3(30); lumpur(m); isi((-.7, 2.3, 2.0), (.4, 1.0, 1.0), 13, BU, .6); isi((.2, 2.2, 1.9), (.7, .8, 1.2), 7, KG, .5)
    def u(t, d): _berhadapan(n, m, t, sp); q = ease(t / .8); n.r.location.x -= .34 + .16 * q; n.r.location.y += -.22 + .06 * q; upd(); n.ekspresi(kaget=.5, takut=.5, kedip=0); n.rambut(t, .1); m.ekspresi(marah=.15, kedip=kd(t)); m.rambut(t, 0); kam(c, t, d, (-.98, 2.86, 1.66), (.62, .86, .98), (.03, -.05, 0))
    return u
def s01b():
    K, n, m, sp, c = _set3(42); lumpur(m); isi((-.2, 1.0, .9), (.8, .74, .1), 15, KG, .4); isi((.1, .3, .9), (.8, .74, .1), 11, BU, .4)
    def u(t, d): _berhadapan(n, m, t, sp); m.rambut(t, 0); n.rambut(t, 0); kam(c, t, d, (-.42, 1.06, .36), (.76, .76, .19), (.10, -.05, -.03), .003)
    return u
def s02a():
    K, n, m, sp, c = _set3(54); isi((.55, 1.0, 1.7), (-.12, 1.55, 1.35), 4, KG, .4); isi((-.6, .7, 1.6), (-.12, 1.55, 1.3), 4.5, BU, .4)
    def u(t, d): _berhadapan(n, m, t, sp); n.kepala(z=-6, x=6); lirik(n, 0, -.0007); n.ekspresi(takut=.5, kaget=.3, kedip=kd(t)); n.rambut(t, 0); m.rambut(t, 0); h = kepala_(n, 0); x, z = shake(t, .003); c.at((h.x + .28 + x, h.y - 1.12 + .08 * ease(t / d), h.z + .02 + z), (h.x, h.y, h.z - .06))
    return u
def s02b():
    K, n, m, sp, c = _set3(60); isi((-.2, 1.3, 1.6), (.8, .74, 1.2), 5, KG, .4); isi((.3, 1.8, 1.4), (.8, .74, 1.2), 4, BU, .4)
    def u(t, d): _berhadapan(n, m, t, None); n.r.location.x -= 3; siap(m, t * .5, *MP, yaw((*MP, 0), (*NP, 0))); m.kepala(z=-9); lirik(m, -.0009, 0); m.ekspresi(marah=.18, kedip=0); m.rambut(t, 0); n.rambut(t, 0); h = kepala_(m, 0); x, z = shake(t, .002); e = ease(t / d); c.at((h.x - .92 + .14 * e + x, h.y + .96 - .14 * e, h.z - .05 + z), (h.x, h.y, h.z - .135))
    return u
def s03a():
    K, n, m, sp, c = _set3(40); isi((-.1, 1.0, 1.9), (.8, .74, 1.2), 7, KG, .5); isi((.4, 2.0, 1.8), (.8, .74, 1.2), 7, BU, .5)
    def u(t, d): _berhadapan(n, m, t, sp); n.rambut(t, 0); tatap(m, tuple(kepala_(n, 0)), .8); ucap_tokoh(m, MT, 's03a', t, marah=.15); m.rambut(t, 0); kam(c, t, d, (-.10, 2.36, 1.56), (.70, .78, 1.20), (.03, -.08, 0))
    return u
def s03b():
    K, n, m, sp, c = _set3(56); isi((-.1, 1.0, 1.7), (.8, .74, 1.3), 5, KG, .4); isi((.5, 1.9, 1.6), (.8, .74, 1.3), 4, BU, .4)
    def u(t, d): _berhadapan(n, m, t + 1, sp); n.r.location.x -= 3; upd(); n.rambut(t, 0); m.kepala(z=-6 + 22 * ease((t - .1) / .4) * (1 - ease((t - 1.1) / .5)), x=2); ucap_tokoh(m, MT, 's03b', t, marah=.2); m.rambut(t, 0); h = kepala_(m, 0); x, z = shake(t, .003); c.at((h.x - .88 + x, h.y + 1.10, h.z + .02 + z), (h.x, h.y, h.z - .09))
    return u
# ---------- s04-s05 ibu tetangga
NG, TG = (4.30, 5.55), (5.62, 5.75)
def _pagar_set(lens): H = Halaman('siang', kuat=1.0, rumput=1800); return H, nadia(), tetangga(), Bayi(.55), Cam(lens)
def gendong(n, b, t):
    """Ibu tetangga menggendong bayi di lengan kiri."""
    upd(); p = titik(n, 'spine_03', False); f, l = arah(n, (0, -1, 0)), arah(n, (1, 0, 0)); g = .010 * sin(t * 1.7); h = p + f * .215 + l * .125 + UP * (.075 + g); b.di(h, l * .86 + f * .05 + UP * .42, f * .45 + UP * .85 - l * .15); b.n.ekspresi(kedip=1, sedih=.3); b.n.rambut(t, 0); a = (l * .86 + UP * .42).normalized(); tgn(n, 'l', h + l * .010 - a * .06 - UP * .065 + f * .015, (-l * .35 + f * .85 + UP * .1), UP * .8 - f * .3, siku=l * .8 - UP * .8); n.jari('l', 22, 18); c_ = h - a * .24; tgn(n, 'r', c_ + f * .055 - UP * .045 - l * .04, l * .9 + f * .25 + UP * .15, UP * .7 - f * .6, siku=-l * .9 - UP * .6); n.jari('r', 20, 16)
def _ngobrol(n, g, b, t, muka_=True):
    siap(n, t * .6, *NG, yaw((*NG, 0), (*TG, 0))); siap(g, t * .5 + 1, *TG, yaw((*TG, 0), (*NG, 0))); gendong(g, b, t)
    if muka_: tatap(g, tuple(kepala_(n, 0)), .7); g.ekspresi(sedih=.45, takut=.2, kedip=kd(t, 1), bicara=0); g.rambut(t, .2)
def s04a():
    H, n, g, b, c = _pagar_set(37); isi((3.4, 2.4, 2.6), (5, 5.6, 1.1), 24, PG, 1.0)
    def u(t, d): H.angin(t, 1); _ngobrol(n, g, b, t); tatap(n, tuple(kepala_(g, 0)), .8); n.ekspresi(sedih=.2, kedip=kd(t)); n.rambut(t, .25); kam(c, t, d, (4.55, 1.75, 1.50), (4.98, 5.7, 1.02), (.06, .18, 0))
    return u
def s04b():
    H, n, g, b, c = _pagar_set(56); isi((4.6, 4.2, 1.9), (5.6, 5.7, 1.3), 7, PG, .5)
    def u(t, d): H.angin(t, 1); _ngobrol(n, g, b, t + 2); a = math.radians(-62 + 124 * ease((t - .35) / (d - .8))); H_ = g.m; M = g.r.matrix_world @ g.r.pose.bones['neck_01'].matrix @ g.r.data.bones['neck_01'].matrix_local.inverted(); na, nb, ny, _ = H_['leher']; z0 = g.r.data.bones['neck_01'].head_local.z + .045; p = M @ Vector((na * 1.10 * sin(a), ny - nb * 1.10 * cos(a), z0)); o_ = (M.to_3x3() @ Vector((sin(a), -cos(a), 0))).normalized(); dr = (o_ * .9 - UP * .35 + arah(g, (-.35, 0, 0))).normalized(); tgn(g, 'r', p + dr * .118, -dr, (arah(g, (0, 1, 0)) * .4 - UP), siku=arah(g, (-.8, -.1, -.7)), gaya='tunjuk'); g.kepala(z=0, x=-9); g.ekspresi(takut=.35, sedih=.35, kedip=kd(t)); g.rambut(t, .2); n.rambut(t, 0); h = kepala_(g, 0); x, z = shake(t, .003); c.at((h.x - 1.12 + x, h.y - .82, h.z + .0 + z), (h.x, h.y, h.z - .12))
    return u
def s05a():
    H, n, g, b, c = _pagar_set(38); isi((4.2, 7.2, 2.4), (5.4, 5.7, 1.2), 15, PG, .7)
    def u(t, d): H.angin(t, 1); _ngobrol(n, g, b, t + 5, False); g.kepala(x=22, z=14); g.ekspresi(sedih=.6, kedip=kd(t)); g.rambut(t, .2); tatap(n, tuple(b.n.r.matrix_world @ b.ph), .9); n.ekspresi(sedih=.5, kedip=kd(t)); n.rambut(t, .2); kam(c, t, d, (4.72, 8.25, 1.70), (5.02, 5.72, 1.06), (.08, -.16, -.02))
    return u
def s05b():
    H, n, g, b, c = _pagar_set(50); isi((5.4, 4.4, 1.8), (4.3, 5.5, 1.3), 7, PG, .5)
    def u(t, d): H.angin(t, 1); _ngobrol(n, g, b, t + 8); q = ease((t - .9) / .7); n.kepala(z=-14 + 40 * q * -1, x=6 - 6 * q); b_ = titik(n, 'neck_01', False); f, l = arah(n, (0, -1, 0)), arah(n, (1, 0, 0)); w = ease((t - .5) / .8); tgn(n, 'r', (b_ + f * .22 - UP * .22 - l * .12).lerp(b_ + f * .115 + UP * .015 - l * .045, w), (l * .55 + UP * .75 - f * .1), (-f * .9 + l * .1), siku=-l * .7 - UP * .8); n.jari('r', 14, 12); n.ekspresi(takut=.35, kaget=.25 * q, sedih=.2, kedip=kd(t)); n.rambut(t, .25); h = kepala_(n, 0); x, z = shake(t, .003); c.at((h.x + .82 + x, h.y - 1.22, h.z + .02 + z), (h.x, h.y, h.z - .09))
    return u
# ---------- s06 cuci piring
def _cuci(S, m, t, pr):
    """Bu Marni mencuci piring di baskom, menghadap dinding kanan."""
    siap(m, t * .5, 1.27, 3.02, pi / 2); m.putar('spine_02', 8); upd(); C = Vector((1.76, 3.02, S.md.atas + .16)); a = t * 3.0; pr.e.location = C + Vector((-.02, .0, .05)); pr.e.rotation_euler = (.9 + .1 * sin(a), -.75, .1 * cos(a)); tgn(m, 'l', C + Vector((-.13, .13, .055)), (.75, -.55, -.1), (0, -.3, -1), siku=(-.4, .8, -.6)); m.jari('l', 34, 26); tgn(m, 'r', C + Vector((-.13 + .03 * cos(a), -.07 + .04 * sin(a), .085)), (.80, .45, -.15), (.1, .3, -1), siku=(-.4, -.8, -.6)); m.jari('r', 20, 16); m.kepala(x=20)
def _cuci_set(lens):
    S = Rumah('siang', kosong=4, penuh=2, tanpa=('depan',)); K = Rakit(empty('baskom', (1.80, 3.02, S.md.atas))); K.b(bahan('besi', (.24, .25, .24), metal=.3), [(0, 0), (.13, 0), (.185, .10), (.195, .102), (.185, .095), (.125, .008), (0, .008)], n=36); K.b(mat('air_c', (.12, .15, .15), .05, coat=1), [(0, .070), (.165, .070)], n=30); K.jadi('baskom'); pr = P.piring(1.75, 3.0, 1.0, gaya='polos'); [o.__setitem__('tempel', 1) for o in pr.e.children_recursive]; pr.e['tempel'] = 1; return S, marni(), pr, Cam(lens)
def s06a():
    S, m, pr, c = _cuci_set(37); n = nadia(); isi((.2, 1.8, 2.0), (1.3, 3.0, 1.1), 11, PG, .6)
    def u(t, d): S.api(t); _cuci(S, m, t, pr); m.rambut(t, 0); siap(n, t * .5, -.28, 1.18 - 0, yaw((-.28, 1.18, 0), (1.27, 3.02, 0))) if 0 else siap(n, t * .5, -.62, 2.62, yaw((-.62, 2.62, 0), (1.27, 3.02, 0))); n.rambut(t, 0); kam(c, t, d, (-1.42, 2.02, 1.55), (.98, 3.02, 1.02), (.10, .05, 0))
    return u
def s06b():
    S, m, pr, c = _cuci_set(62); isi((.3, 2.3, 1.7), (1.3, 3.0, 1.3), 5, PG, .4); isi((.6, 3.7, 1.7), (1.3, 3.0, 1.3), 2.5, KG, .4)
    def u(t, d): S.api(t); _cuci(S, m, t + 3, pr); m.rambut(t, 0); h = kepala_(m, 0); x, z = shake(t, .002); e = ease(t / d); c.at((h.x - .95 + .10 * e + x, h.y - .98, h.z + .05 + z), (h.x - .02, h.y, h.z - .115))
    return u
# ---------- s07-s09 lewat pintu
class Celah:
    """Papan pintu/dinding dari dekat di y = 0 dengan celah tegak di x = 0 (lebar) atau celah di bawah (bawah). Kamera di -y, tokoh di +y."""
    def __init__(s, lebar=.040, bawah=.004, warna=(.105, .070, .042), sisi=1.1, tinggi=2.05, gelap=1.0):
        suasana('malam', .004); K = Rakit(empty('celah')); m = bahan('kayu', warna); n = 7
        for q in (-1, 1):
            for i in range(n): w = sisi / n; K.k(m, q * (lebar / 2 + (i + .5) * w), 0, bawah + (tinggi - bawah) / 2, w - .005, .035, tinggi - bawah, bv=.004)
            [K.k(m, q * (lebar / 2 + .012 + sisi / 2), -.030, z, sisi - .02, .024, .11, bv=.006) for z in (.42, 1.55)]
        K.jadi('celah'); balok_([(0, 0, -.02, 4, 5, .04)], bahan('kayu', (.115, .074, .044)), 'lantai_c'); balok_([(0, 2.0, 1.2, 3.2, .05, 2.6)], bahan('kayu', (.08, .064, .048)), 'belakang_c')
def s07a():
    S = Rumah('malam', lorong=1.1); n = nadia(); isi((-.55, 7.2, 1.9), (.05, 8.4, .8), 6, KG, .5); isi((.6, 7.0, 1.8), (.0, 8.5, .8), 6, BH, .5); c = Cam(38)
    def u(t, d): S.api(t); sikap(n, 'jongkok', t, di=(.06, 8.30), rz=pi + .12, tangan=None); upd(); n.putar('spine_03', 6); tgn(n, 'l', Vector((.14 - .24, 8.86, .86)) if 0 else Vector((-.10, 8.84, .80)), (-.1, .35, .93), (0, 1, 0), siku=(-.8, -.2, -.6)); n.jari('l', 6, 6); b = titik(n, 'upperarm_r', False); tgn(n, 'r', b + Vector((-.04 + .08, .24, -.24)), (0, .7, -.6), (0, .3, -1), siku=(.8, -.2, -.6)); n.kepala(x=-4, z=-6); n.ekspresi(sedih=.4); n.rambut(t, 0); kam(c, t, d, (-.62, 6.35, 1.18), (.02, 8.5, .76), (.08, .16, 0), .003)
    return u
def _di_celah(sh, lens, lebar=.052, basah=False, dx=0, t0=0, terang_=1.0, warna=(.105, .070, .042), **ek):
    C = Celah(lebar, warna=warna); r = rena(); basah and air_mata(r); isi((.0, -.9, 1.75), (0, .22, 1.42), 5.4 * terang_, KG, .22); isi((.5, 1.0, 1.9), (0, .3, 1.4), 4.6 * terang_, BU, .4); isi((-.9, -1.2, 1.8), (0, 0, 1.4), 1.6, BH, .5); c = Cam(lens)
    def u(t, d):
        siap(r, t * .4, 0, 0, .0); r.kepala(z=4 * sin(t * .9 + t0), x=2); upd(); h = kepala_(r, 0); r.r.location.x += dx - h.x + .030; r.r.location.y += .150 - (h.y - .095); upd()
        for k, g in (('l', 1), ('r', -1)): tgn(r, k, Vector((g * .10, .115, 1.24 + .02 * g)), (-g * .25, -.35, .9), (0, -1, 0), siku=(g * .7, .4, -.7)); r.jari(k, 16, 12)
        ucap_tokoh(r, 'RENA', sh, t, **ek); r.rambut(t, 0); h = kepala_(r, 0); x, z = shake(t, .002); e = ease(t / d); c.at((.05 + x, -1.02 + .06 * e, h.z + .03 + z), (.004, .1, h.z - .03))
    return u
def s07b(): return _di_celah('s07b', 62, .085, sedih=.5, takut=.35)
def usap_leher(r, t, k='l', q0=1.0):
    """Rena mengusap leher di balik rambutnya."""
    upd(); q = 1 if k == 'l' else -1; p = titik(r, 'neck_01', False); l, f = arah(r, (q, 0, 0)), arah(r, (0, -1, 0)); w = .5 + .5 * sin(t * 2.2); a = titik(r, 'pelvis', False) + l * .16 + f * .26 + UP * .13; tgn(r, k, a.lerp(p + l * (.085 + .015 * w) + f * (.02 + .02 * w) + UP * (.005 + .035 * w), q0) + l * .10 * sin(pi * q0), (-l * .35 - f * .55 + UP * .65), (-l * .9 - f * .1), siku=l * .9 - UP * .35 + f * .2); r.jari(k, 24, 14)
def s08a():
    K = Kamar('rena', hari='siang', tanpa=('depan', 'kiri'), isian=.8); r = rena(); S1.keringat_r(r) if hasattr(S1, 'keringat_r') else None; isi((-1.0, 1.3, 1.9), (.4, 2.2, 1.0), 11, PG, .6); c = Cam(50)
    def u(t, d): duduk_tepi_k(r, t, K, 2.18, maju=8); pegang_perut(r, t, 'r'); q = ease((t - 1.0) / .8); usap_leher(r, t, q0=q); r.kepala(x=12, z=8 + 5 * sin(t * .8), y=-10 * q); r.ekspresi(sedih=.5, kedip=max(.22, kd(t))); r.rambut(t, 0); kam(c, t, d, (-1.72, 2.62, 1.42), (.36, 2.2, 1.06), (.08, -.06, 0))
    return u
def s08b():
    K = Kamar('rena', hari='siang', tanpa=('depan', 'kiri'), isian=.8); r = rena(); isi((-.6, 1.6, 1.7), (.45, 2.2, 1.3), 6, PG, .5); isi((-.5, 2.9, 1.6), (.45, 2.2, 1.2), 2.6, KG, .4); c = Cam(56)
    def u(t, d): duduk_tepi_k(r, t + 4, K, 2.18, maju=8); usap_leher(r, t + 4); r.kepala(x=8, z=10, y=-12); r.ekspresi(sedih=.5, kedip=.45 + .5 * (kd(t) > 0)); r.rambut(t, 0); dekat(c, t, d, r, -1.24, -.62, .02, .06, -.10)
    return u
def hanya_lengan(n, k):
    """Sisakan hanya lengan k: badan lainnya disembunyikan, untuk tangan yang muncul dari celah."""
    aw = tuple(f'{b}_{k}' for b in ('hand', 'lowerarm')) + tuple(f'{j}_0{i}_{k}' for j in ('thumb', 'index', 'middle', 'ring', 'pinky') for i in (1, 2, 3)); sembunyi(n, 'mata', 'iris', 'pupil', 'gigi', 'bulumata', 'celana', 'bawahan'); tanpa_rambut(n)
    if getattr(n, 'jurai', None): n.jurai.hide_render = True
    for q in ('kulit', 'baju'):
        o = n.o[q]; g = o.vertex_groups.new(name='sisa'); nm = {x.index: x.name for x in o.vertex_groups}
        for v in o.data.vertices: sum(x.weight for x in v.groups if nm[x.group].startswith(aw)) > .5 and g.add([v.index], 1, 'REPLACE')
        m = o.modifiers.new('sisa', 'MASK'); m.vertex_group = 'sisa'; o.modifiers.move(len(o.modifiers) - 1, 0)
def _ulur(n, k, p, rz, turun=.0, tekuk_=20):
    """Lengan k terulur lurus ke arah hadap; seluruh badan digeser supaya pergelangan tepat di p."""
    siap(n, 0, 0, 0, rz); f = arah(n, (0, -1, 0)); b = titik(n, 'upperarm_' + k, False); tgn(n, k, b + f * .42 - UP * turun, f - UP * turun * 1.2, -UP, siku=arah(n, ((1 if k == 'l' else -1) * .5, .2, -.6))); n.jari(k, tekuk_, 14); upd(); w = titik(n, 'hand_' + k, False); n.r.location += Vector(p) - w; upd()
def s09a():
    C = Celah(.004, .075); r, n = rena(), nadia(); hanya_lengan(r, 'r'); hanya_lengan(n, 'l'); isi((.5, -.9, .9), (0, -.08, .03), 7, KG, .3); isi((-.8, -.5, .7), (0, -.05, .03), 5, BU, .3); isi((0, .7, .5), (0, 0, .03), 3, BU, .3); c = Cam(50)
    def u(t, d): q = ease((t - .10) / .65); g = .006 * sin(t * 3); w = ease((t - .55) / .5); _ulur(r, 'r', (-.03, .13 - .125 * q + g, .034), -.10, 0, 8 + 14 * q + 12 * w); _ulur(n, 'l', (-.02 - .06 * (1 - w), -.325 + .055 * w - .10 * (1 - w) + g, .092 - .012 * w + .05 * (1 - w)), pi - .28, .03, 14 + 26 * w); kam(c, t, d, (.58, -.80, .46), (-.02, -.12, .045), (-.05, .05, -.02), .002)
    return u
def s09b(): return _di_celah('s09b', 56, .110, True, t0=2, terang_=.95, sedih=.75, takut=.3)
# ---------- s10-s13 melonggarkan syal
def _lipat(m, S, t, kn):
    """Bu Marni berdiri di balik meja melipat kain."""
    siap(m, t * .5, .12, 1.02, pi); m.putar('spine_02', 6); m.kepala(x=16); upd(); q = .5 - .5 * cos(t * 1.5); z = S.mj.atas; a, b = Vector((-.14, 1.52, z + .05 + .16 * q)), Vector((.40 - .22 * q, 1.52, z + .05 + .16 * q)); [(tgn(m, k, p - Vector((g * .02, .085, -.01)), (-g * .35, .9, -.25), (0, -.2, -1), siku=(g * .8 * -1, -.3, -.6)), m.jari(k, 40, 32)) for k, p, g in (('l', a, -1), ('r', b, 1))]; kn.set([a + Vector((-.03, .02, 0)), a.lerp(b, .3) - UP * (.03 + .09 * q), a.lerp(b, .7) - UP * (.03 + .09 * q), b + Vector((.03, .02, 0))], (0, 1, .25 - .5 * q), .34, t * .4, rapat=([0, 1], [1, 1]))
def _lipat_set(lens, tanpa=()):
    S = Rumah('siang', kosong=4, penuh=2, tanpa=tanpa); m = marni(); kn = Kain((.30, .26, .20), 'cucian', 26, 15, .006); [balok_([(-.36, 1.78, S.mj.atas + .022 + .040 * i, .30 - .01 * i, .24, .034)], bahan('kain', w), f'lipatan{i}', .012) for i, w in enumerate(((.17, .27, .38), (.33, .27, .175), (.22, .10, .08), (.30, .30, .26)))]; return S, m, kn, Cam(lens)
def s10a():
    S, m, kn, c = _lipat_set(33); n = nadia(); isi((.9, 3.2, 2.1), (.1, 1.2, 1.1), 14, PG, .7); isi((-.9, 3.0, 2.0), (.1, 1.2, 1.1), 8, KG, .6)
    def u(t, d): S.api(t); _lipat(m, S, t, kn); m.ekspresi(kedip=kd(t)); m.rambut(t, 0); siap(n, t * .5, -.42, 4.62, .16); n.rambut(t, 0); kam(c, t, d, (-.18 + .36, 6.30, 1.62), (.02, 1.6, .98), (-.05, -.16, 0))
    return u
def s10b():
    S = Rumah('siang', tanpa=('depan',)); n = nadia(); isi((.5, 3.0, 1.8), (-.3, 4.5, 1.3), 6, PG, .5); isi((-1.0, 3.0, 1.7), (-.3, 4.5, 1.3), 3, KG, .4); c = Cam(54)
    def u(t, d): S.api(t); siap(n, t * .5, -.30, 4.50, .25); n.kepala(z=-22, x=4); lirik(n, -.0012, -.0004); n.ekspresi(takut=.2, marah=.12, kedip=kd(t)); n.rambut(t, 0); dekat(c, t, d, n, .52, -1.35, .02, .07, -.07)
    return u
KT = (.55, 3.00)
def _tidur_kursi(S, m, t, k): sikap(m, 'duduk', t * .3, kursi=k); m.putar('spine_02', 6, 5); m.putar('spine_03', 8, 6); m.kepala(x=13 + 1.5 * sin(t * 1.7), y=17, z=8); m.ekspresi(kedip=1); upd()
def _kursi_set(lens, tanpa=('depan',), **k): S = Rumah('sore', lampu=1.0, tanpa=tanpa, **k); kr = P.kursi(*KT, 0, 0, gaya='rotan', warna=(.20, .13, .07)); m = marni(); return S, kr, m, nadia(), Cam(lens)
def s11a():
    S, kr, m, n, c = _kursi_set(34); isi((-.9, 1.2, 2.2), (.5, 3.0, 1.0), 14, PG, .7); isi((1.4, 1.6, 2.0), (.5, 3.1, 1.0), 7, KG, .6)
    def u(t, d): S.api(t); _tidur_kursi(S, m, t, kr); m.rambut(t, 0); siap(n, t * .4, .16, 5.1 - .30 * ease(t / d), .0); n.putar('spine_02', 5); n.ekspresi(takut=.35, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-.62, .20, 1.58), (.46, 3.2, .98), (.06, .16, -.02))
    return u
def s11b():
    S, kr, m, n, c = _kursi_set(40); isi((-.5, 3.2, .9), (.2, 4.4, .1), 7, PG, .5); isi((1.0, 3.0, .8), (.2, 4.4, .1), 4, KG, .4)
    def u(t, d):
        S.api(t); _tidur_kursi(S, m, t, kr); m.rambut(t, 0); sikap(n, 'jalan', t, dari=(.12, 4.95), ke=(.34, 3.85), detik=max(3.2, d + .7), gaya='mengendap'); upd(); [n.putar(f'foot_{k}', 26) for k in 'lr']; [n.putar(f'ball_{k}', -24) for k in 'lr']; n.r.location.z += .085; n.rambut(t, 0); kam(c, t, d, (-.52, 3.12, .24), (.24, 4.35, .22), (.04, .03, 0), .003)
    return u
def _di_belakang(n, m, t, x=.40, y=3.50): siap(n, t * .3, x, y, .10); [n.putar(s_, v) for s_, v in (('spine_01', 12), ('spine_02', 14), ('spine_03', 10))]; upd()
def _leher(m): M = m.r.matrix_world @ m.r.pose.bones['neck_01'].matrix @ m.r.data.bones['neck_01'].matrix_local.inverted(); H = m.m; z0 = m.r.data.bones['neck_01'].head_local.z; return lambda x, y, z: M @ Vector((x, H['leher'][2] + y, z0 + z))
def jepit(n, k, p, dr, siku=None):
    """Ujung jempol dan telunjuk tangan k menjepit titik p; dr = arah dari telapak ke p."""
    d = Vector(dr).normalized(); g = 1 if k == 'l' else -1; N = arah(n, (-g, .1, -.6)); N = (N - d * N.dot(d)).normalized(); tgn(n, k, Vector(p) - d * .112 - N * .022, d, N, siku=siku or arah(n, (g * .8, .3, -.4))); n.tekuk(k, 'index', 26, 36, 18); n.tekuk(k, 'middle', 42, 50, 26); n.tekuk(k, 'ring', 54, 56, 30); n.tekuk(k, 'pinky', 60, 58, 30); n.jempol(k, 40, 10)
def _tarik_syal(n, m, t, q):
    """q 0..1 = seberapa longgar syalnya; jari Nadia di lipatan samping kanan leher Bu Marni."""
    m.syal.longgar(q, (-.0, -.0, 0)); L = _leher(m); k = 1 + .34 * q; p = L(-.098 * k, -.035 * k, .030 - .050 * q); _di_belakang(n, m, t); jepit(n, 'r', p, arah(m, (.35, -.50, -.62)), siku=arah(n, (-.8, .2, .1))); b = titik(n, 'upperarm_l', False); tgn(n, 'l', b + Vector((.05, -.10, -.42)), (0, -.2, -1), (-1, 0, 0), siku=(.6, .6, -.3)); return p
def s12a():
    S, kr, m, n, c = _kursi_set(52, isian=.8); isi((-.7, 2.0, 1.8), (.45, 3.0, 1.15), 5, PG, .4); isi((-.6, 3.3, 1.7), (.45, 3.0, 1.15), 2.6, KG, .4)
    def u(t, d): S.api(t); _tidur_kursi(S, m, t, kr); q = ease((t - .7) / 1.6); p = _tarik_syal(n, m, t, .12 * q); n.ekspresi(takut=.5, kedip=0); n.rambut(t, 0); m.rambut(t, 0); x, z = shake(t, .002); c.at((p.x - .88 + x, p.y - .82, p.z + .22 + z), (p.x + .06, p.y - .02, p.z + .02))
    return u
def s12b():
    S, kr, m, n, c = _kursi_set(47, isian=.8); bekas(m); isi((-.5, 1.7, 1.9), (.45, 3.0, 1.2), 6, PG, .4); isi((1.2, 2.2, 1.7), (.45, 3.1, 1.2), 3, KG, .4)
    def u(t, d): S.api(t); _tidur_kursi(S, m, t + 2, kr); q = .10 + .42 * ease(t / d) + .02 * sin(t * 5); p = _tarik_syal(n, m, t, q); tatap(n, tuple(p), .8); n.ekspresi(takut=.55, kaget=.2, kedip=0); n.rambut(t, 0); m.rambut(t, 0); kam(c, t, d, (-.22, 1.22, 1.62), (.44, 3.12, 1.20), (.04, .10, 0), .002)
    return u
def _garis(lens, q0, q1, maju, sx=0):
    S, kr, m, n, c = _kursi_set(lens, isian=.8, tanpa=('depan', 'plafon')); bekas(m, 1.15); isi((-.35, 2.0, 1.9), (.5, 2.95, 1.12), 5.5, PG, .4); isi((1.1, 2.1, 1.8), (.5, 2.95, 1.12), 2.6, KG, .4)
    def u(t, d): S.api(t); _tidur_kursi(S, m, t + 5, kr); m.kepala(x=-9, y=15, z=14); upd(); q = q0 + (q1 - q0) * ease(t / (d * .8)); _tarik_syal(n, m, t, q); n.rambut(t, 0); m.rambut(t, 0); p = _leher(m)(-.01, -.04, .055); x, z = shake(t, .002); e = 1 - maju * ease(t / d); c.at((p.x - .20 * e + sx + x, p.y - .72 * e, p.z + .50 * e + z), (p.x, p.y, p.z - .01))
    return u
def s13a(): return _garis(42, .50, .85, .05)
def s13b(): return _garis(56, .85, 1.0, .12, -.05)
# ---------- s14-s15 ketahuan
def s14a():
    S, kr, m, n, c = _kursi_set(47, isian=.8); bekas(m); isi((-.7, 2.0, 1.8), (.4, 3.0, 1.15), 5.5, PG, .4); isi((1.0, 2.0, 1.7), (.4, 3.0, 1.15), 3, KG, .4); tk = W('s14a', 'nyambar', .8) - .08
    def u(t, d):
        S.api(t); q = ease((t - tk) / .14); _tidur_kursi(S, m, t, kr); m.ekspresi(kedip=1 - ease((t - tk - .10) / .15), kaget=.25 * q, marah=.3 * q); p = _tarik_syal(n, m, t + (.02 * sin(t * 40) if t > tk else 0), 1 - .25 * q); w = titik(n, 'hand_r', False); el = titik(n, 'lowerarm_r', False); ax = (el - w).normalized()
        if q > .01: b = titik(m, 'upperarm_l', False); F = arah(m, (-.88, .12, .42)).normalized(); tj = w + ax * .040 - F * .045 + arah(m, (.0, -.030, .0)); a = (b + arah(m, (-.03, -.28, -.16))).lerp(tj, q); tgn(m, 'l', a, F, arah(m, (-.1, .95, -.2)), siku=arah(m, (.7, -.3, -.8))); m.jari('l', 14 + 34 * q, 30)
        n.ekspresi(kaget=.6 * q, takut=.5, kedip=0); n.rambut(t, 0); m.rambut(t, 0); h = w; x, z = shake(t * (3 if t > tk else 1), .003 + .010 * q * math.exp(-max(0, t - tk) * 4)); c.at((h.x - .72 + x, h.y - .98, h.z + .16 + z), (h.x + .06, h.y - .02, h.z - .03))
    return u
def _cekal(S, kr, m, n, t):
    """Bu Marni terbangun, tangannya mencengkeram pergelangan Nadia."""
    sikap(m, 'duduk', t * .3, kursi=kr); m.putar('spine_03', 2, 0, -14); upd(); m.syal.longgar(.55); _di_belakang(n, m, t); L = _leher(m); b = titik(n, 'upperarm_r', False); w = Vector((KT[0] - .24, 2.84, 1.13 + .006 * sin(t * 9))); tgn(n, 'r', w, (.25, -.75, .45), (.6, .1, -.6), siku=(-.8, .3, -.2)); n.jari('r', 22, 16); w = titik(n, 'hand_r', False); ax = (titik(n, 'lowerarm_r', False) - w).normalized(); F = arah(m, (-.88, .12, .42)).normalized(); tgn(m, 'l', w + ax * .040 - F * .045 + arah(m, (0, -.030, 0)), F, arah(m, (-.1, .95, -.2)), siku=arah(m, (.7, -.3, -.8))); m.jari('l', 48, 30)
def s14b():
    S, kr, m, n, c = _kursi_set(48, isian=.8); bekas(m); isi((-.6, 1.9, 1.7), (.5, 3.0, 1.25), 5.5, PG, .4); isi((1.2, 2.0, 1.6), (.5, 3.0, 1.2), 3, KG, .4)
    def u(t, d): S.api(t); _cekal(S, kr, m, n, t); m.kepala(z=-46, x=-14, y=6); lirik(m, -.0022, .0008); ucap_tokoh(m, MT, 's14b', t, marah=.35, kaget=.30); m.rambut(t, 0); n.ekspresi(kaget=.5, takut=.6, kedip=0); n.rambut(t, 0); kam(c, t, d, (.02, 1.32, 1.42), (.42, 3.05, 1.24), (.03, .10, 0), .005)
    return u
def s15a():
    S, kr, m, n, c = _kursi_set(43, tanpa=()); isi((-.3, 2.2, 1.9), (.3, 3.6, 1.3), 6, PG, .5); isi((1.3, 2.7, 1.8), (.3, 3.6, 1.3), 3, KG, .4)
    def u(t, d): S.api(t); _cekal(S, kr, m, n, t); m.kepala(z=-24, x=-12); m.rambut(t, 0); q = ease(t / .3); n.kepala(z=13 * sin(t * 5.2) * q, x=9); ucap(n, 's15a', t, takut=.5, kaget=.2); n.rambut(t, 0); kam(c, t, d, (.98, 1.98, 1.50), (.30, 3.5, 1.24), (-.03, .06, 0), .004)
    return u
def s15b():
    S, kr, m, n, c = _kursi_set(58, isian=.8); isi((-.6, 1.9, 1.7), (.5, 3.0, 1.25), 4.6, PG, .4); isi((1.2, 2.0, 1.6), (.5, 3.0, 1.2), 2.6, KG, .4)
    def u(t, d): S.api(t); _cekal(S, kr, m, n, t); m.syal.longgar(.55 * (1 - ease(t / 1.0))); m.kepala(z=-44, x=-10 - 4 * ease(t / d), y=4); lirik(m, -.0020, .0006); m.ekspresi(marah=.30, kedip=.18); m.rambut(t, 0); n.ekspresi(takut=.5); n.rambut(t, 0); h = kepala_(m, 0); x, z = shake(t, .002); c.at((h.x - .60 + x, h.y - 1.12, h.z + .04 + z), (h.x, h.y, h.z - .09))
    return u
# ---------- s16 kunci digantung
def s16a():
    S = Rumah('malam', tanpa=('depan', 'kanan'), kosong=5, penuh=1); m = marni(); kc = Kunci(skala=1.25); isi((-.9, 1.7, 1.9), (-1.9, 2.6, 1.3), 7, KG, .5); isi((-.8, 3.6, 1.9), (-1.9, 2.6, 1.3), 8, KG, .5); c = Cam(38); G = S.paku + Vector((.035, 0, -.080 * 1.25 - .02))
    def u(t, d): S.api(t); siap(m, t * .5, -1.76, 2.36, -pi / 2 - .45); q = ease((t - .15) / .9); w = ease((t - 1.15) / .6); A = G + Vector((.22, -.10, -.10)); p = A.lerp(G, q); a = math.radians(18 * math.exp(-max(0, t - 1.2) * 1.6) * sin(max(0, t - 1.2) * 7)); up = Vector((0, sin(a), -cos(a))); pegang_kunci(m, 'r', kc, p, up, (1, 0, 0), siku=(.5, .6, -.6)); kc.di(p, up, (1, 0, 0)); b = titik(m, 'hand_r', False); w and tgn(m, 'r', b.lerp(titik(m, 'upperarm_r', False) + Vector((.0, .06, -.42)), w), (-.6 * (1 - w), .1, -.5 - .5 * w), (0, -1, 0), siku=(.5, .6, -.6)); m.kepala(z=-34 * w, x=-6 + 8 * w); lirik(m, -.0010 * w, 0); m.ekspresi(marah=.18, kedip=kd(t)); m.rambut(t, 0); kam(c, t, d, (-.42, 3.78, 1.55), (-1.88, 2.52, 1.24), (-.06, -.05, 0))
    return u
def s16b():
    S = Rumah('malam', tanpa=('depan', 'kanan'), kosong=5, penuh=1); kc = Kunci(skala=1.25); isi((-1.5, 1.7, 1.8), (-2.1, 2.62, 1.38), 13, KG, .15); isi((-1.0, 3.1, 1.6), (-2.1, 2.62, 1.35), 5, BH, .4); c = Cam(62); G = S.paku + Vector((.035, 0, -.080 * 1.25 - .02))
    def u(t, d): S.api(t); a = .22 * math.exp(-t * .8) * sin(t * 6.5 + .6); kc.di(S.paku + Vector((.035, 0, -.02)) + Vector((0, sin(a), -cos(a))) * .100, (0, sin(a), -cos(a)), (1, 0, 0)); kam(c, t, d, (-1.12, 1.95, 1.52), (-2.12, 2.66, 1.34), (-.06, .04, 0), .002)
    return u
# ---------- s17-s18 ketukan
def s17a():
    K = Kamar('nadia', tanpa=('depan', 'kanan') if 0 else ('depan',), isian=1.2, bulan=1.2); n = nadia(); isi((-.2, 1.1, 1.7), (.75, 2.9, 1.2), 7, BU, .5); isi((-.1, 2.2, 1.6), (.75, 3.0, 1.2), 3, KG, .4); c = Cam(47); X, Y = -.02, 2.72
    X = .62
    def u(t, d): sikap(n, 'berlutut', t * .3, di=(X, 2.68, K.ks.atas - .02), rz=pi + 1.10); [n.putar(s_, v) for s_, v in (('spine_02', 4),)]; upd(); q = ease(t / .7); n.kepala(z=10, y=-8 * q, x=2); h = kepala_(n, 0); n.r.location.y += (3.095 - (h.y + .072 if 0 else h.y + .085)) * q; upd(); h = kepala_(n, 0); tgn(n, 'r', Vector((h.x - .17, 3.165, h.z - .12)), (-.1, .1, 1), (0, 1, 0), siku=(-.5, -.8, -.5)); n.jari('r', 5, 5); lirik(n, -.0012 * q, 0); n.ekspresi(takut=.25, kaget=.15, kedip=kd(t)); n.rambut(t, 0); h = kepala_(n, 0); x, z = shake(t, .002); c.at((h.x - 1.18 + x, h.y - .98, h.z + .05 + z), (h.x + .02, h.y, h.z - .10))
    return u
def s17b(): return _di_celah('s17b', 60, .070, t0=5, terang_=.8, warna=(.165, .128, .088), sedih=.3, takut=.2)
def s17c(): return _di_celah('s17c', 78, .070, t0=8, terang_=.8, dx=.012, warna=(.165, .128, .088), sedih=.25, takut=.15)
def s18a():
    K = Kamar('nadia', tanpa=('depan', 'plafon'), isian=1.4, bulan=1.3); n = nadia(); jm = P.jam(.95, 3.17, 1.86, 0, gaya='bulat', pukul='11:48', ukuran=.30); isi((-.2, 1.1, 2.2), (.8, 2.3, .8), 8, BU, .6); isi((1.3, 1.4, 2.0), (.8, 2.3, .8), 3.4, KG, .5); c = Cam(35)
    def u(t, d): _peluk_lutut(n, K, t, -.60, 2.40); n.kepala(x=-14, z=-12 * ease((t - .4) / .6)); n.ekspresi(takut=.35, sedih=.2, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (.05, .80, 2.05), (.80, 2.30, .82), (.03, .06, -.06), .003)
    return u
def _peluk_lutut(n, K, t, rz=pi + .35, y=2.02): sikap(n, 'meringkuk', t * .3, di=(.86, y, K.ks.atas + .0), rz=rz); upd()
def s18b():
    K = Kamar('nadia', tanpa=('depan',), isian=1.3, bulan=1.3); n = nadia(); jm = P.jam(.95, 3.17, 1.72, 0, gaya='bulat', pukul='11:49', ukuran=.34); isi((.2, 1.9, 2.0), (.95, 3.1, 1.6), 6, KG, .4); isi((.0, 1.3, 1.6), (.86, 2.1, .9), 5, BU, .5); c = Cam(40)
    def u(t, d): hasattr(jm, 'detik') and None; _peluk_lutut(n, K, t); n.kepala(x=-16, z=-14); n.rambut(t, 0); kam(c, t, d, (.42, .55, 1.12), (.90, 3.0, 1.40), (.03, .14, .02), .003)
    return u
# ---------- s19 pilihan
def s19a():
    K = Kamar('nadia', tanpa=('depan', 'kiri'), isian=1.2, bulan=1.2); n = nadia(); isi((-.3, .9, 1.6), (.7, 2.1, 1.0), 6, BU, .5); isi((1.2, .9, 1.6), (.8, 2.1, 1.0), 3, KG, .4); c = Cam(47)
    def u(t, d): sikap(n, 'meringkuk', t * .3, di=(.86, 2.25, K.ks.atas), rz=-.45); upd(); q = ease((t - .8) / .7); n.kepala(z=-16 + 34 * q, x=-6); lirik(n, .0010 * (2 * q - 1), 0); n.ekspresi(takut=.45, sedih=.3, kedip=kd(t)); n.rambut(t, 0); h = kepala_(n, 0); x, z = shake(t, .003); c.at((h.x - .82 + x, h.y - 1.30 + .08 * ease(t / d), h.z + .10 + z), (h.x, h.y, h.z - .14))
    return u
def s19b():
    S = Rumah('malam', lorong=1.2, kosong=5, penuh=1); isi((-.4, 6.4, 1.9), (0, 8.9, 1.1), 10, KG, .6); isi((.5, 6.8, 1.8), (0, 8.9, 1.1), 6, BH, .5); c = Cam(36)
    def u(t, d): S.api(t); kam(c, t, d, (0, 5.55, 1.42), (0, 8.95, 1.06), (0, .35, -.03), .003)
    return u
def s19c():
    K = Kamar('marni', tanpa=('depan', 'kiri'), isian=1.2, bulan=1.3); m = marni(); sikap(m, 'tidur', 0, kasur=K.ks); upd(); Selimut_([m], K.XK - .52, K.XK + .52, K.YK - 1.0, K.YK + .22, K.ks.atas - .02, (.085, .050, .030), (.20, .14, .08)); isi((-.2, 1.9, 1.6), (.85, 2.75, .7), 6, BU, .4); isi((-.1, 2.9, 1.3), (.85, 2.75, .7), 5, KG, .4); c = Cam(47)
    def u(t, d): sikap(m, 'tidur', 0, kasur=K.ks); m.putar('spine_03', -2 * (.5 - .5 * cos(t * 2.3))); upd(); m.kepala(x=-5, z=9 + 10 * ease((t - 1.0) / 1.0)); m.ekspresi(kedip=1); m.rambut(t, 0); kam(c, t, d, (.10, 2.22, 1.62), (.87, 2.88, .66), (.05, .07, -.03), .003)
    return u
# ---------- sampul
def s90c():
    S, kr, m, n, c = _kursi_set(62, isian=.9, tanpa=('depan', 'plafon')); bekas(m, 1.2); isi((-.3, 2.0, 1.9), (.5, 2.95, 1.15), 8, KG, .4); isi((1.2, 2.2, 1.6), (.5, 2.95, 1.15), 6, BU, .4)
    def u(t, d): _tidur_kursi(S, m, 5, kr); m.kepala(x=-8, y=14, z=14); upd(); _tarik_syal(n, m, 1, .92); n.rambut(0, 0); m.rambut(0, 0); p = _leher(m)(-.01, -.04, .075); c.at((p.x - .26, p.y - .98, p.z + .40), (p.x - .01, p.y, p.z + .055))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
