"""Jangan Lihat Punggungnya Part 3. Set dan tokoh dari jlp1, alat kamar dari jlp2. Punggung Nisa tidak pernah terlihat; punggung Dewi hanya teraba di s14 lewat selimut."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'jlp1'))
from dasar import *; from dasar import _muat
import cv2
P2 = _muat('jlp2_sc', 'jlp2'); from jlp2_sc import siap, mata, pantulan, tuas, gemetar
DS = os.path.dirname(os.path.abspath(__file__)); muat(DS); DUR = rencana(os.path.basename(DS))
def helai_tarik(n, k, t):
    """Rambut depan Dewi/Yuli ikut tertarik ke belakang oleh angin."""
    o = next((q for q in bpy.data.objects if q.name.startswith(n.n + '.helai_poni')), None)
    if o is None: return
    A = o.data.attributes['position'].data
    if 'hp0' not in n.__dict__: v = np.empty(len(A) * 3, np.float32); A.foreach_get('vector', v); n.hp0 = v.reshape(-1, 18, 3)
    P = n.hp0.copy(); u = np.linspace(0, 1, 18)[None]; f = (np.sin(np.arange(len(P)) * 1.3 + t * 8) * .3 + .7)[:, None]; w = np.clip((u - .3) / .7, 0, 1) ** 1.5 * f * k; P[..., 1] += .095 * w; P[..., 2] += .030 * w; P[..., 0] += np.sign(P[..., 0]) * .018 * w; A.foreach_set('vector', P.astype(np.float32).ravel()); o.data.update_tag()
def lorong_luar(K): X = K.XP; balok([(X, -.95, -.03, 3.4, 1.7, .06)], tegel(), None, 'lantai_l'); balok([(X, -1.95, 1.35, 3.4, .06, 2.7)], K.m['hj'], None, 'dinding_l'); light('AREA', (X, -1.2, 2.3), 14, BR, .5, target=(X, -.4, 0), gl=False)
# ---------- s01-s03 lorong
def s01a():
    L = Lorong(True, buka={5: 6, 3: 2}, bilik={5: .8, 3: 1.2}, paku=True, lampu=.8); L.kain(0); isi((-.2, 6.2, 2.4), (-.9, 5.0, 1.0), 8, BU, .6); c = Cam(37)
    def u(t, d): L.p[5].buka(5 + 24 * ease((t - .3) / 1.6)); L.p[3].buka(2 + 34 * ease((t - .8) / 1.5)); a, b = shake(t, .004); e = ease(t / d); c.at((.62 + a, 8.55 - .22 * e, 1.52 + b), (-.62, 4.6, 1.12))
    return u
def s02a():
    L = Lorong(True, buka={5: 74}, bilik={5: .7}, paku=True, lampu=.8); L.kain(0); n = nisa((-1.02, 6.87, 0)); isi((.2, 5.7, 1.8), (-1.0, 6.9, 1.3), 7, KN, .5); isi((.6, 7.8, 1.7), (-1.0, 6.9, 1.3), 4, BR, .4); c = Cam(56)
    def u(t, d): q = ease((t - .15) / .7); siap(n, t * .3, -1.17 + .17 * q, 6.86, pi / 2 - .55); n.putar('spine_03', 5 * q); w = ease((t - 1.5) / .5); n.kepala(x=2, z=-22 * q + 46 * w); lirik(n, -.0018 * q + .0030 * w, 0); n.ekspresi(takut=.65, kaget=.2, kedip=kd(t, 2)); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((.30 - .05 * e + a, 6.05, 1.46 + b), (-.96, 6.84, 1.25))
    return u
def s02b(): return pantulan(86, (.70, 6.90, 1.26), (-.12, 9.72, 1.10), 1.1, .7, .7)
def s03a():
    L = Lorong(True, rt=False, lampu=.9); n = nisa((0, 6, 0), 0); isi((.6, 3.4, 1.0), (0, 5, .1), 10, KN, .5); isi((-.7, 6.2, 1.5), (0, 5, .1), 8, BR, .5); c = Cam(44); T = DUR('s03a') + .1
    def u(t, d): jalan(n, 'walk', (.02, 7.2), (-.02, 3.6), t, detik=max(1.9, T)); n.rambut(t, .2); y = n.r.location.y; a, b = shake(t, .009); c.at((.40 + a, y - 1.18, .20 + b), (-.02, y - .02, .20))
    return u
def s03b():
    L = Lorong(True, paku=True, lampu=.9); L.kain(0); n = nisa((0, 6, 0), 0); isi((.5, 1.6, 2.0), (0, 4.5, 1.2), 14, KN, .6); c = Cam(40); T = max(2.2, DUR('s03b') + .1)
    def u(t, d): jalan(n, 'walk', (-.02, 6.6), (-.22, 4.75), t, detik=T); q = ease((t - .35) / .4); n.kepala(x=2, z=-26 * q); lirik(n, -.0018 * q, 0); n.ekspresi(takut=.6 + .2 * q, kaget=.3 * q, kedip=kd(t)); n.rambut(t, .25); a, b = shake(t, .006); e = ease(t / d); c.at((.42 + a, 2.35 - .10 * e, 1.44 + b), (-.08, 5.2, 1.08))
    return u
# ---------- s04-s08 kamar Dewi
def kd_(lampu=.75, **a): K = Kamar('dewi', True, lampu=lampu, **a); return K
def s04a():
    K = kd_(.8, buka=95); lorong_luar(K); m = dewi((1.18, .62, 0), -pi / 2); n = nisa((.78, -.4, 0), pi); isi((-.2, 1.9, 2.0), (.8, .5, 1.1), 14, KN, .6); c = Cam(37); T = 1.15
    def u(t, d):
        q = min(1, t / T); jalan(n, 'walk', (.80, -.55), (.76, .60), min(t, T), detik=T); t > T - .25 and gerak(n, 'walk', 0, _f=16, ke=('idle-subtle', t, ease((t - T + .25) / .35))); n.r.rotation_euler.z = pi - .35 * ease((t - T) / .4); upd(); n.kepala(x=3, z=-10); y = n.r.location.y
        siap(m, t * .3, 1.23, .52 + .22 * ease(t / T), -pi / 2 - .15); mata(m, (.62, y, 1.3), .7, x=4); X = n.r.location.x; n.letak('r', (.95, .30 + .42 * ease(t / T), 1.03), (.85, .45, .0), (.2, .1, -1), siku=(.4, -.7, -.8)); n.rileks('r', .7); cengkeram(m, 'r', n, 'r', (0, .5, .8), q=.84); m.ekspresi(takut=.5, kedip=kd(t, 5)); m.rambut(t, .1); n.ekspresi(takut=.6, kaget=.35, kedip=kd(t)); n.rambut(t, .15); K.p.buka(95 - 95 * ease((t - 1.75) / .6)) if False else None; a, b = shake(t, .005); e = ease(t / d); c.at((-.62 + .04 * e + a, 2.55, 1.50 + b), (.80, .45, 1.04))
    return u
DB, NB = (1.16, .74, 0), (.44, .74, 0)
def s04b():
    K = kd_(.8); tuas_ = None; m = dewi(DB, -pi / 2); n = nisa(NB, pi / 2); muka(m, 3, (-.6, .7, .2), KN); isi((.2, 2.2, 1.8), (.8, .74, 1.1), 7, BR, .5); c = Cam(50)
    def u(t, d):
        siap(m, t * .3, *DB[:2], -pi / 2); m.kepala(x=9 - 5 * ease((t - .5) / .4), z=4); siap(n, t * .3, *NB[:2], pi / 2); n.kepala(x=5); upd(); g = .006 * sin(t * 5); n.letak('r', (.76, .70, 1.06 + g), (.95, .05, .05), (0, .25, -1), siku=(-.2, -.6, -1)); n.rileks('r', .6); m.letak('l', (.84, .70, 1.015 + g), (-.90, .15, 0), (0, 0, 1), siku=(.3, -.5, -1)); m.jari('l', 26, 14); m.letak('r', (.83, .74, 1.098 + g), (-.80, -.35, -.05), (0, 0, -1), siku=(.4, .8, -.9)); m.jari('r', 28, 14)
        ucap_tokoh(m, 'DEWI', 's04b', t, takut=.35); m.rambut(t, 0); n.ekspresi(takut=.3, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((.62 + .03 * e + a, 2.34 - .10 * e, 1.44 + b), (1.0, .74, 1.20))
    return u
def peluk(n, t):
    """Memeluk badan sendiri: tiap telapak di lengan atas seberang."""
    upd(); f = arah(n, (0, -1, 0)); g = .004 * sin(t * 26)
    for k, j, q in (('r', 'l', 1), ('l', 'r', -1)): a, b = titik(n, 'upperarm_' + j, False), titik(n, 'lowerarm_' + j, False); s_ = arah(n, (q, 0, 0)); p = a.lerp(b, .62) + f * (.085 + .03 * (k == 'l')) + s_ * .012 + UP * (-.02 * (k == 'l') + g); n.letak(k, p, s_ * .9 + UP * .3 - f * .25, -f - s_ * .15, siku=-s_ * .5 + f * .5 - UP); n.rileks(k, .9)
def s05a():
    K = kd_(.8); n = nisa(); isi((1.1, .7, 1.9), (-.6, 1.5, .9), 13, KN, .5); c = Cam(44)
    def u(t, d): K.update(t); tepi_kasur(n, t * .5, K, 1.55); n.putar('spine_02', 6); n.putar('spine_01', 5); q = ease((t - 1.8) / .5); n.kepala(x=16 - 8 * q, z=-8 + 14 * q); lirik(n, 0, -.0012); peluk(n, t); n.ekspresi(takut=.35, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((.88 - .10 * e + a, .55 + .04 * e, 1.22 + b), (-.66, 1.55, .84))
    return u
class Koyo:
    def __init__(s): s.e = empty('koyo'); s.e['tempel'] = 1; balok([(0, 0, 0, .066, .092, .0016)], mat('koyo_k', (.46, .34, .22), .8, bump=.3, bscale=300), s.e, 'koyo_k', .0006); balok([(0, 0, -.0012, .062, .088, .0008)], mat('koyo_l', (.62, .58, .48), .5), s.e, 'koyo_l', .0002); [o.__setitem__('tempel', 1) for o in s.e.children_recursive]
def s06a():
    K = kd_(.8); m = dewi((0, 1.6, 0), 0); k = Koyo(); w = empty('bungkus'); w['tempel'] = 1; balok([(0, 0, 0, .084, .118, .0030)], mat('bungkus_k', (.10, .30, .16), .35, coat=.3), w, 'bungkus_k', .001); balok([(0, .030, .0018, .070, .030, .0006)], mat('bungkus_l', (.70, .68, .55), .5), w, 'bungkus_l'); q_ = teks('KOYO', .021, mat('cat_ky', (.35, .02, .02), .6), w, (0, .030, .0024), (0, 0, 0)); [o.__setitem__('tempel', 1) for o in w.children_recursive]; isi((.5, .7, 1.9), (0, 1.3, 1.1), 5, KN, .4); isi((-.5, 1.0, 1.7), (0, 1.3, 1.1), 3, BR, .3); c = Cam(52); P0 = Vector((.0, 1.22, 1.10))
    def u(t, d): siap(m, 0, 0, 1.6, 0); m.kepala(x=26); upd(); q = ease((t - .55) / .9); M_ = Matrix.Translation(P0 + Vector((.035, 0, 0))) @ Matrix.Rotation(.80, 4, 'X') @ Matrix.Rotation(1.35, 4, 'Z'); w.matrix_world = M_; k.e.matrix_world = M_ @ Matrix.Translation((0, .010 + .088 * q, .0002)); Y = M_.to_3x3() @ Vector((0, 1, 0)); Z = M_.to_3x3() @ Vector((0, 0, 1)); m.letak('l', M_ @ Vector((0, -.066, -.030)), Y * .5 + Vector((0, -1, .2)), Z, siku=(.8, .4, -.8)); m.jari('l', 30, 26); m.letak('r', M_ @ Vector((0, .095 + .088 * q, .026)), -Y * .7 + Vector((0, -.8, 0)), -Z, siku=(-.8, .4, -.8)); m.jari('r', 34, 24); m.rambut(0, 0); a, b = shake(t, .002); e = ease(t / d); c.at((-.02 + a, .74 + .02 * e, 1.52 + b), (0, 1.24, 1.09))
    return u
def s06b():
    K = kd_(.8); n = nisa((-.05, 1.1, 0), 0); k = Koyo(); isi((.7, 1.9, 1.5), (0, 1.3, 0), 3, KN, .4); isi((-.6, 1.6, 1.4), (0, 1.3, 0), 1.6, BR, .3); c = Cam(44); tj = max(.7, W('s06b', 'jatuh', 1.5) - .42)
    def u(t, d): siap(n, t * .3, -.05, 1.08, 0); n.rambut(t, 0); s_ = max(0, t - tj); q = min(1, (s_ / .55)); z = .93 * (1 - q * q) + .020; k.e.location = (.02 + .05 * sin(q * 7) * (1 - q), 1.36 + .02 * q, z if t > tj else 1.3); k.e.rotation_euler = ((1.2 * sin(q * 9)) * (1 - q), .6 * cos(q * 8) * (1 - q), .5 + q); a, b = shake(t, .003); e = ease(t / d); c.at((.24 + a, 1.94, .92 - .14 * e + b), (.02, 1.32, .02))
    return u
def s06c():
    K = kd_(.8); n = nisa(); isi((.9, .8, 1.7), (-.6, 1.5, 1.1), 9, KN, .5); c = Cam(56)
    def u(t, d): tepi_kasur(n, t * .5, K, 1.55); q = ease((t - .15) / .45); n.kepala(x=3 + 6 * q, z=34 * q); lirik(n, .0028 * q, -.0006); n.ekspresi(takut=.45, kaget=.25 * q, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, n, pi / 2, -34, 1.35 - .10 * e, .05 + b, -.02, (a, 0))
    return u
def berdua(kuat=1.0): K = kd_(.7); m, n = dewi(), nisa(); isi((-.2, .4, 2.0), (1.0, 1.35, 1.0), 8 * kuat, KN, .5); return K, m, n
def duduk_dw(m, t, K): duduk_k(m, t * .4, K.kr, maju=-3); pangkuan(m)
def s07a():
    K, m, n = berdua(); c = Cam(46)
    def u(t, d): duduk_dw(m, t, K); m.kepala(x=5 + 2 * sin(t * 1.7), z=-5); ucap_tokoh(m, 'DEWI', 's07a', t, takut=.3); m.rambut(t, 0); tepi_kasur(n, t * .4, K, 1.5); pangkuan(n); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-.16 + .06 * e + a, .42, 1.22 + b), (1.10, 1.38, .92))
    return u
def s07b():
    K, m, n = berdua(.6); isi((.7, .6, 1.5), (-.6, 1.5, 1.1), 7, KN, .4); c = Cam(62)
    def u(t, d): duduk_dw(m, t, K); m.rambut(t, 0); tepi_kasur(n, t * .4, K, 1.5); pangkuan(n); g = math.exp(-((t - 1.5) / .16) ** 2); q = ease((t - .5) / .4); n.kepala(x=4 - 3 * q + 5 * g, z=-4); lirik(n, -.0006 + .0012 * sin(t * 3), 0); n.ekspresi(takut=.4 + .35 * q, kaget=.35 * q, bicara=.18 * g, kedip=1 if 2.3 < t < 2.42 else 0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, n, pi / 2, -58, 1.28 - .12 * e, .02 + b, .01, (a, 0))
    return u
def s08a():
    K, m, n = berdua(.7); isi((.7, .6, 1.6), (-.6, 1.5, 1.0), 8, KN, .5); c = Cam(43)
    def u(t, d): duduk_dw(m, t, K); m.rambut(t, 0); tepi_kasur(n, t * .4, K, 1.5); pangkuan(n); n.putar('spine_02', 5 * ease(t / .5)); n.kepala(x=0, z=-3); ucap(n, 's08a', t, takut=.35, kaget=.15); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((1.02 - .05 * e + a, .90, 1.30 + b), (-.64, 1.48, .92))
    return u
def s08b():
    K, m, n = berdua(1.1); c = Cam(50)
    def u(t, d):
        duduk_dw(m, t, K); q = ease((t - .15) / .7); m.kepala(x=6 + 20 * q, z=-4); lirik(m, 0, -.0012 * q); w = ease((t - .9) / .6); p = Vector((.90, 1.36, .70)); m.letak('l', p, (-.85, .35, .05), (0, 0, -1), siku=(.6, -.9, -.5)); m.jari('l', 34, 20); h = titik(m, 'hand_l', False); m.letak('r', h + Vector((-.05 - .05 * w, .055, .045)), (-.35, -.85, -.25), (0, -.2, -1), siku=(.5, .9, -.4)); m.jari('r', 52, 34)
        m.ekspresi(takut=.45, kedip=.35 * q); m.rambut(t, 0); tepi_kasur(n, t * .4, K, 1.5); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-.10 + .05 * e + a, .62, 1.26 + b), (1.02, 1.36, .92))
    return u
# ---------- s09-s15 di kasur
YK = 1.90
def garis_sl():
    m = mat('selimut_g', (.034, .062, .092), .95, bump=.35, bscale=110); nt = m.node_tree; N, L = nt.nodes, nt.links
    if 'grs' in N: return m
    p = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); q0 = p.inputs['Base Color']; s0 = q0.links[0].from_socket if q0.links else None; tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sx.inputs[0]); a = N.new('ShaderNodeMath'); a.name = 'grs'; a.operation = 'PINGPONG'; L.new(sx.outputs[0], a.inputs[0]); a.inputs[1].default_value = .055; b = N.new('ShaderNodeMath'); b.operation = 'LESS_THAN'; L.new(a.outputs[0], b.inputs[0]); b.inputs[1].default_value = .013; x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(b.outputs[0], x.inputs[0]); L.new(s0, x.inputs[6]) if s0 else x.inputs[6].__setattr__('default_value', q0.default_value); x.inputs[7].default_value = (.150, .145, .120, 1); L.new(x.outputs[2], q0); return m
class Selimut:
    """Selimut yang mengikuti bentuk badan. atur(ytop, lubang=(x, y, dalam, lebar))."""
    def __init__(s, K, O, x0=-1.45, x1=-.445, tutup=2.62):
        upd(); dg = bpy.context.evaluated_depsgraph_get(); V, F = [], []; j = 0
        for n in O:
            for k in ('kulit', 'baju', 'celana'):
                if k not in n.o: continue
                o = n.o[k].evaluated_get(dg); me = o.to_mesh(); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); M_ = np.array(o.matrix_world); v = v.reshape(-1, 3) @ M_[:3, :3].T + M_[:3, 3]; V.append(v); F += [tuple(i + j for i in p.vertices) for p in me.polygons]; j += len(v); o.to_mesh_clear()
        bv = BVHTree.FromPolygons(np.concatenate(V).tolist(), F); s.X = np.linspace(x0, x1, 62); s.Y = np.linspace(.98, tutup, 96); H = np.full((62, 96), K.ZK)
        for i, x in enumerate(s.X):
            for q, y in enumerate(s.Y): h = bv.ray_cast(Vector((x, y, 2.0)), Vector((0, 0, -1)))[0]; H[i, q] = max(K.ZK, h.z) if h is not None and h.z < 1.05 else K.ZK
        A = cv2.dilate(H.astype(np.float32), np.ones((5, 5), np.uint8)); G = cv2.GaussianBlur(A, (9, 9), 2.2); s.H = np.maximum(G, H) + .014; s.U, s.V = 62, 80; m = garis_sl(); s.o = mesh('selimut', np.zeros((s.U * s.V, 3)), [(i * s.V + q, (i + 1) * s.V + q, (i + 1) * s.V + q + 1, i * s.V + q + 1) for i in range(s.U - 1) for q in range(s.V - 1)], m); s.o['tempel'] = 1; q = s.o.modifiers.new('tebal', 'SOLIDIFY'); q.thickness = .012; q.offset = 1
    def tinggi(s, x, y): i = np.clip((x - s.X[0]) / (s.X[1] - s.X[0]), 0, 60.99); j = np.clip((y - s.Y[0]) / (s.Y[1] - s.Y[0]), 0, 94.99); a, b = np.floor(i).astype(int), np.floor(j).astype(int); f, g = i - a, j - b; H = s.H; return H[a, b] * (1 - f) * (1 - g) + H[a + 1, b] * f * (1 - g) + H[a, b + 1] * (1 - f) * g + H[a + 1, b + 1] * f * g
    def atur(s, ytop, lubang=None, miring=None):
        x, v = np.meshgrid(s.X, np.linspace(0, 1, s.V), indexing='ij'); yt = ytop if miring is None else ytop + (miring - ytop) * np.clip((s.X[-1] - x) / (s.X[-1] - s.X[0]) * 1.6 - .2, 0, 1); y = s.Y[0] + (yt - s.Y[0]) * v; z = s.tinggi(x, y) + .004 * np.sin(x * 40 + y * 13) + .010 * np.exp(-((v - 1) / .03) ** 2)
        if lubang: r = np.hypot((x - lubang[0]) / lubang[3], (y - lubang[1]) / (lubang[3] * 1.25)); w = np.exp(-r ** 2.6); z = z - lubang[2] * w
        s.o.data.vertices.foreach_set('co', np.stack([x, y, z], -1).astype(np.float32).ravel()); s.o.data.update(); s.o.data.shade_smooth()
def baring(n, x, K, putar, t=0, f=0): rebah(n, x, YK, putar, f, K.ZK - .012); n.putar('spine_03', -.9 * sin(t * 2.1)); [n.putar('thigh_' + k, -12) or n.putar('calf_' + k, 22) for k in 'lr']; upd()
def lengan_dw(m, x, K, t=0): m.letak('r', (x + .185, 2.21, K.ZK + .046), (.35, .9, 0), (0, 0, -1), siku=(.5, -.8, .6)); m.rileks('r', .8); m.letak('l', (x + .185, 2.45, K.ZK + .036), (.1, 1, 0), (0, 0, -1), siku=(.8, -.5, .1)); m.rileks('l', .8)
def lengan_ns(n, x, K, kiri=True): kiri and (n.letak('l', (x - .175, 2.19, K.ZK + .046), (-.35, .9, 0), (0, 0, -1), siku=(-.5, -.8, .6)), n.rileks('l', .8)); n.letak('r', (x - .185, 2.33, K.ZK + .036), (-.1, 1, 0), (0, 0, -1), siku=(-.8, -.5, .1)); n.rileks('r', .8)
XD, XN = -1.23, -.65
def kasur_dua(lampu=.35, tanpa=(), ytop=2.10, lubang=0, putar=78, xd=XD, xn=XN, dewi_=True, nisa_=True, kuat=1.0):
    K = kd_(lampu, tanpa=tanpa); m = dewi(lubang=lubang) if dewi_ else None; n = nisa() if nisa_ else None
    def pose(t, kiri=True, pd=putar):
        m and (baring(m, xd, K, pd, t), lengan_dw(m, xd, K)); n and (baring(n, xn, K, -78, t + 1), lengan_ns(n, xn, K, kiri))
    pose(0); O = [q for q in (m, n) if q]; S = Selimut(K, O); S.atur(ytop); isi((-.2, 1.2, 2.1), (-.95, 2.4, .6), 11 * kuat, BU, .5); isi((-.5, 1.4, 1.9), (-.95, 2.4, .6), 7 * kuat, KN, .4); return K, m, n, S, pose
def s09a():
    K, m, n, S, pose = kasur_dua(.5, ('plafon',)); c = Cam(43)
    def u(t, d): pose(t); S.atur(2.24 + .004 * sin(t * 2)); m.kepala(x=2); n.kepala(x=2); m.ekspresi(kedip=.30, takut=.15); n.ekspresi(kedip=kd(t), takut=.2); m.rambut(t, 0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-.93 + a, 1.86 + .03 * e, 2.78 - .16 * e + b), (-.93, 2.02, .5))
    return u
def s09b():
    K, m, n, S, pose = kasur_dua(.5, nisa_=False); c = Cam(56)
    def u(t, d): pose(t); S.atur(1.92); m.kepala(x=3); m.ekspresi(kedip=.35 + .4 * ease((t - 1) / .8), takut=.2); m.rambut(t, 0); p = titik(m, 'neck_01', False); a, b = shake(t, .003); e = ease(t / d); c.at((-.38 - .04 * e + a, 1.72 + .05 * e, 1.26 + b), (p.x + .10, p.y - .03, p.z + .0))
    return u
def s10a():
    K, m, n, S, pose = kasur_dua(.3, ('plafon',)); c = Cam(56); tb = max(.4, W('s10a', 'siulan', 1.1) + .1)
    def u(t, d): pose(t); S.atur(2.30); q = ease((t - tb) / .12); m.kepala(x=2); m.ekspresi(kedip=1); n.kepala(x=2); n.ekspresi(kedip=1 - q, kaget=.35 * q, takut=.4 * q); m.rambut(t, 0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-.93 + a, 1.62 + .05 * e, 1.62 - .06 * e + b), (-.90, 2.42, .60))
    return u
def dekat_ns(sudut_=0, kaku=0, lampu=.3):
    K, m, n, S, pose = kasur_dua(lampu, dewi_=False); return K, n, S, pose
def s10b():
    K, n, S, pose = dekat_ns(); c = Cam(66)
    def u(t, d): pose(t); S.atur(2.10); n.kepala(x=1, z=6); lirik(n, .0030 * sin(max(0, t - .3) * 3.2), 0); n.ekspresi(kaget=.45, takut=.6, kedip=0); n.rambut(t, 0); h = titik(n, 'head', False); a, b = shake(t, .003); e = ease(t / d); c.at((-1.30 + a, 1.78 + .06 * e, 1.18 + b), (h.x + .015, h.y + .05, h.z + .01))
    return u
def s11a():
    K = kd_(.4); tuas(K) if False else None; c = Cam(30)
    def u(t, d): K.update(t); K.lp and None; a, b = shake(t, .006); e = ease(t / d); c.at((-.55 + a, 2.45 - .25 * e, 1.02 + b), (.66, .0, 1.12))
    return u
def s11b():
    K, n, S, pose = dekat_ns(); isi((-1.3, 1.9, 1.3), (-.75, 2.5, .6), 2.2, KN, .2); c = Cam(88); tk = max(.5, W('s11b', 'jendela', .6))
    def u(t, d): pose(t); S.atur(2.10); q = ease((t - tk + .25) / .35); n.kepala(x=1, z=4); lirik(n, .0036 - .0072 * q, 0); n.ekspresi(kaget=.35, takut=.65, kedip=1 if tk + .9 < t < tk + 1.0 else 0); n.rambut(t, 0); h = titik(n, 'head', False); a, b = shake(t, .002); e = ease(t / d); c.at((-1.32 + a, 2.12 + .04 * e, 1.12 + b), (h.x - .005, h.y + .075, h.z + .012))
    return u
def s12a():
    K, n, S, pose = dekat_ns(); isi((-1.25, 1.7, 1.0), (-.75, 2.4, .6), 4.5, KN, .2); c = Cam(47)
    def u(t, d): pose(t); S.atur(2.10); n.kepala(x=-3, z=10); lirik(n, .0026, 0); n.ekspresi(kaget=.45, takut=.75, kedip=0); n.putar('spine_03', -2.4 * abs(sin(t * 3))); n.rambut(t, 0); h = titik(n, 'head', False); a, b = shake(t, .003); e = ease(t / d); c.at((-1.30 + a, 1.96 + .04 * e, .60 + b), (h.x + .02, h.y + .0, h.z + .03))
    return u
def s12b():
    K, n, S, pose = dekat_ns(); isi((-1.3, 1.9, 1.2), (-.75, 2.5, .6), 2.2, KN, .2); c = Cam(84)
    def u(t, d): pose(t); S.atur(2.10); q = ease((t - .35) / .7); n.kepala(x=2 + 4 * q, z=10 - 14 * q); lirik(n, .0028 - .0026 * q, -.0010 * q); n.ekspresi(kaget=.45 + .4 * q, takut=.8, kedip=0); n.rambut(t, 0); h = titik(n, 'head', False); a, b = shake(t, .003); e = ease(t / d); c.at((-1.34 + a, 2.05 + .05 * e, 1.02 + b), (h.x + .010, h.y + .05, h.z + .01))
    return u
XD2, XN2 = -1.17, -.67
def s13a():
    K, m, n, S, pose = kasur_dua(.35, nisa_=False, xd=XD2); isi((-.5, 1.9, 1.3), (-1.0, 2.5, .6), 2.4, KN, .2); c = Cam(74)
    def u(t, d): pose(t); S.atur(1.92); m.kepala(x=2); m.ekspresi(kedip=1, takut=.1); m.rambut(t, .8); helai_tarik(m, .35 + .65 * ease(t / .9), t); h = titik(m, 'head', False); a, b = shake(t, .003); e = ease(t / d); c.at((-.42 - .03 * e + a, 1.96 + .04 * e, 1.10 + b), (h.x + .01, h.y + .045, h.z + .01))
    return u
def s13b():
    K, m, n, S, pose = kasur_dua(.4, ('plafon',), xd=XD2, xn=XN2); c = Cam(47)
    def u(t, d): pose(t, False); q = ease((t - .30) / 1.7); y = 1.92 + .40 * q; S.atur(1.92, miring=y); x = -1.02 - .10 * q; z = float(S.tinggi(np.array(x), np.array(min(y, 2.4)))); n.letak('l', (x, y - .015, z + .062), (-.75, .35, -.15), (0, -.1, -1), siku=(.4, -.3, 1.6)); n.jari('l', 40, 26); m.kepala(x=2); m.ekspresi(kedip=1); n.kepala(x=4); n.ekspresi(takut=.6, kedip=0); m.rambut(t, .3); helai_tarik(m, .7, t); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-.98 + a, 1.55 + .04 * e, 1.86 + b), (-.97, 2.30, .62))
    return u
def kosongkan(m, X, Y, r):
    """Badan dan jaket di dalam jari-jari r (dilihat dari atas) tidak ada: di situ memang kosong."""
    for k in ('baju', 'kulit', 'celana'):
        if k not in m.o: continue
        me = m.o[k].data
        for i, q in enumerate(list(me.materials)):
            if q is None: continue
            q = q.copy(); me.materials[i] = q; nt = q.node_tree; N, L = nt.nodes, nt.links; o = next(x for x in N if x.type == 'OUTPUT_MATERIAL'); s0 = o.inputs[0].links[0].from_socket; g = N.new('ShaderNodeNewGeometry'); v = N.new('ShaderNodeVectorMath'); v.operation = 'SUBTRACT'; L.new(g.outputs['Position'], v.inputs[0]); v.inputs[1].default_value = (X, Y, 0); w = N.new('ShaderNodeVectorMath'); w.operation = 'MULTIPLY'; L.new(v.outputs[0], w.inputs[0]); w.inputs[1].default_value = (1 / r, 1 / (r * 1.25), 0); l = N.new('ShaderNodeVectorMath'); l.operation = 'LENGTH'; L.new(w.outputs[0], l.inputs[0]); c = N.new('ShaderNodeMath'); c.operation = 'LESS_THAN'; L.new(l.outputs['Value'], c.inputs[0]); c.inputs[1].default_value = 1; x = N.new('ShaderNodeMixShader'); t = N.new('ShaderNodeBsdfTransparent'); L.new(c.outputs[0], x.inputs[0]); L.new(s0, x.inputs[1]); L.new(t.outputs[0], x.inputs[2]); L.new(x.outputs[0], o.inputs[0])
def lubang_sl(m, K):
    """Titik lubang punggung di dunia: dari tulang spine_03 ke arah punggung."""
    upd(); p = titik(m, 'spine_03', False); return p
def s14a():
    K, m, n, S, pose = kasur_dua(.55, ('plafon', 'kiri'), lubang=1, putar=122, xd=-1.10, xn=-.66, ytop=2.34); isi((-1.7, 1.7, 1.7), (-1.15, 2.2, .7), 4, KN, .3); c = Cam(58); pose(0); p = lubang_sl(m, K); X, Y = p.x - .045, p.y - .01; tm = max(.3, W('s14a', 'masuk', .6) - .05); z0 = float(S.tinggi(np.array(X), np.array(Y))); kosongkan(m, X, Y, .150)
    def u(t, d):
        pose(t, False); q = ease((t - tm) / .30); g = .010 * max(0, sin((t - tm - .3) * 5)) * (t > tm + .3); dl = .20 * q + g; S.atur(2.36, (X, Y, dl, .105)); zz = z0 + .050 * (1 - q) + (.105 - dl) * q; k = ease((t + .1) / max(.3, tm)); n.letak('l', (X + .05 * (1 - k), Y - .02, zz + .05 * (1 - k)), (-.55 + .32 * q, .25 - .1 * q, -.10 - .90 * q), (-.55, -.1, -.80 + .5 * q), siku=(.6, -.3, 1)); n.jari('l', 14 + 10 * q, 10); m.kepala(x=2); m.ekspresi(kedip=1); m.rambut(t, .2); n.kepala(x=2); n.ekspresi(takut=.8, kaget=.5, kedip=0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-1.24 + a, 1.86 + .03 * e, 1.92 - .10 * e + b), (X + .05, Y + .02, .66))
    return u
def s14b():
    K, n, S, pose = dekat_ns(); isi((-1.3, 1.9, 1.2), (-.75, 2.5, .6), 2.4, KN, .2); c = Cam(72)
    def u(t, d): pose(t); S.atur(2.10); q = ease(t / .4); n.kepala(x=3 - 9 * q, z=2); lirik(n, 0, -.0012 * (1 - q)); n.ekspresi(kaget=.5 + .5 * q, takut=.9, kedip=0, bicara=.10 * q); n.rambut(t, .1); h = titik(n, 'head', False); a, b = shake(t, .005); e = ease(t / d); c.at((-1.32 + a, 2.02 + .06 * e, 1.05 + b), (h.x + .010, h.y + .05, h.z + .01))
    return u
def s15a():
    K, m, n, S, pose = kasur_dua(.35, nisa_=False, xd=XD2); isi((-.5, 1.9, 1.3), (-1.0, 2.5, .6), 2.4, KN, .2); c = Cam(96); tb = max(.3, W('s15a', 'kebuka', .6) + .02)
    def u(t, d): pose(t); S.atur(1.92); q = ease((t - tb) / .10); m.kepala(x=0); lirik(m, .0004, 0); m.ekspresi(kedip=1 - q, takut=.25); m.rambut(t, .1); h = titik(m, 'head', False); a, b = shake(t, .002); e = ease(t / d); c.at((-.44 - .03 * e + a, 2.02 + .03 * e, 1.06 + b), (h.x - .01, h.y + .06, h.z + .01))
    return u
def s15b():
    K, m, n, S, pose = kasur_dua(.4, ('plafon',), xd=XD2, xn=XN2); c = Cam(66)
    def u(t, d): pose(t, False); S.atur(2.20, miring=2.26); q = ease((t - .1) / .5); n.letak('l', (-1.12 + .40 * q, 2.26 - .04 * q, .92 - .02 * q), (-.75, .35, -.1), (0, -.1, -1), siku=(.5, -.6, .8)); n.jari('l', 20, 12); m.kepala(x=-2, y=2 * sin(t * 2)); ucap_tokoh(m, 'DEWI BISIK', 's15b', t, takut=.55); n.kepala(x=-4 * q); n.ekspresi(kaget=.8, takut=.9, kedip=0); m.rambut(t, .15); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-.74 + a, 1.72 + .06 * e, 1.52 - .05 * e + b), (-1.02, 2.50, .63))
    return u
# ---------- s16-s18
def s16a():
    K = kd_(.6); m = dewi(); baring(m, XD, K, 60); lengan_dw(m, XD, K); n = nisa(); isi((.9, .3, 2.0), (.2, 1.6, 1.0), 14, KN, .5); c = Cam(36); T = max(1.5, DUR('s16a') - .55)
    def u(t, d): m.kepala(x=-4, z=8); m.ekspresi(kedip=0, takut=.4); m.rambut(t, 0); jalan(n, 'walk', (-.12, 2.35), (.52, .98), min(t, T), detik=T); t > T - .2 and gerak(n, 'walk', 0, _f=16, ke=('idle-subtle', t, ease((t - T + .2) / .3))); n.r.rotation_euler.z = .42; upd(); q = ease((t - T + .5) / .5); q > 0 and (lambda b0: (n.letak('l', (.88, .72, 1.06), (.75, -.6, 0), (0, 0, -1), siku=(.3, .5, -1)), n.pasang_pose('l', b0, n.ambil('l'), q)))(n.ambil('l')); n.kepala(x=2, z=8 * q); n.ekspresi(kaget=.6, takut=.9, kedip=0); n.rambut(t, .4); a, b = shake(t, .010); e = ease(t / d); c.at((1.22 + a, .32, 1.46 + b), (.02, 1.75, .98))
    return u
def s16b():
    L = Lorong(True, paku=True, lampu=.9); n = nisa((.42, 5.42, 0), pi / 2); isi((.1, 4.6, 1.9), (.95, 5.5, 1.4), 5, KN, .4); isi((-.2, 6.3, 1.8), (.95, 5.5, 1.4), 3, BR, .3); c = Cam(50); t0 = .08
    def u(t, d): siap(n, 0, .53, 5.40, pi / 2 - .1); k = (t - t0) % .27 / .27; hb = t - t0 < 2.0; g = (.5 - .5 * cos(2 * pi * k)) if hb else .15; n.putar('spine_03', 3 * (1 - g)); n.kepala(x=2, z=10); n.letak('r', (.905 - .125 * g, 5.42, 1.47 + .035 * g), (.30, .05, .95), (1, 0, -.2), siku=(-.2, -.6, -1)); n.jari('r', 78, 60); n.letak('l', (.925, 5.70, 1.30), (.1, .1, 1), (1, 0, 0), siku=(-.3, .6, -1)); n.jari('l', 5, 4); n.ekspresi(takut=.8, kaget=.4, kedip=kd(t)); n.rambut(t, .2); a, b = shake(t, .008); e = ease(t / d); c.at((.05 + a, 4.42 + .05 * e, 1.56 + b), (.84, 5.50, 1.42))
    return u
def s17a():
    L = Lorong(True, buka={4: 2}, bilik={4: .9}, paku=True, lampu=.9); m = yuli((1.05, 5.58, 0), -pi / 2); isi((-.1, 4.9, 1.7), (1.1, 5.6, 1.25), 9, KN, .5); c = Cam(43); tb = max(.25, W('s17a', 'kebuka', .6) - .15); ts = W('s17a', 'senyum', 2.9)
    def u(t, d): L.p[4].buka(2 + 78 * ease((t - tb) / .7)); siap(m, t * .3, 1.16, 5.60, -pi / 2 + .30); mata(m, (.1, 5.1, 1.3), .8, x=2); m.ekspresi(senyum=.15 + .85 * ease((t - ts + .3) / .7), kedip=0); m.rambut(t, .05); a, b = shake(t, .004); e = ease(t / d); c.at((-.72 + .04 * e + a, 4.55 + .12 * e, 1.42 + b), (1.08, 5.60, 1.12))
    return u
def s17b():
    L = Lorong(True, buka={4: 86}, bilik={4: 1.5}, paku=True, lampu=.7); m = yuli((2.42, 5.2, 0), -pi / 2); isi((1.3, 5.3, 1.7), (2.45, 5.5, 1.15), 8, KN, .4); c = Cam(37)
    def u(t, d): gerak(m, 'walk-female', t * .55); m.r.rotation_euler.z = -pi / 2; m.r.location.x, m.r.location.y = 2.40, 5.25 + .52 * ease(t / d); upd(); [m.letak(k, (2.545, m.r.location.y - s_ * .25, .80), (0, -s_ * .25, -1), (1, 0, 0), siku=(-.8, -s_ * .7, -.1)) for k, s_ in (('l', 1), ('r', -1))]; mata(m, (-.3, 5.3, 1.3), .9, x=2); m.ekspresi(senyum=1, kedip=0); m.rambut(t, .05); a, b = shake(t, .004); e = ease(t / d); c.at((-.10 + .10 * e + a, 5.42, 1.44 + b), (2.40, 5.56, 1.06))
    return u
PT_ = [('sekar', 2, 1, 3.0), ('dewi', 3, -1, 4.3), ('yuli', 4, 1, 5.6)]
def lorong_tiga(buka=78, bilik=.8, lampu=.7): L = Lorong(True, buka={2: buka, 3: buka, 4: buka}, bilik={2: bilik, 3: bilik, 4: bilik}, paku=True, lampu=lampu); L.kain(0); return L
def s18a():
    L = lorong_tiga(3, .1); c = Cam(33); E = [L.lb[k] for k in (2, 3, 4)]
    def u(t, d):
        for i, k in enumerate((4, 3, 2)): q = ease((t - .15 - .38 * i) / .6); L.p[k].buka(2 + 78 * q); L.lb[k].data.energy = 110 * q
        a, b = shake(t, .004); e = ease(t / d); c.at((.05 + a, .35 + .12 * e, 2.42 + b), (0, 4.4, .75))
    return u
def s18b():
    L = lorong_tiga(); O = [(sekar(lubang=0), *PT_[0][2:], .0), (dewi(), *PT_[1][2:], max(.7, W('s18b', 'Dewi', 1.0) - .1)), (yuli(), *PT_[2][2:], max(1.5, W('s18b', 'Yuli', 1.9) - .1))]; isi((0, .8, 2.4), (0, 4, 1.2), 24, KN, .8); c = Cam(35)
    def u(t, d):
        for m, s_, y, t0 in O: q = ease((t - t0) / .8); gerak(m, 'walk-female', t, ke=('idle-subtle', t, 1 if t < t0 or q > .97 else 0)); m.r.location.x, m.r.location.y = s_ * (1.55 - 1.0 * q), y; m.r.rotation_euler.z = -s_ * (pi / 2 - .75 * ease((t - t0 - .3) / .6)); upd(); mata(m, (-.1, .9, 1.4), .8, x=4); m.ekspresi(senyum=.75, kedip=0); m.rambut(t, .1)
        a, b = shake(t, .004); e = ease(t / d); c.at((.05 + a, .42 + .15 * e, 2.36 + b), (0, 4.0, .85))
    return u
def s18c():
    L = lorong_tiga(lampu=.8); O = [(sekar(lubang=0), .02, 3.00), (dewi(), -.60, 3.45), (yuli(), .60, 3.45)]; isi((-.4, .9, 2.2), (0, 3.2, 1.2), 22, KN, .7); isi((.7, 1.4, 1.2), (0, 3.2, 1.2), 5, BR, .4); c = Cam(33)
    def u(t, d):
        w = ease((t - .1) / .6)
        for i, (m, x, y) in enumerate(O): siap(m, t * .3 + i, x, y, -x * .25); mata(m, (-.32, .7, 1.35), .85, x=3); m.ekspresi(senyum=.6 + .4 * w, kedip=0); m.rambut(t, .3 + 1.2 * w * (.75 + .25 * sin(t * 2.2))); i and helai_tarik(m, w * (.6 + .4 * sin(t * 2.2)), t)
        a, b = shake(t, .004); e = ease(t / d); c.at((.20 + a, .12 + .32 * e, 1.46 + b), (.0, 3.3, 1.06))
    return u
# ---------- s19-s20
def s19a():
    L = Lorong(True, buka={1: 16}, bilik={1: .1}, paku=True, lampu=.55); L.lb[1].data.color = (1, .62, .28); isi((-.2, 3.6, 2.2), (-.9, 1.8, 1.0), 4, BU, .5); c = Cam(43); tn = max(.4, W('s19a', 'nyala', 2.4) - .1); s_ = light('AREA', (-1.35, 1.95, 1.2), 0, (1, .62, .28), .35, target=(0, 1.2, .2), gl=False)
    def u(t, d): q = min(1, max(0, (t - tn) / .06)) * (1 - .6 * (tn + .10 < t < tn + .17)); L.lb[1].data.energy = 70 * q; s_.data.energy = 16 * q; L.p[1].buka(16 + 8 * ease((t - tn) / .8)); a, b = shake(t, .004); e = ease(t / d); c.at((.62 + a, 3.75 - .15 * e, 1.46 + b), (-.98, 1.62, 1.10))
    return u
def s19b():
    D = Depan(True, 38); D.p.buka(100); balok([(0, 1.2, -.0, 3, 2.2, .10)], tegel(), None, 'lantai_d'); c = Cam(47)
    def u(t, d): D.update(t); D.pg.buka(27 + 5 * sin(t * 1.5)); a, b = shake(t, .005); e = ease(t / d); c.at((-.16 + a, 1.55 - .35 * e, 1.50 + b), (.50, -7.0, 1.02))
    return u
def s20a():
    L = Lorong(True, buka={1: 74}, bilik={1: 1.0}, paku=True); L.lb[1].data.color = (1, .66, .34); m = ratmi((-1.0, 1.67, 0)); psi = pi / 2 - .62; isi((-.2, .35, 1.8), (-1.0, 1.7, 1.25), 7, KN, .5); c = Cam(43)
    def u(t, d): siap(m, t * .3, -1.00, 1.67, psi); m.kepala(x=2, z=-2 + 4 * sin(t * 1.5)); upd(); w = .5 + .5 * sin(t * 6.0); m.letak('r', (-.72, 1.42, 1.18 + .03 * w), (.35 * (1 - w) + .05, -.45 + .3 * w, .95), (-.75, .55, .1), siku=(.1, -.8, -1)); [m.tekuk('r', j, 6 + 50 * w, 8 + 46 * w, 5 + 24 * w) for j in ('index', 'middle', 'ring', 'pinky')]; m.ekspresi(senyum=.12, takut=.15, kedip=kd(t, 4)); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((.30 - .03 * e + a, -.28 + .12 * e, 1.42 + b), (-.98, 1.67, 1.16))
    return u
def s20b():
    D = Depan(True, 24); isi((.4, -4.4, 2.6), (.3, -7, 1.0), 40, BU, 1.0); c = Cam(37)
    def u(t, d): D.update(t); D.pg.buka(27 + 6 * sin(t * 1.4)); a, b = shake(t, .006); e = ease(t / d); c.at((.95 + a, -3.70 - .30 * e, .42 + b), (.74, -7.0, 1.10))
    return u
def s90c():
    K, m, n, S, pose = kasur_dua(.8, ('plafon', 'kiri'), xd=-1.17, xn=-.67, kuat=.9); isi((-.92, 1.9, 1.5), (-.92, 2.55, .6), 4, KN, .3); c = Cam(47)
    def u(t, d): pose(0, False); S.atur(2.20, miring=2.42); X, Y = -1.19, 2.31; n.letak('l', (X, Y, float(S.tinggi(np.array(X), np.array(Y))) + .085), (-.95, .25, .02), (0, 0, -1), siku=(.4, -.5, 1.2)); n.jari('l', 22, 14); m.kepala(x=2, z=8); n.kepala(x=0, z=-10); lirik(n, 0, -.0006); m.ekspresi(kedip=1); n.ekspresi(kaget=.8, takut=.9, kedip=0); m.rambut(0, 0); n.rambut(0, 0); c.at((-.94, 2.02, 2.02), (-.94, 2.50, .62))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
