"""Jangan Berhenti Nari Part 1. Set, tokoh, dan fungsi tari di dasar.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))) if 'dasar_jbn' not in sys.modules else None
import importlib.util as _iu
if 'dasar_jbn' not in sys.modules: _s = _iu.spec_from_file_location('dasar_jbn', os.path.dirname(os.path.abspath(__file__)) + '/dasar.py'); _m = _iu.module_from_spec(_s); sys.modules['dasar_jbn'] = _m; _s.loader.exec_module(_m)
from dasar_jbn import *; import dasar_jbn as DS
_J4 = DS._muat('jd4_s', 'jd4'); Teplok, bawa_teplok = _J4.Teplok, _J4.bawa_teplok; Selimut_ = DS.JD.Selimut_
muat(DJ); DUR = rencana('jbn1'); _W0 = W
def W(s, k, d=1.0): return _W0(s, k.lower().replace('-', ''), d)
_isi0 = isi
def isi(p, tgt, k, w=BR, sz=.7): return _isi0(p, tgt, k * 1.35, w, sz)
def kam(c, t, d, a, tj, dorong=(0, 0, 0), g=.004): x, y = shake(t, g); e = ease(t / d); c.at((a[0] + x + dorong[0] * e, a[1] + dorong[1] * e, a[2] + y + dorong[2] * e), tj)
def telunjuk(n, p, dari=(.055, -.105, .050), k='r'): v = Vector(dari); return tgn(n, k, Vector(p) + v, -v, Vector((0, .15, -1)), siku=arah(n, (-.8 if k == 'r' else .8, .5, -.2)), gaya='tunjuk')
def lipat_kaki(n, t, x, y, rz, z=0): sikap(n, 'duduk lantai', t, di=(x, y), rz=rz); n.r.location.z += z; upd()
def juntai(n, t, a=.15): n.sl and n.sl.ikut(t, {}); n.rambut(t, a)
def pulas(n, t, a=.4): lepas(n)
def siluet_ratih(gelap=.9):
    """Ratih hanya sebagai bayangan: hitam, selendang tetap merah tua."""
    r = ratih(rambut=.5); m = mat('siluet_r', (.0030, .0035, .0040), 1)
    for o in list(r.o.values()) + [h['ob'] for h in r.hr] + [c for _, e in r.nempel for c in ([e] + list(e.children_recursive)) if c.type == 'MESH']:
        if o is not r.sl.simpul and o not in r.sl.simpul.children_recursive: [o.data.materials.__setitem__(i, m) for i in range(len(o.data.materials))]
    return r
def bayangan(n):
    """Tokoh tidak terlihat kamera, hanya bayangannya yang jatuh."""
    L = [o for o in list(n.o.values()) + [h['ob'] for h in n.hr] + ([n.sl.lilit] + [k.o for k in n.sl.k.values()] if n.sl else [])] + [c for _, e in n.nempel for c in ([e] + list(e.children_recursive)) if c.type != 'EMPTY']
    for o in L: o.visible_camera = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False
    return n
def keringat(n):
    am = mat('keringat', (.62, .64, .62), .04, coat=1); H = n.m; g = random.Random(6); e = empty('keringat'); s = H['hS']
    L = [(-.045, .052), (.030, .060), (.052, .040), (-.018, .068), (-.058, .012), (.060, .002), (-.050, -.020), (.047, -.030), (.010, .050), (-.034, .036)]
    v = np.empty(len(n.o['kulit'].data.vertices) * 3, np.float32); n.o['kulit'].data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); v = v[v[:, 1] < H['cy']]
    for x, z in L: q = v[np.argmin((v[:, 0] - x * s) ** 2 + (v[:, 2] - H['ez'] - z * s) ** 2 + .15 * (v[:, 1] - H['cy'] + H['b']) ** 2)]; ball((q[0], q[1] - .0004, q[2]), (.0020, .0018, .0020 + g.uniform(0, .0045)), am, e, 3)
    pasang(n, 'head', e); p = next(q for q in n.o['kulit'].data.materials[0].node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); p.inputs['Roughness'].default_value = .30; p.inputs['Coat Weight'].default_value = .35; return e
LT = (0, 3.95)      # tempat menari
def tari_lastri(n, t, x=LT[0], y=LT[1], rz=0, **k): return nari(n, t, x, y, rz, **k)
# ---------- s01 gamelan berbunyi sendiri
def s01a():
    S = Sanggar(); isi((-2.4, 5.0, 1.7), (-1.45, 6.7, .5), 11, KG, .4); isi((-.2, 7.8, 1.5), (-1.5, 6.7, .5), 8, BH, .5); c = Cam(52)
    def u(t, d): S.G.main(max(.02, t - .35) + .16, .86, kuat=ease(t / .7) * 1.25); kam(c, t, d, (-2.25, 5.55, 1.02), (-1.42, 6.70, .50), (.10, .07, -.05), .003)
    return u
def s01b():
    S = Sanggar(); m = lastri(); isi((-1.2, .4, 2.5), (0, 4, 1.0), 40, KG, 1.2); c = Cam(27)
    def u(t, d): S.G.main(t, .86); tari_lastri(m, t + .6); selesai(m, t); m.ekspresi(kedip=1); kam(c, t, d, (.35, -.95, 1.55), (.05, 4.3, 1.18), (-.06, .35, -.03))
    return u
# ---------- s02 pesan
def _ambang(pintu=88): S = Sanggar(pintu=pintu, tanpa=('depan',)); return S
def s02a():
    S = _ambang(); S.G.diam(); m = lastri((-3.72, 3.55, 0), pi / 2); tp = Teplok(kuat=.15); isi((-2.6, 2.4, 2.1), (-3.7, 3.5, 1.3), 9, BH, .5); c = Cam(44)
    def u(t, d): siap(m, t * .5, -3.72, 3.55, pi / 2 - .35); bawa_teplok(m, tp, t, 'l', .27, .16, .02); m.kepala(z=-6, x=-6 + 5 * ease((t - .5) / .6)); m.ekspresi(marah=.18, kedip=kd(t, 3)); m.rambut(t, 0); kam(c, t, d, (-2.05, 2.55, 1.52), (-3.55, 3.48, 1.20), (-.10, .06, 0))
    return u
def s02b():
    S = _ambang(); S.G.diam(); m = lastri((-3.72, 3.55, 0), pi / 2); n = ayu((-2.72, 3.1, 0), -pi / 2); tp = Teplok(kuat=.55); isi((-3.3, 2.5, 1.7), (-2.7, 3.1, 1.4), 6, KG, .4); c = Cam(50)
    def u(t, d): siap(m, t * .5, -3.72, 3.55, pi / 2 - .35); bawa_teplok(m, tp, t, 'l', .27, .16, .02); m.rambut(t, 0); siap(n, t * .4, -2.72, 3.05, -pi / 2 - .2); tatap(n, (-3.72, 3.55, 1.38), 1); q = ease((t - .9) / .5); n.kepala(z=-6 - 4 * q, x=8 + 5 * sin(q * pi)); n.ekspresi(takut=.22, kedip=kd(t)); juntai(n, t, 0); h = kepala_(n, 0); kam(c, t, d, (h.x - .95, h.y - 1.0, h.z + .02), tuple(h - UP * .05), (.05, .08, 0))
    return u
# ---------- s03-s04 longsor
def s03a():
    J = Jalan_(); isi((3.2, 3.6, 3.0), (0, 8, .8), 40, KG, 1.2); c = Cam(25)
    def u(t, d): J.angin(t, .8); J.m and J.m.e.location.__setattr__('y', 2.2 - .7 * (1 - ease(t / 1.1))); kam(c, t, d, (2.55, -4.0, 2.15), (.1, 6.2, 1.05), (-.10, .35, -.05), .006)
    return u
def s03b():
    J = Jalan_(); J.m.e.location.y = .6; A = [dinda((-.62, 4.35, 0), pi, False), ayu((.02, 4.2, 0), pi, False), bagas((.72, 4.45, 0), pi)]; isi((-2.4, 6.4, 2.4), (0, 4.4, 1.2), 24, BH, .9); isi((1.8, 6.9, 1.2), (0, 4.4, 1.2), 10, KG, .6); c = Cam(33)
    def u(t, d):
        J.angin(t, .8)
        for i, (n, x, y, r) in enumerate(zip(A, (-.62, .02, .72), (4.35, 4.2, 4.45), (.12, .0, -.10))): siap(n, t * .5 + i, x, y, pi + r); n.kepala(x=-7 * ease((t - .2 * i) / .8), z=(8, 0, -8)[i] * sin(t)); n.ekspresi(kaget=.22, takut=.15, kedip=kd(t, i)); juntai(n, t, .5)
        b = A[2]; q = ease((t - .5) / .7); h = kepala_(b, .10); w = titik(b, 'upperarm_r', False); tgn(b, 'r', (w + Vector((.25, .16, -.32))).lerp(h + Vector((.115, .06, .075)), q), Vector((-.75, .0, .65)), Vector((-.5, -.5, -.6)), siku=(1, -.2, -.1)); b.rambut(t, .3); kam(c, t, d, (.62, 7.35, 1.62), (.05, 4.3, 1.28), (-.10, -.12, 0), .006)
    return u
def s04a():
    H = Depan(); n = ayu((.42, -.6, 0), pi, False); isi((1.6, -1.4, 2.4), (.4, -.6, 1.3), 10, BH, .7); c = Cam(30)
    def u(t, d): H.angin(t, .7); siap(n, t * .5, .42, -.6 + .25 * ease(t / d), pi - .05); n.kepala(z=-4 + 6 * sin(t), x=-3); juntai(n, t, .6); kam(c, t, d, (.98, -2.35, 1.74), (-.10, 6.5, 1.75), (-.05, .20, 0), .006)
    return u
def s04b():
    H = Depan(lampu=1.25); A = [ayu((.35, 3.0, 0), pi, False), dinda((-.35, 2.8, 0), pi, False), bagas((.95, 2.5, 0), pi)]; isi((0, 1.0, 3.0), (0, 3, .8), 18, BH, 1.0); c = Cam(30); T = max(3.0, DUR('s04b') + .3)
    def u(t, d): H.angin(t, .7); [(jalan(n, 'walk-relaxed', (x, y), (x * .9, y + 1.7), t, detik=T, mulai=.3 * i), juntai(n, t, .4)) for i, (n, x, y) in enumerate(zip(A, (.35, -.38, 1.02), (2.9, 2.6, 2.3)))]; kam(c, t, d, (-1.6, -2.2, 1.55), (.15, 8.6, 1.95), (.10, .35, .02), .006)
    return u
# ---------- s05 pintu
def _pintu5(buka=26):
    H = Depan(buka=buka); m = lastri((.10, 9.55, .32), 0); isi((-1.1, 7.2, 2.4), (0, 9.3, 1.5), 13, KG, .6); isi((.10, 10.1, 1.9), (.05, 9.4, 1.5), 7, KG, .4); return H, m
def s05a():
    H, m = _pintu5(34); n = ayu((.28, 8.15, .32), pi, False); e = dinda((-.42, 8.05, .32), pi, False); isi((1.8, 6.2, 2.4), (0, 8.1, 1.3), 10, BH, .8); c = Cam(34)
    def u(t, d): q = ease((t - .15) / .8); H.p.buka(8 + 30 * q); siap(m, t * .5, .02, 9.60, .05); m.kepala(z=4, x=-4); m.ekspresi(marah=.15, kedip=kd(t, 2)); m.rambut(t, 0); siap(n, t * .4, .34, 8.15, pi - .15); juntai(n, t, .2); siap(e, t * .4 + 1, -.44, 8.02, pi + .1); e.kepala(x=8); [tgn(e, k, titik(e, 'upperarm_' + o, False) + Vector((0, .16, -.16)), arah(e, (-g * .5, .1, .8)), arah(e, (0, 1, .1)), siku=arah(e, (g * .7, -.3, -.8))) for k, o, g in (('l', 'r', 1), ('r', 'l', -1))]; e.ekspresi(takut=.3); juntai(e, t + .15 * sin(t * 30), .2); kam(c, t, d, (1.35, 5.9, 1.95), (-.02, 9.0, 1.50), (-.06, .15, 0))
    return u
def s05b():
    H, m = _pintu5(44); muka(m, 7, (.55, -.8, .15), KG, .35); muka(m, 5, (-.7, -.5, .2), BH, .4); c = Cam(54)
    def u(t, d): siap(m, t * .5, -.02, 9.42, .12); m.kepala(z=10 * sin(t * 3.6) * ease(t / .3), x=-3); ucap_tokoh(m, 'MBAH LASTRI', 's05b', t, marah=.18); m.rambut(t, 0); h = kepala_(m, 0); kam(c, t, d, (h.x + .52, h.y - 1.30, h.z + .05), tuple(h - UP * .05), (-.04, .08, 0), .003)
    return u
def s05c():
    H, m = _pintu5(80); n = ayu((.42, 8.05, .32), pi, False); e = dinda((-.45, 8.0, .32), pi, False); isi((.3, 9.2, 1.9), (0, 8.0, 1.5), 9, KG, .4); isi((-1.8, 7.2, 2.2), (0, 8.0, 1.4), 9, BH, .6); c = Cam(36)
    def u(t, d):
        siap(m, t * .5, .02, 9.50, .25); m.kepala(z=8 * sin(t * 3.4), x=-3); ucap_tokoh(m, 'MBAH LASTRI', 's05c', t, marah=.18); m.rambut(t, 0)
        for n_, x, y, r in ((n, .46, 8.05, -.25), (e, -.16, 7.95, .0)): siap(n_, t * .4 + x, x, y, pi + r); tatap(n_, (-.02, 9.42, 1.70), 1); n_.ekspresi(sedih=.35, takut=.2, kedip=kd(t, 2 + x))
        [tgn(e, k, titik(e, 'upperarm_' + o, False) + Vector((0, .16, -.16)), arah(e, (-g * .5, .1, .8)), arah(e, (0, 1, .1)), siku=arah(e, (g * .7, -.3, -.8))) for k, o, g in (('l', 'r', 1), ('r', 'l', -1))]; juntai(n, t, .2); juntai(e, t, .2); kam(c, t, d, (.98, 10.35, 1.90), (.02, 8.2, 1.46), (-.04, -.06, 0), .003)
    return u
# ---------- s06 kamar
XD6 = (-1.02, 2.05)
def s06a():
    K = KamarT(); e = dinda((*XD6, 0), 0, False); lipat_kaki(e, 0, -1.02, 2.15, .15, .17); S6 = Selimut_([e], -1.48, -.56, 1.50, 2.45, .166, (.17, .06, .05), (.30, .22, .13), atas=.52); b = bagas((.55, 1.15, 0), pi / 2); isi((.1, .9, 1.9), (-1, 2.1, .7), 8, KG, .5); c = Cam(26)
    def u(t, d): K.api(t); lipat_kaki(e, t * .4, -1.02, 2.15, .15, .17); e.kepala(x=6 + 1.2 * sin(t * 24), z=8); e.ekspresi(takut=.3, sedih=.2, kedip=kd(t)); [tgn(e, k, titik(e, 'upperarm_' + o, False) + arah(e, (0, -.15, -.15)), arah(e, (-g * .5, -.1, .8)), arah(e, (0, 1, .1)), siku=arah(e, (g * .7, -.3, -.8))) for k, o, g in (('l', 'r', 1), ('r', 'l', -1))]; e.rambut(t, 0); jalan(b, 'walk-relaxed', (1.35, .95), (.62, 1.35), t, detik=1.6); b.rambut(t, .1); kam(c, t, d, (.62, -1.05, 1.62), (-.22, 2.4, .74), (-.08, .16, -.02))
    return u
def s06b():
    K = KamarT(); b = bagas((.40, 1.55, 0), pi); ts = PR.tas(warna=(.05, .09, .07), ukuran=1.0); isi((1.2, .7, 1.9), (.4, 1.8, .8), 8, KG, .5); c = Cam(32)
    def u(t, d):
        K.api(t); q = ease((t - .3) / 1.0); siap(b, t * .4, .34, 1.42, pi - .5); [b.putar(s_, a * q) for s_, a in (('spine_01', 26), ('spine_02', 28), ('spine_03', 18))]; b.kepala(x=16 * q); P_ = Vector((.50, 1.78, .165 + .56 * (1 - q))); ts.e.location = P_; ts.e.rotation_euler.z = pi - .4; [tgn(b, k, P_ + Vector((g * .12, -.03, .33)), (0, .8, -.4), (g * -1, 0, 0), siku=(g * .8, -.3, -.3), gaya='genggam_gagang') for k, g in (('r', 1), ('l', -1))]; b.rambut(t, .05); kam(c, t, d, (-1.45, .35, 1.30), (.36, 1.62, .72), (.06, .14, -.02))
    return u
# ---------- s07-s10 gamelan, gong, kaki
def s07a():
    S = Sanggar(tanpa=('depan', 'plafon')); S.G.diam(); isi((-.4, 4.4, 3.0), (-.4, 7.0, .3), 46, KG, 1.4); c = Cam(30)
    def u(t, d): S.G.goyang(t, .5); kam(c, t, d, (-1.5, 4.35, 3.55), (-.75, 6.95, .28), (.75, .12, -.12))
    return u
def s07b():
    S = Sanggar(); S.G.diam(); S.G.P[1][0].location.x -= 3; n = ayu((-1.55, 6.05, 0), pi); isi((-2.2, 5.9, 1.3), (-1.4, 6.7, .5), 5, KG, .35); isi((-.6, 7.6, 1.3), (-1.4, 6.7, .5), 6, BH, .4); c = Cam(56)
    def u(t, d): q = ease((t - .2) / max(1.0, d - .6)); siap(n, t * .3, -1.66, 6.03, pi); [n.putar(s_, a) for s_, a in (('spine_01', 24), ('spine_02', 24), ('spine_03', 16))]; n.kepala(x=18); x = -1.62 + .28 * q; tgn(n, 'r', Vector((x + .03, 6.615, .575)), (-.15, .95, -.30), (0, -.25, -1), siku=(.8, -.4, .2)); n.jari('r', 4, 6); juntai(n, t, 0); kam(c, t, d, (-2.10, 6.12, .98), (-1.42, 6.70, .50), (.12, .03, -.03), .002)
    return u
def s08a():
    S = Sanggar(); S.G.diam(); isi((1.0, 4.6, 2.3), (2.4, 7.1, 1.2), 26, KG, .8); isi((3.7, 6.0, 2.4), (2.45, 7.1, 1.2), 14, BH, .6); c = Cam(27)
    def u(t, d): S.G.goyang(t, 1.0); kam(c, t, d, (3.30, 3.45, 1.45), (2.45, 7.15, 1.10), (-.12, .30, 0))
    return u
def s08b():
    S = Sanggar(); S.G.diam(); isi((1.4, 5.9, 2.0), (2.4, 7.1, 1.5), 9, KG, .4); isi((3.5, 7.8, 2.0), (2.45, 7.1, 1.4), 10, BH, .5); c = Cam(48)
    def u(t, d): S.G.goyang(t + .5, 1.5); kam(c, t, d, (1.72, 5.35, 1.34), (2.45, 7.15, 1.52), (.06, .10, .04), .003)
    return u
L9, A9 = (.75, 4.25), (1.35, 5.45)
def kain_lipat(p=(0, 0, 0), warna=(.16, .085, .045)):
    e = empty('kainl', p); K = Rakit(e); m = bahan('kain', (.105, .018, .024)); m2 = bahan('kain', (.17, .11, .055)); [K.i(m if i % 2 == 0 else m2, (.004 * (-1) ** i, -.005 * i, .010 + .017 * i), (.29 - .010 * i, .21 - .006 * i, .022), .95, .45, 34) for i in range(4)]; [o.__setitem__('tempel', 1) for o in K.jadi('kainl')]; return e
def tangan_lipat(m, e, p, q):
    """Dua tangan di kain terlipat; q 0..1 = lipatan atas diangkat tangan kanan."""
    e.location = p; tgn(m, 'l', Vector(p) + arah(m, (.13, .02, -.006)), arah(m, (-.85, -.35, 0)), UP, siku=arah(m, (.8, .4, -.6))); a = q * pi * .85; o = arah(m, (-.13 + .22 * q, -.02, .070 + .10 * sin(a))); tgn(m, 'r', Vector(p) + o, arah(m, (.75, -.55, -.10)), -UP, siku=arah(m, (-.8, .4, -.4))); m.jari('r', 16, 18)
def s09a():
    S = Sanggar(); S.G.diam(); m = lastri((*L9, 0), pi); n = ayu((*A9, 0), 0); e = kain_lipat(); r = yaw((*A9, 0), (*L9, 0)); muka(n, 5, (-.3, -.8, .2), KG); isi((2.5, 4.3, 2.2), (1.4, 5.6, 1.3), 13, KG, .7); c = Cam(40)
    def u(t, d): S.G.goyang(t); siap(m, t * .4, *L9, pi + .1); m.kepala(x=16); tangan_lipat(m, e, (.75, 4.52, .98), .5 + .5 * sin(t * 2.6)); m.rambut(t, 0); siap(n, t * .4, *A9, r); tatap(n, (.75, 4.25, 1.35), 1); ucap(n, 's09a', t, kaget=.1); b = titik(n, 'upperarm_l', False); q = ease((t - .1) / .5); tgn(n, 'l', b + Vector((.12 + .26 * q, .10 + .28 * q, -.30 + .24 * q)), (.72, .68, .05), (-.1, -.2, -1), siku=(.6, -.3, -.8), gaya='tunjuk'); juntai(n, t, .05); kam(c, t, d, (1.02, 2.85, 1.58), (1.12, 5.4, 1.18), (.05, .08, 0))
    return u
def s09b():
    S = Sanggar(); S.G.diam(); m = lastri((*L9, 0), pi); e = kain_lipat(); isi((.1, 5.0, 1.7), (.75, 4.5, 1.0), 5, KG, .4); isi((1.6, 4.9, 1.6), (.75, 4.5, 1.0), 5, BH, .4); c = Cam(56); a = max(.7, W('s09b', 'pura-pura', .6))
    def u(t, d): siap(m, t * .3, *L9, pi); m.kepala(x=18); q = t if t < a else a if t < a + 1.0 else t - 1.0; tangan_lipat(m, e, (.75, 4.52, .98), .5 + .5 * sin(q * 2.8)); m.rambut(t, 0); kam(c, t, d, (.26, 5.36, 1.38), (.75, 4.50, 1.0), (.05, -.05, 0), .003)
    return u
def s10a():
    S = Sanggar(); S.G.diam(); m = lastri((.2, 3.0, 0), pi); isi((-1.2, 2.0, 2.2), (.1, 4.2, .8), 22, KG, .9); c = Cam(36); T = max(2.6, DUR('s10a') + .3)
    def u(t, d): jalan(m, 'walk-female', (.35, 3.0), (-.10, 4.7), t, detik=T); m.kepala(x=8); m.rambut(t, .1); y = m.r.location.y; x, z = shake(t, .005); c.at((-.45 + x, y - 2.7, .95 + z), (.10, y + .2, .68))
    return u
def s10b():
    S = Sanggar(); S.G.diam(); m = lastri((.2, 3.4, 0), pi); isi((-.6, 2.6, .8), (.1, 4.0, .08), 8, KG, .4); isi((.9, 3.0, 1.0), (.1, 4.0, .08), 5, BH, .4); c = Cam(50); T = max(3.0, DUR('s10b') + .4)
    def u(t, d): jalan(m, 'walk-female', (.12, 3.35), (.06, 4.55), t, detik=T); m.rambut(t, 0); y = m.r.location.y; x, z = shake(t, .003); c.at((-.28 + x, y - 1.38, .20 + z), (.08, y - .02, .115))
    return u
# ---------- s11-s12 tengah malam
def rapat():
    """Dua kasur dirapatkan: Ayu di kanan (x .02), Dinda di kiri (x -.72)."""
    K = KamarT(tanpa=('depan', 'plafon')); return K
def _tidur(K, a, e, t):
    sikap(a, 'tidur', t * .3, kasur=K.k2, geser=-.06); sikap(e, 'tidur', t * .3, kasur=K.k1, miring=0); upd()
def s11a():
    K = KamarT(tanpa=('depan', 'plafon')); K.k1.e.location.x = -.52; K.k2.e.location.x = .44; upd(); a, e = ayu((0, 0, 0), 0, False), dinda((0, 0, 0), 0, False); _tidur(K, a, e, 0); [Selimut_([n], x - .44, x + .44, 1.45, 2.72, .15, w, w2) for n, x, w, w2 in ((a, .44, (.06, .08, .14), (.18, .20, .22)), (e, -.52, (.17, .06, .05), (.30, .22, .13)))]; isi((-.9, 1.2, 2.3), (0, 2.6, .2), 12, KG, .8); isi((1.1, 3.4, 2.0), (.2, 2.7, .3), 9, BH, .6); c = Cam(36)
    def u(t, d): K.api(t); _tidur(K, a, e, t); q = ease((t - .5) / .35); a.kepala(x=0, z=-14 * ease((t - 1.3) / .8)); a.ekspresi(kedip=1 - q, kaget=.15 * q); lirik(a, .0012 * ease((t - 1.0) / .5), 0); e.kepala(z=10); e.ekspresi(kedip=1); a.rambut(t, 0); e.rambut(t, 0); kam(c, t, d, (.10, 2.10, 2.62), (.02, 2.55, .15), (.03, .10, -.22), .003)
    return u
def s11b():
    K = KamarT(tanpa=('depan', 'plafon')); K.k1.e.location.x = -.52; K.k2.e.location.x = .44; upd(); a, e = ayu((0, 0, 0), 0, False), dinda((0, 0, 0), 0, False); _tidur(K, a, e, 0); [Selimut_([n], x - .44, x + .44, 1.45, 2.72, .15, w, w2) for n, x, w, w2 in ((a, .44, (.06, .08, .14), (.18, .20, .22)), (e, -.52, (.17, .06, .05), (.30, .22, .13)))]; isi((1.0, 2.2, 1.0), (.4, 3.0, .35), 3.5, KG, .35); isi((-.4, 3.3, 1.3), (.4, 3.0, .35), 3, BH, .4); c = Cam(52)
    def u(t, d): K.api(t); _tidur(K, a, e, t); q = ease((t - .35) / .6); a.kepala(z=-34 * q - 6, x=-3); lirik(a, -.0014 * q, 0); a.ekspresi(kaget=.22, takut=.25, kedip=1 if .15 < t < .30 or 1.8 < t < 1.92 else 0); a.rambut(t, 0); e.kepala(z=10); e.ekspresi(kedip=1); e.rambut(t, 0); h = kepala_(a, 0); kam(c, t, d, (h.x + .62, h.y - .78, h.z + .72), tuple(h + UP * .04), (-.03, .06, -.05), .003)
    return u
def s12a():
    K = KamarT(); b = bagas((.05, 1.45, 0), 0); n = ayu((-.75, 1.75, 0), 0, False); isi((-1.0, .7, 1.4), (0, 1.5, .8), 6, KG, .5); isi((1.3, .9, 1.7), (.05, 1.5, .9), 5, BH, .5); c = Cam(42); r = -.95
    def u(t, d): K.api(t); lipat_kaki(b, t * .4, .22, 1.62, r); b.kepala(z=0, x=-4); tatap(b, (-.80, 1.55, 1.0), .8); ucap_tokoh(b, 'BAGAS', 's12a', t, kaget=.2, takut=.15); b.rambut(t, 0); sikap(n, 'berlutut', t, di=(-.82, 1.20), rz=yaw((-.82, 1.20, 0), (.22, 1.62, 0))); tatap(n, (.22, 1.62, .85), .8); juntai(n, t, 0); kam(c, t, d, (-1.12, -.30, 1.16), (.02, 1.62, .72), (.05, .08, 0), .003)
    return u
# pintu kamar dilihat dari sanggar: dinding x = -4, lubang y 3.16..4.04
def _intip(S, A, t, q=1.0, extra=(0, 0, 0)):
    b, a, e = A; G = ((b, -4.62, 3.92, .0, 4), (a, -4.38, 3.66, .16, -2), (e, -4.08, 3.42, .20, -6))
    for i, (n, x, y, tr, ro) in enumerate(G):
        siap(n, t * .4 + i, x, y, pi / 2); w = (.0, .72, 1.0)[i]; [n.putar(s_, v * w) for s_, v in (('spine_01', 15), ('spine_02', 14), ('spine_03', 8))]; tapak_ = 0
        if i: W_ = PO._baca_W(n); PO._kaki_W(n, W_, -34 * w, 34 * w, 4); PO._tulis_W(n, W_); PO.tapak(n); upd()
        n.kepala(x=-26 * w, z=ro * .8, y=ro * 1.2)
        if i: [tgn(n, k, titik(n, 'calf_' + k, False).lerp(titik(n, 'thigh_' + k, False), .45) + arah(n, (0, -.095, .02)), arah(n, (-.3 * g, -.5, -.85)), arah(n, (0, 1, -.35)), siku=arah(n, (.7 * g, .5, .1))) for k, g in (('l', 1), ('r', -1))]
def s12b():
    S = Sanggar(pintu=62, isian=.8); S.G.main(0); A = [bagas(), ayu(), dinda()]; isi((-2.5, 3.3, 1.9), (-4.4, 3.75, 1.4), 13, KG, .5); c = Cam(40)
    def u(t, d):
        q = ease((t - .1) / .7); _intip(S, A, t)
        for i, n in enumerate(A): tatap(n, (-.4, 5.6, .9), .9 * ease((t - .1 * i) / .6)); n.r.location.x -= .22 * (1 - ease((t - .12 * i) / .6)); n.ekspresi(takut=.35, kaget=.25, kedip=kd(t, i * 2)); juntai(n, t, 0)
        kam(c, t, d, (-2.20, 2.55, 1.32), (-4.05, 3.62, 1.16), (-.10, .06, 0), .003)
    return u
def s13a():
    S = Sanggar(); isi((-.4, 4.4, 2.6), (-.6, 7.0, .4), 26, KG, 1.2); c = Cam(27)
    def u(t, d): S.G.main(t, .60); kam(c, t, d, (-.55, 3.35, 1.50), (-.60, 7.0, .66), (.20, .30, -.04))
    return u
def s13b():
    S = Sanggar(); isi((-.9, 5.4, 1.6), (-.1, 6.9, .5), 11, KG, .5); isi((.9, 7.7, 1.6), (-.1, 6.9, .5), 9, BH, .5); c = Cam(44)
    def u(t, d): S.G.main(t + 1.3, .60, kuat=1.15); kam(c, t, d, (.75, 5.62, 1.10), (-.12, 6.90, .52), (-.12, .06, -.04), .003)
    return u
# ---------- s14-s17 dua bayangan
def s14a():
    S = Sanggar(); m = lastri(); isi((-1.2, 2.0, 2.2), (0, 3.9, 1.1), 17, KG, .8); c = Cam(36)
    def u(t, d): S.G.main(t, .60); tari_lastri(m, t + 1.2); m.ekspresi(kedip=1); selesai(m, t); kam(c, t, d, (-1.05, 1.25, 1.30), (.02, 3.95, .92), (.10, .12, 0))
    return u
def s14b():
    S = Sanggar(); m = lastri(); keringat(m); isi((.9, 2.9, 1.8), (0, 3.9, 1.35), 6, KG, .35); isi((-1.1, 3.4, 1.7), (0, 3.9, 1.35), 5, BH, .4); c = Cam(56)
    def u(t, d): S.G.main(t, .60); tari_lastri(m, t + .4, rz=.15); m.ekspresi(kedip=1, sedih=.12); selesai(m, t, 0); h = kepala_(m, .01); a, b = shake(t, .004); e = ease(t / d); c.at((.62 + a, h.y - 1.25 + .06 * e, 1.42 + b), (.35 * 0 + h.x * .8, h.y, h.z - .05))
    return u
def s15a():
    S = Sanggar(); m = lastri(); isi((-.8, 2.8, 1.0), (0, 3.9, .1), 8, KG, .4); isi((1.2, 3.4, .9), (0, 3.9, .1), 6, BH, .4); c = Cam(44)
    def u(t, d): S.G.main(t, .60); tari_lastri(m, t + 2.0, geser=.13, tempo=1.1); selesai(m, t); kam(c, t, d, (-.42, 2.55, .22), (.02, 3.92, .16), (.06, .05, 0), .003)
    return u
def s15b():
    S = Sanggar(pintu=62, isian=.8); A = [bagas(), ayu(), dinda()]; isi((-2.6, 3.0, 1.7), (-4.1, 3.6, 1.2), 6, KG, .4); c = Cam(54)
    def u(t, d):
        _intip(S, A, t + 2); a = A[1]; [tatap(n, (-.2, 4.2, 1.0), .9) for n in A]; q = ease((t - .5) / .3) - 2 * ease((t - 1.5) / .4) + 1.2 * ease((t - 2.6) / .4); a.kepala(z=10 + 12 * q, x=-14); lirik(a, .0018 * q, .0006); a.ekspresi(takut=.40, kaget=.25, kedip=0); [n.ekspresi(takut=.3, kedip=kd(t, 3)) for n in A if n is not a]; [juntai(n, t, 0) for n in A]; h = kepala_(a, 0); kam(c, t, d, (h.x + 1.35, h.y - .85, h.z + .06), tuple(h), (-.10, .06, 0), .003)
    return u
def s16a():
    S = Sanggar(pintu=62, isian=.8); A = [bagas(), ayu(), dinda()]; isi((-2.7, 2.9, 1.5), (-3.9, 3.4, 1.0), 6, KG, .4); c = Cam(50)
    def u(t, d):
        _intip(S, A, t); e = A[2]; [tatap(n, (-.6, 4.3, .1), .8) for n in A]; q = ease((t - .15) / .5); p = Vector((-3.92, 3.30, 1.02)).lerp(Vector((-3.60, 3.42, .92)), q); tgn(e, 'r', p, (.9, .15, -.42), (0, -.2, -1), siku=(-.3, -.8, -.7), gaya='tunjuk'); [n.ekspresi(takut=.4, kaget=.35, kedip=0) for n in A]; [juntai(n, t, 0) for n in A]; kam(c, t, d, (-2.45, 2.55, 1.25), (-3.82, 3.42, .96), (-.08, .05, 0), .003)
    return u
BY = (.95, 3.55)      # tempat penari yang hanya bayangannya terlihat
def _dua(sudut=(3.6, 1.0, 5.2), kuat=2900):
    """Lampu rendah dari depan kanan melempar dua bayangan panjang ke lantai kiri belakang."""
    S = Sanggar(tanpa=('depan', 'plafon'), lampu=.05, isian=.22, tiang=(0, 2, 3)); s = light('SPOT', sudut, kuat, KG, .05, target=(.2, 4.0, .4), angle=70, blend=.6, gl=False); return S
def s16b():
    S = _dua(); m = lastri(rambut=.5); r = bayangan(ratih(rambut=.5)); c = Cam(30)
    def u(t, d): S.G.main(t, .60); tari_lastri(m, t + .8, -.05, 3.9, .2); m.ekspresi(kedip=1); selesai(m, t); nari(r, t + .8, .85, 4.55, .2); selesai(r, t); kam(c, t, d, (-.10, 2.10, 4.10), (-.42, 4.72, .1), (-.06, .16, -.08), .003)
    return u
def s17a():
    S = _dua(); m = lastri(rambut=.5); r = bayangan(ratih(rambut=.6)); c = Cam(34)
    def u(t, d): S.G.main(t, .60); tari_lastri(m, t + 3.2, -.05, 3.9, .2); m.ekspresi(kedip=1); selesai(m, t); nari(r, t + 3.2, .85, 4.55, .2); selesai(r, t); kam(c, t, d, (-.55, 2.95, 3.10), (-.85, 4.95, .05), (-.10, .12, -.10), .003)
    return u
def s17b():
    S = _dua(); r = bayangan(ratih(rambut=.6)); c = Cam(38)
    def u(t, d): S.G.main(t, .60); nari(r, t + 1.75 * 1.55, .75, 4.35, -.95, putar=.15); selesai(r, t, pegang={'r': 1, 'l': .2}); kam(c, t, d, (-.02, 3.70, 2.75), (-.12, 5.12, .02), (-.05, .10, -.12), .003)
    return u
# ---------- s18-s21 harus nari
def s18a():
    S = Sanggar(pintu=62, isian=.9); A = [bagas(), ayu(), dinda()]; isi((-2.3, 2.7, 2.0), (-4.0, 3.6, 1.2), 9, KG, .5); c = Cam(38); a = max(.1, W('s18a', 'kesenggol', .4) - .1)
    def u(t, d):
        q = ease((t - a) / .9); S.p.buka(40 + 50 * q); _intip(S, A, t); n = A[1]; siap(n, t * .3, -3.98, 3.86, pi / 2 - .1); tatap(n, (-.2, 4.0, 1.2), .9); n.ekspresi(takut=.4 * q, kaget=.45 * q, kedip=0); w = ease((t - a - .1) / .4); b = titik(n, 'upperarm_l', False); tgn(n, 'l', b + Vector((.16 - .02 * w, .16 - .05 * w, -.10 + .06 * w)), (.3, .5, .8), (.2, -.9, .2), siku=(-.2, .5, -.9)); [tatap(m, (-.2, 4.0, 1.2), .9) for m in A if m is not n]; [m.ekspresi(takut=.4, kaget=.3 * q, kedip=kd(t, 4)) for m in A if m is not n]; [juntai(m, t, 0) for m in A]; kam(c, t, d, (-2.35, 2.72, 1.46), (-4.02, 3.62, 1.16), (-.06, .04, 0))
    return u
def s18b():
    S = Sanggar(); m = lastri(); n = ayu((-2.6, 2.1, 0), 0); isi((-1.4, 1.2, 2.3), (0, 3.9, 1.0), 26, KG, .9); c = Cam(28)
    def u(t, d): S.G.main(t, .60); tari_lastri(m, t + .3, .25, 4.3, pi - .15, putar=.6); selesai(m, t); m.ekspresi(kedip=1); kam(c, t, d, (-1.05, .45, 1.55), (.12, 4.5, 1.05), (.06, .30, 0))
    return u
def s19a():
    S = Sanggar(); m = lastri(); keringat(m); isi((-.9, 2.8, 1.8), (0, 3.9, 1.35), 6, KG, .35); isi((1.1, 3.3, 1.7), (0, 3.9, 1.35), 5, BH, .4); c = Cam(48)
    def u(t, d): S.G.main(t, .60); tari_lastri(m, t + 1.75 * 2 + .3, rz=-.35, putar=.6); ucap_tokoh(m, 'MBAH LASTRI', 's19a', t, kedip_=0) if 0 else ucap_tokoh(m, 'MBAH LASTRI', 's19a', t); _pejam(m); selesai(m, t, 0); h = kepala_(m, .0); a, b = shake(t, .003); c.at((h.x - .75 + a, h.y - 1.40 + .10 * ease(t / d), 1.40 + b), (h.x + .02, h.y, h.z - .12))
    return u
def s19b():
    S = Sanggar(); m = lastri(); isi((-.9, 2.8, 1.6), (0, 3.9, 1.1), 7, KG, .4); isi((1.2, 3.5, 1.5), (0, 3.9, 1.0), 6, BH, .4); c = Cam(44)
    def u(t, d): S.G.main(t, .60); tari_lastri(m, t + 1.75 * 3.1, rz=.25, putar=.6); ucap_tokoh(m, 'MBAH LASTRI', 's19b', t); _pejam(m); selesai(m, t, 0); kam(c, t, d, (.95, 2.35, 1.22), (-.02, 3.88, 1.10), (-.06, .05, 0), .003)
    return u
def _pejam(n): k = dict(getattr(n, 'muka', {})); k['kedip'] = 1; n.ekspresi(**k)
def s20a():
    S = Sanggar(isian=.8); m = lastri(); r = siluet_ratih(); isi((-1.1, 2.0, 2.1), (0, 3.8, 1.1), 13, KG, .7); isi((.2, 6.0, 1.9), (.35, 4.7, 1.1), 16, BH, .7); kn = Kain((.46, .012, .016), 'merah20', 44, 11); c = Cam(38); [setattr(o, 'hide_render', True) for o in list(r.o.values()) + [h['ob'] for h in r.hr] + [r.sl.lilit] + [k.o for k in r.sl.k.values()] + [q for _, e in r.nempel for q in e.children_recursive + [e] if q.type == 'MESH']]
    def u(t, d): S.G.main(t, .60); tari_lastri(m, t + .9, -.10, 3.7); m.ekspresi(kedip=1); selesai(m, t); q = ease((t - .15) / max(1.2, d - .5)); z = .35 + 1.15 * q; x = .46 + .04 * sin(t * 1.6); kn.set([Vector((x, 4.35, z)), Vector((x + .03, 4.37, z - .22)), Vector((x + .10 + .04 * sin(t * 1.4), 4.40, z * .45)), Vector((x + .20, 4.45, .03)), Vector((x + .55, 4.55, .012))], [(1, -.2, 0), (1, .1, 0), (.8, .5, 0), (.4, .9, 0)], .24, t, rapat=([0, .10, .4, 1], [.22, .6, 1, 1])); kam(c, t, d, (-.72, 1.55, 1.28), (.12, 4.0, .98), (.08, .10, 0))
    return u
def s20b():
    S = Sanggar(isian=.8); r = ratih(); m = lastri(); isi((.1, 3.4, 1.6), (.5, 4.5, 1.4), 1.8, KG, .3); isi((1.4, 5.0, 1.7), (.5, 4.5, 1.4), 3.5, BH, .4); c = Cam(56)
    def u(t, d):
        S.G.main(t, .60); nari(r, t + 1.75 * 1.85, 1.10, 4.72, 0, putar=0, geser=.02, tempo=.7, tangan='l'); b = Vector((.44 + .015 * sin(t * 1.8), 4.40, 1.36 + .05 * ease(t / d) + .012 * sin(t * 2.4))); tgn(r, 'r', b, (-.45, -.35, .80), (.35, -.60, -.55), siku=(-.7, .2, -.7)); DS.lentik(r, 'r', 1.0); r.hide = 0; wajah_ratih(r); selesai(r, t, pegang={'r': 1}); tari_lastri(m, t, -.55, 3.35); selesai(m, t); kam(c, t, d, (.10, 3.36, 1.46), (.50, 4.40, 1.34), (.02, .08, -.01), .002)
    return u
def s21a():
    S = Sanggar(isian=.8); m = lastri(); keringat(m); r = siluet_ratih(); isi((-1.1, 1.9, 2.1), (0, 3.6, 1.2), 18, KG, .7); isi((1.0, 6.6, 2.4), (.6, 5.0, 1.2), 34, BH, .9); c = Cam(36)
    def u(t, d): S.G.main(t, .60); tari_lastri(m, t + 1.75 * 2 + .2, -.25, 3.55, -.15, putar=.6); ucap_tokoh(m, 'MBAH LASTRI', 's21a', t, marah=.12); _pejam(m) if t < 1.0 else None; selesai(m, t); nari(r, t + 1.75, .55, 5.05, 0); selesai(r, t); kam(c, t, d, (-.92, 1.05, 1.38), (.08, 4.0, 1.12), (.08, .12, 0))
    return u
def s21b():
    S = Sanggar(isian=.8); m = lastri(); keringat(m); r = siluet_ratih(); isi((-.9, 2.4, 1.8), (-.2, 3.6, 1.35), 4.5, KG, .35); isi((1.0, 6.6, 2.4), (.6, 5.0, 1.2), 34, BH, .9); c = Cam(50)
    def u(t, d): S.G.main(t, .60); tari_lastri(m, t + 1.75 * 4.6, -.25, 3.55, -.25, putar=.5); ucap_tokoh(m, 'MBAH LASTRI', 's21b', t, marah=.15); q = 1 - ease((t - .05) / .25); k = dict(m.muka); k['kedip'] = q; k['kaget'] = .25 * (1 - q); m.ekspresi(**k); selesai(m, t, 0); nari(r, t + 1.75 * 3, .45, 5.05, 0); selesai(r, t); h = kepala_(m, 0); a, b = shake(t, .003); c.at((h.x - .70 + a, h.y - 1.32, 1.42 + b), (h.x + .10, h.y, h.z - .06))
    return u
def s21c():
    S = Sanggar(pintu=88, isian=.9); A = [bagas(), ayu(), dinda()]; m = lastri(); r = siluet_ratih(); isi((-1.6, 1.8, 2.2), (-3.3, 3.6, 1.1), 30, KG, .7); isi((1.4, 5.8, 2.2), (.0, 4.4, 1.2), 30, BH, .9); c = Cam(27)
    def u(t, d):
        S.G.main(t, .60); q = [ease((t - 1.2 - .25 * i) / .8) for i in range(3)]
        for i, (n, x, y) in enumerate(zip(A, (-3.30, -3.12, -3.05), (4.28, 3.60, 2.95))): nari(n, t + .3 * i, x, y, pi / 2 - .1, kuat=.8 * q[i] + .05, putar=.3 * q[i]) if 0 else siap(n, t * .3 + i, x, y, pi / 2 + (-.12, 0, .12)[i]); tatap(n, (-.3, 4.2, 1.3), .9); n.ekspresi(takut=.5, kaget=.4, kedip=0); juntai(n, t, .05)
        tari_lastri(m, t + .6, -.75, 3.55, -.3); m.ekspresi(kedip=1); selesai(m, t); nari(r, t + .6, .20, 4.55, -.5); selesai(r, t); kam(c, t, d, (1.95, 1.15, 1.72), (-1.98, 4.0, 1.02), (.12, .14, 0))
    return u
# ---------- sampul
def s90c():
    S = Sanggar(tanpa=('depan', 'plafon'), lampu=.05, isian=.30, tiang=(0, 2, 3)); s = light('SPOT', (2.6, .4, 4.6), 2300, KG, .05, target=(-.1, 4.2, .3), angle=66, blend=.6, gl=False); m = lastri(); r = bayangan(ratih()); c = Cam(38)
    def u(t, d): S.G.main(.3, .6); tari_lastri(m, 1.75 * .97, .12, 3.75, .05, putar=.3); m.ekspresi(kedip=1); selesai(m, 0); nari(r, 1.75 * 2.0, .92, 4.35, .35, putar=.2); selesai(r, 0, pegang={'r': 1}); c.at((.20, .75, 3.0), (.02, 4.55, .55))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
