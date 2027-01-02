"""Jangan Berhenti Nari Part 3. Memakai jbn1 dan jbn2. Baru di sini: tangan Mbah Lastri menari dari kasur (tangan_kasur, dipakai lagi di Part 5), pemukul jatuh, badan Bagas diambil."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); _B = os.path.dirname(_D)
import importlib.util as _iu
def _muat_(nm, f):
    if nm not in sys.modules: q = _iu.spec_from_file_location(nm, f); m = _iu.module_from_spec(q); sys.modules[nm] = m; q.loader.exec_module(m)
    return sys.modules[nm]
S1 = _muat_('jbn1_s', _B + '/jbn1/scenes.py'); from jbn1_s import *; S2 = _muat_('jbn2_s', _B + '/jbn2/scenes.py'); from jbn2_s import rombongan, menari, _ranjang, _depan; from dasar_jbn import *; import dasar_jbn as DS; isi = S1.isi; W = S1.W
muat(_D); DUR = rencana('jbn3')
CC = (0, 3.95); RG = dict(ayu=(.02, 4.92), dinda=(-.88, 3.45), bagas=(.90, 3.42))      # lingkaran kecil, menghadap ke tengah
def _ke(p, q=CC): return yaw((*p, 0), (*q, 0))
def melingkar(A, t, lemas=.15, tempo=1.0, muka_=True, **kw):
    for i, (k, n) in enumerate(A.items()): nari(n, t - .08 * i, *RG[k], _ke(RG[k]), tempo=tempo, lemas=lemas * (1.9 if k == 'bagas' else 1), kuat=.8, putar=.45, **kw); muka_ and n.ekspresi(takut=.35, sedih=.2, kedip=kd(t, i)); selesai(n, t)
def sunyi(S, t=0): S.G.jatuh(9, 0); S.G.goyang(t, .4)
def airmata(n, k=1.0):
    am = mat('air_mata_n', (.66, .72, .74), .04, coat=1); H = n.m; s = H['hS']; e = empty('airmata'); v = np.empty(len(n.o['kulit'].data.vertices) * 3, np.float32); n.o['kulit'].data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); v = v[v[:, 1] < H['cy']]
    for q in (-1, 1):
        for x, z, r in ((.031, -.020, .0062), (.034, -.036, .0080), (.034, -.055, .0050)): p = v[np.argmin((v[:, 0] - q * x * s) ** 2 + (v[:, 2] - H['ez'] - z * s) ** 2 + .15 * (v[:, 1] - H['cy'] + H['b']) ** 2)]; ball((p[0], p[1] - .0004, p[2]), (.0022, .0018, r), am, e, 3)
    pasang(n, 'head', e); return e
def tangan_kasur(m, t, K, di=None):
    """Mbah Lastri menari dengan tangan kanannya saja di atas selimut: pergelangan berputar, jari menekuk dan membuka bergiliran. di = tempat pergelangan (kalau tidak di kasur)."""
    b = titik(m, 'pelvis', False); a = t * 1.35; b = Vector(di) if di is not None else Vector((b.x - .06, b.y + .18, K.ks.atas + .36)); p = b + Vector((.035 * sin(a), .02 * cos(a), .025 * sin(a * 1.0 + .8))); w = .55 * sin(a); tgn(m, 'r', p, (.25 + .35 * w, -.75, .42 + .25 * w), (-.35 - .3 * w, -.25, -.75), siku=(-.9, .1, -.5))
    for i, j in enumerate(('index', 'middle', 'ring', 'pinky')): g = .5 + .5 * sin(a * 1.6 - i * .75); m.tekuk('r', j, -6 + 46 * g, 4 + 48 * g, 2 + 28 * g)
    m.jempol('r', 30 + 14 * sin(a * 1.6), 14)
def _kamar_l(tanpa=('depan', 'kiri')): K = KamarT(lastri_=True, tanpa=tanpa); return K
def _selimut(m, y1=2.62): return Selimut_([m], .24, 1.32, 1.45, y1, .44, (.13, .10, .07), (.26, .20, .13))
# ---------- s01-s02
def s01a():
    S = Sanggar(); A = [dinda((-.85, 3.7, 0), pi), ayu((0, 3.6, 0), pi), bagas((.85, 3.75, 0), pi)]; isi((-1.2, 1.4, 2.5), (0, 3.8, 1.0), 30, KG, 1.0); c = Cam(27)
    def u(t, d): S.G.diam(t); [(siap(n, t * .5 + i, x, y, pi + o), n.kepala(z=5 * sin(t * 1.1 + i)), juntai(n, t, .1)) for i, (n, x, y, o) in enumerate(zip(A, (-.85, 0, .85), (3.7, 3.55, 3.75), (-.05, 0, .05)))]; kam(c, t, d, (.42, -.55, 1.62), (.02, 5.0, 1.02), (-.08, .40, -.03))
    return u
def _ikat(n, t, d):
    upd(); p = n.r.matrix_world @ n.r.pose.bones['pelvis'].matrix @ n.r.data.bones['pelvis'].matrix_local.inverted() @ Vector((n.sl.sx, -n.sl.depan - .012, n.sl.zp - .01)); f, l = arah(n, (0, -1, 0)), arah(n, (1, 0, 0)); q = sin(t * 3.4); w = .055 + .040 * max(0, q)
    for k, g in (('l', 1), ('r', -1)): tgn(n, k, p + l * g * w + f * (.055 + .012 * q * g) + UP * (.012 * g * q - .02), -l * g * .80 + f * .25 - UP * .25, -f * .6 - UP * .5 * g * q - l * g * .3, siku=l * g * .9 - UP * .5); n.jari(k, 38 + 14 * q, 30)
def s02a():
    S = Sanggar(); S.G.diam(); n = ayu((0, 3.6, 0), 0); isi((-.6, 2.5, 1.5), (0, 3.5, 1.0), 5, KG, .4); isi((.9, 2.7, 1.4), (0, 3.5, 1.0), 5, BH, .4); c = Cam(52)
    def u(t, d): siap(n, t * .3, 0, 3.6, .1); n.kepala(x=26); _ikat(n, t, d); juntai(n, t, 0); kam(c, t, d, (-.52, 2.35, 1.22), (.04, 3.46, .96), (.06, .08, -.01), .003)
    return u
def s02b():
    S = Sanggar(); S.G.diam(); n = ayu((0, 3.6, 0), 0); e = dinda((-.85, 4.1, 0), .2); isi((.8, 2.5, 1.8), (0, 3.6, 1.4), 7, KG, .4); isi((-1.0, 2.9, 1.7), (0, 3.6, 1.4), 5, BH, .4); c = Cam(48)
    def u(t, d): S.G.goyang(t); siap(n, t * .4, 0, 3.6, .45); q = ease((t - .5) / .6); n.kepala(z=8 + 10 * q, x=12 - 14 * q); n.ekspresi(marah=.12, takut=.25, kedip=kd(t)); juntai(n, t, .05); siap(e, t * .4, -.85, 4.2, .3); e.ekspresi(takut=.35, sedih=.2); juntai(e, t, .05); kam(c, t, d, (-.48, 2.05, 1.48), (-.06, 3.6, 1.36), (.05, .10, 0))
    return u
# ---------- s03-s04 Mbah Lastri di kasur
def s03a():
    K = _kamar_l(); m = lastri(); _ranjang(0, m, K); _selimut(m, 2.78); isi((-.9, 1.7, 2.0), (.7, 2.6, .6), 11, KG, .6); c = Cam(30)
    def u(t, d): K.api(t); _ranjang(t, m, K); m.kepala(z=-26, x=4); m.ekspresi(sedih=.45, kedip=.35 + .65 * (kd(t) > 0)); m.rambut(t, 0); kam(c, t, d, (-1.35, 1.95, 1.62), (.62, 2.62, .56), (.08, .10, -.03))
    return u
def s03b():
    K = _kamar_l(); m = lastri(); _ranjang(0, m, K); _selimut(m, 2.62); isi((-.4, 1.7, 1.5), (.6, 2.7, .8), 5, KG, .4); isi((.2, 3.3, 1.7), (.6, 2.4, .8), 6, BH, .4); c = Cam(50)
    def u(t, d): K.api(t); _ranjang(t, m, K); tangan_kasur(m, t, K); m.kepala(z=-8, x=4); m.ekspresi(sedih=.3, kedip=1); m.rambut(t, 0); kam(c, t, d, (-.62, 2.05, 1.20), (.62, 2.80, .80), (.06, .06, -.02), .003)
    return u
def _bicara_l(t, m, a, K, sh): _ranjang(t, m, K); tangan_kasur(m, t, K); m.kepala(z=-44, x=18); ucap_tokoh(m, 'MBAH LASTRI', sh, t, sedih=.3, marah=.12); m.rambut(t, 0)
def s04a():
    K = _kamar_l(); m, a = lastri(), ayu(); _ranjang(0, m, K); _selimut(m, 2.62); isi((-.3, 1.9, 1.7), (.75, 2.9, .7), 8, KG, .5); isi((.3, 3.4, 1.6), (.75, 2.9, .7), 4, BH, .4); c = Cam(38); AP = (-.16, 2.02)
    def u(t, d): K.api(t); _bicara_l(t, m, a, K, 's04a'); sikap(a, 'berlutut', t, di=AP, rz=yaw((*AP, 0), (.78, 2.9, 0))); tatap(a, (.78, 3.0, .60), .6); juntai(a, t, 0); kam(c, t, d, (-1.02, 1.72, 1.40), (.66, 2.86, .66), (.05, .08, -.02))
    return u
def s04b():
    K = _kamar_l(); m = lastri(); _ranjang(0, m, K); _selimut(m, 2.62); isi((-.2, 2.3, 1.5), (.78, 3.0, .65), 5.5, KG, .4); isi((.4, 3.45, 1.5), (.78, 3.0, .65), 4, BH, .35); c = Cam(52)
    def u(t, d): K.api(t); _bicara_l(t + 2, m, None, K, 's04b'); ucap_tokoh(m, 'MBAH LASTRI', 's04b', t, sedih=.3, marah=.15); h = kepala_(m, 0); x, z = shake(t, .003); c.at((h.x - 1.18 + x, h.y - .30 + .05 * ease(t / d), h.z + .62 + z), (h.x - .02, h.y - .10, h.z + .02))
    return u
def s04c():
    K = _kamar_l(('depan',)); a = ayu(); isi((.4, 2.4, 1.3), (-.16, 2.02, 1.0), 2.8, KG, .4); isi((-.9, 2.5, 1.5), (-.16, 2.02, 1.0), 4, BH, .4); c = Cam(52); AP = (-.16, 2.02)
    def u(t, d): K.api(t); sikap(a, 'berlutut', t, di=AP, rz=1.75); tatap(a, (.78, 3.0, .60), .7); q = ease((t - .3) / .5); a.kepala(z=10, x=10 - 5 * q, y=10 * q); a.ekspresi(kaget=.12, takut=.2, sedih=.15, kedip=kd(t, 1)); juntai(a, t, 0); h = kepala_(a, 0); x, z = shake(t, .003); c.at((h.x + 1.12 + x, h.y + .62, h.z + .10 + z), (h.x, h.y, h.z - .06))
    return u
# ---------- s05-s09 malam kedua
CP = .36      # ketukan cepat
def s05a():
    S = Sanggar(tanpa=('depan', 'plafon')); isi((-.6, 4.8, 2.8), (-.6, 7.0, .4), 36, KG, 1.0); c = Cam(36)
    def u(t, d): S.G.main(t * ease((t + .4) / 1.0), CP, kuat=1.2); kam(c, t, d, (-1.0, 5.0, 2.75), (-.85, 6.92, .35), (.35, .10, -.15))
    return u
def s05b():
    S = Sanggar(); A = rombongan(('ayu', 'dinda', 'bagas')); isi((-1.1, .9, 2.5), (0, 3.9, 1.0), 40, KG, 1.2); isi((2.6, 1.5, 2.2), (.4, 4, 1.0), 14, BH, 1.0); c = Cam(27)
    def u(t, d): S.G.main(t, CP); melingkar(A, t + .5, tempo=1.25); kam(c, t, d, (.35, -.55, 1.72), (.0, 4.2, .98), (-.05, .30, -.03))
    return u
def s06a():
    S = Sanggar(); A = rombongan(('dinda', 'ayu', 'bagas')); isi((-.9, 1.7, 2.1), (0, 3.9, 1.0), 23, KG, .8); isi((1.8, 2.2, 2.0), (0, 3.9, 1), 11, BH, .7); c = Cam(33)
    def u(t, d):
        S.G.main(t, CP); e, a, b = (A[k] for k in ('dinda', 'ayu', 'bagas')); q = ease((t - .7) / .35); s_ = ease((t - 2.4) / .9); w = q * (1 - s_); g = ease((t - .95) / .4); nari(e, t + .3, 0, 3.85, 0, tempo=1.2, kuat=.5, putar=.1, lemas=.3 + 1.0 * w, condong=26 * w); nari(a, t + .3, .56, 3.98, -.35, tempo=1.2, kuat=.55, putar=.1, tangan='l' if g > .02 else 'lr'); nari(b, t + .3, -.60, 3.98, .35, tempo=1.2, kuat=.55, putar=.1, lemas=.3, tangan='r' if g > .02 else 'lr')
        if g > .02:
            for n, k, m_, dx in ((a, 'r', 'l', 1), (b, 'l', 'r', -1)): el = titik(e, 'lowerarm_' + m_, False); w0 = titik(n, 'upperarm_' + k, False) + Vector((-dx * .10, -.18, -.32)); tgn(n, k, w0.lerp(el + Vector((dx * .045, .015, -.035)), g), (-dx * .55, -.62, .15), (-dx * .55, .2, .8), siku=(dx * .3, .6, -.8)); n.jari(k, 40, 30)
        e.ekspresi(kaget=.6 * w, takut=.4, kedip=0 if w > .1 else kd(t)); a.ekspresi(kaget=.4 * w, takut=.3, kedip=kd(t, 1)); b.ekspresi(kaget=.3 * w, sedih=.25, kedip=kd(t, 2)); [selesai(n, t) for n in (e, a, b)]; kam(c, t, d, (.42, 1.05, 1.46), (-.02, 3.9, .98), (-.05, .15, 0), .006)
    return u
def s07a():
    S = Sanggar(); A = rombongan(('ayu', 'dinda', 'bagas')); r = ratih(); isi((-1.1, .9, 2.5), (0, 3.9, 1.0), 34, KG, 1.2); isi((2.6, 1.5, 2.2), (.4, 4, 1.0), 14, BH, 1.0); c = Cam(29)
    def u(t, d): S.G.main(t, CP); melingkar(A, t + 1.6, tempo=1.2); nari(r, t + 1.6, *CC, -.25 + .9 * t, tempo=1.1, langkah=.36); wajah_ratih(r); selesai(r, t); kam(c, t, d, (.30, -.10, 1.85), (.0, 4.1, .98), (-.08, .22, -.03))
    return u
def s07b():
    S = Sanggar(); a = ayu(); r = ratih(); isi((.7, 3.0, 1.8), (0, 4.6, 1.45), 5, KG, .4); isi((-.9, 3.4, 1.7), (0, 4.6, 1.4), 5, BH, .4); kn = Kain((.42, .012, .016), 'lewat7', 48, 13); c = Cam(52)
    def u(t, d):
        S.G.main(t, CP); nari(a, t + .4, .02, 4.75, 0, tempo=1.2, kuat=.5, putar=.1); lirik(a, .0016 * (1 - 2 * ease((t - .5) / 1.3)), 0); a.kepala(z=10 - 16 * ease((t - .5) / 1.3), x=-2); a.ekspresi(takut=.6, kaget=.45, kedip=0); selesai(a, t); h = kepala_(a, .02); x0 = h.x + 1.05 - 1.75 * ease((t - .1) / 2.3); y0 = h.y - .22
        kn.set([(x0 - .50 + .08 * i * 1.6, y0 + .025 * sin(i * 1.2 + t * 3), h.z - .02 + .10 * sin(i * .55 + t * 2.4) - .045 * i) for i in range(9)], [(0, .25, 1)] * 9, .24, t * 2, rapat=([0, .12, .8, 1], [.35, .8, 1, .9])); nari(r, t + .4, h.x - 1.55 + .2 * t, 4.2, -pi / 2, tempo=1.1, putar=.1); selesai(r, t); x, z = shake(t, .004); c.at((h.x - .34 + x, h.y - 1.42, h.z + .04 + z), (h.x + .02, h.y, h.z - .03))
    return u
def _bagas_capek(sudut, t0, lens, cam, tj, dagu=False):
    S = Sanggar(); b = bagas(); S1.keringat(b); isi((.9, 1.9, 1.8), (0, 3.8, 1.35), 9, KG, .45); isi((-1.0, 2.3, 1.7), (0, 3.8, 1.3), 6, BH, .4); c = Cam(lens); td = [ball((0, 0, 0), (.0035, .0035, .0065), mat('keringat', (.62, .64, .62), .04, coat=1), None, 3) for _ in range(2)]
    def u(t, d):
        S.G.main(t, CP); nari(b, t + t0, 0, 3.8, sudut, tempo=1.1, kuat=.65, putar=.25, lemas=.65); q = .55 + .35 * sin(t * 1.5 - .6); b.kepala(x=12 + 9 * q, z=4 * sin(t), y=5 * sin(t * .9)); b.ekspresi(kedip=min(1, .35 + .5 * q), sedih=.3); selesai(b, t); h = kepala_(b, 0); g = arah(b, (0, -1, 0))
        for i, o in enumerate(td): f = ((t * .8 + i * .5) % 1); p = h + g * (b.m['b'] * 1.02 + .012) - UP * (.095 + .9 * f * f); o.location = p; o.hide_render = bool(not dagu or f < .04)
        if cam is None: x, z = shake(t, .004); c.at((h.x - .66 + x, h.y - 1.22, h.z + .02 + z), (h.x, h.y - .02, h.z - .07))
        else: kam(c, t, d, cam, tj, (.05, .10, 0))
    return u
def s08a(): return _bagas_capek(-.2, .4, 36, (-.80, 1.25, 1.48), (.02, 3.8, 1.12))
def s08b(): return _bagas_capek(.15, 2.2, 54, None, None, True)
def s09a():
    S = Sanggar(); b, a = bagas(), ayu(); S1.keringat(b); isi((.9, 2.4, 1.8), (0, 3.8, 1.4), 7, KG, .4); isi((-1.0, 2.6, 1.7), (0, 3.8, 1.3), 6, BH, .4); c = Cam(46)
    def u(t, d): S.G.main(t, CP); nari(b, t + .8, .30, 3.75, -.55, tempo=1.1, kuat=.6, putar=.15, lemas=.6); tatap(b, (-.70, 3.35, 1.45), .7); ucap_tokoh(b, 'BAGAS', 's09a', t, sedih=.3); k = dict(b.muka); k['kedip'] = max(k.get('kedip', 0), .35); k['kaget'] = .12 * (sin(t * 7) > 0); b.ekspresi(**k); selesai(b, t); nari(a, t + .8, -.72, 3.30, 2.05, tempo=1.1, kuat=.5, putar=.1); selesai(a, t); h = kepala_(b, 0); x, z = shake(t, .004); c.at((h.x - .95 + x, h.y - 1.32, h.z + .03 + z), (h.x - .06, h.y, h.z - .08))
    return u
def s09b():
    S = Sanggar(); a = ayu(); isi((-.7, 2.1, 1.8), (0, 3.7, 1.2), 9, KG, .5); isi((1.1, 2.5, 1.8), (0, 3.7, 1.2), 7, BH, .5); c = Cam(40)
    def u(t, d): S.G.main(t, CP); nari(a, t + 2.0, 0, 3.75, .25, tempo=1.2, kuat=.75, putar=.3); tatap(a, (1.1, 3.0, 1.50), .55); ucap(a, 's09b', t, sedih=.25, takut=.25); selesai(a, t); kam(c, t, d, (.62, 1.55, 1.42), (.04, 3.75, 1.10), (-.05, .10, 0))
    return u
# ---------- s10-s12 gamelan berhenti
def s10a():
    S = Sanggar(); A = rombongan(('bagas', 'dinda')); isi((-.4, 4.0, 2.6), (-.6, 6.6, .3), 34, KG, 1.2); c = Cam(33); a = W('s10a', 'berhenti', .9) - .05
    def u(t, d): S.G.jatuh(t, a, CP); menari(A, t + .4, muka_=False, bagas=(1.55, 3.9), dinda=(-2.25, 4.0)); kam(c, t, d, (-.35, 2.35, 1.55), (-.55, 6.6, .42), (.05, .22, -.04), .005)
    return u
def s10b():
    S = Sanggar(); sunyi(S); a = ayu(); isi((-.7, 2.9, 1.1), (0, 3.8, .05), 6, KG, .4); isi((1.0, 3.0, 1.0), (0, 3.8, .05), 5, BH, .4); e = S.G.P[2][0]; c = Cam(46)
    def u(t, d): sunyi(S, t); nari(a, t + 1.0, .22, 4.05, .1, kuat=.6, putar=.2, geser=.09); selesai(a, t); q = 1 - (1 - min(1, t / 2.0)) ** 2.2; e.location = (-.62 + .62 * q, 4.55 - .82 * q, .024); e.rotation_euler = (0, .1 * sin(q * 9) * (1 - q), .75 + .35 * q); [(o.rotation_euler.__setitem__(0, q * 9)) for o in e.children if 'tube' in o.name.lower()] if 0 else None; kam(c, t, d, (-.42, 2.55, .42), (.04, 3.86, .12), (.04, .05, -.02), .003)
    return u
BD_ = (.55, 3.35)
def _duduk_b(b, t, rz=.15): sikap(b, 'duduk lantai', t, di=BD_, rz=rz); upd()
def s11a():
    S = Sanggar(); sunyi(S); b = bagas(); S1.keringat(b); A = rombongan(('ayu',)); isi((-.5, 1.4, 2.0), (.5, 3.3, .9), 18, KG, .7); isi((1.9, 1.9, 1.9), (.5, 3.3, .9), 9, BH, .6); c = Cam(33)
    def u(t, d):
        sunyi(S, t); q = max(0, min(1, (t - .55) / .75)); q = q * q * (3 - 2 * q); sikap(b, 'berdiri', t, di=BD_, rz=.15, lanjut=('duduk lantai', q, dict())); b.r.location.z += .06 * sin(pi * q); upd(); ucap_tokoh(b, 'BAGAS', 's11a', t, senyum=.8, tertawa=.25, kaget=.1); b.kepala(x=-10 * (1 - q) - 4, z=8 * sin(t * 2)); b.rambut(t, .1); menari(A, t + .3, ayu=(-.55, 4.5)); kam(c, t, d, (-.35, .85, 1.30), (.40, 3.5, .82), (.05, .12, -.05), .005)
    return u
def s11b():
    S = Sanggar(); sunyi(S); b = bagas(); S1.keringat(b); _duduk_b(b, 0); isi((-.3, 1.9, 1.3), (.55, 3.3, .8), 7, KG, .5); isi((1.6, 2.3, 1.3), (.55, 3.3, .8), 5, BH, .4); c = Cam(44)
    def u(t, d): sunyi(S, t); _duduk_b(b, t); g = abs(sin(t * 8)); b.putar('spine_03', -5 + 2.5 * g); b.kepala(x=-14 + 5 * g, z=-6); b.ekspresi(tertawa=.5 + .3 * g, senyum=.5, kedip=.5); b.rambut(t, .05); h = kepala_(b, 0); x, z = shake(t, .004); kam(c, t, d, (-.18, 1.72, 1.28), (.55, 3.32, .76), (.05, .08, 0))
    return u
def s12a():
    S = Sanggar(); sunyi(S); A = rombongan(('dinda', 'ayu')); isi((-.7, 1.5, 2.0), (-.4, 3.8, .9), 18, KG, .7); isi((1.6, 2.0, 1.9), (-.2, 3.8, .9), 9, BH, .6); c = Cam(35)
    def u(t, d): sunyi(S, t); e, a = A['dinda'], A['ayu']; q = ease((t - .2) / 1.0); nari(e, t + .6, -.62, 3.75, .1, kuat=.5 * (1 - .5 * q), putar=.1, lemas=.4 + 1.3 * q, condong=7 * q); e.kepala(x=14 * q); e.ekspresi(sedih=.3, kedip=.4); selesai(e, t); nari(a, t + .6, .32, 4.0, 0, kuat=.7, putar=.2); a.ekspresi(takut=.35, kaget=.2, kedip=0); selesai(a, t); kam(c, t, d, (.35, 1.05, 1.40), (-.18, 3.85, .92), (-.05, .12, 0))
    return u
def s12b():
    S = Sanggar(); sunyi(S); A = rombongan(('dinda', 'ayu')); isi((-.7, 1.9, 1.9), (-.1, 3.9, 1.2), 12, KG, .5); isi((1.3, 2.2, 1.8), (-.1, 3.9, 1.2), 8, BH, .5); c = Cam(36)
    def u(t, d):
        sunyi(S, t); e, a = A['dinda'], A['ayu']; nari(e, t + 1.8, -.50, 3.80, .1, kuat=.3, putar=.05, lemas=1.7 - .7 * ease((t - .5) / .6), condong=5); e.ekspresi(sedih=.3, kaget=.25, kedip=kd(t)); selesai(e, t); nari(a, t + 1.8, .20, 4.0, 0, kuat=.55, putar=.1, tangan='l'); p = titik(e, 'spine_03', False); w = titik(a, 'upperarm_r', False); q = ease((t - .1) / .4); tgn(a, 'r', (w + Vector((-.12, -.22, -.25))).lerp(w + Vector((-.30, -.26, -.08)), q), (-.25, -.25, .93), (-.65, -.65, .0), siku=(-.6, .4, -.7)); a.jari('r', 4, 8); r_ = ease((t - .7) / .5); a.kepala(z=20 * r_, x=-2, y=9 * r_); lirik(a, .0014 * r_, 0); a.ekspresi(takut=.45, kaget=.35 * r_, kedip=0); selesai(a, t); kam(c, t, d, (.52, 1.75, 1.46), (-.08, 3.95, 1.24), (-.05, .10, 0))
    return u
# ---------- s13-s15 dia belum berhenti
def s13a():
    S = Sanggar(isian=.55, lampu=.35); sunyi(S); r = ratih(); isi((-2.8, 4.2, 1.2), (-1.8, 5.9, .2), 9, BH, .5); isi((-.6, 4.4, .9), (-1.6, 5.9, .1), 4, KG, .4); c = Cam(42)
    def u(t, d): sunyi(S, t); nari(r, t, jalur=lambda q: (-2.62 + .36 * q, 5.88, pi / 2 - .5), tempo=1.0, putar=.2, langkah=.62); selesai(r, t); kam(c, t, d, (-1.05, 3.75, .30), (-2.02, 5.85, .38), (-.03, .06, 0), .003)
    return u
def s13b():
    S = Sanggar(isian=.55, lampu=.35); sunyi(S); r = ratih(); isi((-1.9, 4.6, .8), (-1.3, 5.6, .1), 5, BH, .4); isi((-.4, 4.6, .8), (-1.2, 5.6, .1), 4, KG, .4); c = Cam(52)
    def u(t, d): sunyi(S, t); nari(r, t, jalur=lambda q: (-1.62 + .32 * q, 5.72, pi / 2 - .5), tempo=1.0, putar=.2, langkah=.62); selesai(r, t); y = -1.62 + .32 * t; x, z = shake(t, .003); c.at((y + .55 + x, 4.35, .20 + z), (y + .02, 5.70, .13))
    return u
RS = (-.55, 5.35)
def s14a():
    S = Sanggar(isian=.8, lampu=.7); sunyi(S); r = ratih(); isi((.5, 3.4, 2.0), (-.5, 5.3, 1.2), 11, KG, .6); isi((-2.2, 4.0, 2.0), (-.5, 5.3, 1.2), 10, BH, .6); c = Cam(36)
    def u(t, d): sunyi(S, t); nari(r, t + .5, *RS, .35, tempo=.95, putar=.55); tatap(r, (.7, 3.2, .9), .45); wajah_ratih(r); selesai(r, t); kam(c, t, d, (.52, 2.75, 1.38), (-.52, 5.35, 1.0), (-.05, .15, 0))
    return u
def s14b():
    S = Sanggar(isian=.6, lampu=.5); sunyi(S); r = ratih(); isi((.2, 4.1, 1.6), (-.5, 5.3, 1.45), 2.4, KG, .35); isi((-1.4, 4.3, 1.5), (-.5, 5.3, 1.45), 3.2, BH, .35); c = Cam(56)
    def u(t, d): sunyi(S, t); nari(r, t + 2.4, *RS, .35, tempo=.95, putar=.15, kuat=.7); q = ease((t - .2) / .7); r.kepala(z=16 - 6 * q, x=6, y=-14 * q); wajah_ratih(r); selesai(r, t); h = kepala_(r, .01); x, z = shake(t, .003); e = ease(t / d); c.at((h.x - .30 + x, h.y - 1.42 + .16 * e, h.z + .02 + z), (h.x, h.y, h.z - .03))
    return u
def _ayu_sadar(t0, k0, lens):
    S = Sanggar(); sunyi(S); a = ayu(); isi((.8, 2.7, 1.8), (0, 3.9, 1.4), 6, KG, .4); isi((-1.0, 3.0, 1.7), (0, 3.9, 1.4), 5, BH, .4); c = Cam(lens)
    def u(t, d): sunyi(S, t); nari(a, t + t0, 0, 3.9, .1, kuat=.55, putar=.2); q = k0 + (1 - k0) * ease((t - .5) / .7); a.kepala(z=-22, x=4 - 6 * q); a.ekspresi(takut=.3 + .4 * q, kaget=.15 + .6 * q, kedip=1 if .30 < t < .42 and k0 < .5 else 0); selesai(a, t); h = kepala_(a, 0); x, z = shake(t, .004); e = ease(t / d); c.at((h.x + .42 + x, h.y - 1.40 + .14 * e, h.z + .03 + z), (h.x, h.y, h.z - .05))
    return u
def s15a(): return _ayu_sadar(.6, 0, 52)
def s15b():
    S = Sanggar(isian=.85, lampu=.8); sunyi(S); r = ratih(); isi((-1.0, 3.0, 2.3), (.2, 5.6, .9), 22, KG, .9); c = Cam(29)
    def u(t, d): sunyi(S, t); nari(r, t + 1.4, .15, 5.10, -.2, tempo=.95); wajah_ratih(r); selesai(r, t); kam(c, t, d, (-.75, 1.75, 1.55), (.12, 5.6, .92), (.05, .20, 0))
    return u
def s15c():
    S = Sanggar(isian=.8, lampu=.7); sunyi(S); r, a = ratih(), ayu(); isi((.8, 3.2, 1.9), (0, 4.6, 1.2), 11, KG, .5); isi((-1.8, 3.4, 1.9), (0, 4.8, 1.2), 9, BH, .6); c = Cam(38)
    def u(t, d): sunyi(S, t); nari(r, t + 2.6, jalur=lambda q: (-.42 + .02 * q, 5.45 - .16 * (q - 2.6), .12), tempo=.95, putar=.5, langkah=.5); wajah_ratih(r); selesai(r, t); nari(a, t + 1.0, .52, 3.95, pi - .15, kuat=.6, putar=.2); selesai(a, t); kam(c, t, d, (.62, 2.35, 1.55), (-.10, 5.2, 1.16), (-.04, .10, 0))
    return u
# ---------- s16-s19 Bagas diambil
def s16a():
    S = Sanggar(); sunyi(S); b = bagas(); A = rombongan(('dinda', 'ayu')); sikap(b, 'duduk lantai', 0, di=(.35, 3.0), rz=pi); isi((-.9, 1.9, 2.2), (0, 4.2, 1.0), 20, KG, .8); isi((1.7, 2.5, 2.0), (0, 4.2, 1.0), 10, BH, .7); c = Cam(33)
    def u(t, d):
        sunyi(S, t); sikap(b, 'duduk lantai', t, di=(.42, 2.75), rz=pi); upd(); b.kepala(x=4); b.rambut(t, 0); e, a = A['dinda'], A['ayu']; q = ease((t - .15) / .8); nari(e, t * 1.0 + .5, jalur=lambda p: (-.72 + .30 * ease((p - .65) / .8), 4.15, .1), kuat=.4, putar=.1, lemas=1.4 * (1 - q) + .4, tangan='r'); nari(a, t + .5, .28, 4.3, -.35, kuat=.55, putar=.1, tangan='l'); el, wr = titik(e, 'lowerarm_l', False), None; sh = titik(e, 'upperarm_l', False); tgn(e, 'l', sh + Vector((.26, -.16, -.20)), (.8, -.3, -.2), (0, -.3, -1), siku=(.5, .5, -.7)); upd(); w = titik(e, 'hand_l', False); tgn(a, 'r', w + Vector((.030, -.012, .045)), (-.75, -.35, -.35), (-.2, .15, -1), siku=(-.2, .8, -.8)); a.jari('r', 46, 32); a.ekspresi(takut=.5, kaget=.3); ucap(a, 's16a', t, takut=.5, kaget=.2); e.ekspresi(kaget=.4, sedih=.4, kedip=kd(t)); selesai(e, t); selesai(a, t); kam(c, t, d, (.72, .98, 1.32), (-.02, 4.0, .92), (-.05, .12, 0), .006)
    return u
def s16b():
    S = Sanggar(); sunyi(S); a = ayu(); isi((.6, 2.0, 1.7), (0, 3.9, 1.3), 10, KG, .45); isi((-1.1, 2.5, 1.7), (0, 3.9, 1.3), 7, BH, .4); c = Cam(43)
    def u(t, d): sunyi(S, t); nari(a, t + 1.9, 0, 3.95, .25, kuat=.8, putar=.25, condong=10); tatap(a, (.75, 2.7, .70), .55); ucap(a, 's16b', t, takut=.5, marah=.2, teriak=.12); selesai(a, t); kam(c, t, d, (-.55, 1.75, 1.36), (.02, 3.9, 1.18), (.05, .10, 0), .007)
    return u
def s17a():
    S = Sanggar(isian=.9); sunyi(S); b = bagas(); S1.keringat(b); _duduk_b(b, 0); isi((-.2, 2.1, 1.2), (.55, 3.3, .9), 5.5, KG, .4); isi((1.4, 2.4, 1.3), (.55, 3.3, .9), 5, BH, .4); c = Cam(54)
    def u(t, d): sunyi(S, t); _duduk_b(b, t * .3); q = ease((t - .3) / .7); b.kepala(x=-10 + 14 * q, z=-4 + 6 * sin(t * 9) * (t > 1.2) * .3); b.ekspresi(senyum=.7 * (1 - q), tertawa=.4 * (1 - q), takut=.55 * q, kaget=.55 * q, kedip=0); b.rambut(t, 0); h = kepala_(b, 0); x, z = shake(t, .004); c.at((h.x - .56 + x, h.y - 1.28, h.z + .04 + z), (h.x, h.y, h.z - .05))
    return u
def s17b():
    S = Sanggar(isian=.9); sunyi(S); b = bagas(); r = ratih(); isi((-.4, 1.8, 1.6), (.5, 3.4, .9), 13, KG, .6); isi((2.0, 2.4, 1.8), (.5, 3.4, .9), 11, BH, .6); c = Cam(28)
    def u(t, d):
        sunyi(S, t); q = max(0, min(1, (t - .15) / 1.35)); q = q * q * (3 - 2 * q); sikap(b, 'duduk lantai', 0, di=BD_, rz=.15, lanjut=('berdiri', q, dict())); b.r.location.z += .06 * sin(pi * q); [b.putar(s_, a * q) for s_, a in (('spine_02', 10), ('spine_03', 14))]; b.kepala(x=44 * q + 6, y=8 * q); upd()
        for k, g in (('l', 1), ('r', -1)): b0 = titik(b, 'upperarm_' + k, False); w = ease((q - .3) / .6); tgn(b, k, b0 + Vector((g * (.10 + .16 * w), -.10 * (1 - w) - .04, -.44 + .10 * w)), (g * .1, -.1, -1), (-g, 0, 0), siku=(g * .9, .4, .2)); b.jari(k, 10, 8)
        b.ekspresi(takut=.6, kaget=.4); b.rambut(t, 0); nari(r, t + .4, -.75, 5.2, .5, putar=.3); wajah_ratih(r); selesai(r, t); kam(c, t, d, (.12, 1.35, .34), (.42, 3.55, .98), (.03, .05, .0), .005)
    return u
PB, PR_ = (.62, 3.85), (-.62, 3.85)
def s18a():
    S = Sanggar(isian=.9); sunyi(S); b = bagas(); isi((-.3, 2.6, 1.7), (.3, 3.6, 1.3), 5, KG, .35); isi((1.4, 2.9, 1.6), (.4, 3.6, 1.3), 5, BH, .4); c = Cam(54)
    def u(t, d):
        sunyi(S, t); nari(b, .3, .45, 3.9, .15, kaku=1, kuat=.3, putar=0, geser=.02, tangan=''); p = titik(b, 'upperarm_r', False) + Vector((-.05, -.36, -.22 + .20 * ease(t / 1.1))); tgn(b, 'r', p, (.10, -.15, 1), (.55, -.80, 0), siku=(-.8, .2, -.7)); tgn(b, 'l', titik(b, 'upperarm_l', False) + Vector((.1, -.1, -.44)), (.1, -.1, -1), (-1, 0, 0), siku=(.9, .4, .2))
        for i, j in enumerate(('pinky', 'ring', 'middle', 'index')): q = max(0, min(1, (t - .45 - .32 * i) / .16)); a = (30, 40, 52, 8)[i] * q - 5; b.tekuk('r', j, a, a * 1.1 + 4, a * .6 + 2)
        b.jempol('r', 10 + 36 * ease((t - 1.5) / .3), 22 * ease((t - 1.5) / .3)); b.kepala(x=26, z=-14); b.ekspresi(takut=.7, kaget=.5, kedip=0); b.rambut(t, 0); x, z = shake(t, .003); c.at((p.x - .42 + x, p.y - 1.02, 1.30 + z), (p.x + .06, p.y, 1.30))
    return u
def _berdua(b, r, t, y=3.85, jarak=.62, ta=True):
    """Bagas dan Ratih berhadapan: pose, tempo, dan fase sama persis."""
    k = dict(tempo=1.0, kaku=1, putar=.35, kuat=1); nari(b, t, jarak, y, -pi / 2, **k); nari(r, t, -jarak, y, pi / 2, **k)
def s18b():
    S = Sanggar(isian=1.0); sunyi(S); b, r = bagas(), ratih(); isi((-.4, 1.2, 2.3), (0, 3.9, 1.1), 26, KG, .9); isi((2.4, 1.8, 2.2), (0, 3.9, 1.1), 14, BH, .8); c = Cam(31)
    def u(t, d): sunyi(S, t); _berdua(b, r, t + .9, jarak=.62); b.ekspresi(takut=.8, kaget=.5, kedip=0); wajah_ratih(r); selesai(b, t); selesai(r, t); kam(c, t, d, (.22, .75, 1.45), (0, 3.9, 1.02), (-.05, .18, 0))
    return u
def s19a():
    S = Sanggar(isian=.9); sunyi(S); b = bagas(); airmata(b); isi((-.4, 2.6, 1.8), (.1, 3.8, 1.5), 5, KG, .4); isi((1.2, 2.8, 1.7), (.1, 3.8, 1.5), 4.5, BH, .4); c = Cam(52)
    def u(t, d): sunyi(S, t); nari(b, t + .4, .1, 3.85, -.25, kaku=1, putar=.25); b.kepala(z=-6, x=0, y=5 * sin(t * 1.4)); ucap_tokoh(b, 'BAGAS', 's19a', t, takut=.7, sedih=.6); selesai(b, t); h = kepala_(b, 0); x, z = shake(t, .004); c.at((h.x - .85 + x, h.y - 1.15, h.z + .02 + z), (h.x, h.y, h.z - .06))
    return u
def s19b():
    S = Sanggar(isian=.95); sunyi(S); b, r = bagas(), ratih(); airmata(b); isi((-.5, 1.9, 1.9), (.1, 3.7, 1.3), 11, KG, .5); isi((1.6, 3.0, 2.0), (0, 4.4, 1.3), 12, BH, .6); c = Cam(39)
    def u(t, d): sunyi(S, t); nari(b, t + 2.0, .28, 3.65, -.15, kaku=1, putar=.35); b.kepala(z=-10, x=2, y=4 * sin(t * 1.4)); ucap_tokoh(b, 'BAGAS', 's19b', t, takut=.75, sedih=.6); selesai(b, t); nari(r, t + 2.0, -.62, 4.95, -.15, kaku=1, putar=.35); wajah_ratih(r); selesai(r, t); kam(c, t, d, (-.42, 1.45, 1.48), (.02, 3.95, 1.18), (.04, .12, 0), .005)
    return u
# ---------- s20 pilihan
def s20a():
    S = Sanggar(isian=.95); sunyi(S); a, b, r = ayu(), bagas(), ratih(); isi((.7, 2.1, 1.9), (0, 3.6, 1.3), 9, KG, .45); isi((-1.4, 3.2, 2.0), (-.3, 4.6, 1.2), 13, BH, .6); c = Cam(42)
    def u(t, d): sunyi(S, t); nari(a, t + .3, .25, 3.5, .25, kuat=.55, putar=.15); a.kepala(z=-30 + 45 * ease((t - .6) / .7), x=2); a.ekspresi(takut=.6, kaget=.3, sedih=.3, kedip=kd(t)); selesai(a, t); nari(b, t + .8, -.62, 5.0, .1, kaku=1); b.ekspresi(takut=.8); selesai(b, t); nari(r, t + .8, .62, 5.35, .1, kaku=1); wajah_ratih(r); selesai(r, t); kam(c, t, d, (.10, 1.40, 1.48), (.08, 3.9, 1.18), (.0, .12, 0))
    return u
def s20b():
    K = _kamar_l(); m = lastri(); _ranjang(0, m, K); _selimut(m, 2.62); isi((-.3, 2.3, 1.5), (.7, 2.9, .65), 6.5, KG, .4); isi((.3, 3.45, 1.6), (.75, 2.95, .65), 4, BH, .35); c = Cam(40)
    def u(t, d): K.api(t); _ranjang(t, m, K); tangan_kasur(m, t + 1.5, K); q = ease((t - .3) / .7); m.kepala(z=-8 - 48 * q, x=4 + 4 * q); m.ekspresi(sedih=.35, takut=.25, kaget=.15 * q, kedip=kd(t, 2)); m.rambut(t, 0); kam(c, t, d, (-.62, 1.92, 1.46), (.62, 2.84, .62), (.05, .07, -.02), .003)
    return u
def s20c():
    S = Sanggar(tanpa=(), isian=.45, lampu=.25); sunyi(S); b = bagas(); isi((.5, 3.6, 1.7), (.05, 2.6, 1.25), 7, KG, .4); isi((-1.4, 1.4, 2.4), (0, .3, 1.2), 24, BH, .7); S.R.pintu[-1].buka(70) if len(S.R.pintu) > 1 else None; c = Cam(38)
    def u(t, d): nari(b, t + 1.0, .66, 2.55, pi - .1, kaku=1, putar=0, geser=.02, tangan='r'); a = t * 1.8; p = Vector((.10 + .05 * sin(a), 2.42, 1.26 + .05 * sin(a * 1.4))); tgn(b, 'l', p, (-.35 + .25 * sin(a), .10, .90), (-.75, .1, -.35), siku=(.4, .1, -1)); DS.lentik(b, 'l', .5 + .5 * sin(a * 1.2)); b.rambut(t, 0); kam(c, t, d, (-.10, 4.75, 1.42), (.02, .30, 1.16), (.02, -.15, 0))
    return u
# ---------- sampul
def s90c():
    S = Sanggar(isian=1.0); sunyi(S); b, r = bagas(), ratih(); airmata(b); isi((-.7, 1.8, 2.0), (.1, 3.6, 1.4), 17, KG, .5); isi((1.6, 3.2, 2.1), (-.3, 4.5, 1.4), 17, BH, .6); isi((-1.7, 3.4, 1.8), (-.55, 4.45, 1.45), 7, KG, .4); c = Cam(43)
    def u(t, d):
        nari(b, 1.75, .30, 3.60, .05, kaku=1, putar=0, geser=0, tangan=''); [(tgn(b, k, titik(b, 'upperarm_' + k, False) + Vector((g * .27, -.20, .06 + .10 * (k == 'l'))), (g * .15, -.25, .95), (-g * .5, -.75, -.2), siku=(g * .9, .1, -.6)), DS.lentik(b, k, 1.0 if k == 'r' else 0)) for k, g in (('l', 1), ('r', -1))]; b.kepala(z=-12, x=-2, y=6); b.ekspresi(takut=.85, kaget=.65, sedih=.4); b.rambut(0, 0); nari(r, 1.75 * 2, -.52, 4.42, .10, putar=.0, kuat=.7); r.kepala(z=8, x=3, y=-9); wajah_ratih(r); selesai(r, 0); c.at((-.15, 1.32, 1.52), (-.02, 3.9, 1.34))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
