"""Jangan Berhenti Nari Part 5 (tamat). Memakai jbn1-jbn4. Baru di sini: lubang gong di lantai, gong diseret dan dipukul, Ratih berhenti dan hilang (larut), kabin mobil (Kabin), spion."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); _B = os.path.dirname(_D)
import importlib.util as _iu
def _muat_(nm, f):
    if nm not in sys.modules: q = _iu.spec_from_file_location(nm, f); m = _iu.module_from_spec(q); sys.modules[nm] = m; q.loader.exec_module(m)
    return sys.modules[nm]
S1 = _muat_('jbn1_s', _B + '/jbn1/scenes.py'); from jbn1_s import *; S2 = _muat_('jbn2_s', _B + '/jbn2/scenes.py'); from jbn2_s import rombongan, menari, _bengkak; S3 = _muat_('jbn3_s', _B + '/jbn3/scenes.py'); from jbn3_s import airmata, tangan_kasur; S4 = _muat_('jbn4_s', _B + '/jbn4/scenes.py'); from jbn4_s import Gong, PemukulGong, pegang_pemukul, kembar, papan, papan_gelap, strip, PX, PY, LB, CC4, kosongkan; from dasar_jbn import *; import dasar_jbn as DS; isi = S1.isi; W = S1.W
muat(_D); DUR = rencana('jbn5')
GX, GY, GZ = 2.45, 7.15, 1.20      # tengah gong di rangkanya
def _tangan_seret(a, p, t):
    """Dua tangan memegang ujung kain di titik p, di depan pinggang."""
    for k, g in (('l', 1), ('r', -1)): tgn(a, k, p + arah(a, (g * .050, .02, .035 * g)), arah(a, (-g * .75, -.5, -.3)), arah(a, (-g * .1, .5, -.8)), siku=arah(a, (g * .9, .4, -.5))); a.jari(k, 60, 34)
    kosongkan(a)
def lubangi(S, x0=PX - .49, x1=PX + .49, y0=PY - .50, y1=PY + .50):
    """Lubang di lantai: papan dalam kotak ini dihilangkan, di bawahnya tanah."""
    e = bpy.data.meshes.new('pemotong'); e.from_pydata([(x, y, z) for z in (-.5, .3) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], [], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); c = bpy.data.objects.new('pemotong', e); bpy.context.scene.collection.objects.link(c); c.hide_render = True; c.hide_viewport = False; c['tempel'] = 1; c.display_type = 'WIRE'
    for o in [o for o in bpy.context.scene.objects if o.type == 'MESH' and 'lantai' in o.name]: q = o.modifiers.new('lubang', 'BOOLEAN'); q.object = c; q.operation = 'DIFFERENCE'; q.solver = 'EXACT'; q.use_self = True
    tn = mat('tanah_l', (.055, .036, .024), .95, color2=(.030, .020, .014), nscale=8, bump=.8, bscale=22); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; w, h = x1 - x0, y1 - y0; balok_([(cx, cy, -.33, w + .1, h + .1, .03), (x0 - .02, cy, -.17, .04, h + .1, .30), (x1 + .02, cy, -.17, .04, h + .1, .30), (cx, y0 - .02, -.17, w + .1, .04, .30), (cx, y1 + .02, -.17, w + .1, .04, .30)], tn, 'lubang')
class KainBungkus:
    """Kain batik berdebu di atas gong yang terbaring di (cx, cy, z). buka(q): kain tersingkap ke arah -Y."""
    def __init__(s, cx, cy, z, R=.50, N=46):
        s.c = (cx, cy, z); s.N = N; s.R = R; a = np.linspace(-1, 1, N); s.X, s.Y = [q * R for q in np.meshgrid(a, a, indexing='ij')]; s.o = mesh('kain_gong', np.stack([s.X, s.Y, s.X * 0], -1).reshape(-1, 3), [(i * N + j, (i + 1) * N + j, (i + 1) * N + j + 1, i * N + j + 1) for i in range(N - 1) for j in range(N - 1)], mat('batik_g', (.125, .075, .042), .92, color2=(.075, .045, .028), nscale=9, bump=.4, bscale=120)); s.o['tempel'] = 1; DS._sela(s.o, (.30, .22, .13), lambda n, v: n.m('MULTIPLY', n.m('LESS_THAN', n.m('FRACT', n.m('ADD', n.m('MULTIPLY', n.m('ADD', n.xyz(v)[0], n.xyz(v)[1]), 13), n.m('MULTIPLY', n.m('SINE', n.m('MULTIPLY', n.m('SUBTRACT', n.xyz(v)[0], n.xyz(v)[1]), 95)), .16))), .36), .75)); q = s.o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .004
    def bentuk(s, x, y): r = np.hypot(x, y); return np.where(r < .115, .125 - .02 * (r / .115) ** 2, np.where(r < .43, .045, .045 - .9 * (r - .43))) + .010 * np.sin(x * 26 + 3 * np.sin(y * 9)) * np.clip(r / .3, 0, 1)
    def buka(s, q, t=0):
        X, Y = s.X, s.Y; L = s.R - q * (s.R * 1.35); d = np.maximum(0, Y - L); r = .045; a = np.minimum(d / r, pi); lw = np.maximum(0, d - pi * r); y = np.where(d > 0, L + r * np.sin(a) - lw, Y); z = np.where(d > 0, r * (1 - np.cos(a)), 0); V = np.stack([X + .012 * np.sin(Y * 18 + t), y, np.maximum(s.bentuk(X, y), -.10) + z + .006 * np.sin(X * 34)], -1).reshape(-1, 3) + np.array(s.c); s.o.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); s.o.data.update(); return Vector((s.c[0], s.c[1] + (L - (2 * s.R - 0) * 0) - max(0, (s.R - L) - pi * r), s.c[2] + .15))
def tidurkan(g, x, y, z): g.e.rotation_euler = (-pi / 2, 0, 0); g.e.location = (x, y, z); upd()
# ---------- s01-s03
def _malam(**k): return Sanggar(isian=1.0, **k)
def s01a():
    S = _malam(); papan_gelap(S); a = ayu(); b, e, r = bagas(), dinda(), ratih(); isi((-.8, 1.0, 2.4), (.2, 4.2, 1.0), 34, KG, 1.1); isi((3.2, 1.8, 2.2), (1.6, 4.4, 1.0), 15, BH, .9); c = Cam(29)
    def u(t, d): S.G.main(t, CC4, 1.25); kembar(b, e, r, t + .6, 3.95, .78, -.55 * 0 - .55); b.r.location.x -= .55; e.r.location.x -= .55; upd(); kembar_x(b, e, t); nari(a, t + .4, jalur=lambda w: (1.30 + .22 * w, 4.05 + .22 * w, pi - .9), tempo=1.25, kuat=.8, putar=.3, langkah=.42); a.kepala(z=-14, x=6); a.ekspresi(takut=.45, kedip=kd(t)); selesai(a, t); [selesai(n, t) for n in (b, e, r)]; b.ekspresi(takut=.6); e.ekspresi(senyum=.35, sedih=.5); wajah_ratih(r); kam(c, t, d, (-.55, -.60, 1.75), (.42, 4.5, 1.0), (.10, .30, -.04))
    return u
def kembar_x(b, e, t): pass
def s01b():
    S = _malam(); papan_gelap(S); a = ayu(); isi((1.0, 3.2, 1.9), (2.2, 5.0, 1.0), 13, KG, .6); isi((3.7, 3.4, 1.9), (2.4, 5.2, 1.0), 9, BH, .5); c = Cam(36)
    def u(t, d): S.G.main(t, CC4, 1.25); nari(a, t + 1.0, jalur=lambda w: (1.95 + .16 * w, 4.30 + .14 * w, pi - .85), tempo=1.25, kuat=.8, putar=.25, langkah=.42); a.kepala(z=-6, x=16); selesai(a, t); kam(c, t, d, (.95, 2.05, 1.52), (2.38, 5.25, .86), (.06, .14, -.02))
    return u
def s02a():
    S = _malam(); a = ayu(); S1.keringat(a); isi((3.1, 3.2, 1.8), (2.4, 4.7, 1.35), 6, KG, .4); isi((1.5, 3.3, 1.7), (2.4, 4.7, 1.35), 6, BH, .4); c = Cam(54)
    def u(t, d): S.G.main(t, CC4, 1.25); nari(a, t + .7, 2.4, 4.75, -.10, tempo=1.25, kuat=.55, putar=.15); q = .45 + .55 * ease((t - .5) / .6); a.kepala(z=22 * q, x=2 + 14 * q, y=4 * sin(t * 2)); lirik(a, .0010 * q, -.0014 * q); a.ekspresi(takut=.5, sedih=.25, kedip=kd(t)); selesai(a, t); h = kepala_(a, 0); x, z = shake(t, .004); c.at((2.05 + x, h.y - 1.36, h.z - .02 + z), (h.x * .8 + .48, h.y, h.z - .06))
    return u
def s02b():
    S = _malam(); b, e = bagas(), dinda(); airmata(e); isi((-.5, 1.7, 2.0), (0, 3.8, 1.3), 16, KG, .7); isi((1.4, 2.2, 2.0), (0, 3.9, 1.3), 10, BH, .6); c = Cam(36)
    def u(t, d): S.G.main(t, CC4, 1.25); kembar(b, e, None, t + 1.7, 3.8, .50); b.ekspresi(takut=.75, sedih=.5, kedip=.1); e.ekspresi(takut=.4, sedih=.6, senyum=.4, kaget=.3, kedip=0); [selesai(n, t) for n in (b, e)]; kam(c, t, d, (.15, 1.25, 1.48), (0, 3.8, 1.20), (-.04, .14, 0))
    return u
def s02c():
    S = _malam(); a = ayu(); S1.keringat(a); r = ratih(); isi((1.2, 2.9, 1.8), (2.2, 4.4, 1.3), 8, KG, .4); isi((3.4, 2.9, 1.7), (2.2, 4.4, 1.3), 7, BH, .4); c = Cam(42)
    def u(t, d): S.G.main(t, CC4, 1.25); nari(a, t + 2.4, 2.25, 4.45, .10, tempo=1.25, kuat=.7, putar=.2); a.kepala(z=-6, x=8 - 6 * ease(t / .8)); a.ekspresi(takut=.45, marah=.18, kedip=kd(t)); selesai(a, t); nari(r, t + 1, -.20, 5.35, .2); wajah_ratih(r); selesai(r, t); kam(c, t, d, (2.75, 2.10, 1.48), (2.0, 4.6, 1.15), (-.04, .10, 0))
    return u
YP0, YP1 = PY - .49, PY + .49
def s03a():
    S = _malam(tanpa=('depan', 'plafon', 'kanan')); pg = papan_gelap(S); lubangi(S, strip(PX) - LB / 2 + .002, strip(PX) + LB / 2 - .002, YP0, YP1); a = ayu(); isi((1.6, 4.0, 1.9), (2.7, 5.2, 0), 9, KG, .5); isi((3.8, 4.2, 1.6), (2.7, 5.3, 0), 8, BH, .5); c = Cam(42); tk = W('s03a', 'kucongkel', .6) - .1
    def u(t, d):
        S.G.main(t, CC4, 1.25); q = ease((t - tk) / .55); s_ = ease((t - tk - .25) / 1.1); nari(a, .8 + .25 * t, 2.98, 4.88, pi - .30, tempo=1.25, kuat=.45, putar=.1, geser=.05); a.kepala(x=26, z=6)
        W_ = PO._baca_W(a); th = -20 * ease((t - tk + .35) / .3) * (1 - .55 * ease((t - tk - .3) / .6)); upd(); selesai(a, t); A_ = .30 * q + .06 * sin(t * 5) * s_ * 0; pg.rotation_euler = (A_, 0, 0); pg.location = (strip(PX) , PY + .0, -.0075 + .49 * sin(A_)); kam(c, t, d, (2.25, 4.18, 1.50), (2.76, 5.36, .06), (.03, .08, -.08), .004)
    return u
def s03b():
    S = _malam(tanpa=()); lubangi(S); g = Gong(.45); tidurkan(g, PX, PY, -.17); K_ = KainBungkus(PX, PY, -.085); [setattr(p_, 'rotation_euler', (0, 0, r_)) or setattr(p_, 'location', l_) for p_, r_, l_ in ((papan(0, 0, .98), .12, (2.02, 5.30, .012)), (papan(0, 0, .98, 0, 'papan_b'), -.05, (3.46, 5.62, .012)), (papan(0, 0, .98, 0, 'papan_c'), .10, (3.62, 5.58, .030)))]; a = ayu(); isi((1.7, 6.3, 1.8), (PX, 5.3, .2), 13, KG, .4); isi((3.7, 6.2, 1.6), (PX, 5.3, .2), 9, BH, .4); c = Cam(33)
    def u(t, d):
        S.G.main(t, CC4, 1.25); q = .5 + .5 * ease((t - .15) / 1.0); tp = K_.buka(q, 0); PT = Vector((PX, 4.80)); sikap(a, 'berlutut', t, di=(PX - .06, 4.92), rz=pi); [a.putar(s_, v + 2 * sin(t * 2.4)) for s_, v in (('spine_01', 28), ('spine_02', 24), ('spine_03', 12))]; a.kepala(x=12, y=8 * sin(t * 2.4), z=6 * sin(t * 1.2)); upd()
        for k, g_ in (('r', 1), ('l', -1)): tgn(a, k, Vector((PX + g_ * .17, min(tp.y + .015, 5.44), max(.02, tp.z - .03))) + Vector((.012 * sin(t * 2.4), 0, .006 * sin(t * 4))), (-g_ * .25, .85, -.35), (0, -.35, -1), siku=(g_ * .9, -.4, .2)); a.jari(k, 34, 26)
        juntai(a, t, 0); kam(c, t, d, (2.25, 7.02, 1.55), (2.72, 5.38, .22), (.03, -.10, -.06), .003)
    return u
# ---------- s04 diseret
class Tarik:
    def __init__(s): s.k = Kain((.125, .075, .042), 'tarik', 34, 11, .014)
    def set(s, a, b, t): m = (a + b) / 2 - UP * .05; s.k.set([a, a.lerp(m, .5), m, b.lerp(m, .4) , b], (1, 0, 0), .34, t, rapat=([0, .2, .8, 1], [.16, .5, 1, 1.2]))
def _seret(cam, tj, lens, t0, dekat):
    S = _malam(tiang=(0, 1, 2)); a = ayu(); g = Gong(.35); T = Tarik(); isi((.9, 3.4, 1.2), (2.0, 5.0, .3), 9, KG, .5); isi((3.6, 3.8, 1.2), (2.2, 5.0, .3), 8, BH, .5); c = Cam(lens); v = .20
    def u(t, d):
        S.G.main(t, CC4, 1.25); w = t + t0; mx = lambda q: 1.62 + v * q; nari(a, w, jalur=lambda q: (mx(q), 5.30, -pi / 2 + .25), tempo=1.25, kuat=.6, putar=.12, langkah=.42, tangan='', condong=14); a.kepala(x=16, z=-10); a.ekspresi(takut=.35, marah=.25, sedih=.2, kedip=kd(t)); f = arah(a, (0, -1, 0)); f.z = 0; f.normalize(); p = titik(a, 'pelvis', False) + f * .30 + UP * .10; gx = mx(w) - 1.12 + .035 * sin(w * 4.2); tidurkan(g, gx, 5.18, .135); g.e.rotation_euler.z = .1 * sin(w * 1.4); _tangan_seret(a, p, t); T.set(p, Vector((gx + .40, 5.18, .10)), t); selesai(a, t); g_ = v * t; kam(c, t, d, (cam[0] + g_, *cam[1:]), (tj[0] + g_, *tj[1:]), (0, .06, 0), .004)
    return u
def s04a(): return _seret((.62, 3.05, .34), (1.22, 5.2, .42), 38, .4, 0)
def s04b(): return _seret((.70, 3.35, .20), (1.62, 5.2, .24), 42, 2.0, 1)
# ---------- s05-s07 Ratih melihat gong
def s05a():
    S = _malam(); r = ratih(); isi((-.6, 2.2, 2.0), (0, 4.2, 1.2), 12, KG, .5); isi((1.6, 2.6, 1.9), (0, 4.2, 1.2), 10, BH, .5); c = Cam(39)
    def u(t, d): S.G.main(t, CC4, 1.25); nari(r, t + .5, 0, 4.2, -.2, putar=.4); q = ease((t - .4) / .6); r.kepala(z=48 * q, x=4 + 8 * q, y=-4); wajah_ratih(r); lirik(r, .0014 * q, -.0006 * q); selesai(r, t); kam(c, t, d, (.42, 1.70, 1.46), (.02, 4.2, 1.12), (-.04, .14, 0))
    return u
def s05b():
    S = _malam(isian_=0) if 0 else _malam(); r = ratih(); isi((.8, 2.9, 1.7), (0, 4.2, 1.4), 5, KG, .4); isi((-.8, 3.0, 1.6), (0, 4.2, 1.4), 5.5, BH, .4); c = Cam(60); tk = lambda: W('s05b', 'hilang', 1.4) - .5
    def u(t, d): S.G.main(t, CC4, 1.25); nari(r, t + 2.4, 0, 4.2, .15, putar=.1, kuat=.5); q = ease((t - tk()) / 1.0); r.kepala(z=8, x=6, y=5 * sin(t * 1.3) * (1 - .4 * q)); r.ekspresi(senyum=.95 * (1 - q), kaget=.34, sedih=.40 * q, kedip=0); selesai(r, t); h = kepala_(r, 0); x, z = shake(t, .002); c.at((h.x * .5 + .34 + x, h.y - 1.36 + .12 * ease(t / d), h.z + .02 + z), (h.x, h.y, h.z - .045))
    return u
def s06a():
    S = _malam(tiang=(0, 1, 2)); r, a = ratih(), ayu(); g = Gong(.2); tidurkan(g, 2.35, 6.02, .135); isi((-.8, 1.4, 2.4), (.6, 4.4, 1.0), 32, KG, 1.0); isi((3.4, 2.2, 2.2), (1.6, 4.8, 1.0), 16, BH, .8); c = Cam(30)
    def u(t, d): S.G.main(t, CC4, 1.25); nari(r, t + .3, jalur=lambda w: (-1.15 + .55 * w, 4.05 + .20 * w, pi / 2 + .25), tempo=1.5, kuat=.9, putar=.3, langkah=.34); wajah_ratih(r, .35); selesai(r, t, .4); nari(a, t + .6, 1.95, 5.10, -.85, tempo=1.25, kuat=.6, putar=.15); a.ekspresi(takut=.7, kaget=.5, kedip=0); selesai(a, t); kam(c, t, d, (.15, .20, 1.62), (.42, 4.6, 1.0), (.14, .22, -.02), .006)
    return u
def s06b():
    S = _malam(); r = ratih(); isi((.9, 1.7, 1.0), (.1, 3.6, .1), 9, KG, .5); isi((-1.2, 1.9, 1.0), (.1, 3.6, .1), 8, BH, .5); c = Cam(34)
    def u(t, d): S.G.main(t, CC4, 1.25); nari(r, t + .3, jalur=lambda w: (.04, 4.75 - .56 * w, 0), tempo=1.5, kuat=.8, putar=.2, langkah=.32); wajah_ratih(r, .3); selesai(r, t, .4); kam(c, t, d, (-.12, 1.20, .22), (.04, 4.0, .40), (.02, .02, 0), .005)
    return u
def _muka_ratih(cam, tj, lens, sebelum):
    S = _malam(tanpa=()); a, r = ayu(), ratih(); airmata(r); isi((-.1, 3.0, 1.9), (-1.0, 3.85, 1.35), 7, KG, .4); isi((-.2, 4.9, 1.7), (-1.0, 3.85, 1.35), 7, BH, .4); isi((-2.0, 4.7, 1.8), (-1.0, 3.8, 1.35), 5, BH, .4); c = Cam(lens)
    def u(t, d): S.G.main(t, CC4, 1.25); S2._hadap(t + sebelum, a, r); sebelum and r.kepala(z=-8, x=-9, y=5 * sin(t * 1.9)); q = ease((t - .1) / .7) if not sebelum else 1; a.ekspresi(takut=.7 - .3 * q, kaget=.45, sedih=.2 * q, kedip=0 if not sebelum else kd(t)); r.ekspresi(sedih=.85, kaget=.25, takut=.2, kedip=.05); selesai(a, t, 0); selesai(r, t, 0); kam(c, t, d, cam, tj, (-.08, .02, 0), .003)
    return u
def s07a(): return _muka_ratih((.62, 3.62, 1.42), (-1.02, 3.86, 1.36), 54, 0)
def s07b(): return _muka_ratih((-.02, 4.62, 1.50), (-1.00, 3.86, 1.43), 60, 2.6)
# ---------- s08 gong digantung
def _gantungkan(a, t, q=1): nari(a, t, 2.42, 6.62, pi, tempo=1.25, kuat=.35, putar=.08, geser=.03, tangan='', lantai=.18)
def s08a():
    S = _malam(tiang=(0, 1, 2)); g = Gong(.15); a = ayu(); isi((.8, 4.4, 2.0), (2.3, 6.8, 1.3), 15, KG, .6); isi((3.7, 4.6, 2.0), (2.4, 6.8, 1.3), 10, BH, .5); c = Cam(40)
    def u(t, d):
        S.G.main(t, CC4, 1.25); g.gantung(S, t, .10); q = ease(t / 1.0); g.e.location.z -= .10 * (1 - q); _gantungkan(a, t + .5); a.kepala(x=-10, z=8 * sin(t)); y = 6.98
        for k, s_ in (('l', -1), ('r', 1)): tgn(a, k, Vector((2.45 + s_ * .285, 7.02 - .02, 1.53 - .10 * (1 - q) + .008 * sin(t * 5 + s_))), (-s_ * .25, .75, .55), (s_ * .1, .5, -.8), siku=(s_ * .9, -.3, -.6)); a.jari(k, 48, 30)
        kosongkan(a); a.ekspresi(takut=.3); selesai(a, t); kam(c, t, d, (1.10, 3.95, 1.52), (2.36, 6.75, 1.16), (.08, .12, 0))
    return u
def s08b():
    S = _malam(tanpa=('depan', 'plafon', 'kanan'), tiang=(0, 1, 2)); g = Gong(.15); g.gantung(S, 0, 0); a = ayu(); isi((1.6, 5.0, 2.0), (2.5, 6.0, .1), 12, KG, .5); isi((3.8, 5.0, 1.8), (2.5, 6.0, .1), 8, BH, .5); c = Cam(38)
    def u(t, d):
        S.G.main(t, CC4, 1.25); g.gantung(S, t, .3); sikap(a, 'berlutut', t, di=(2.55, 5.50), rz=pi); w = sin(t * 2.5); [a.putar(s_, v, 0, 5 * w) for s_, v in (('spine_01', 34), ('spine_02', 28), ('spine_03', 14))]; a.kepala(x=4, z=16 * w, y=6 * w); upd()
        for k, g_ in (('l', -1), ('r', 1)): p = Vector((2.55 + g_ * .20 + .14 * w, 5.94 + .04 * cos(t * 2.5 + g_), .035)); tgn(a, k, p, (.35 * w, .9, -.12), (0, 0, -1), siku=(g_ * .9, -.3, .3)); a.jari(k, 6 + 8 * abs(sin(t * 5 + g_)), 6)
        juntai(a, t, 0); kam(c, t, d, (3.62, 5.30, 1.75), (2.50, 5.88, .32), (-.05, .04, -.06), .004)
    return u
def s09a():
    S = _malam(); e = dinda(); airmata(e); isi((.8, 2.4, 1.7), (0, 3.8, 1.35), 6, KG, .4); isi((-1.0, 2.6, 1.6), (0, 3.8, 1.3), 6, BH, .4); c = Cam(50)
    def u(t, d): S.G.main(t, CC4, 1.25); nari(e, t + .5, 0, 3.85, .25, kaku=1, putar=.25, kuat=.85, lemas=.25); tatap(e, (1.5, 3.0, 1.45), .6); ucap_tokoh(e, 'DINDA', 's09a', t, sedih=.65, takut=.35); e.ekspresi(**{**e.muka, 'kedip': max(e.muka.get('kedip', 0), .15), 'teriak': e.muka.get('teriak', 0) + .03 * sin(t * 31)}); selesai(e, t); h = kepala_(e, 0); x, z = shake(t, .004); c.at((.46 + x, h.y - 1.62 + .08 * ease(t / d), 1.46 + z), (h.x * .6 + .04, h.y, h.z - .12))
    return u
# ---------- s10-s12 Mbah Lastri keluar
def _cahaya_kamar(k=1.0): light('AREA', (-5.9, 3.6, 1.9), 95 * k, KG, 1.2, target=(-3.6, 3.6, .8), gl=False); light('POINT', (-5.6, 3.9, 1.5), 32 * k, KG, .15, gl=False)
def pincang(m, t, jalur):
    """Berjalan pincang, tidak ikut irama: kaki kanan terseret, badan turun-naik."""
    nari(m, t, jalur=jalur, tempo=1.0, kuat=0, putar=0, geser=0, langkah=.62, tangan=''); w = sin(t / .62 * pi); m.putar('spine_01', 14 + 3 * w, 5 * w); m.putar('spine_02', 10, 4 * w); m.kepala(x=-10, y=-4 * w, z=0); upd()
    for k, g in (('l', 1), ('r', -1)): b = titik(m, 'upperarm_' + k, False); tgn(m, k, b + arah(m, (g * .07, -.06 - .03 * w * g, -.40)), arah(m, (0, -.25, -1)), arah(m, (-g, 0, 0)), siku=arah(m, (g * .5, .8, -.2))); m.jari(k, 26, 20)
    kosongkan(m)
def s10a():
    S = Sanggar(pintu=1, isian=.8, tiang=(1, 2, 3)); _cahaya_kamar(); m = lastri(); isi((-.8, 1.6, 2.0), (-3.2, 3.6, 1.0), 8, BH, .8); c = Cam(35); tk = W('s10a', 'keluar', .8) - .2; e = dinda(); b = bagas()
    def u(t, d): S.G.main(t, CC4, 1.25); q = ease((t - tk) / .9); S.p.buka(88 * q); pincang(m, .3 + max(0, t - tk) * .6, lambda w: (-4.60 + .16 * w, 3.58, pi / 2)); m.ekspresi(sedih=.2, kedip=kd(t)); m.rambut(t, 0); nari(e, t + .8, -1.05, 4.75, .3, kaku=1); e.ekspresi(sedih=.5); selesai(e, t); kam(c, t, d, (-.62, 1.55, 1.42), (-3.5, 3.72, 1.02), (-.14, .10, 0), .004)
    return u
def s10b():
    S = Sanggar(pintu=88, isian=.8); _cahaya_kamar(.8); m = lastri(); _bengkak(m); isi((-1.0, 2.2, .9), (-2.8, 3.6, .1), 9, KG, .5); isi((-2.6, 1.8, 1.1), (-2.7, 3.6, .1), 6, BH, .5); c = Cam(43)
    def u(t, d): S.G.main(t, CC4, 1.25); pincang(m, t * .85, lambda w: (-3.30 + .27 * w, 3.55, pi / 2)); m.rambut(t, 0); kam(c, t, d, (-2.05, 1.75, .26), (-2.80, 3.56, .28), (.20, .02, 0), .003)
    return u
LM, AL = (1.62, 5.02), (2.35, 5.02)
def _hadapan(S, m, a, pk, t, ta=0):
    """Mbah Lastri (kiri) dan Ayu (kanan) di depan panggung. Ayu terus menari."""
    siap(m, t * .5, *LM, pi / 2 - .30); [m.putar(s_, v) for s_, v in (('spine_01', 5), ('spine_02', 6))]; upd(); nari(a, t + ta, *AL, -pi / 2 + .35, tempo=1.25, kuat=.6, putar=.12)
def _dua_l(m, pk, t, q=1): s_ = titik(m, 'spine_03', False); f = arah(m, (0, -1, 0)); l = arah(m, (1, 0, 0)); p = s_ + f * (.24 + .05 * q) - UP * (.16 - .03 * q) - l * .06; pegang_pemukul(m, 'r', pk, p, l * .75 + UP * .62 + f * .12); pl = pk.e.matrix_world.to_translation() if 0 else p + (l * .75 + UP * .62 + f * .12).normalized() * .15; tgn(m, 'l', pl - UP * .035 + f * .015, (-l * .5 + f * .75), UP, siku=l * .8 - UP * .6); m.jari('l', 30, 20)
def _s11(sh, lens, cam, tj, ta):
    S = _malam(tiang=(0, 1, 2)); g = Gong(.15); m, a = lastri(), ayu(); pk = PemukulGong(); isi((1.0, 3.2, 1.9), (1.8, 5.0, 1.1), 10, KG, .5); isi((3.2, 3.2, 1.9), (1.9, 5.0, 1.1), 8, BH, .5); c = Cam(lens)
    def u(t, d): S.G.main(t, CC4, 1.25); g.gantung(S, t, .3); _hadapan(S, m, a, pk, t, ta); _dua_l(m, pk, t, ease(t / .8)); tatap(m, tuple(kepala_(a, 0)), .75); ucap_tokoh(m, 'MBAH LASTRI', sh, t, sedih=.30, senyum=.10); m.rambut(t, 0); tatap(a, (LM[0] + .15, LM[1], 1.15), .6); a.ekspresi(takut=.35, kaget=.35, kedip=kd(t)); selesai(a, t); kam(c, t, d, cam, tj, (.04, .10, 0))
    return u
def s11a(): return _s11('s11a', 37, (2.35, 2.35, 1.40), (1.95, 5.05, 1.04), .4)
def s11b(): return _s11('s11b', 50, (2.42, 3.20, 1.36), (1.72, 5.02, 1.16), 2.4)
def s12a():
    S = _malam(tiang=(0, 1, 2)); g = Gong(.15); m, a = lastri(), ayu(); pk = PemukulGong(); isi((1.3, 3.5, 1.8), (2.3, 5.0, 1.3), 7, KG, .4); isi((3.3, 3.6, 1.8), (2.3, 5.0, 1.3), 7, BH, .4); c = Cam(50)
    def u(t, d): S.G.main(t, CC4, 1.25); g.gantung(S, t, .3); _hadapan(S, m, a, pk, t, 1.2); _dua_l(m, pk, t); m.rambut(t, 0); tatap(a, tuple(kepala_(m, 0)), .8); ucap(a, 's12a', t, takut=.55, sedih=.3, kaget=.2, teriak=.1); selesai(a, t); h = kepala_(a, 0); x, z = shake(t, .005); c.at((1.52 + x, 3.72, 1.46 + z), (h.x * .7 + .3 * 2.33, h.y, h.z - .12))
    return u
def s12b():
    S = _malam(tiang=(0, 1, 2)); g = Gong(.15); m, a = lastri(), ayu(); airmata(a); pk = PemukulGong(); isi((1.1, 3.4, 1.8), (1.95, 5.0, 1.2), 8, KG, .4); isi((3.1, 3.4, 1.8), (2.0, 5.0, 1.2), 7, BH, .4); c = Cam(44)
    def u(t, d):
        S.G.main(t, CC4, 1.25); g.gantung(S, t, .3); siap(m, t * .4, 1.72, 5.02, pi / 2 - .15); nari(a, t + 2.6, 2.37, 5.02, -pi / 2 + .25, tempo=1.25, kuat=.3, putar=.05, geser=.02); a.kepala(z=0, x=10); b = titik(m, 'upperarm_r', False); pegang_pemukul(m, 'r', pk, b + Vector((.06, -.10, -.36)), (.35, -.25, -.9)); q = ease((t - .45) / .7); h = kepala_(a, 0); f = arah(a, (0, -1, 0)); f.z = 0; f.normalize(); sd = arah(a, (-1, 0, 0)); wt = a.r.matrix_world @ a.r.pose.bones['head'].matrix @ a.r.data.bones['head'].matrix_local.inverted(); s_ = a.m['hS']; pipi = wt @ Vector((-.066 * s_, a.m['cy'] - a.m['b'] * .20, a.m['ez'] - .045 * s_)); n_ = (pipi - (wt @ Vector((0, a.m['cy'], a.m['ez'] - .045 * s_)))).normalized(); w = .012 * sin(t * 3); bl = titik(m, 'upperarm_l', False); F = Vector((.35, .15, .95)); p = pipi + n_ * .028 - F.normalized() * .055 + UP * w; tgn(m, 'l', (bl + Vector((.22, -.02, -.25))).lerp(p, q), F, -n_, siku=(-.1, .6, -.8)); m.jari('l', 8, 6); tatap(m, tuple(h), .7); m.ekspresi(senyum=.55 * ease((t - .3) / .6), sedih=.15, kedip=kd(t)); m.rambut(t, 0); a.ekspresi(sedih=.7, takut=.25, kedip=.2); selesai(a, t); kam(c, t, d, (2.05, 3.05, 1.40), (2.06, 5.02, 1.24), (.0, .08, 0))
    return u
# ---------- s13-s15 di depan gong
ML, MR = (2.02, 6.62), (2.72, 6.62)
def _muka_gong(m, r, t, pk, jarak=0, kuat=.55):
    siap(m, t * .5, ML[0] + jarak, ML[1], pi / 2 - .12); m.r.location.z += .18; upd(); nari(r, t + .6, MR[0] - jarak, MR[1], -pi / 2 + .12, kuat=kuat, putar=.10, geser=.02, lantai=.18, tangan='')
    for k, g in (('l', 1), ('r', -1)): a_ = t * 2.1 + g; tgn(r, k, titik(r, 'upperarm_' + k, False) + arah(r, (g * (.13 + .02 * sin(a_)), -.12, -.30 + .03 * cos(a_))), arah(r, (g * .25, -.55, -.35 + .2 * sin(a_))), arah(r, (-g * .4, .2, -.8)), siku=arah(r, (g * .8, .5, -.4))); DS.lentik(r, k, .5 + .5 * sin(a_ * .8))
    kosongkan(r); b = titik(m, 'upperarm_r', False); pegang_pemukul(m, 'r', pk, b + Vector((.10, -.10, -.36)), (.45, -.35, -.8)); tatap(m, tuple(kepala_(r, 0)), .8); r.kepala(z=0, x=10, y=4 * sin(t * 1.6))
def s13a():
    S = _malam(tiang=(0, 1, 2)); g = Gong(); m, r = lastri(), ratih(); pk = PemukulGong(); isi((1.0, 4.0, 2.1), (2.3, 6.7, 1.3), 24, KG, .8); isi((3.6, 4.2, 2.1), (2.4, 6.7, 1.3), 15, BH, .7); c = Cam(34)
    def u(t, d): S.G.main(t, CC4, 1.25); g.gantung(S, t, .3); _muka_gong(m, r, t, pk); m.ekspresi(sedih=.4, kedip=kd(t)); r.ekspresi(sedih=.55, kaget=.25, kedip=0); m.rambut(t, 0); selesai(r, t); kam(c, t, d, (2.30, 3.02, 1.48), (2.38, 6.7, 1.20), (.0, .20, 0))
    return u
def s13b():
    S = _malam(tiang=(0, 1, 2)); g = Gong(); m, r = lastri(), ratih(); airmata(r); pk = PemukulGong(); isi((1.5, 5.2, 1.9), (2.35, 6.62, 1.5), 8, KG, .4); isi((3.3, 5.2, 1.9), (2.4, 6.62, 1.5), 8, BH, .4); c = Cam(48)
    def u(t, d): S.G.main(t, CC4, 1.25); g.gantung(S, t, .2); _muka_gong(m, r, t + 1.5, pk, .10, .4); m.ekspresi(sedih=.5, kedip=kd(t)); r.ekspresi(sedih=.6, kaget=.25, kedip=0); m.rambut(t, 0); selesai(r, t); kam(c, t, d, (2.34, 4.45, 1.58), (2.37, 6.62, 1.46), (.0, .10, 0), .003)
    return u
def _maaf(sh, lens, t0, maju):
    S = _malam(tiang=(0, 1, 2)); g = Gong(); m, r = lastri(), ratih(); airmata(m); pk = PemukulGong(); isi((3.0, 5.4, 1.8), (2.1, 6.6, 1.4), 6.5, KG, .4); isi((1.4, 5.5, 1.7), (2.1, 6.6, 1.4), 5, BH, .4); c = Cam(lens)
    def u(t, d): S.G.main(t, CC4, 1.25); g.gantung(S, t, .2); _muka_gong(m, r, t + t0, pk, .04, .4); m.kepala(z=-22, x=-12); ucap_tokoh(m, 'MBAH LASTRI', sh, t, sedih=.70); m.rambut(t, 0); r.ekspresi(sedih=.6, kaget=.2); selesai(r, t); h = kepala_(m, 0); x, z = shake(t, .003); c.at((h.x + .62 + x, h.y - 1.36 + maju * ease(t / d), h.z + .06 + z), (h.x + .03, h.y, h.z - .08))
    return u
def s14a(): return _maaf('s14a', 47, 0, .08)
def s14b(): return _maaf('s14b', 56, 3, .10)
def ayun_pukul(m, pk, t, tk):
    """Ancang-ancang ke atas-belakang lalu ayun ke pencu gong tepat di tk. Kembalikan 0..1 ayunan."""
    a = ease((t - tk + 1.35) / 1.0); b = max(0, min(1, (t - tk + .20) / .20)) ** 1.7; c_ = ease((t - tk - .06) / .8); P0, P1, P2, P3 = Vector((-.02, -.20, -.32)), Vector((-.16, -.06, .20)), Vector((.02, .30, -.05)), Vector((-.02, .12, -.18)); D0, D1, D2, D3 = Vector((.2, .5, .75)), Vector((-.25, -.55, .80)), Vector((.05, 1, .06)), Vector((-.1, .75, .55)); p = P0.lerp(P1, a).lerp(P2, b).lerp(P3, c_); dr = D0.normalized().lerp(D1.normalized(), a).lerp(D2.normalized(), b).lerp(D3.normalized(), c_); return p, dr, b * (1 - c_), a * (1 - b)
def _pukul_set(m, pk, t, tk, g):
    p, dr, b, a = ayun_pukul(m, pk, t, tk); PK = Vector((GX, GY - .116 - .345, GZ)); siap(m, 0, GX + .16, 6.42, pi); m.r.location.z += .18; [m.putar(s_, v * b - w * a, 0, z_ * (b - a)) for s_, v, w, z_ in (('spine_01', 8, 3, 10), ('spine_02', 9, 5, 12), ('spine_03', 6, 5, 8))]; m.kepala(x=-4 - 6 * a, z=0); upd(); sh = titik(m, 'upperarm_r', False); q = sh + p
    if b > 0: q = q.lerp(PK, b)
    pegang_pemukul(m, 'r', pk, q, dr, siku=(.8, -.5, -.4)); bl = titik(m, 'upperarm_l', False); tgn(m, 'l', bl + Vector((-.14, .06 - .06 * a, -.34 + .10 * a)), (-.4, .4, -.8), (.8, 0, -.2), siku=(-.8, -.5, -.3)); m.jari('l', 24, 18)
def s15a():
    S = _malam(tiang=(0, 1, 2)); g = Gong(); m, r = lastri(), ratih(); pk = PemukulGong(); isi((.9, 4.6, 2.1), (2.4, 6.6, 1.3), 20, KG, .7); isi((3.7, 4.4, 2.1), (2.5, 6.6, 1.3), 12, BH, .6); c = Cam(38)
    def u(t, d): S.G.main(t, CC4, 1.25); g.gantung(S, t, .15); _pukul_set(m, pk, t, d + .15, g); m.ekspresi(sedih=.4, marah=.15, kedip=0); m.rambut(t, 0); nari(r, t + .4, 3.02 + .30 * 0, 5.75, -.9 + pi * 0 + pi, kuat=.6, putar=.15); r.kepala(z=-8); selesai(r, t); kam(c, t, d, (.92, 4.15, 1.62), (2.42, 6.72, 1.30), (.08, .14, 0))
    return u
def s15b():
    S = _malam(tiang=(0, 1, 2)); g = Gong(); m = lastri(); pk = PemukulGong(); isi((1.5, 5.4, 2.0), (2.4, 7.0, 1.2), 9, KG, .5); isi((3.4, 5.6, 1.8), (2.5, 7.0, 1.2), 7, BH, .4); c = Cam(47); tk = .16; gr = random.Random(5); D_ = [(ball((0, 0, 0), (gr.uniform(.0022, .0050),) * 3, mat('debu_g', (.5, .42, .30), 1, emit=(.5, .40, .26), power=.35), None, 1), gr.uniform(0, 2 * pi), gr.uniform(.05, .41), gr.uniform(.25, 1.1), gr.uniform(-.25, .5)) for _ in range(90)]; [o.__setitem__('tempel', 1) for o, *_ in D_]
    def u(t, d):
        S.G.main(min(t, tk), CC4, 1.25); g.gantung(S, 0, 0); g.getar(t, tk); _pukul_set(m, pk, t, tk, g); m.rambut(t, 0); q = max(0, t - tk)
        for o, a, R, v, w in D_: k = (1 - math.exp(-q * 2.6)) / 2.6; o.location = (GX + R * cos(a) + .5 * w * cos(a) * k, GY - .06 - v * k, GZ + R * sin(a) + .35 * w * k - .16 * q * q); o.hide_render = bool(q <= 0 or o.location.z < .2)
        x, z = shake(t * 2.2, .012 * math.exp(-q * 2.5) * (q > 0) + .002); e = ease(t / d); c.at((1.38 + .06 * e + x, 5.62 + .10 * e, 1.42 + z), (2.40, 7.05, 1.22))
    return u
# ---------- s16-s17 semuanya berhenti
def rebah(n, t, x, y, rz, tk, ta=0, **k):
    """Menari, lalu lemas dan rebah ke lantai mulai tk."""
    q = max(0, min(1, (t - tk) / .60)); w = max(0, min(1, (t - tk - .50) / .60))
    if q <= 0: nari(n, min(t, tk) + ta, x, y, rz, kaku=1, **k); return selesai(n, t)
    nari(n, tk + ta, x, y, rz, kaku=1, **k); A = PO._potret(n); sikap(n, 'duduk lantai', 0, di=(n.r.location.x, n.r.location.y), rz=rz, lanjut=('tidur', w, dict(di=(x, y - .1, 0), rz=rz))) if w < 1 else sikap(n, 'tidur', 0, di=(x, y - .1, 0), rz=rz); e = q * q * (3 - 2 * q)
    if e < 1:
        B = PO._potret(n)
        for b_, a in A[0].items(): v = B[0][b_]; n.r.pose.bones[b_].rotation_quaternion = a.slerp(v if a.dot(v) >= 0 else -v, e)
        n.r.pose.bones['pelvis'].location = A[1].lerp(B[1], e); n.r.location = A[2].lerp(B[2], e); n.r.rotation_euler = A[3].slerp(B[3], e).to_euler('XYZ', n.r.rotation_euler)
    upd(); n.ekspresi(kedip=ease((t - tk) / .3)); n.sl and n.sl.ikut(0, {}, lantai=0); n.rambut(t, 0)
def s16a():
    S = _malam(); r = ratih(); a = ayu(); isi((-.6, 3.4, 2.4), (-.4, 6.4, .5), 24, KG, .9); isi((1.8, 3.0, 2.0), (0, 5.4, .8), 10, BH, .7); c = Cam(33); g = Gong()
    def u(t, d): S.G.jatuh(t, .25, CC4); g.gantung(S, 0, 0); g.getar(t, -1.8); w = min(t, .35); nari(r, w + 1.75 * 2 - .3, .34, 5.05, -.1, putar=.3); r.ekspresi(sedih=.4, kaget=.3); selesai(r, w); kam(c, t, d, (-.55, 2.35, 1.62), (-.10, 6.0, .72), (.05, .18, -.04), .004)
    return u
def s16b():
    S = _malam(); S.G.jatuh(9, 0); b, e = bagas(), dinda(); isi((-.9, 1.3, 2.3), (0, 3.8, .6), 26, KG, 1.0); isi((1.9, 1.8, 2.0), (0, 3.9, .6), 12, BH, .8); c = Cam(30)
    def u(t, d): rebah(b, t, .58, 3.65, .18, .08, 1.75 * 2); rebah(e, t, -.55, 3.65, -.20, .14, 1.75 * 2); kam(c, t, d, (.10, .55, 1.62), (.02, 3.85, .62), (-.03, .12, -.05), .005)
    return u
def s16c():
    S = _malam(); S.G.jatuh(9, 0); r = ratih(); isi((-.7, 2.6, 1.0), (0, 4.0, .1), 7, KG, .4); isi((.9, 2.8, .9), (0, 4.0, .1), 6, BH, .4); c = Cam(47); T1 = .85
    def u(t, d): w = t if t < .45 else .45 + (T1 - .45) * (1 - math.exp(-(t - .45) / .28)); nari(r, 1.24 * 2 - T1 + w, 0, 4.0, .1, putar=.2, kuat=.6, langkah=.62, geser=.05); selesai(r, w); kam(c, t, d, (-.34, 2.22, .20), (.03, 3.94, .15), (.03, .05, 0), .002)
    return u
def _simpuh(r, t, q):
    """Ratih bersimpuh, dua telapak menangkup di depan dahi (q 0..1)."""
    sikap(r, 'berlutut', 0, di=(0, 4.2), rz=.05); r.putar('spine_01', 4 + 5 * q); r.putar('spine_02', 4 + 6 * q); r.kepala(x=6 + 14 * q); upd(); h = kepala_(r, 0); f = arah(r, (0, -1, 0)); f.z = 0; f.normalize(); l = arah(r, (1, 0, 0)); c0 = titik(r, 'pelvis', False) + f * .28 + UP * .12; c1 = h + f * .185 + UP * .005
    for k, g in (('l', 1), ('r', -1)): a = c0 + l * g * .09; b = c1 + l * g * .014 - UP * .10; tgn(r, k, a.lerp(b, q) + f * .06 * sin(pi * q), (l * -g * .3 + f * .8 - UP * .4).lerp(UP * .97 - f * .10 + l * -g * .02, q), (-UP).lerp(-l * g, q), siku=l * g * (.55 + .2 * q) - UP * .7); r.jari(k, 12 * (1 - q), 8)
    kosongkan(r)
def larut(n):
    """Tokoh memudar jadi butiran: k 0..1. Semua bahan tokoh dibuat berlubang menurut derau halus."""
    V = []; O = [o for o in n.o.values()] + [h['ob'] for h in n.hr] + [c for e in [n.r, *n.r.children_recursive] for c in ([e] if e.type in ('MESH', 'CURVES') else [])]; O += [o for e in (getattr(n, 'nempel', [])) for o in [e[1], *e[1].children_recursive]] + ([n.sl.lilit, n.sl.simpul, *n.sl.simpul.children_recursive, n.sl.k['l'].o, n.sl.k['r'].o] if n.sl else [])
    seen = set(); RB = {m.name for o in O if o is not None and getattr(o, 'type', '') == 'CURVES' for m in o.data.materials if m}
    for o in O:
        if o is None or not getattr(o, 'data', None) or not hasattr(o.data, 'materials'): continue
        for m in o.data.materials:
            if o.type == 'CURVES' or m is None: continue      # bahan helai rambut + derau membuat Cycles berhenti: helai dipendekkan lewat jari-jarinya
            if m.name in RB: i_ = list(o.data.materials).index(m); m = m.copy(); o.data.materials[i_] = m
            if m.name in seen: continue
            seen.add(m.name); nt = m.node_tree; N, L = nt.nodes, nt.links; out = next(q for q in N if q.type == 'OUTPUT_MATERIAL'); src = out.inputs[0].links[0].from_socket; g = N.new('ShaderNodeNewGeometry'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 95; nz.inputs['Detail'].default_value = 1; L.new(g.outputs['Position'], nz.inputs['Vector']); mr = N.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .30; mr.inputs[2].default_value = .70; L.new(nz.outputs[0], mr.inputs[0]); v = N.new('ShaderNodeValue'); lt = N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; L.new(mr.outputs[0], lt.inputs[0]); L.new(v.outputs[0], lt.inputs[1]); tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); L.new(lt.outputs[0], mx.inputs[0]); L.new(src, mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0]); V.append(v)
    def f(k):
        [setattr(v.outputs[0], 'default_value', float(-.01 + 1.03 * k)) for v in V]
        for o in [o for o in bpy.context.scene.objects if o.type == 'CURVES' and o.name.startswith(n.n + '.helai')]:   # dipanggil sesudah rambut(): helai yang hilang dipindah jauh ke bawah lantai
            o.hide_render = bool(k > .90 or (o.name.endswith('.helai') and '_sisir' not in o.name and any(q.name.startswith(n.n + '.helai_sisir') for q in bpy.context.scene.objects)))
            if k <= 0: continue
            P_ = o.data.attributes['position'].data; v = np.empty(len(P_) * 3, np.float32); P_.foreach_get('vector', v); v = v.reshape(-1, 3); m = len(o.data.curves); a = np.repeat(np.random.default_rng(1).random(m) < (k * 1.05) ** .35, len(v) // m); v[a] = (0, 0, -60); P_.foreach_set('vector', v.ravel()); o.data.update_tag()
    f(0); return f
class Butiran:
    """Butiran debu kuning pucat yang lepas dari badan dan naik."""
    def __init__(s, n, N=150, z=(.3, 1.35), seed=3):
        g = random.Random(seed); upd(); m = mat('butir', (.7, .62, .42), 1, emit=(.95, .78, .45), power=1.1, fog=False); o = n.o['baju']; v = [n.r.matrix_world @ Vector((g.uniform(-.24, .24), g.uniform(-.13, .10), 0)) for _ in range(N)]; s.L = [(ball((0, 0, 0), (g.uniform(.0018, .0045),) * 3, m, None, 1), p, g.uniform(*z), g.uniform(0, 1), g.uniform(.10, .30), g.uniform(0, 6)) for p in v]; [q[0].__setitem__('tempel', 1) for q in s.L]
    def update(s, t, t0, lama=1.0):
        for o, p, z, a, v, f in s.L: q = t - t0 - a * lama; o.hide_render = bool(q <= 0); o.location = (p.x + .05 * sin(q * 1.7 + f) + .06 * q, p.y + .04 * cos(q * 1.5 + f), z + v * q)
def s17a():
    S = _malam(); S.G.jatuh(9, 0); r = ratih(); isi((-.9, 2.0, 1.9), (0, 4.2, .8), 15, KG, .6); isi((1.3, 2.4, 1.8), (0, 4.2, .8), 11, BH, .6); c = Cam(39)
    def u(t, d):
        q = max(0, min(1, (t - .1) / 1.1)); sikap(r, 'berdiri', 0, di=(0, 4.2), rz=.05, lanjut=('berlutut', q, dict())); upd()
        if q >= 1: _simpuh(r, t, 0)
        else:
            for k, g in (('l', 1), ('r', -1)): b = titik(r, 'upperarm_' + k, False); c0 = titik(r, 'pelvis', False) + Vector((g * .09, -.28, .12)); tgn(r, k, (b + Vector((g * .08, -.10, -.44))).lerp(c0, ease(q)), (-g * .3, -.8 * q - .1, -.4 - .6 * (1 - q)), (-g * (1 - q), .1, -q), siku=(g * .7, .3, -.6)); r.jari(k, 12, 8)
            kosongkan(r); r.kepala(x=6 * q)
        r.ekspresi(sedih=.3, kaget=.2 * (1 - q), kedip=kd(t)); selesai(r, 0); kam(c, t, d, (.42, 1.80, 1.22), (0, 4.2, .84), (-.04, .10, -.03), .003)
    return u
def s17b():
    S = _malam(); S.G.jatuh(9, 0); r = ratih(); isi((-.9, 2.4, 1.7), (0, 4.1, .9), 11, KG, .5); isi((1.2, 2.6, 1.6), (0, 4.1, .9), 8, BH, .5); c = Cam(45)
    def u(t, d): q = ease((t - .1) / 1.5); _simpuh(r, t, q); r.ekspresi(sedih=.25 * (1 - q), senyum=.15 * q, kedip=ease((t - .6) / .7)); selesai(r, 0); kam(c, t, d, (-.45, 2.02, 1.12), (0, 4.15, .90), (.04, .08, 0), .003)
    return u
def s17c():
    S = _malam(); S.G.jatuh(9, 0); r = ratih(); _simpuh(r, 0, 1); lr = larut(r); B_ = Butiran(r, 170, (.45, 1.30)); isi((-.7, 2.9, 1.6), (0, 4.1, 1.05), 6.5, KG, .4); isi((.9, 3.0, 1.5), (0, 4.1, 1.0), 5, BH, .4); c = Cam(52)
    def u(t, d): _simpuh(r, t, 1); r.ekspresi(senyum=.18, kedip=1); selesai(r, 0); lr(max(0, min(1, (t - .15) / 1.15))); r.r.hide_render = False; B_.update(t, .15, 1.0); kam(c, t, d, (-.30, 2.45, 1.16), (0, 4.12, 1.02), (.03, .05, 0), .003)
    return u
# ---------- s18 pagi
def bersihkan_jalan():
    for o in list(bpy.context.scene.objects):
        if o.type == 'MESH' and any(o.name.startswith(q) for q in ('longsor', 'tumbang', 'batu')): bpy.data.objects.remove(o)
def _papah(b, e, m, t, x, y, rz, v=0):
    """Bagas (kanan Mbah Lastri) dan Dinda (kirinya) memapah; bertiga melangkah pelan ke arah rz."""
    R = rz_(rz); f = lambda dx, dy: (lambda p: (x + p.x, y + p.y))(R @ Vector((dx, dy, 0))); jl = lambda dx, dy: (lambda w: (lambda p: (x + p.x + R.col[1].x * -v * w, y + p.y + R.col[1].y * -v * w, rz))(R @ Vector((dx, dy, 0))))
    for n, dx, dy, ta in ((m, 0, 0, 0), (b, -.50, .08, .31), (e, .47, .08, .31)): nari(n, t + ta, jalur=jl(dx, dy), kuat=0, putar=0, geser=0, langkah=.62, tangan='')
    m.putar('spine_01', 12, 0); m.putar('spine_02', 10, 0); m.kepala(x=16, y=5 * sin(t * 2)); upd(); s_ = titik(m, 'spine_03', False); sp = titik(m, 'spine_02', False)
    for n, k, g, dz in ((b, 'l', -1, .02), (e, 'r', 1, -.05)): tgn(n, k, sp + R @ Vector((g * .02, .135, dz)), R @ Vector((-g, .05, 0)), R @ Vector((0, -1, 0)), siku=R @ Vector((g * .3, .9, -.5))); kk = 'r' if g < 0 else 'l'; w = titik(m, 'lowerarm_' + ('r' if g < 0 else 'l'), False); tgn(n, kk, w + R @ Vector((g * .05, -.055, .01)), R @ Vector((-g * .8, .1, .2)), R @ Vector((0, .9, -.1)), siku=R @ Vector((g * .8, -.1, -.6))); n.jari(kk, 34, 26)
    for k, g in (('l', 1), ('r', -1)): pass
def s18a():
    J = Jalan_('siang'); bersihkan_jalan(); J.m.e.location.y = 4.2; b, e, m = bagas(), dinda((0, 0, 0), 0, False), lastri(); isi((-2.2, -1.0, 3.2), (.2, 2.0, 1), 50, PG, 1.4); c = Cam(37)
    def u(t, d):
        J.angin(t, 1); lm = [(m, k, g) for k, g in (('l', 1), ('r', -1))]; _papah(b, e, m, t, .55, 1.05, pi + .18, .26)
        [tgn(m, k, titik(m, 'upperarm_' + k, False) + rz_(pi + .18) @ Vector((g * .06, -.12, -.34)), rz_(pi + .18) @ Vector((-g * .2, -.5, -.7)), rz_(pi + .18) @ Vector((-g, 0, 0)), siku=rz_(pi + .18) @ Vector((g * .6, .6, -.3))) for _, k, g in lm]; m.rambut(t, .2); b.kepala(z=-18, x=8); e.kepala(z=18, x=8); b.rambut(t, .3); e.rambut(t, .3); kam(c, t, d, (-1.15, -3.1, 1.75), (.35, 3.0, .98), (.10, .30, -.02), .005)
    return u
# ---------- tempat D: kabin mobil
class Kabin:
    """Kabin menghadap -Y. Setir di kanan (x -.38). Kursi depan y 0, bangku belakang y .98 (dudukan z .42). Pohon di luar bergerak ke +Y: jalan(t)."""
    XS, YB, ZD, ZB = -.38, .98, .40, .42
    def __init__(s, depan=True, atap=True, laju=6.0, seed=3, kaca=True):
        suasana('siang', .004); s.laju = laju; K = Rakit(empty('kabin')); jk = bahan('kain', (.085, .085, .090)); pl = bahan('plastik', (.040, .040, .043), rough=.6); lp = bahan('kain', (.24, .235, .22)); m = bahan('plastik', (.20, .035, .030), rough=.25, coat=1)
        K.i(jk, (0, s.YB + .02, s.ZB - .10), (1.30, .58, .20), .25, .3, 50); K.i(jk, (0, s.YB + .36, .76), (1.30, .16, .72), .25, .3, 50); [K.i(jk, (q * .36, s.YB + .37, 1.17), (.27, .10, .17), .5, .5, 26) for q in (-1, 1)]
        if depan:
            for q in (-1, 1): K.i(jk, (q * .38, .03, s.ZD - .10), (.50, .52, .20), .3, .35, 40); K.i(jk, (q * .38, .33, .72), (.48, .14, .64), .3, .4, 40); K.i(jk, (q * .38, .345, 1.12), (.26, .10, .17), .5, .5, 26); [K.p(bahan('krom', 'krom'), [(q * .38 + a * .06, .345, .98), (q * .38 + a * .06, .345, 1.08)], .006, halus=False) for a in (-1, 1)]
        K.k(pl, 0, .5, .06, 1.50, 3.0, .04); K.i(pl, (0, -.86, .80), (1.46, .46, .26), .3, .4, 50); K.k(pl, 0, -.95, .45, 1.46, .30, .60); K.i(pl, (0, .1, .40), (.16, .9, .22), .3, .3, 26)
        for q in (-1, 1): K.k(pl, q * .755, .45, .58, .05, 2.9, .72, bv=.02); K.i(jk, (q * .725, .05, .64), (.04, .70, .30), .3, .3, 26); K.i(jk, (q * .725, .95, .64), (.04, .60, .30), .3, .3, 26); K.p(lp, [(q * .74, -.98, .93), (q * .66, -.45, 1.40)], .032, .032, 10, False); K.k(lp, q * .735, .42, 1.17, .05, .10, .52, bv=.015); K.k(lp, q * .72, 1.42, 1.15, .06, .16, .56, bv=.02); K.k(lp, q * .69, .45, 1.415, .07, 1.95, .07, bv=.025)
        if atap: K.i(lp, (0, .45, 1.47), (1.40, 2.0, .10), .25, .3, 50); K.k(lp, 0, -.46, 1.42, 1.36, .08, .06, bv=.02)
        K.k(lp, 0, 1.50, 1.42, 1.36, .10, .06, bv=.02); K.k(pl, 0, 1.50, .82, 1.46, .06, .22); K.jadi('kabin'); e = s.st = empty('setir', (s.XS, -.50, .86)); e.rotation_euler.x = math.radians(-62); K = Rakit(e); K.p(pl, [(.185 * cos(a), .185 * sin(a), 0) for a in np.linspace(0, 2 * pi, 41)], .0145, n=12, halus=False); K.i(pl, (0, 0, -.015), (.15, .11, .05), .5, .5, 26); [K.p(pl, [(.05 * cos(a), .05 * sin(a), -.012), (.18 * cos(a), .18 * sin(a), 0)], .013, n=8, halus=False) for a in (0, pi, -pi / 2)]; K.p(pl, [(0, 0, -.03), (0, 0, -.32)], .03, halus=False); K.jadi('setir'); s.sp = empty('spion', (0, -.42, 1.335)); K = Rakit(s.sp); K.i(pl, (0, 0, 0), (.235, .035, .070), .3, .35, 34); K.p(pl, [(0, -.01, .02), (0, -.05, .085)], .008, halus=False); K.jadi('spion'); cm = mesh('kaca_sp', [(-.105, .0186, -.026), (.105, .0186, -.026), (.105, .0186, .026), (-.105, .0186, .026)], [(3, 2, 1, 0)], mat('cermin_sp', (.42, .47, .46), .05, metal=.9, fog=False), s.sp); [o.__setitem__('tempel', 1) for o in bpy.context.scene.objects if o.type == 'MESH']
        TP._tanah(-30, 30, -40, 40, z=-.62, rumput=0, benih=seed); balok_([(0, 0, -.60, 4.4, 80, .02)], bahan('tembok', (.085, .085, .085), rough=.9), 'aspal'); g = random.Random(seed); a = [P.pohon(-5, 0, gaya='rindang', seed=seed, tinggi=6), P.pohon(5, 0, gaya='rindang', seed=seed + 2, tinggi=7)]; s.ph = [(a[i % 2].e if i < 2 else PR.salin(a[i % 2], 0, 0, -.6, g.uniform(0, 360), g.uniform(.8, 1.2)), (1 if i % 2 else -1) * g.uniform(3.9, 8.5), i * 60 / 26 - 30) for i in range(26)]
        light('AREA', (-2.4, -1.4, 2.2), 85, PG, 1.4, target=(0, .5, .9), gl=False); light('AREA', (2.4, .2, 2.0), 60, PG, 1.4, target=(0, .7, .9), gl=False); light('AREA', (0, -2.4, 2.0), 60, PG, 1.4, target=(0, .4, .9), gl=False)
    def jalan(s, t):
        for o, x, y0 in s.ph: o.location = (x, (y0 + s.laju * t + 30) % 60 - 30, -.62)
        s.st.rotation_euler.z = 0
    def dudukkan(s, n, t, x, depan=True): PO.duduk_tepi(n, 'sitting-idle', t * .4, x, (.06 if depan else s.YB + .06), (s.ZD if depan else s.ZB) + .03, 0, tepi=.22 if depan else .24); upd()
    def nyetir(s, a, t):
        e = s.st; upd(); M = e.matrix_world
        for k, g in (('l', 1), ('r', -1)): w = -pi / 2 + g * 1.15 + .04 * sin(t * 1.3); c = M @ Vector((.185 * cos(w), .185 * sin(w), 0)); tn = (M.to_3x3() @ Vector((-sin(w), cos(w), 0))).normalized() * g; n_ = (M.to_3x3() @ Vector((0, 0, 1))).normalized(); rd = (M.to_3x3() @ Vector((cos(w), sin(w), 0))).normalized(); F = (-n_ * .75 - rd * .65).normalized(); N_ = (-rd * .75 + -n_ * -.0 - n_ * .3); tgn(a, k, c - F * .020 + rd * .020 + n_ * .012, F, -rd * .9 - n_ * .35, siku=(g * .6, .3, -.9)); a.jari(k, 58, 36)
def s18b():
    K = Kabin(laju=0); e, m = dinda((0, 0, 0), 0, False), lastri(); c = Cam(37); isi((-.2, -.6, 1.3), (0, 1, 1), 3.5, PG, .5)
    def u(t, d): K.jalan(1.3); sandar(K, m, e, t, ease((t - .15) / 1.1)); m.ekspresi(sedih=.2, kedip=.55 + .45 * ease((t - .8) / .8)); e.ekspresi(sedih=.4, kedip=kd(t)); m.rambut(t, 0); e.rambut(t, 0); kam(c, t, d, (.0, -.62, 1.17), (.08, 1.0, .94), (.0, .05, 0), .003)
    return u
XM, XD = -.18, .33
def sandar(K, m, e, t, q=1):
    """Mbah Lastri di tengah bangku, kepalanya bersandar ke bahu kanan Dinda."""
    K.dudukkan(e, t, XD, False); K.dudukkan(m, t * .2, XM, False); [m.putar(s_, 4, v * q) for s_, v in (('spine_01', 5), ('spine_02', 6), ('spine_03', 6))]; m.kepala(x=6 + 6 * q, y=24 * q, z=8 * q); e.kepala(x=6, z=-14, y=-4); upd()
    for k, g in (('l', 1), ('r', -1)): p = titik(e, 'pelvis', False); tgn(e, k, p + Vector((g * .13, -.33, .125)), (-g * .25, -.95, -.10), (0, .05, -1), siku=(g * .7, .5, -.4)); e.jari(k, 14, 10); p = titik(m, 'pelvis', False); tgn(m, k, p + Vector((g * .075, -.27, .130)), (-g * .35, -.9, -.12), (0, .05, -1), siku=(g * .7, .5, -.4)); m.jari(k, 16, 12)
def _setir(cam, tj, lens, mata_=None, lega=0, t0=0):
    K = Kabin(); a = ayu((0, 0, 0), 0, False); c = Cam(lens); isi((.4, -.7, 1.35), (-.38, .1, 1.1), 2.6, PG, .5)
    def u(t, d):
        K.jalan(t + t0); K.dudukkan(a, t, K.XS); a.putar('spine_02', 3); K.nyetir(a, t); a.kepala(z=2 * sin(t * .8), x=0); a.ekspresi(sedih=.22, senyum=lega * ease((t - .8) / 1.2), kedip=max(.18, kd(t)))
        if mata_: q = ease((t - .7) / .4); lirik(a, .0007 * q, .0005 * q); a.kepala(z=9 * q, x=-3 * q); a.ekspresi(sedih=.15, kaget=.30 * ease((t - 1.3) / .4), takut=.3 * ease((t - 1.3) / .4), kedip=kd(t) if q < .1 else 0)
        a.rambut(t, .1); kam(c, t, d, cam, tj, (0, .04, 0), .004)
    return u
def s19a(): return _setir((.48, -.40, 1.24), (-.38, -.22, 1.02), 24)
def s19b(): return _setir((.00, -.94, 1.30), (-.38, .10, 1.14), 42, lega=.35, t0=3)
def s20a(): return _setir((-.02, -.90, 1.22), (-.30, .12, 1.16), 38, mata_=True, t0=6)
class Bingkai:
    """Spion di depan lensa: rangka hitam dengan lubang kaca, di baliknya kaca depan yang kabur. ikut(c) tiap frame."""
    def __init__(s, w=.250, h=.128, jarak=.62):
        s.j = jarak; s.e = empty('bingkai'); n = 96; a = np.linspace(0, 2 * pi, n, endpoint=False); f = lambda v, e: np.sign(v) * np.abs(v) ** e; R = lambda W_, H_, e: np.stack([W_ / 2 * f(np.cos(a), e), H_ / 2 * f(np.sin(a), e)], 1); pl = mat('sp_r', (.018, .018, .020), .45, fog=False); P0, P1, P2 = R(w, h, .45), R(w + .030, h + .030, .5), R(1.6, 2.6, .3)
        L = [(P0, -.004), (P0, .012), ((P0 + P1) / 2, .018), (P1, .008), (P1, -.02)]; V = np.concatenate([np.c_[p, np.full(n, z)] for p, z in L]); mesh('sp_ring', V, [(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for i in range(len(L) - 1) for j in range(n)], pl, s.e)
        bg = mat('sp_bg', (.045, .055, .052), 1, emit=(.20, .25, .235), power=.10, color2=(.05, .07, .06), nscale=2.5, fog=False); nt = bg.node_tree; V = np.concatenate([np.c_[P1 * .99, np.full(n, -.03)], np.c_[P2, np.full(n, -.03)]]); mesh('sp_bg', V, [(j, n + j, n + (j + 1) % n, (j + 1) % n) for j in range(n)], bg, s.e); at_ = mat('sp_atap', (.05, .048, .045), .9, fog=False); mesh('sp_at', [(-.9, .14, -.012), (.9, .14, -.012), (.9, 1.4, -.012), (-.9, 1.4, -.012)], [(0, 1, 2, 3)], at_, s.e); tube([(0, h / 2 + .01, -.01), (0, h / 2 + .09, -.02)], .011, pl, s.e, 10); [o.__setitem__('tempel', 1) for o in s.e.children]; [setattr(o, 'visible_shadow', False) for o in s.e.children]
        s.l = light('AREA', (.3, .3, .35), 1.6, PG, .4, s.e, target=None, gl=False) if 0 else None
    def ikut(s, c): upd(); s.e.matrix_world = c.o.matrix_world @ Matrix.Translation((0, 0, -s.j)); upd()
def _panggung_akhir(m, t, y=9.62, x=.0, **k): nari(m, t, x, y, 0, tempo=.85, kuat=1.0, putar=.7, lantai=.32, **k); m.ekspresi(kedip=1, senyum=.2); selesai(m, t)
def _sanggar_jauh():
    H = Depan('siang', buka=112, lampu=1.0); m = lastri(); m.bungkuk_tua = 0; light('AREA', (0, 8.7, 1.8), 6, KG, .5, target=(0, 9.7, 1.2), gl=False); balok_([(0, 10.2, .309, 9, 2.4, .02)], bahan('kayu', (.120, .066, .036)), 'lantai_d'); light('POINT', (.3, 9.35, 2.25), 3, KG, .10, gl=False); return H, m
def s20b():
    H, m = _sanggar_jauh(); B_ = Bingkai(); c = Cam(33)
    def u(t, d): H.angin(t, .8); _panggung_akhir(m, t + .4); y = 1.2 - 1.35 * t; x, z = shake(t * 1.6, .010); c.at((.10 + x, y, 1.72 + z), (.02, 9.0, 1.55)); B_.ikut(c)
    return u
def s21a():
    H, m = _sanggar_jauh(); c = Cam(47); isi((-1.6, 6.0, 2.6), (0, 9.4, 1.4), 7, PG, .8)
    def u(t, d): H.angin(t, .8); _panggung_akhir(m, t + .8); kam(c, t, d, (-.42, .90, 1.62), (.02, 9.4, 1.42), (.06, .55, -.01), .003)
    return u
def s21b():
    H, m = _sanggar_jauh(); c = Cam(50); isi((-1.0, 7.2, 1.9), (0, 9.5, .9), 5, KG, .6)
    def u(t, d): H.angin(t, .8); _panggung_akhir(m, t + 3.2, geser=.08); kam(c, t, d, (.22, 4.55, 1.16), (.0, 9.55, 1.12), (-.03, .40, -.02), .003)
    return u
def _belakang(cam, tj, lens, sh, t0, tunduk):
    K = Kabin(depan=False); e, m = dinda((0, 0, 0), 0, False), lastri(); c = Cam(lens); isi((-.2, -.6, 1.3), (.1, 1, 1), 3.2, PG, .5)
    def u(t, d): K.jalan(t + t0); sandar(K, m, e, t * .3); q = tunduk(t); e.kepala(x=8 + 12 * q, z=-26 + 6 * q, y=0); ucap_tokoh(e, 'DINDA', sh, t, sedih=.45, takut=.40); lirik(e, -.0010, -.0012 * q); m.ekspresi(kedip=1); m.rambut(t, 0); e.rambut(t, 0); kam(c, t, d, cam, tj, (.0, .05, 0), .004)
    return u
def s22a(): return _belakang((-.02, -.55, 1.17), (.08, 1.0, .95), 38, 's22a', 9, lambda t: 0)
def s22b(): return _belakang((-.12, -.16, 1.16), (.13, 1.02, 1.03), 38, 's22b', 12, lambda t: ease((t - .3) / .7))
def s22c():
    K = Kabin(depan=False); e, m = dinda((0, 0, 0), 0, False), lastri(); c = Cam(48); isi((-.6, .1, 1.35), (-.15, .75, .65), 1.8, PG, .4)
    def u(t, d): K.jalan(t + 15); sandar(K, m, e, t * .1); p = titik(m, 'pelvis', False); tangan_kasur(m, t + .3, None, di=(p.x - .035, p.y - .27, p.z + .185)); m.ekspresi(kedip=1); m.rambut(t, 0); e.rambut(t, 0); kam(c, t, d, (-.38, -.18, 1.08), (-.14, .70, .66), (.02, .05, -.02), .002)
    return u
# ---------- sampul
def s90c():
    S = Sanggar(isian=1.1, tiang=(0, 1, 2)); g = Gong(); m, r = lastri(), ratih(); pk = PemukulGong(); isi((1.0, 4.2, 2.1), (2.3, 6.7, 1.4), 27, KG, .7); isi((3.7, 4.4, 2.1), (2.5, 6.7, 1.4), 20, BH, .6); c = Cam(42)
    def u(t, d): S.G.main(.4, CC4); g.gantung(S, 0, 0); siap(m, 0, 2.02, 6.58, pi / 2 - .45); m.r.location.z += .18; upd(); b = titik(m, 'upperarm_r', False); pegang_pemukul(m, 'r', pk, b + Vector((.02, -.12, .24)), (-.15, .10, 1)); tgn(m, 'l', titik(m, 'upperarm_l', False) + Vector((.05, -.06, -.36)), (.1, -.3, -.9), (0, -1, 0), siku=(-.3, .8, -.4)); nari(r, 1.75 * 2, 2.70, 6.60, -pi / 2 + .55, kuat=.5, putar=0, geser=0, lantai=.18); r.kepala(z=-14, x=6); m.kepala(z=-10, x=-8); m.ekspresi(sedih=.5, takut=.2); wajah_ratih(r); m.rambut(0, 0); selesai(r, 0); c.at((2.05, 3.62, 1.66), (2.36, 6.7, 1.44))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
