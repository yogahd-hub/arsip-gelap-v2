"""Syal Ibu Mertua Part 3. Memakai sim1 dan sim2. Baru di sini: badan Rena tanpa kepala dengan cahaya lampu yang merayap (Rayap), rambut basah yang merayap di ambang jendela (RambutAmbang), dan wajah kuyang yang akhirnya terlihat (_kuyang_jendela)."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); _B = os.path.dirname(_D)
import importlib.util as _iu
def _muat_(nm, f):
    if nm not in sys.modules: q = _iu.spec_from_file_location(nm, f); m = _iu.module_from_spec(q); sys.modules[nm] = m; q.loader.exec_module(m)
    return sys.modules[nm]
S2 = _muat_('sim2_s', _B + '/sim2/scenes.py'); from sim2_s import *; from dasar_sim import *; import dasar_sim as DS
muat(_D); DUR = rencana('sim3')
KW = dict(kosong=6, penuh=0)
def kunci_saku(n, kc, t, k='l'):
    """Kunci besar dibawa di tangan k, menggantung di samping badan."""
    upd(); q = 1 if k == 'l' else -1; b = titik(n, 'upperarm_' + k, False); p = b + arah(n, (q * .06, -.16, -.40)); pegang_kunci(n, k, kc, p, arah(n, (0, -.75, -.5)), arah(n, (q, 0, 0)), siku=arah(n, (q * .5, .7, -.5)))
# ---------- s01-s02 mengambil kunci
def s01a():
    S = Rumah('malam', tanpa=('depan', 'kanan'), **KW); n = nadia(); kc = Kunci(skala=1.25); isi((-1.2, 1.9, 1.7), (-2.1, 2.62, 1.38), 5.5, KG, .4); isi((-1.0, 3.1, 1.6), (-2.1, 2.62, 1.35), 4, BH, .4); c = Cam(47); G = S.paku + Vector((.035, 0, -.080 * 1.25 - .02))
    def u(t, d): S.api(t); siap(n, t * .4, -1.74, 2.34, -pi / 2 - .45); q = ease((t - .55) / .35); w = ease((t - .95) / .9); p = G + Vector((.030 * q + .20 * w, -.06 * w, .055 * q - .12 * w)); a = .10 * sin(t * 7) * q * (1 - w); up = Vector((0, sin(a), -cos(a))); kc.di(p, up, (1, 0, 0)); g = p - up * .100; e_ = ease((t - .10) / .42); tgn(n, 'r', g + Vector((.088 + .10 * (1 - e_), .034, -.004 - .05 * (1 - e_))), (-1, -.22, .06), (.12, -1, -.2), siku=(.5, .5, -.8)); [n.tekuk('r', f_, a_ * (.35 + .65 * e_), b_, 26) for f_, a_, b_ in (('index', 34, 44), ('middle', 44, 50), ('ring', 54, 56), ('pinky', 60, 58))]; n.jempol('r', 40, 20); n.kepala(z=-6); n.ekspresi(takut=.3, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-1.38, 3.42, 1.64), (-2.00, 2.58, 1.36), (-.03, -.04, 0), .003)
    return u
def s01b():
    S = Rumah('malam', tanpa=(), **KW); n = nadia(); kc = Kunci(skala=1.25); isi((-.5, 3.3, 1.8), (-1.5, 2.4, 1.3), 6, KG, .4); isi((-.4, 1.7, 1.7), (-1.5, 2.4, 1.3), 4, BH, .4); c = Cam(47)
    def u(t, d): S.api(t); siap(n, t * .5, -1.50, 2.40, pi - .75); b = titik(n, 'upperarm_r', False); pegang_kunci(n, 'r', kc, b + arah(n, (.13, -.30, -.17)), arah(n, (.25, -.15, .95)), arah(n, (0, -1, 0)), siku=arah(n, (-.5, .3, -.9))); q = ease((t - .3) / .5); n.kepala(z=16 * q, x=4 * (1 - q)); lirik(n, .0009 * q, 0); n.ekspresi(takut=.35, kaget=.12, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-.52, 3.62, 1.46), (-1.46, 2.44, 1.22), (-.04, -.06, 0), .003)
    return u
def _lorong(lens, tanpa=(), **k): S = Rumah(lorong=k.pop('lorong', 1.0), tanpa=tanpa, **KW, **k); return S, nadia(), Kunci(skala=1.25), LampuM(), Cam(lens)
def s02a():
    S, n, kc, lp, c = _lorong(42); isi((-.4, 7.4, 1.9), (0, 5.6, 1.2), 6, BH, .5)
    def u(t, d): S.api(t); sikap(n, 'jalan', t + .2, dari=(-.08, 4.65), ke=(.02, 6.6), detik=4.2, gaya='hati-hati'); bawa_lampu(n, lp, t, 'r', maju=.30, turun=.16, luar=.08, dz=.27); kunci_saku(n, kc, t); n.ekspresi(takut=.3, kedip=kd(t)); n.kepala(z=5 * sin(t * 1.4)); n.rambut(t, .15); kam(c, t, d, (-.22, 7.75, 1.42), (.0, 5.4, 1.08), (0, .30, 0), .006)
    return u
def s02b():
    S, n, kc, lp, c = _lorong(35, lorong=1.1); isi((.3, 7.4, 2.2), (0, 8.9, 1.1), 7, KG, .5)
    def u(t, d): S.api(t); sikap(n, 'jalan', t + .4, dari=(.06, 5.3), ke=(.04, 7.3), detik=5.0, gaya='hati-hati'); bawa_lampu(n, lp, t, 'r', maju=.30, turun=.16, luar=.08, dz=.27); kunci_saku(n, kc, t); n.rambut(t, .15); kam(c, t, d, (-.34, 3.72, 1.56), (.04, 7.6, 1.10), (.02, .45, -.02), .006)
    return u
# ---------- s03 tas dan motor
def s03a():
    S = Rumah('malam', tanpa=(), **KW); pt = P.pintu(-.95, .09, 0, 180, gaya='tua', warna=(.105, .070, .042), ukuran=(.84, 2.0), tebal=.06); ts = tas_kain((.20, .13, .08)); n = nadia(); isi((-.2, 1.5, 1.4), (-.45, .35, .3), 9, KG, .4); isi((-1.5, 1.3, 1.2), (-.5, .4, .3), 6, BH, .5); c = Cam(31); T = Vector((-.22, .34, .555))
    def u(t, d): S.api(t); q = ease((t - .15) / .45); w = ease((t - .75) / .7); p = T + Vector((0, 0, .10 * (1 - q))); sikap(n, 'membungkuk', t, di=(.25, .50), rz=-pi / 2 - .15, kuat=.98 - .40 * w); upd(); ts.location = p; ts.rotation_euler = (0, .03 * sin(t * 6) * (1 - q), .25); h = p + Vector((.040, .01, .050)); h = h.lerp(h + Vector((.10, .06, .22)), w); tgn(n, 'r', h, (-.65, -.05, -.75), (0, .2, -1), siku=(.2, .8, .3)); n.jari('r', 58 - 34 * w, 30); n.rambut(t, 0); kam(c, t, d, (-.98, 1.12, .82), (-.22, .34, .36), (.04, -.04, 0), .003)
    return u
def s03b():
    H = Halaman('malam', kuat=1.25, rumput=2000); mo = PR.motor(1.05, 5.1, 0, 62, warna='hitam'); isi((-.6, 2.4, 2.6), (1.0, 5.0, .6), 60, BU, 1.0); isi((2.6, 3.4, 1.6), (1.0, 5.1, .6), 16, KG, .5); c = Cam(35)
    def u(t, d): H.angin(t, 1); kam(c, t, d, (-.95, 1.55, 1.30), (.85, 5.6, .98), (.16, .30, -.02), .005)
    return u
# ---------- s04-s05 bayi menangis, bergegas
def _jendela_lorong():
    j = P.jendela(-.845, 7.75, 0, 90, gaya='kotak', ukuran=(.70, .85), sengkang=1.15, warna=(.085, .055, .034), cahaya='malam'); light('AREA', (-.72, 7.75, 1.62), 9, BU, .5, target=(.3, 7.3, 1.35), gl=False); return j
def s04a():
    S, n, kc, lp, c = _lorong(33); _jendela_lorong(); isi((-.3, 8.6, 1.4), (.05, 7.1, 1.3), 5, KG, .4)
    def u(t, d): S.api(t); sikap(n, 'jalan', t + .5, dari=(.10, 5.9), ke=(.12, 7.05), detik=1.9, gaya='hati-hati'); bawa_lampu(n, lp, t, 'l', maju=.28, turun=.20, luar=.06, dz=.27); kunci_saku(n, kc, t, 'r'); n.ekspresi(takut=.35, kedip=kd(t)); n.rambut(t, .1); kam(c, t, d, (-.38, 8.35, .52), (.08, 7.0, 1.20), (0, -.05, .02), .004)
    return u
def s04b():
    S, n, kc, lp, c = _lorong(46); _jendela_lorong(); isi((-.45, 8.2, 1.7), (.1, 7.1, 1.4), 4, BU, .3)
    def u(t, d): S.api(t); siap(n, t * .4, .12, 7.05, pi); bawa_lampu(n, lp, t, 'l', maju=.28, turun=.22, luar=.06, dz=.27); kunci_saku(n, kc, t, 'r'); q = ease((t - .05) / .5); n.putar('spine_03', 0, 0, 10 * q); n.kepala(z=40 * q, x=-2); lirik(n, .0010 * q, 0); n.ekspresi(takut=.45, kaget=.35 * q, kedip=0 if t < 1.2 else kd(t)); n.rambut(t, .1); kam(c, t, d, (-.30, 8.42, 1.20), (.06, 7.1, 1.34), (.02, -.08, 0), .004)
    return u
def s05a():
    S, n, kc, lp, c = _lorong(40); isi((-.3, 8.6, 1.8), (0, 7.0, 1.3), 5, BH, .5)
    def u(t, d): S.api(t); sikap(n, 'jalan', t + .3, dari=(-.02, 5.2), ke=(.06, 8.0), detik=2.5); bawa_lampu(n, lp, t * 1.6, 'l', maju=.30, turun=.18, luar=.07, dz=.27); kunci_saku(n, kc, t, 'r'); n.ekspresi(marah=.16, takut=.2, kedip=kd(t)); n.rambut(t, .35); y = n.r.location.y; kam(c, t, d, (-.18, min(8.75, y + 2.0), 1.40), (.02, y, 1.10), (0, 0, 0), .009)
    return u
def s05b():
    S, n, kc, lp, c = _lorong(52); isi((-.4, 8.5, 1.7), (0, 7.0, 1.4), 4.5, KG, .4)
    def u(t, d): S.api(t); sikap(n, 'jalan', t + .3, dari=(-.02, 4.7), ke=(.04, 7.9), detik=4.4); bawa_lampu(n, lp, t * 1.6, 'l', maju=.30, turun=.18, luar=.07, dz=.27); kunci_saku(n, kc, t, 'r'); n.ekspresi(marah=.22, takut=.15, kedip=kd(t)); n.kepala(x=2); n.rambut(t, .35); h = kepala_(n, 0); x, z = shake(t, .008); c.at((h.x - .34 + x, h.y + 1.45, h.z - .02 + z), (h.x, h.y, h.z - .10))
    return u
# ---------- s06-s07 Bu Marni di kasur
def s06a():
    S, n, kc, lp, c = _lorong(33, pintu_m=86); light('AREA', (1.62, 7.45, 1.7), 12, BU, .5, target=(1.2, 7.0, .8), gl=False); isi((-.5, 5.6, 2.0), (.6, 7.1, 1.2), 6, KG, .5)
    def u(t, d): S.api(t); q = ease(t / 1.1); siap(n, t * .5, -.40, 5.75 + .28 * q, 2.55 - .12 * q); bawa_lampu(n, lp, t, 'l', maju=.26, turun=.20, luar=.02, dz=.27); kunci_saku(n, kc, t, 'r'); n.kepala(z=-14 * q); n.rambut(t, .05); kam(c, t, d, (-.52, 4.42, 1.52), (.55, 7.2, 1.10), (.06, .22, 0), .004)
    return u
def _marni_tidur(isian=1.2):
    K = Kamar('marni', tanpa=('depan', 'kiri'), isian=isian, bulan=1.2); m = marni(); sikap(m, 'tidur', 0, kasur=K.ks); upd(); s = Selimut_([m], K.XK - .52, K.XK + .52, K.YK - 1.0, K.YK + .22, K.ks.atas - .02, (.085, .050, .030), (.20, .14, .08)); return K, m, s
def s06b():
    K, m, s = _marni_tidur(); isi((-.2, 1.9, 1.6), (.85, 2.75, .7), 6, BU, .4); isi((-.1, 2.9, 1.3), (.85, 2.75, .7), 5, KG, .4); c = Cam(46); V0 = V3(s.o).copy(); p = titik(m, 'spine_03', False); D = np.exp(-((V0[:, 0] - p.x) ** 2 / .05 + (V0[:, 1] - p.y + .05) ** 2 / .06))
    def u(t, d): b = .5 - .5 * cos(t * 2 * pi / 2.7); sikap(m, 'tidur', 0, kasur=K.ks); m.putar('spine_03', -2.6 * b); upd(); v = V0.copy(); v[:, 2] += .020 * b * D; tulis(s.o, v); m.kepala(x=-5 + 2 * b, z=9); m.ekspresi(kedip=1, bicara=.16 + .20 * b); m.rambut(t, 0); kam(c, t, d, (.12, 2.18, 1.64), (.87, 2.86, .66), (.05, .07, -.03), .003)
    return u
def s07a():
    S, n, kc, lp, c = _lorong(50, pintu_m=62); isi((.55, 7.6, 1.7), (-.3, 6.5, 1.35), 5, BU, .4); isi((.5, 6.0, 1.6), (-.3, 6.5, 1.3), 4, KG, .4)
    def u(t, d): S.api(t); siap(n, t * .4, -.36, 6.45, 2.25); bawa_lampu(n, lp, t, 'l', maju=.26, turun=.24, luar=.0, dz=.27); kunci_saku(n, kc, t, 'r'); q = ease((t - .55) / .35); lirik(n, .0004 + .0015 * q, 0); n.kepala(z=-16 + 6 * q, x=3 - 3 * q); n.ekspresi(kaget=.20 + .45 * q, takut=.25 + .3 * q, kedip=0 if q > .02 else kd(t)); n.rambut(t, 0); h = kepala_(n, 0); x, z = shake(t, .003); c.at((h.x + .66 + x, h.y + 1.02, h.z + .01 + z), (h.x, h.y, h.z - .08))
    return u
def s07b():
    S, n, kc, lp, c = _lorong(38, pintu_m=62, lorong=1.1); isi((.35, 7.6, 2.1), (0, 8.95, 1.1), 7, KG, .4)
    def u(t, d): S.api(t); q = ease((t - .15) / .9); siap(n, t * .5, -.34, 6.40, 2.55 + .50 * q); bawa_lampu(n, lp, t, 'l', maju=.26, turun=.22, luar=.05, dz=.27); kunci_saku(n, kc, t, 'r'); n.kepala(z=10 * q); n.rambut(t, .05); kam(c, t, d, (.18, 4.62, 1.58), (-.06, 8.4, 1.08), (-.02, .32, 0), .004)
    return u
# ---------- s08-s09 membuka kamar Rena
def s08a():
    S = Rumah(tanpa=(), **KW); n = nadia(); kc = Kunci(skala=1.25); isi((-.62, 8.0, 1.6), (-.3, 8.9, 1.0), 9, KG, .3); isi((.4, 8.2, 1.5), (-.3, 8.9, 1.0), 5, BH, .3); c = Cam(47); tk = W('s08a', 'kubuka', .7)
    def u(t, d): S.api(t); siap(n, t * .4, -.12, 8.60, pi - .05); n.kepala(x=16, z=-8); memutar(n, S, kc, t, -92 * ease((t - tk + .1) / .40)); n.rambut(t, 0); kam(c, t, d, (-.60, 8.42, 1.58), (-.27, 8.88, .99), (.02, .03, -.03), .003)
    return u
def s08b():
    S = Rumah(tanpa=(), dalam=False, pintu_r=8, lorong=.8, **KW); n = nadia(); lp = LampuM(); isi((.35, 9.75, 1.8), (.12, 8.8, 1.35), 5.0, BU, .4); isi((-.45, 8.2, 1.3), (.14, 8.6, 1.35), 5, KG, .3); c = Cam(43)
    def u(t, d): S.api(t); q = ease(t / 1.0); S.pr.buka(14 + 38 * q); siap(n, t * .4, .27, 8.36 + .12 * q, pi); bawa_lampu(n, lp, t, 'l' if 0 else 'r', maju=.22, turun=.22, luar=-.10, dz=.27); n.putar('spine_03', 5); n.kepala(z=-26 + 8 * ease((t - .8) / .7), x=6, y=4); lirik(n, -.0010, -.0003); n.ekspresi(takut=.5, kaget=.25, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (.50, 10.30, 1.42), (.24, 8.7, 1.24), (-.02, -.10, 0), .004)
    return u
def _kamar_rena(**k): a = dict(tanpa=('depan',), buka=62, isian=.9, bulan=1.25); a.update(k); K = Kamar('rena', **a); [setattr(q.inputs['Emission Strength'], 'default_value', q.inputs['Emission Strength'].default_value * .28) for m in bpy.data.materials if m.name.startswith('langit_m') and m.node_tree for q in m.node_tree.nodes if 'Emission Strength' in q.inputs]; return K
def s09a():
    K = _kamar_rena(tanpa=(), pintu=78); n = nadia(); lp = LampuM(kuat=1.2); isi((.2, 1.5, 2.1), (1.0, .7, 1.1), 7, BU, .5); c = Cam(33)
    def u(t, d): sikap(n, 'jalan', t + .2, dari=(1.42, .70), ke=(.30, .78), detik=3.4, gaya='hati-hati'); bawa_lampu(n, lp, t, 'r', maju=.28, turun=.14, luar=.04, dz=.27); n.ekspresi(takut=.5, kaget=.15, kedip=kd(t)); n.kepala(z=10 * sin(t)); n.rambut(t, .1); kam(c, t, d, (-.80, 2.36, 1.52), (.72, .72, .98), (.05, -.04, 0), .004)
    return u
def s09b():
    K = _kamar_rena(); n = nadia(); lp = LampuM(); isi((.3, .3, 1.9), (-.3, 1.4, 1.1), 4, KG, .5); g = P.gorden(-.62, 3.10, 0 + 2.10, 0, 1.2, 1.2, (.36, .40, .40)); c = Cam(35)
    def u(t, d): g.buka(.52 + .08 * sin(t * 1.9)); K.j.buka(62 + 5 * sin(t * 1.5)); q = ease(t / d); siap(n, t * .7, -.10 - .10 * q, .80 + .32 * q, pi + .12); bawa_lampu(n, lp, t, 'l', maju=.28, turun=.14, luar=.04, dz=.27); n.kepala(z=-6 + 12 * q); n.rambut(t, .25); kam(c, t, d, (-.22, -1.15, 1.56), (-.46, 2.6, 1.22), (.0, .30, 0), .005)
    return u
# ---------- s10-s11 cuka dan perut
def _badan(**k): K = _kamar_rena(**k); return K, Badan(K)
def s10a():
    K, b = _badan(isian=1.1); e = P.ember(-.02, 1.72, 0, 0, warna=(.30, .26, .20), ukuran=.40, air=False); K_ = Rakit(empty('cuka_b')); ck = mat('cuka_air', (.20, .15, .06), .03, coat=1); air = grid_(ck, -.02, 1.72, .235); botol(.17, 1.98, 0, .0, putar=.4); botol(-.30, 1.95, 0, .3, putar=-.3); isi((-.7, 1.3, 1.1), (0, 1.75, .2), 6, KG, .3); isi((-.5, 2.7, 1.3), (0, 1.75, .2), 7, BU, .4); c = Cam(45)
    def u(t, d): b.napas(t); air(t); kam(c, t, d, (-.72, .92, .92), (.0, 1.76, .20), (.10, .05, -.02), .003)
    return u
def grid_(m, x0, y0, z, r=.180, n=30):
    """Permukaan cairan bundar dengan riak halus dari tengah: f(t)."""
    V = [(0, 0)] + [(r * i / 10 * cos(a), r * i / 10 * sin(a)) for i in range(1, 11) for a in np.linspace(0, 2 * pi, n, endpoint=False)]; F = [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)] + [(1 + i * n + j, 1 + (i + 1) * n + j, 1 + (i + 1) * n + (j + 1) % n, 1 + i * n + (j + 1) % n) for i in range(9) for j in range(n)]; o = mesh('cairan', [(x0 + a, y0 + b, z) for a, b in V], F, m); o['tempel'] = 1; A = np.array(V); R = np.hypot(A[:, 0], A[:, 1])
    def f(t): tulis(o, np.c_[A[:, 0] + x0, A[:, 1] + y0, z + .0022 * np.sin(R * 95 - t * 7) * np.exp(-R * 7)])
    return f
def s10b():
    K, b = _badan(); isi((-.6, 1.2, 1.7), (.85, 1.75, .6), 9, KG, .5); isi((-.5, 2.6, 1.8), (.85, 1.8, .6), 8, BU, .5); c = Cam(47)
    def u(t, d): b.napas(t + .6); kam(c, t, d, (-.86, 2.00, 1.42), (.88, 1.72, .56), (.10, -.10, -.02), .003)
    return u
def tangan_jatuh(b, t=0):
    """Tangan kanan badan Rena terkulai di tepi kasur. Kembalikan titik telapak."""
    n = b.n; p = Vector((.30, 2.52, .43 + .003 * sin(t * 1.8))); tgn(n, 'r', p, (-.22, -.28, -.93), (1, .1, -.2), siku=(-.7, -.3, .35)); n.jari('r', 20, 18); return p
def _genggam(n, b, t, q=1.0):
    """Nadia berlutut di samping kasur, dua tangan menggenggam tangan yang terkulai."""
    sikap(n, 'berlutut', t, di=(-.06, 2.26), rz=2.0); [n.putar(a_, 13) for a_ in ('spine_01', 'spine_02', 'spine_03')]; p = tangan_jatuh(b, t); upd(); w = p + Vector((-.035, -.035, -.075)); a = Vector((-.14, -.10, -.06)) * (1 - q); tgn(n, 'r', w + a + Vector((-.045, -.055, .010)), (.75, .60, -.10), (.6, -.7, .1), siku=(-.2, -.8, -.6)); n.jari('r', 34, 28); tgn(n, 'l', w + a + Vector((-.060, .055, .020)), (.80, -.45, -.05), (.45, .85, .1), siku=(-.7, .4, -.6)); n.jari('l', 34, 28); return p
def s11a():
    K, b = _badan(isian=1.0); n = nadia(); lp = LampuM((-.35, 2.42, 0), .9); isi((-.9, 2.4, 1.6), (.2, 2.1, .5), 6, KG, .4); isi((-.5, .9, 1.7), (.1, 2.3, .7), 13, BU, .4); c = Cam(43)
    def u(t, d): lp.api(t); b.napas(t); _genggam(n, b, t, ease((t - .1) / .7)); n.kepala(x=16, z=-6); n.rambut(t, 0); kam(c, t, d, (-.02, .92, 1.06), (.16, 2.38, .60), (.03, .08, -.02), .003)
    return u
def s11b():
    K, b = _badan(isian=1.0, tanpa=()); n = nadia(); lp = LampuM((-.35, 2.42, 0), .9); isi((.35, 2.35, 1.5), (-.2, 1.9, 1.0), 4.0, KG, .4); isi((.62, 2.0, .92), (.1, 2.25, 1.0), 5.0, KG, .3); isi((.7, 1.5, 1.2), (.1, 2.2, 1.0), 4, BU, .4); c = Cam(50)
    def u(t, d): lp.api(t); b.napas(t + 2); _genggam(n, b, t); q = ease((t - .4) / .8); n.kepala(x=12 - 6 * q, z=-8, y=5 * q); lirik(n, -.0004, -.0004); n.ekspresi(sedih=.35 * (1 - q) + .15, senyum=.30 * q, takut=.2 * (1 - q), kedip=kd(t)); n.rambut(t, 0); h = kepala_(n, 0); x, z = shake(t, .003); c.at((h.x + 1.08 + x, h.y - .30, h.z + .10 + z), (h.x, h.y, h.z - .09))
    return u
# ---------- s12-s13 lampu merayap, tidak ada kepala
class Rayap:
    """Cahaya lentera yang merayap di atas badan: di(y, k) = letak sepanjang kasur dan kuatnya."""
    def __init__(s, K, z=.62, k=5.5): s.K, s.z, s.k = K, z, k; s.L = light('POINT', (.45, 1.5, .5 + z), k, KG, .05, gl=False); s.L.data.use_shadow = True
    def di(s, y, t, k=1.0, x=.42): s.L.location = (x, y, s.K.ks.atas + s.z); s.L.data.energy = s.k * k * (1 + .05 * sin(t * 11) + .03 * sin(t * 17.3))
def _angkat(n, lp, t, q, k='r', y0=1.55):
    """Nadia berdiri di samping kasur, lentera di tangan k naik dan maju mengikuti q."""
    siap(n, t * .3, .02, y0, 2.50); n.putar('spine_02', 5 + 5 * q); upd(); b = titik(n, 'upperarm_' + k, False); p = b + Vector((.10 + .12 * q, .20 + .20 * q, -.36 + .22 * q)); tgn(n, k, p, (.55, .75, -.15), (.5, -.4, -.7), siku=(-.1, -.5, -1)); n.jari(k, 62, 36); T = n.telapak(k).translation; lp.e.location = (T.x + .02, T.y + .025, T.z - .27); lp.e.rotation_euler = (.04 * sin(t * 2.3), .05 * sin(t * 1.9), .4); lp.api(t); upd(); return lp.e.location
def s12a():
    K, b = _badan(isian=.55, bulan=.55, tanpa=()); n = nadia(); lp = LampuM(kuat=1.1); c = Cam(40)
    def u(t, d): b.napas(t); q = ease((t - .2) / (d - .3)); e = _angkat(n, lp, t, q); n.ekspresi(takut=.5, kaget=.2, kedip=kd(t)); n.kepala(x=10, z=-10); n.rambut(t, 0); x, z = shake(t, .003); c.at((1.10 + x, 2.72, 1.40 + z), (e.x - .10, e.y - .10, e.z + .30))
    return u
def s12b():
    K, b = _badan(isian=.28, bulan=.40, tanpa=('depan', 'kiri')); R = Rayap(K, .66, 6.0); isi((.1, 1.3, 2.2), (.9, 1.7, .5), 5, BU, .7); c = Cam(47)
    def u(t, d): b.napas(t + 2); q = ease(t / (d - .5)); y = 1.55 + .66 * q; R.di(y, t, x=.66); kam(c, t, d, (.02, 1.02 + .18 * q, 1.42), (.88, 1.80 + .34 * q, .62), (0, 0, 0), .003)
    return u
def s13a():
    K, b = _badan(isian=.55, bulan=.60, tanpa=('depan', 'plafon')); R = Rayap(K, .62, 6.5); isi((.2, 2.2, 1.9), (.9, 2.75, .55), 2.4, BU, .5); c = Cam(45)
    def u(t, d): b.napas(t); R.di(2.30 + .22 * ease(t / .5), t); kam(c, t, d, (.62, 1.72, 2.28), (.88, 2.44, .56), (.02, .06, -.16), .003)
    return u
def s13b():
    K, b = _badan(isian=.55, bulan=.60, tanpa=('depan', 'kiri')); R = Rayap(K, .50, 5.0); c = Cam(47)
    def u(t, d): b.napas(t + 2.5); q = ease(t / d); R.di(2.40 + .42 * q, t, x=.50); kam(c, t, d, (-.02, 2.20, 1.36), (.90, 2.88, .62), (.05, .10, -.02), .003)
    return u
def s13c():
    K, b = _badan(isian=.45, bulan=.60, tanpa=('depan', 'kiri')); R = Rayap(K, .46, 4.0); isi((1.3, 3.0, 1.2), (.9, 2.6, .6), 1.5, BU, .3); c = Cam(58)
    def u(t, d): b.napas(t + 4.2); R.di(2.44 + .03 * sin(t), t, 1 - .25 * ease((t - 1.0) / 1.5)); kam(c, t, d, (.10, 2.42, 1.22), (.90, 2.76, .60), (.05, .02, -.02), .003)
    return u
# ---------- s14-s15 terduduk
def bekap(n, w=1.0):
    """Dua telapak menutup mulut. w 0 = di depan dada."""
    upd(); H = n.m; pb = n.r.pose.bones['head']; M = n.r.matrix_world @ pb.matrix @ pb.bone.matrix_local.inverted(); R = M.to_3x3().normalized(); f, l, a = R @ Vector((0, -1, 0)), R @ Vector((1, 0, 0)), R @ Vector((0, 0, 1)); m = M @ Vector((0, H['cy'] - H['b'] * 1.02, H['mz'])); d = titik(n, 'spine_03', False) + arah(n, (0, -.26, .02))
    for k, g, dz, df in (('l', 1, -.004, .040), ('r', -1, -.018, .018)):
        F = (-l * g * .92 + a * .36 + f * .02).normalized(); p = m - F * .085 + f * df + a * dz; tgn(n, k, (d + l * g * .10).lerp(p, w), F, -f, siku=l * g * .7 - a * .8 + f * .1); n.jari(k, 10, 8)
def _lantai(n, t, x=-.42, y=1.62, rz=1.95): sikap(n, 'duduk lantai', t * .5, di=(x, y), rz=rz); upd()
def s14a():
    K, b = _badan(isian=1.0, tanpa=()); n = nadia(); lp = LampuM((-.02, 1.18, 0), 1.0); isi((.4, 2.6, 1.7), (-.4, 1.6, .7), 6, BU, .5); isi((.5, .7, 1.5), (-.4, 1.6, .7), 4, KG, .4); c = Cam(37)
    def u(t, d): lp.api(t); b.napas(t); q = ease(t / .45); _lantai(n, t); n.r.location.z += .16 * (1 - q); n.putar('spine_02', -8 + 12 * q); n.kepala(x=2, z=-6 + 1.2 * sin(t * 15)); bekap(n, .35 + .65 * ease((t - .1) / .5)); n.ekspresi(kaget=.8, takut=.7, kedip=0); n.rambut(t, .1); kam(c, t, d, (1.05, 1.02, 1.36) if 0 else (.28, .02, .98), (-.34, 1.55, .60), (-.03, .10, 0), .006)
    return u
def s14b():
    K, b = _badan(isian=.9, tanpa=()); n = nadia(); air_mata(n); isi((.3, 2.3, 1.3), (-.4, 1.6, .8), 3.4, BU, .4); isi((.3, 1.0, 1.1), (-.4, 1.6, .8), 2.8, KG, .4); c = Cam(56)
    def u(t, d): b.napas(t); _lantai(n, t + 2); n.kepala(x=0, z=-4 + 1.0 * sin(t * 15)); bekap(n); lirik(n, -.0006, .0004 + .0004 * sin(t * 9)); n.ekspresi(kaget=.65, takut=.8, sedih=.4, kedip=kd(t)); n.rambut(t, 0); h = kepala_(n, 0); x, z = shake(t, .004); c.at((h.x + .72 + x, h.y - .92, h.z + .02 + z), (h.x, h.y, h.z - .06))
    return u
def s15a():
    K, b = _badan(isian=.9, tanpa=()); n = nadia(); air_mata(n); isi((.4, 2.1, 1.3), (-.4, 1.6, .8), 3.6, BU, .4); isi((.2, .9, 1.1), (-.4, 1.6, .8), 3.0, KG, .4); c = Cam(60)
    def u(t, d): b.napas(t); _lantai(n, t + 4); q = ease((t - .2) / 1.0); n.kepala(x=2 + 6 * q, z=-6 - 8 * q, y=3 * q); lirik(n, -.0006 + .0002 * sin(t * 3), -.0006 * q); n.ekspresi(sedih=.75, takut=.4, kedip=kd(t)); n.rambut(t, 0); h = kepala_(n, 0); x, z = shake(t, .003); c.at((h.x + .84 + x, h.y - .70, h.z + .02 + z), (h.x, h.y, h.z - .08))
    return u
def s15b():
    S = Rumah(tanpa=('depan',), lorong=1.1, kosong=1, penuh=4); m = marni(); kc = Kunci(skala=1.25); isi((.4, 7.4, 2.0), (-.05, 8.6, 1.2), 11, BH, .5); isi((-.4, 6.6, 2.0), (-.05, 8.6, 1.1), 15, KG, .5); c = Cam(33)
    def u(t, d): S.api(t); siap(m, t * .4, -.02, 8.52, pi - .05); m.kepala(x=14, z=-10); memutar(m, S, kc, t, -80 * ease((t - .35) / .7)); m.rambut(t, 0); kam(c, t, d, (.30, 5.35, 1.60), (-.08, 8.7, 1.10), (-.03, .25, 0), .004)
    return u
# ---------- s16 garam tersibak
CL = (2.04, 2.22)
def _garam(lens, **k): H = Halaman('malam', kuat=1.15, rumput=700, buka_r=60); Garam(1.35, 2.95, 7.42, CL, N=3400); [setattr(q, 'hide_render', q.hide_render) for q in ()]; return H, Cam(lens)
def basah(y0=7.10, y1=7.90, seed=2, n=60):
    """Tanah basah bekas seretan: satu jalur tipis tidak rata yang melewati celah garam."""
    g = np.random.default_rng(seed); y = np.linspace(y0, y1, n); u = np.linspace(0, 1, n); w = .052 * np.sin(np.pi * u) ** .35; e = lambda: np.convolve(g.normal(0, .016, n + 6), np.ones(7) / 7 * 1.6, 'valid') ; c_ = 2.13 + .018 * np.sin(y * 9); a, b = c_ - w + e(), c_ + w + e(); V = [(q, h, .0022) for q, h in zip(a, y)] + [(q, h, .0022) for q, h in zip(b, y)]; o = mesh('basah', V, [(i, n + i, n + i + 1, i + 1) for i in range(n - 1)], mat('jejak_b', (.040, .034, .028), .22, coat=.6)); o['tempel'] = 1; o.visible_shadow = False
def s16a():
    H, c = _garam(43); basah(); isi((1.0, 6.2, 1.8), (2.1, 7.4, 0), 34, BU, .5); isi((3.1, 6.6, 1.5), (2.1, 7.4, 0), 15, KG, .4)
    def u(t, d): kam(c, t, d, (1.62 + .30 * ease(t / d), 6.55, 1.62), (1.90 + .22 * ease(t / d), 7.42, 0), (0, 0, -.10), .003)
    return u
def s16b():
    H, c = _garam(35); basah(); isi((.4, 5.2, 2.4), (2.1, 7.8, .9), 48, BU, .7); isi((3.4, 6.0, 1.4), (2.1, 7.7, .6), 12, KG, .4)
    def u(t, d): H.angin(t, 1); H.r.jr.buka(58 + 8 * sin(t * 1.8)); kam(c, t, d, (1.20, 4.75, .62), (2.12, 7.9, 1.02), (.08, .25, .04), .004)
    return u
def s16c():
    H, c = _garam(52); basah(); isi((1.3, 6.7, .9), (2.13, 7.42, 0), 13, BU, .3); isi((2.9, 6.9, .8), (2.13, 7.42, 0), 7, KG, .3)
    def u(t, d): kam(c, t, d, (1.72, 6.62, .62), (2.12, 7.42, .01), (.10, .14, -.06), .002)
    return u
# ---------- s17 yang pulang
class RambutAmbang:
    """Ujung rambut basah merayap melewati ambang jendela lalu turun di dinding. maju(t, q): q 0..1."""
    def __init__(s, x=-.62, y=3.2, z=1.0, N=330, seed=9):
        g = np.random.default_rng(seed); s.N, s.K, s.M = N, 30, 5; ku = np.linspace(-.27, .27, 9) + g.normal(0, .02, 9); kk = g.integers(0, 9, N); s.x = x + ku[kk] + g.normal(0, .011, N); s.ph = g.uniform(0, 6.28, (9, 2))[kk] + g.normal(0, .18, (N, 2)); s.r = g.uniform(.0022, .0046, N); s.pj = np.linspace(.70, 1.0, 9)[g.permutation(9)][kk] * g.uniform(.86, 1.0, N); s.y, s.z = y, z; s.gr = g.normal(0, .07, 9)[kk]; m = mat('rambut_basah', (.004, .0035, .0035), .22); K, M = s.K, s.M; s.o = mesh('rambut_basah', np.zeros((N * K * M, 3)), [(n * K * M + i * M + j, n * K * M + i * M + (j + 1) % M, n * K * M + (i + 1) * M + (j + 1) % M, n * K * M + (i + 1) * M + j) for n in range(N) for i in range(K - 1) for j in range(M)], m); s.o['tempel'] = 1
        s.jl = np.array([(y + .34, z - .26), (y + .16, z + .030), (y + .09, z + .026), (y - .10, z + .020), (y - .150, z + .010), (y - .162, z - .06), (y - .160, z - .42)]); L = np.r_[0, np.cumsum(np.hypot(*np.diff(s.jl, axis=0).T))]; s.L = L
    def maju(s, t, q):
        u = np.linspace(0, 1, s.K)[None]; U = u * (s.pj * (.42 + .58 * q))[:, None] * s.L[-1]; Y = np.interp(U, s.L, s.jl[:, 0]); Z = np.interp(U, s.L, s.jl[:, 1]); X = s.x[:, None] + s.gr[:, None] * u + .020 * np.sin(u * 9 + s.ph[:, :1] + t * 1.6) * u + .010 * np.sin(u * 23 + s.ph[:, 1:] - t * 2.1) * u; Z = Z + .004 * np.sin(u * 14 + s.ph[:, 1:] + t * 3) * (U < s.L[4]); C = np.stack([X, Y, Z], -1); d = np.gradient(C, axis=1); d /= np.linalg.norm(d, axis=2)[..., None] + 1e-9; e1 = np.cross(d, (1, 0, 0)); e1 /= np.linalg.norm(e1, axis=2)[..., None] + 1e-9; e2 = np.cross(d, e1); a = np.linspace(0, 2 * pi, s.M, endpoint=False); r = s.r[:, None] * (1 - .75 * u ** 2); tulis(s.o, (C[:, :, None] + r[..., None, None] * (np.cos(a)[None, None, :, None] * e1[:, :, None] + np.sin(a)[None, None, :, None] * e2[:, :, None])).reshape(-1, 3))
def s17a():
    K = _kamar_rena(tanpa=('depan', 'kanan')); Rb = RambutAmbang(); isi((.2, 2.3, 1.7), (-.6, 3.15, .95), 6.5, KG, .3); isi((-1.2, 2.2, 1.6), (-.6, 3.15, .95), 6, BU, .4); c = Cam(47)
    def u(t, d): Rb.maju(t, ease(t / (d + .2))); K.j.buka(62 + 4 * sin(t * 1.7)); kam(c, t, d, (-.16, 1.98, 1.44), (-.62, 3.14, .96), (-.03, .10, -.02), .003)
    return u
def _menoleh(sh, t0, lens, gelap=False):
    K = _kamar_rena(isian=.9, tanpa=()); n = nadia(); air_mata(n); lp = LampuM((-.05, 1.05, 0), .8); isi((.45, .75, 1.3), (-.4, 1.55, .8), 3.4, KG, .4); L = light('AREA', (-.62, 2.95, 1.7), 0, BU, .6, target=(-.42, 1.6, .8), gl=False); c = Cam(lens)
    def u(t, d):
        T = t + t0; lp.api(T); q = ease((t - .15) / .9) if not gelap else 1; _lantai(n, T, -.42, 1.50, 1.45); n.putar('spine_03', 0, 0, 12 * q); n.kepala(z=48 * q, x=2 - 6 * q); lirik(n, .0010 * q, .0003 * q); w = ease((t - .2) / .9) if gelap else 0; L.data.energy = 9 * (1 - .82 * w); n.ekspresi(takut=.6 + .2 * w, kaget=.25 * q + .45 * w, sedih=.2, kedip=0 if (q > .1 or gelap) else kd(t)); n.rambut(T, .05); h = kepala_(n, 0); x, z = shake(T, .003)
        c.at((h.x + .74 + x, h.y + .62 if 0 else h.y + .30, h.z + .10 + z), (h.x, h.y, h.z - .10)) if gelap else kam(c, t, d, (.62, 1.90, 1.02), (-.36, 1.52, .72), (-.04, -.02, 0), .004)
    return u
def s17b(): return _menoleh('s17b', 5, 40)
def s17c(): return _menoleh('s17c', 7, 50, True)
# ---------- s18 kepala Rena
KY = Vector((-.62, 3.40, 1.68))
def _mata_gelap(n):
    """Rongga mata gelap di atas kulit pucat kuyang."""
    H = n.m; h = H['hS']; e = V3(n.o['mata']); ex = float(np.abs(e[:, 0]).mean())
    def f(q, v): X = q.xyz(v); m = q.m; d = m('ADD', m('POWER', m('DIVIDE', m('SUBTRACT', m('ABSOLUTE', X[0]), ex), .029 * h), 2), m('POWER', m('DIVIDE', m('SUBTRACT', X[2], H['ez'] - .003), .024 * h), 2)); return m('MULTIPLY', m('MULTIPLY', m('POWER', m('MAXIMUM', m('SUBTRACT', 1, d), 0), .8), .93), m('LESS_THAN', X[1], H['cy']))
    DS._sela(n.o['kulit'], (.016, .008, .010), f)
def _kuyang_jendela(sh, lens, isian=.9):
    K = _kamar_rena(isian=isian, tanpa=('depan',), buka=84, bulan=.9); mat('untaian', (.034, .0062, .0056), .22, color2=(.014, .003, .003), nscale=12, coat=.5, bump=.5, bscale=50); k = Kuyang(muka=True, cahaya=0); _mata_gelap(k.n); light('AREA', (-1.15, 2.75, 1.95), 1.5, BU, .35, target=tuple(KY), gl=False); light('AREA', (.05, 2.55, 1.25), .35, KG, .35, target=tuple(KY), gl=False); light('AREA', (-.55, 1.9, 1.15), 5.0, BH, .35, target=(-.62, 3.3, 1.12), gl=False).data.__setattr__('spread', math.radians(38)); light('AREA', (-.9, 4.6, 2.3), 12, BU, .6, target=tuple(KY + Vector((0, 0, -.2))), gl=False); bpy.context.view_layer.update(); [setattr(o, 'hide_render', True) for o in bpy.context.scene.objects if o.type == 'MESH' and o.matrix_world.translation.y > 5]; return K, k, Cam(lens)
def _ucap_kuyang(k, sh, t, tj, **e): n = k.n; ucap_tokoh(n, 'RENA', sh, t, **e)
def s18a():
    K, k, c = _kuyang_jendela('s18a', 54); n = nadia(); lp = LampuM((-.02, 1.35, 0), .9)
    def u(t, d): lp.api(t); _lantai(n, t, -.40, 1.42, 2.95); n.kepala(x=-14, z=2 + 1.2 * sin(t * 14)); n.rambut(t, .1); q = ease(t / 1.2); p = KY + Vector((.02 * sin(t * .9), .16 * (1 - q), .035 * sin(t * 1.5) - .06 * (1 - q))); k.di(t, p, .06, 13, 5 * sin(t * .8), (.10 * sin(t * 1.1), -.10 * exp_(t), 0)); k.n.tiup = (.16 * sin(t * 1.3), .42, .05); lirik(k.n, 0, -.0006); _ucap_kuyang(k, 's18a', t, None, senyum=.6); k.rambut(t, .75); kam(c, t, d, (-.12, -.62, 1.16), (-.58, 2.9, 1.40), (.0, .28, .02), .004)
    return u
def exp_(t): return math.exp(-t * 2.5)
def s18b():
    K, k, c = _kuyang_jendela('s18b', 50)
    def u(t, d): p = KY + Vector((.02 * sin(t * .9 + 1), -.02, .025 * sin(t * 1.5 + 1))); k.di(t, p, .12, 12 + 2 * sin(t), 7 * sin(t * .8 + .8), (.10 * sin(t * 1.1 + 1), 0, 0)); k.n.tiup = (.16 * sin(t * 1.3 + 1), .42, .05); lirik(k.n, .0003, -.0007); _ucap_kuyang(k, 's18b', t, None, senyum=.75); k.rambut(t + 3, .7); kam(c, t, d, (-.18, 1.78, 1.50), (-.62, 3.3, 1.53), (-.05, .22, .01), .003)
    return u
# ---------- s19 pilihan
def s19a():
    K = _kamar_rena(tanpa=(), isian=.9); n = nadia(); air_mata(n); isi((.25, 2.6, 1.5), (-.3, 1.7, 1.3), 4, BU, .4); isi((.4, 1.2, 1.4), (-.3, 1.7, 1.3), 3, KG, .4); c = Cam(46)
    def u(t, d): siap(n, t * .5, -.32, 1.45, 2.75); a = sin(max(0, t - .3) * 2.4); n.kepala(z=-20 + 14 * a, x=2); lirik(n, -.0010 + .0006 * a, 0); n.ekspresi(takut=.65, kaget=.35, kedip=kd(t)); n.rambut(t, .1); h = kepala_(n, 0); x, z = shake(t, .004); c.at((h.x + .72 + x, h.y + 1.05, h.z + .02 + z), (h.x, h.y, h.z - .12))
    return u
def s19b():
    K = _kamar_rena(tanpa=('depan',), buka=62, isian=1.1); n = nadia(); Rb = RambutAmbang(N=240); isi((.3, 1.6, 1.9), (-.6, 3.1, 1.4), 7, KG, .4); isi((-1.2, 1.8, 1.8), (-.6, 3.1, 1.4), 6, BU, .4); c = Cam(37)
    def u(t, d): Rb.maju(t + 4, .95); K.j.buka(62 + 4 * sin(t * 1.6)); q = ease(t / 1.4); siap(n, t * .5, -.10, 2.22 + .10 * q, pi + .30); n.putar('spine_02', 6 * q); upd(); b = titik(n, 'upperarm_l', False); tgn(n, 'l', b + Vector((-.16 - .04 * q, .28 + .18 * q, -.06 + .10 * q)), (-.35, .9, .25), (-.2, -.3, -.9), siku=(-.6, -.2, -.8)); n.jari('l', 14, 12); n.kepala(z=8); n.rambut(t, .1); kam(c, t, d, (-.66, -.62, 1.50), (-.60, 3.1, 1.40), (0, .22, 0), .004)
    return u
def s19c():
    S = Rumah('malam', lorong=1.1, sekat=(0, 1), tanpa=('depan', 'kiri'), **KW); isi((-1.2, 6.2, 1.9), (.85, 7.1, 1.1), 11, KG, .6); isi((-1.0, 7.9, 1.8), (.85, 7.1, 1.1), 8, BH, .5); c = Cam(35)
    def u(t, d): S.api(t); kam(c, t, d, (-2.75, 7.1, 1.38), (.88, 7.1, 1.06), (.28, 0, -.02), .003)
    return u
# ---------- sampul
def s90c():
    K, b = _badan(isian=1.15, bulan=1.0, tanpa=('depan', 'plafon')); n = nadia(); lp = LampuM(kuat=1.2); R = Rayap(K, .60, 6.5); isi((-.2, .6, 1.9), (.1, 1.9, 1.3), 6, KG, .4); isi((.5, 1.4, 2.1), (.9, 2.7, .6), 5, BU, .5); c = Cam(33)
    def u(t, d): b.napas(1.7); R.di(2.55, 1, x=.50); siap(n, 0, .02, 2.42, 1.62); n.putar('spine_02', 8); upd(); q = titik(n, 'upperarm_r', False); p = q + Vector((.27, .10, -.10)); tgn(n, 'r', p, (.9, .25, -.1), (.2, -.4, -.9), siku=(-.2, -.6, -1)); n.jari('r', 62, 36); T = n.telapak('r').translation; lp.e.location = (T.x + .03, T.y, T.z - .27); lp.api(1); n.kepala(x=16, z=-12); n.ekspresi(kaget=.75, takut=.7, kedip=0); n.rambut(0, 0); c.at((.66, 1.62, 2.86), (.53, 2.60, .80))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
