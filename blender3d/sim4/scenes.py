"""Syal Ibu Mertua Part 4. Memakai sim1-sim3. Baru di sini: kuyang dari dekat (KuyangM), kaca jendela pecah (Pecahan), gigitan(n) = bekas gigitan bertumpuk, garam dilempar (Sebar), lemari dan laci berantakan (Berantakan), langit fajar (fajar)."""
import sys, os
import importlib.util as _iu
_B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _muat_(nm, f):
    if nm not in sys.modules: q = _iu.spec_from_file_location(nm, f); m = _iu.module_from_spec(q); sys.modules[nm] = m; q.loader.exec_module(m)
    return sys.modules[nm]
S3 = _muat_('sim3_s', _B + '/sim3/scenes.py'); globals().update({k: v for k, v in vars(S3).items() if not k.startswith('__') and not (k[:1] == 's' and k[1:3].isdigit())})
_D = os.path.dirname(os.path.abspath(__file__)); muat(_D); DUR = rencana(os.path.basename(_D)); _leher = S2._leher; _sela = DS._sela; MT = 'BU MARNI'; NAD = 'NADIA'; XJ = -.62
# ---------- alat baru
class KuyangM(Kuyang):
    """Kuyang berwajah Rena (Part 3 s18 ke atas). di(...) menyorot wajah dari arah pandangnya sendiri; terang = kuat sorotan."""
    def __init__(s, terang=1.0, lebat=2600, bawah=1.0):
        mat('untaian', (.034, .0062, .0056), .22, color2=(.014, .003, .003), nscale=12, coat=.5, bump=.5, bscale=50); super().__init__(muka=True, cahaya=0, lebat=lebat); _mata_gelap(s.n); s.sr = [(light('AREA', (0, 0, 0), k * terang, w, .35, target=(0, 0, 1), gl=False), o) for k, w, o in ((2.4, BU, (-.55, -.62, .30)), (.8, KG, (.60, -.70, -.35)), (3.2 * bawah, BH, (.1, -1.1, -.85)))]
    def di(s, t, p, rz=0, tunduk=0, miring=0, laju=(0, 0, 0)):
        super().di(t, p, rz, tunduk, miring, laju); R = Matrix.Rotation(rz, 3, 'Z')
        for i, (L, o) in enumerate(s.sr): a = R @ Vector(o); L.location = s.p + a; L.rotation_euler = (Vector((0, 0, -.42 if i == 2 else 0)) - a).to_track_quat('-Z', 'Y').to_euler()
def kaca_daun(j): return [o for e, _ in j.daun for o in e.children_recursive if o.type == 'MESH' and o.data.materials and 'kaca' in o.data.materials[0].name]
class Pecahan:
    """Kaca jendela yang pecah ke dalam kamar: update(t) dengan pecah di detik t0. lepas = daun kaca yang hilang."""
    def __init__(s, j, t0, x0=-1.07, x1=-.17, z0=1.08, z1=2.0, y=3.22, N=70, seed=3, dari=(-.85, 1.75)):
        s.kc = kaca_daun(j); s.t0 = t0; g = np.random.default_rng(seed); m = mat('beling_j', (.20, .30, .32), .04, coat=1, emit=(.10, .17, .22), power=.35); s.L = []
        for i in range(N):
            x, z = g.uniform(x0, x1), g.uniform(z0, z1); r = g.uniform(.018, .062) * (1 if i % 3 else .5); a = np.sort(g.uniform(0, 6.28, 4)); P_ = [(r * cos(q) * g.uniform(.6, 1.1), 0, r * sin(q) * g.uniform(.6, 1.2)) for q in a]; o = mesh('beling_j', P_ + [(u_, .004, w) for u_, _, w in P_], [(0, 1, 2, 3), (7, 6, 5, 4)] + [(k, (k + 1) % 4 + 4 if 0 else k + 4, (k + 1) % 4 + 4, (k + 1) % 4) for k in range(4)], m); o['tempel'] = 1; d = np.array([x - dari[0], z - dari[1]]); v = np.array([d[0] * 1.8 + g.normal(0, .25), -g.uniform(.9, 3.0), d[1] * 1.6 + g.uniform(-.1, .9)]); s.L.append((o, np.array([x, y, z]), v, g.uniform(-9, 9, 3)))
    def update(s, t):
        q = t - s.t0; [setattr(o, 'hide_render', bool(q > 0)) for o in s.kc]
        for o, p, v, w in s.L:
            o.hide_render = bool(q <= 0); T = max(0, q); h = p[2] + v[2] * T - 4.9 * T * T
            if h < .008: T = (v[2] + math.sqrt(v[2] ** 2 + 19.6 * (p[2] - .008))) / 9.8; h = .008; o.rotation_euler = (pi / 2, 0, w[2])
            else: o.rotation_euler = tuple(w * T)
            o.location = (p[0] + v[0] * T, p[1] + v[1] * T, h)
class Sebar:
    """Segenggam garam dilempar dari p ke arah v pada detik t0."""
    def __init__(s, t0, N=420, seed=5, lebar=.55):
        g = np.random.default_rng(seed); s.t0 = t0; s.N = N; s.D = g.normal(0, 1, (N, 3)) * [lebar, .8, lebar]; s.r = g.uniform(.003, .0075, N); s.k = g.uniform(.55, 1.15, N); s.oc = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], float); F0 = np.array([[0, 2, 4], [2, 1, 4], [1, 3, 4], [3, 0, 4], [2, 0, 5], [1, 2, 5], [3, 1, 5], [0, 3, 5]]); s.o = mesh('garam_s', np.zeros((N * 6, 3)), (np.arange(N)[:, None, None] * 6 + F0[None]).reshape(-1, 3), mat('garam_s', (.70, .70, .66), .5, emit=(.5, .55, .55), power=.25), None, False); s.o['tempel'] = 1
    def update(s, t, p, v):
        T = max(0, t - s.t0); s.o.hide_render = bool(t < s.t0); C = np.array(p) + (np.array(v) * s.k[:, None] + s.D) * T * (1 - .25 * min(T, 1)); C[:, 2] = np.maximum(.006, C[:, 2] - 4.9 * T * T); tulis(s.o, (C[:, None] + s.oc[None] * s.r[:, None, None]).reshape(-1, 3))
def _gbr_gigit(seed=7, W_=2048, H_=384, pudar=1.0):
    """Peta bekas gigitan kering bertumpuk: R = kuat bekas. u = sudut leher, v = tinggi."""
    if 'gigit_i' in bpy.data.images: return bpy.data.images['gigit_i']
    import cv2; g = np.random.default_rng(seed); A = np.zeros((H_, W_), np.float32)
    for i in range(34):
        cx = g.uniform(.03, .97) * W_ if i > 15 else (.5 + g.normal(0, .15)) * W_; cy = H_ * (.50 + g.normal(0, .13)); rx, ry = W_ * .052 * g.uniform(.85, 1.15), H_ * .20 * g.uniform(.85, 1.15); rot = g.uniform(-.5, .5); tua = g.uniform(.45, 1)
        for sisi in (1, -1):
            for a in np.linspace(.35, pi - .35, 8): dx, dy = rx * cos(a), sisi * ry * sin(a); x, y = cx + dx * cos(rot) - dy * sin(rot), cy + dx * sin(rot) + dy * cos(rot); q = np.zeros_like(A); cv2.ellipse(q, (int(x), int(y)), (int(W_ * .0062 * g.uniform(.8, 1.2)), int(H_ * .020 * g.uniform(.8, 1.3))), float(np.degrees(rot)) + 90 * cos(a) * .4, 0, 360, float(tua), -1, 16); A = np.maximum(A, q)
        q = np.zeros_like(A); cv2.ellipse(q, (int(cx), int(cy)), (int(rx), int(ry)), float(np.degrees(rot)), 0, 360, float(.30 * tua), int(H_ * .035), 16); A = np.maximum(A, cv2.GaussianBlur(q, (0, 0), 7))
    A = np.maximum(cv2.GaussianBlur(A, (0, 0), 1.6), .55 * cv2.GaussianBlur(A, (0, 0), 9)); im = bpy.data.images.new('gigit_i', W_, H_, float_buffer=False, is_data=True); im.pixels.foreach_set(np.repeat(A[::-1, :, None], 4, 2).astype(np.float32).ravel()); im.update(); im.pack(); return im
def gigitan(n, kuat=1.0, warna=(.235, .030, .026)):
    """Bekas gigitan lama yang kering, bertumpuk melingkar di leher. kuat .35 = sudah pudar (Part 5)."""
    H = n.m; z0 = n.r.data.bones['neck_01'].head_local.z; im = _gbr_gigit(); cy = H['leher'][2]
    def f(q, v):
        N, L = q.nt.nodes, q.nt.links; X = q.xyz(v); a = q.m('ADD', q.m('MULTIPLY', q.m('ARCTAN2', X[0], q.m('SUBTRACT', cy, X[1])), 1 / (2 * pi)), .5); h = q.m('DIVIDE', q.m('SUBTRACT', q.m('SUBTRACT', X[2], q.m('MULTIPLY', X[1], .25)), z0 - .022), .105); c = N.new('ShaderNodeCombineXYZ'); L.new(a, c.inputs[0]); L.new(h, c.inputs[1]); t = N.new('ShaderNodeTexImage'); t.image = im; t.extension = 'CLIP'; L.new(c.outputs[0], t.inputs[0]); s_ = N.new('ShaderNodeSeparateColor'); L.new(t.outputs[0], s_.inputs[0]); return q.m('MINIMUM', q.m('MULTIPLY', q.m('MULTIPLY', s_.outputs[0], kuat), q.m('MULTIPLY', q.m('LESS_THAN', q.m('ABSOLUTE', X[0]), .11), q.m('MINIMUM', 1, q.m('MAXIMUM', 0, q.m('DIVIDE', q.m('SUBTRACT', H['mz'] - .046 * H['hS'], X[2]), .012))))), .92)
    _sela(n.o['kulit'], warna, f)
def marni_luka(kuat=1.0):
    m = marni(syal=False); gigitan(m, kuat); o = m.o['baju']; v = V3(o); z0 = m.r.data.bones['neck_01'].head_local.z; cy = m.m['leher'][2]; w = np.clip((v[:, 2] - z0 + .045) / .05, 0, 1) * (np.hypot(v[:, 0], v[:, 1] - cy) < .115); v[:, 2] -= .030 * w; v[:, 0] *= 1 + .10 * w; v[:, 1] = cy + (v[:, 1] - cy) * (1 + .10 * w); tulis(o, v); return m
def genggam_tegak(n, k, p, siku=None, dr=None, jari=46):
    """Tangan k menggenggam benda tegak (botol, gagang) yang sumbunya lewat p. dr = arah jari."""
    q = 1 if k == 'l' else -1; F = Vector(dr).normalized() if dr is not None else arah(n, (-q * .35, -.94, 0)).normalized(); N = (UP.cross(F) * q).normalized(); tgn(n, k, Vector(p) - F * .078 - N * .034, F, N, siku=siku); n.jari(k, jari, 30)
class Berantakan:
    """Lemari rendah terbuka + laci ditarik di sudut kiri depan dapur (menghadap +X), isinya berserakan."""
    def __init__(s, laci=(.24, .15), buka=(95, 100)):
        w = (.110, .070, .043); s.l = P.lemari(-1.95, .62, 0, 90, gaya='kecil', warna=w, ukuran=(1.00, .44, .95), buka=buka); g = random.Random(4); KN_ = [(.16, .13, .10), (.10, .15, .16), (.24, .20, .13), (.19, .08, .07), (.25, .25, .21)]; s.k = []
        for i, (y, z, r) in enumerate(((.36, .0, 0), (.60, .0, 20), (.86, .0, -12), (.38, 1, 8), (.66, 1, -25), (.88, 1, 14))): h = s.l.papan[min(int(z), len(s.l.papan) - 1)]; s.lipat(-1.95 + .03 * (i % 2), y, h, KN_[i % 5], r, 1 + i % 2)
        for i, (x, y, r) in enumerate(((-1.38, .30, 30), (-1.10, .62, -50), (-1.42, 1.02, 75), (-.86, .28, 10))): s.gumpal(x, y, 0, KN_[(i + 2) % 5], r)
        PR.kardus(-.72, .80, 0, 25, ukuran=(.30, .24, .18), terbuka=True); P.piring(-.46, .42, 0, 0, gaya='blirik'); K = Rakit(empty('laci', (-1.98, 1.60, 0))); m = bahan('kayu', w); mk = bahan('kayu', tuple(q * .7 for q in w)); W2, D2, H2 = .50, .38, .78; [K.k(m, 0, q * (W2 / 2 - .011), H2 / 2, D2, .022, H2) for q in (-1, 1)]; K.k(mk, -D2 / 2 + .006, 0, H2 / 2, .012, W2 - .03, H2); [K.k(m, 0, 0, z, D2 + (.03 if z > .7 else 0), W2 - .044 + (.07 if z > .7 else 0), .020) for z in (.06, .285, .52, H2 - .01)]; K.jadi('laci'); s.lc = []
        for i, z in enumerate((.645, .402, .170)): e = empty('laci_k', (-1.98 + (laci[i] if i < len(laci) else 0), 1.60, z)); K = Rakit(e); hh = .175; [K.k(m, 0, q * .215, -.01, D2 - .03, .012, hh - .03) for q in (-1, 1)]; K.k(mk, 0, 0, -hh / 2 + .012, D2 - .03, .43, .010); K.k(m, -.165, 0, -.01, .012, .43, hh - .03); K.k(m, D2 / 2 - .004, 0, 0, .020, .445, hh, bv=.004); K.o(bahan('kuningan', 'emas'), (D2 / 2 + .016, 0, 0), .014); K.jadi('laci_k'); s.lc.append(e); [s.lipat(.02 * j - .02, -.10 + .19 * j, -hh / 2 + .018, KN_[(i + j) % 5], 10 - 30 * j, 1, e, .7) for j in range(2)]
    def lipat(s, x, y, z, w, putar=0, n=2, induk=None, k=1.0):
        for i in range(n): o = P.bantal(x, y, z + .045 * i * k, putar + 7 * i, warna=w, ukuran=(.24 * k, .18 * k, .055 * k), induk=induk); s.k.append(o); [c.__setitem__('tempel', 1) for c in o.e.children_recursive]
    def gumpal(s, x, y, z, w, putar=0):
        k = Kain(w, f'kain_b{x}', 22, 20, .004); g = random.Random(int(putar)); a = math.radians(putar); T_ = [(x + cos(a) * .36 * (i / 5 - .5) + g.uniform(-.02, .02), y + sin(a) * .36 * (i / 5 - .5), z + .012 + .045 * (i % 2) + .02 * g.random()) for i in range(6)]; k.set(T_, (-sin(a), cos(a), 0), .26, 1); k.o['tempel'] = 1
    def tarik(s, i, q): s.lc[i].location.x = -1.98 + q
def fajar(q=.5):
    """Langit menjelang pagi: kebiruan, makin terang kalau q naik."""
    b = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); b.inputs[0].default_value = (.016 + .12 * q, .040 + .16 * q, .085 + .19 * q, 1); return b
def sembunyi_luar(y=5):
    upd(); [setattr(o, 'hide_render', True) for o in bpy.context.scene.objects if o.type == 'MESH' and o.matrix_world.translation.y > y and 'langit' not in o.name]
def _tutup(**k): a = dict(buka=.02); a.update(k); K = _kamar_rena(**a); m = mat('kaca_bening', (.06, .10, .13), .05, alpha=.07, fog=False); [o.data.materials.__setitem__(0, m) for o in kaca_daun(K.j)]; return K
def pecah_sisa(K, seed=8):
    """Jendela tanpa kaca: daun kacanya disembunyikan, sisa pecahan runcing menempel di bingkai."""
    [setattr(o, 'hide_render', True) for o in kaca_daun(K.j)]; g = np.random.default_rng(seed); m = mat('beling_s', (.05, .085, .095), .06, coat=.6, alpha=.75)
    for x0, x1 in ((-1.055, -.68), (-.56, -.185)):
        for i in range(9): sd = i % 4; a = g.uniform(.08, .92); h = g.uniform(.02, .13); w = g.uniform(.03, .07); z0, z1 = 1.055, 2.005; P_ = {0: [(x0 + a * (x1 - x0) - w, z0), (x0 + a * (x1 - x0) + w, z0), (x0 + a * (x1 - x0) + .02, z0 + h)], 1: [(x0 + a * (x1 - x0) - w, z1), (x0 + a * (x1 - x0) + .01, z1 - h), (x0 + a * (x1 - x0) + w, z1)], 2: [(x0, z0 + a * .9 - w), (x0 + h * .7, z0 + a * .9), (x0, z0 + a * .9 + w)], 3: [(x1, z0 + a * .9 - w), (x1, z0 + a * .9 + w), (x1 - h * .7, z0 + a * .9)]}[sd]; mesh('beling_s', [(x, 3.255, z) for x, z in P_] + [(x, 3.259, z) for x, z in P_], [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], m)['tempel'] = 1
    return K
def _rapat(n, d=0, z=0):
    """Nadia bersandar menahan jendela, dua tangan di kusen."""
    siap(n, d, XJ, 2.93, .10); n.putar('spine_02', -3); upd(); [(tgn(n, k, (XJ + g * .46, 3.06, 1.02 + z), (g * .55, .35, -.55), (0, 1, .1), siku=(g * .8, -.35, -.5)), n.jari(k, 12, 10)) for k, g in (('l', 1), ('r', -1))]
# ---------- s01 membanting jendela
def s01a():
    K = _kamar_rena(tanpa=()); n = nadia(); air_mata(n); isi((-.05, 1.9, 1.9), (XJ, 2.9, 1.4), 7, KG, .5); isi((-1.3, 2.0, 1.8), (XJ, 2.9, 1.3), 5, BU, .5); c = Cam(37); tk = max(.25, W('s01a', 'kubanting', .7))
    def u(t, d):
        q = ease((t - tk + .22) / .26); a = 36 * (1 - q * q); b = .9 * sin(max(0, t - tk - .04) * 34) * math.exp(-max(0, t - tk - .04) * 7) * (t > tk + .04); K.j.buka(max(0, a + b)); siap(n, t * .4, XJ, 2.80 - .05 * q, pi); n.putar('spine_01', 10 - 4 * q); n.putar('spine_02', 8 - 4 * q); upd()
        for k, g in (('l', -1), ('r', 1)): r_ = math.radians(a); e = Vector((XJ + g * .497 - g * .40 * cos(r_), 3.245 + .40 * sin(r_), 1.52)); tgn(n, k, e + Vector((g * .0, -.075, -.075)), (-g * .12, .55, .83), (0, 1, .05), siku=(g * .8, -.3, -.6)); n.jari(k, 16, 12)
        n.ekspresi(takut=.5, marah=.3, kaget=.2, kedip=0); n.kepala(z=-4, x=-2); n.rambut(t, .5 * (1 - q) + .1); kam(c, t, d, (.58, 1.42, 1.56), (-.50, 2.92, 1.34), (-.05, .05, 0), .004 + .012 * math.exp(-max(0, t - tk) * 5) * (t > tk))
    return u
def s01b():
    K = _tutup(tanpa=('depan', 'kanan')); Rb = RambutAmbang(N=230); g = np.random.default_rng(3); Rb.x = XJ + .035 + g.normal(0, .016, Rb.N); Rb.gr = g.normal(0, .05, Rb.N); Rb.pj = g.uniform(.62, 1.0, Rb.N); isi((-.1, 2.35, 1.6), (XJ, 3.15, .98), 6.5, KG, .3); isi((-1.15, 2.3, 1.5), (XJ, 3.15, .98), 6, BU, .4); c = Cam(56)
    def u(t, d): Rb.maju(t * 3.6, .95 + .05 * sin(t * 5.1)); K.j.buka(.5 + .5 * abs(sin(t * 9)) * (sin(t * 2.3) > .2)); kam(c, t, d, (-.28, 2.16, 1.26), (XJ + .03, 3.12, .96), (-.03, .08, -.01), .003)
    return u
# ---------- s02 menahan jendela
def s02a():
    K = _tutup(); b = Badan(K); n = nadia(); air_mata(n); lp = LampuM((-.02, 1.15, 0), 1.1); isi((.2, .5, 2.1), (.1, 2.6, .9), 9, KG, .6); c = Cam(33)
    def u(t, d): lp.api(t); b.napas(t); _rapat(n, t); n.kepala(x=6, z=10 * ease((t - .6) / .8)); lirik(n, .0009 * ease((t - .6) / .5), -.0004); n.ekspresi(takut=.65, kaget=.2, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-.22, -1.02, 1.56), (.12, 2.5, .92), (.06, .28, 0), .004)
    return u
def s02b():
    K = _tutup(tanpa=('depan', 'kanan')); sembunyi_luar(); n = nadia(); air_mata(n); k = KuyangM(1.0); isi((-.0, 1.9, 1.5), (XJ, 2.9, 1.4), 3.6, KG, .4); isi((-1.25, 1.9, 1.6), (XJ, 2.9, 1.4), 3.4, BU, .4); c = Cam(43)
    def u(t, d): _rapat(n, t + 2); n.kepala(z=8 - 14 * ease((t - .7) / .6), x=2); lirik(n, -.0012 * ease((t - .6) / .4), 0); n.ekspresi(takut=.75, kaget=.35, kedip=0 if t > .6 else kd(t)); n.rambut(t, 0); q = ease((t - .1) / 1.0); p = Vector((-.33 - .02 * sin(t), 3.95 - .34 * q, 1.80 + .02 * sin(t * 1.6))); k.di(t, p, -.25, 10, 6 * sin(t), (0, -.3 * math.exp(-t * 2), 0)); k.n.tiup = (.1, .45, .05); k.n.ekspresi(senyum=.5); lirik(k.n, 0, -.0006); k.rambut(t, .6); kam(c, t, d, (-.02, 1.66, 1.50), (-.52, 2.95, 1.44), (-.02, .08, 0), .003)
    return u
# ---------- s03 membujuk dari balik kaca
def _bujuk(sh, lens, t0=0):
    K = _tutup(tanpa=('depan', 'kanan'), bulan=.7); sembunyi_luar(); k = KuyangM(1.25); n = nadia(); light('AREA', (-.6, 4.7, 2.5), 12, BU, .6, target=(-.86, 3.6, 1.5), gl=False); isi((-.2, 1.2, 1.9), (-.2, 2.0, 1.4), 3, KG, .4); return K, k, n, Cam(lens)
def s03a():
    K, k, n, c = _bujuk('s03a', 60); n.r.location.y = -6
    def u(t, d): siap(n, t, 0, -6, 0); n.rambut(t, 0); p = Vector((-.865 + .012 * sin(t * .9), 3.50, 1.60 + .018 * sin(t * 1.5))); k.di(t, p, .32, 6, 8 * sin(t * .7), (.05 * sin(t), 0, 0)); k.n.tiup = (.1 * sin(t), .40, .05); lirik(k.n, .0008, -.0003); ucap_tokoh(k.n, 'RENA', 's03a', t, senyum=.30, sedih=.45); k.rambut(t, .5); kam(c, t, d, (-.42, 1.92, 1.56), (-.83, 3.4, 1.53), (-.03, .18, 0), .003)
    return u
def s03b():
    K, k, n, c = _bujuk('s03b', 50)
    def u(t, d): siap(n, t * .4, -.18, 2.18, pi - .55); n.kepala(z=10 - 16 * ease((t - .9) / .8)); n.rambut(t, 0); T = t + 2; p = Vector((-.865 + .012 * sin(T * .9), 3.46, 1.60 + .018 * sin(T * 1.5))); k.di(T, p, .30, 8, 12 + 4 * sin(T * .7), (.05 * sin(T), 0, 0)); k.n.tiup = (.1 * sin(T), .40, .05); lirik(k.n, .0007, -.0003); ucap_tokoh(k.n, 'RENA', 's03b', t, sedih=.75); k.rambut(T, .5); kam(c, t, d, (.10, 1.16, 1.58), (-.66, 3.3, 1.50), (-.04, .10, 0), .003)
    return u
# ---------- s04-s05 Bu Marni masuk
def mangkuk_garam(): e = P.piring(0, 0, 0, 0, gaya='mangkuk', warna=(.34, .30, .24), ukuran=.17); m = mat('garam_m', (.62, .62, .58), .5, coat=.3); ball((0, 0, .036), (.064, .064, .018), m, e.e, 3); [o.__setitem__('tempel', 1) for o in e.e.children_recursive]; e.e['tempel'] = 1; return e
def bawa_mangkuk(m, mk, t, k='l', maju=.27, turun=.28):
    upd(); q = 1 if k == 'l' else -1; b = titik(m, 'upperarm_' + k, False); f, s_ = arah(m, (0, -1, 0)), arah(m, (-q, 0, 0)); p = b + f * maju - UP * turun + s_ * .07; mk.e.location = p; mk.e.rotation_euler = (0, 0, m.r.rotation_euler.z); tgn(m, k, p - f * .060 - UP * .030 - s_ * .02, f * .9 + s_ * .35 - UP * .1, UP * .95 + s_ * .2, siku=-s_ * .7 - UP * .8); m.jari(k, 20, 16); return p
def s04a():
    K = _tutup(tanpa=(), pintu=84); m = marni(); sp = PR.sapu(gaya='lidi'); mk = mangkuk_garam(); lp = LampuM((-.05, 1.30, 0), 1.0); isi((.0, 1.6, 2.2), (.9, .7, 1.2), 8, BU, .5); c = Cam(33)
    def u(t, d): lp.api(t); sikap(m, 'jalan', t + .3, dari=(1.62, .66), ke=(.30, .84), detik=2.6); pegang_sapu(m, sp, t, 'r', luar=.16); bawa_mangkuk(m, mk, t); m.ekspresi(marah=.22, kedip=kd(t)); lirik(m, -.0008, 0); m.rambut(t, .1); kam(c, t, d, (-.88, 2.42, 1.52), (.62, .78, 1.04), (.05, -.03, 0), .006)
    return u
def s04b():
    K = _tutup(tanpa=('depan', 'kanan')); m = marni(); mk = mangkuk_garam(); jt = Jatuh(N=110); Garam(XJ - .46, XJ + .40, 3.10, None, z=.972, N=900); isi((.1, 2.0, 1.9), (-.5, 2.8, 1.2), 7, KG, .4); isi((-1.3, 2.1, 1.7), (-.6, 2.8, 1.2), 5, BU, .4); c = Cam(43)
    def u(t, d): siap(m, t * .4, -.50, 2.66, pi); m.putar('spine_02', 8); m.kepala(x=18, z=6); bawa_mangkuk(m, mk, t, 'l', .24, .26); x = XJ + .02 - .17 * sin(t * 2.0); p = Vector((x, 3.09, 1.17)); tgn(m, 'r', p + Vector((.02, -.150, .055)), (-.05, .85, -.55), (0, -.35, -1), siku=(.9, -.3, -.5)); m.jari('r', 30 + 14 * sin(t * 11), 26); jt.update(t, p, .985); m.ekspresi(marah=.12, kedip=kd(t)); m.rambut(t, 0); kam(c, t, d, (.62, 2.34, 1.50), (-.44, 2.86, 1.24), (-.05, .05, 0), .003)
    return u
def _rapikan(m, t, di=(.17, 1.80), rz=pi / 2 + .25):
    """Bu Marni membungkuk merapikan tepi selimut."""
    siap(m, t * .4, *di, rz); [m.putar(a, v) for a, v in (('spine_01', 15), ('spine_02', 12), ('spine_03', 2))]; upd(); q = .05 * sin(t * 1.8); [(tgn(m, k, (.45 + .03 * g, y + q * g, .70), (.85, -.1 * g, -.42), (.1, 0, -1), siku=(-.3, g * .8, -.2)), m.jari(k, 18, 14)) for k, y, g in (('l', 2.06, 1), ('r', 1.56, -1))]
def s05a():
    K = _tutup(tanpa=()); b = Badan(K); m = marni(); n = nadia(); lp = LampuM((-.30, 1.15, 0), .9); isi((1.1, 2.4, 1.6), (.3, 1.9, 1.25), 5, KG, .4); isi((.6, 2.95, 1.9), (.25, 1.85, 1.2), 5, BU, .4); c = Cam(46)
    def u(t, d): lp.api(t); b.napas(t); _rapikan(m, t); siap(n, t * .4, -.42, 2.72, -.35 + pi / 4); n.rambut(t, 0); m.kepala(z=22 + 22 * ease((t - .15) / .5), x=-20); lirik(m, .0013, .0003); ucap_tokoh(m, MT, 's05a', t, marah=.25); m.rambut(t, 0); kam(c, t, d, (1.24, 2.70, 1.42), (.24, 1.90, 1.12), (-.05, -.04, 0), .003)
    return u
def s05b():
    K = _tutup(tanpa=()); b = Badan(K); m = marni(); n = nadia(); isi((1.2, 2.6, 1.7), (.3, 1.9, 1.25), 4.5, KG, .4); isi((1.2, 1.2, 1.8), (.3, 1.9, 1.25), 4.5, BU, .4); c = Cam(50)
    def u(t, d): b.napas(t); _rapikan(m, t + 3); siap(n, t * .4, -.30, 2.78, .55); n.kepala(x=8 * ease((t - .8) / .4)); n.rambut(t, 0); m.kepala(z=30, x=-20); lirik(m, .0012, .0003); ucap_tokoh(m, MT, 's05b', t, marah=.30); m.rambut(t, 0); kam(c, t, d, (1.34, 1.72, 1.40), (.30, 1.92, 1.20), (-.05, .02, 0), .003)
    return u
# ---------- s06 kaca pecah
def s06a():
    K = _tutup(tanpa=('depan', 'kanan'), bulan=1.3); sembunyi_luar(); tp = max(.25, W('s06a', 'pecah', .6)); pc = Pecahan(K.j, tp); k = KuyangM(1.0); isi((.1, 1.9, 1.6), (XJ, 3.1, 1.6), 8, KG, .4); isi((-1.3, 2.2, .9), (XJ, 3.1, 1.6), 7, BU, .5); c = Cam(37)
    def u(t, d): pc.update(t); q = ease((t - tp + .30) / .5); p = Vector((-.86, 4.15 - .72 * q, 1.86)); k.di(t, p, 0, 4, 10, (0, -1.1 if q < 1 else 0, 0)); k.n.tiup = (0, .8, .1); k.n.ekspresi(marah=.9, teriak=.5 * q); k.rambut(t, .8); g = t > tp; kam(c, t, d, (-.34, 1.72, .62), (-.70, 3.15, 1.62), (-.03, .05, .03), .004 + .022 * math.exp(-max(0, t - tp) * 5) * g)
    return u
def s06b():
    K = _tutup(tanpa=('depan',), bulan=1.2); sembunyi_luar(); [setattr(o, 'hide_render', True) for o in kaca_daun(K.j)]; pc = Pecahan(K.j, -.45, seed=6); k = KuyangM(1.5); lp = LampuM((.0, 1.15, 0), 1.0); isi((.3, .9, 1.0), (-.5, 2.5, 1.8), 7, KG, .5); c = Cam(33)
    def u(t, d): lp.api(t); pc.update(t); q = ease(t / .8); w = ease((t - .8) / 1.2); a = Vector((-.87, 3.55, 1.86)).lerp(Vector((-.60, 2.35, 1.98)), q); p = a + Vector((.34 * w, -.10 * w, .05 * sin(t * 2.3))); k.di(t, p, .15 + .35 * w, 16, 14 * (1 - q) - 6 * w, (.25, -1.4 * (1 - q) - .05, 0)); k.n.tiup = (-.25, .9 * (1 - .5 * q), .15); k.n.ekspresi(marah=.9, teriak=.45); lirik(k.n, 0, -.0006); k.rambut(t, .9); kam(c, t, d, (-.02, .58, .72), (-.56, 2.55, 1.66), (.02, .10, .02), .007)
    return u
# ---------- s07 menghalangi
def _rentang(m, t, x, y, rz, q=1.0, dz=0):
    """Dua tangan direntangkan melindungi yang di belakangnya."""
    siap(m, t * .3, x, y, rz); m.putar('spine_02', -4 * q); upd()
    for k, g in (('l', 1), ('r', -1)): b = titik(m, 'upperarm_' + k, False); l, f = arah(m, (g, 0, 0)), arah(m, (0, -1, 0)); tgn(m, k, b + (l * (.16 + .30 * q) + f * (.10 + .04 * q) + UP * (-.36 + .36 * q + dz + .012 * sin(t * 13 + g))), l * .9 + f * .15 + UP * .25 * q, f * .8 - UP * .5, siku=l * .5 - UP * .8 - f * .3); m.jari(k, 6, 6)
def s07a():
    K = _tutup(tanpa=(), bulan=1.3); [setattr(o, 'hide_render', True) for o in kaca_daun(K.j)]; sembunyi_luar(); m = marni(); n = nadia(); k = KuyangM(1.6, bawah=.12); lp = LampuM((-.95, .55, 0), 1.0); isi((1.2, .9, 2.2), (-.3, 1.9, 1.3), 12, KG, .6); isi((.9, 2.7, 2.1), (-.3, 2.0, 1.4), 8, BU, .6); c = Cam(27)
    def u(t, d): lp.api(t); q = ease((t - .1) / .45); _rentang(m, t, -.22 - .10 * (1 - q), 1.72, pi, q); m.kepala(x=-4); m.ekspresi(marah=.6, takut=.3, kedip=0); m.rambut(t, .2); siap(n, t, -.30, 1.02, pi); n.putar('spine_01', 10); n.putar('spine_02', 8); upd(); [(tgn(n, kk, titik(n, 'spine_03', False) + arah(n, (g * .10, -.20, .10)), (-g * .3, 0, .95), (0, 1, .2)), n.jari(kk, 30, 24)) for kk, g in (('l', 1), ('r', -1))]; n.kepala(x=6); n.ekspresi(takut=.9, kaget=.5, kedip=0); n.rambut(t, .1); w = ease((t - .5) / (d - .5)); w = w * w; p = Vector((-.62, 2.92, 1.92)).lerp(Vector((-.26, 2.22, 1.50)), w); k.di(t, p, .25, 8, 10 * sin(t * 2), (.2 * w, -.9 * w, -.4 * w)); k.n.tiup = (-.1, .9, .2); k.n.ekspresi(marah=1, teriak=.4 + .4 * w); k.rambut(t, .8); kam(c, t, d, (1.34, .34, 1.66), (-.36, 1.92, 1.20), (-.04, .06, 0), .008)
    return u
def s07b():
    K = _tutup(tanpa=('depan', 'kanan'), bulan=1.1); m = marni(); k = KuyangM(1.1, bawah=.3); isi((.45, 2.3, 1.7), (-.30, 1.86, 1.38), 3.6, KG, .35); isi((.35, 1.3, 1.3), (-.30, 1.80, 1.36), 2.6, BU, .35); c = Cam(62); X = (-.30, 1.72)
    def u(t, d):
        q = ease(t / .16); g = math.exp(-t * 1.2); s_ = .010 * sin(t * 15) * (.5 + g); _rentang(m, t, X[0], X[1] - .03 * q, pi, .85); m.putar('spine_03', -8 * q); m.kepala(x=-30 * q + 2 * sin(t * 15), y=-12 * q, z=-6); m.syal.longgar(.20 + .12 * q, (-.01 * q, .03 * q, 0)); m.ekspresi(takut=.5, marah=.5, sedih=.4, kedip=.75 * q); m.rambut(t, .1); L = _leher(m); H = k.n.m; w = L(-.012, -.100, -.012)
        p0 = w + Vector((0, .5 * (1 - q), .10 * (1 - q))); rz = 0.0; mi = 24; k.di(t, (0, 0, 0), rz, 4 + 3 * sin(t * 15), mi, (0, -.25, 0)); hb = k.n.r.pose.bones['head']; M = k.n.r.matrix_world; mu = M @ Vector((0, H['cy'] - H['b'] * 1.04, H['mz'] - .008)); k.di(t, p0 - mu + Vector((s_, .012 * sin(t * 11), 0)), rz, 4 + 3 * sin(t * 15), mi, (0, -.25, 0)); k.n.tiup = (-.15, .9, .25); k.n.ekspresi(marah=1, teriak=.62 - .25 * ease((t - .1) / .15)); k.rambut(t, .7); kam(c, t, d, (.62, 1.98, 1.42), (X[0], 1.86, 1.37), (-.05, -.01, 0), .004 + .014 * math.exp(-max(0, t - .1) * 4))
    return u
# ---------- s08 garam
def s08a():
    K = _tutup(tanpa=(), bulan=1.3); [setattr(o, 'hide_render', True) for o in kaca_daun(K.j)]; sembunyi_luar(); m = marni(); k = KuyangM(1.6, bawah=.12); lp = LampuM((-.95, .75, 0), .9); isi((1.1, 1.2, 2.1), (-.3, 2.1, 1.4), 9, KG, .5); isi((.9, 2.8, 2.0), (-.4, 2.4, 1.5), 7, BU, .5); c = Cam(32); tl = max(.3, W('s08a', 'dilempar', .6) + .05); sb = Sebar(tl)
    def u(t, d):
        q = ease((t - tl + .28) / .36); siap(m, t * .3, -.28, 1.55, pi - .10); m.putar('spine_03', 6 * q, 0, -22 + 40 * q); upd(); b = titik(m, 'upperarm_r', False); a = b + Vector((.16, -.20, -.10)); e = b + Vector((-.10, .44, .10)); p = a.lerp(e, q) + Vector((.10, 0, .16)) * sin(pi * q); tgn(m, 'r', p, (Vector((.2, .1, .9)).lerp(Vector((-.1, .95, .15)), q)), (0, .4, -.9) if q > .5 else (-.3, .9, 0), siku=(.9, -.2, -.5)); m.jari('r', 52 * (1 - q) + 4, 30 * (1 - q)); bb = titik(m, 'upperarm_l', False); tgn(m, 'l', bb + Vector((-.10, .22, .02)), (.35, .1, .92), (0, 1, 0)); m.kepala(x=-4); m.ekspresi(marah=.85, kedip=0); m.rambut(t, .2); sb.update(t, e + Vector((0, .12, .03)), (-.35, 3.6, .9))
        w = ease((t - tl - .16) / .7); pk = Vector((-.40, 2.30, 1.62)).lerp(Vector((-.80, 2.95, 1.98)), w); k.di(t, pk, .25 - 1.1 * w, 6 - 50 * w, 40 * w, (-.5 * w * (1 - w) * 4, .9 * w * (1 - w) * 4, .4)); k.n.tiup = (.2, .5 - 1.2 * w * (1 - w) * 4, .1); k.n.ekspresi(marah=1 - w, teriak=.35 + .6 * w, takut=w); k.rambut(t, .8); kam(c, t, d, (1.20, .72, 1.60), (-.40, 2.06, 1.36), (-.04, .05, 0), .006)
    return u
def s08b():
    H = Halaman('malam', kuat=1.25, rumput=900, buka_r=80); k = KuyangM(7.0, 2000); isi((1.0, 3.0, 2.0), (2.1, 8, 1.8), 50, BU, 1.0); c = Cam(32)
    def u(t, d): H.angin(t, 1.3); T = min(t / 1.9, 1.25); q = T * T * (.55 + .45 * min(T, 1)); p = Vector((2.15, 7.45, 1.85)).lerp(Vector((.3, 3.6, 6.6)), q); v = (-1.2, -2.6, 3.0); k.di(t, p, .55, -18, 12 * sin(t * 3), tuple(x * .55 for x in v)); k.n.tiup = (.6, 1.2, -1.2); k.n.ekspresi(teriak=.9, sedih=.5); k.rambut(t, 1.0); g_ = Vector((1.9, 7.5, 2.1)).lerp(p, .82); kam(c, t, d, (-.5, .1, 1.1), (g_.x, max(4.5, g_.y), g_.z - .25), (0, 0, 0), .007)
    return u
# ---------- s09-s11 syal robek
def syal_robek(p=(0, 0, 0)):
    """Syal cokelat yang robek: gulungan longgar + dua ujung berumbai."""
    e = syal_lipat(p); w = (.115, .058, .026); m = bpy.data.materials['syal_marni']; g = random.Random(5); k = Kain(w, 'robek', 26, 10, .005); k.o.data.materials[0] = m; k.set([(-.09, -.03, .030), (-.17, -.02, .018), (-.24, .03, .012), (-.30, .10, .006)], (.2, 1, .1), .080, 3, rapat=([0, 1], [.85, 1.1])); k.o.parent = e
    for x, y, a in ((-.305, .105, .9), (.292, -.195, -1.2)): [tube([(x + .004 * i * 0 + .035 * (i / 11 - .5) * sin(a), y + .07 * (i / 11 - .5) * cos(a), .008), (x + .02 * cos(a) + .035 * (i / 11 - .5) + g.uniform(-.008, .008), y + .07 * (i / 11 - .5) + .02 * sin(a), .005), (x + .045 * cos(a) + g.uniform(-.02, .02) + .03 * (i / 11 - .5), y + .07 * (i / 11 - .5) + .045 * sin(a) + g.uniform(-.01, .01), .004)], .0016, m, e, 5) for i in range(12)]
    [o.__setitem__('tempel', 1) for o in e.children]; return e
def s09a():
    K = pecah_sisa(_tutup(tanpa=('depan',))); m = marni_luka(); e = syal_robek(); Garam(-.75, .15, 1.72, None, N=420); isi((-.8, .7, 1.2), (-.3, 1.5, .1), 8, KG, .4); isi((.3, .6, 1.3), (-.3, 1.5, .1), 7, BU, .4); c = Cam(43); tr = max(.1, W('s09a', 'robek', .5) - .15)
    def u(t, d): siap(m, t * .3, -.15, 1.98, .15); m.rambut(t, 0); q = min(1, max(0, t - tr) / .40); w = max(0, t - tr - .40); h = .62 * (1 - q * q) + .03 * abs(sin(w * 14)) * math.exp(-w * 9); e.location = (-.36 + .05 * (1 - q), 1.42, h + .003); e.rotation_euler = (.5 * (1 - q), -.35 * (1 - q), .5 + .6 * (1 - q)); e.scale = (1, 1, 1 + .9 * (1 - q)); kam(c, t, d, (-.70, .42, .74), (-.32, 1.48, .10), (.04, .05, -.02), .003)
    return u
def _muka_nadia(sh, t0, lens, ax, ay, laku, K=None, di=(-.42, 1.15, pi - .35), **k):
    """Close-up Nadia di kamar Rena. laku(n, T, q) mengatur kepala dan ekspresi."""
    K = K or pecah_sisa(_tutup(tanpa=())); n = nadia(); air_mata(n); x, y, rz = di; f = Vector((sin(rz), -cos(rz), 0)); l = Vector((-f.y, f.x, 0)); isi(tuple(Vector((x, y, 1.55)) + f * .7 + l * .5), (x, y, 1.35), 2.5, KG, .4); isi(tuple(Vector((x, y, 1.6)) + f * .6 - l * .6), (x, y, 1.35), 2.7, BU, .4); c = Cam(lens)
    def u(t, d): T = t + t0; siap(n, T * .4, x, y, rz); laku(n, t, d); n.rambut(T, 0); h = kepala_(n, 0); a, z = shake(T, .003); e = ease(t / d); C = h + f * ay * (1 - .06 * e) + l * ax; c.at((C.x + a, C.y, h.z + .02 + z), (h.x, h.y, h.z - .08))
    return u
def s09b():
    def laku(n, t, d): q = ease((t - .5) / 1.2); n.kepala(x=20 - 18 * q, z=-8); lirik(n, -.0006, -.0006 * (1 - q)); n.ekspresi(takut=.45, kaget=.15 + .6 * q, sedih=.2, kedip=kd(t) if q < .1 else 0)
    return _muka_nadia('s09b', 3, 56, .62, .98, laku)
def pegang_leher(m, t, k='r', q=1.0):
    """Bu Marni memegangi pangkal leher samping; bekasnya tetap terlihat."""
    upd(); g = 1 if k == 'l' else -1; L = _leher(m); l, f = arah(m, (g, 0, 0)), arah(m, (0, -1, 0)); p = L(g * .080, -.040, .000) + UP * .004 * sin(t * 2.2); tgn(m, k, p + l * .060 + f * .055 - UP * .045, -l * .62 - f * .10 + UP * .62, -f * .8 - l * .45 - UP * .1, siku=l * .7 - UP * .8 + f * .1); m.jari(k, 24, 18)
def _marni_kamar(lens, **k): a = dict(tanpa=('depan',)); a.update(k); K = pecah_sisa(_tutup(**a)); return K, marni_luka(), Cam(lens)
def s10a():
    K, m, c = _marni_kamar(56); isi((-.9, .7, 1.8), (-.30, 1.75, 1.35), 4.2, KG, .35); isi((.35, .8, 1.5), (-.30, 1.75, 1.35), 4.0, BH, .4)
    def u(t, d): siap(m, t * .4, -.30, 1.75, .10); pegang_leher(m, t); m.kepala(x=-20, z=16 + 8 * ease((t - .6) / 1.2), y=6); lirik(m, .0012, .0002); m.ekspresi(sedih=.45, kedip=max(.18, kd(t))); m.rambut(t, 0); p = _leher(m)(0, -.05, .03); x, z = shake(t, .003); e = 1 - .14 * ease(t / d); c.at((p.x - .28 * e + x, p.y - 1.18 * e, p.z + .06 + z), (p.x, p.y, p.z + .01))
    return u
def s10b():
    def laku(n, t, d): n.kepala(x=4, z=-6 + .9 * sin(t * 14)); bekap(n, ease((t + .15) / .45)); lirik(n, -.0006, 0); n.ekspresi(kaget=.55, takut=.45, sedih=.75, kedip=kd(t))
    return _muka_nadia('s10b', 5, 52, .78, .92, laku)
def s11a():
    K, m, c = _marni_kamar(46, tanpa=()); n = nadia(); air_mata(n); isi((.35, 1.7, 1.7), (-.35, 1.05, 1.4), 4.2, KG, .4); isi((-1.0, 1.9, 1.8), (-.35, 1.05, 1.4), 4.0, BU, .4)
    def u(t, d): siap(m, t * .4, -.25, 1.90, -.20); m.rambut(t, 0); siap(n, t * .4, -.06, 1.04, pi + .36); n.kepala(x=-4, z=4 + .8 * sin(t * 12)); lirik(n, .0004, .0003); ucap_tokoh(n, NAD, 's11a', t, sedih=.85, takut=.2); n.rambut(t, 0); kam(c, t, d, (.06, 2.78, 1.60), (-.14, 1.12, 1.36), (-.04, -.10, 0), .003)
    return u
def s11b():
    K, m, c = _marni_kamar(58); isi((-.95, .9, 1.7), (-.2, 1.8, 1.4), 3.4, KG, .35); isi((.35, .9, 1.5), (-.2, 1.8, 1.4), 3.4, BH, .4)
    def u(t, d): siap(m, t * .4, -.20, 1.80, -.15); m.kepala(x=2, z=-18, y=-4); lirik(m, -.0010, 0); q = ease((t - 1.0) / .7); ucap_tokoh(m, MT, 's11b', t, senyum=.35 + .2 * q, sedih=.45); m.rambut(t, 0); dekat(c, t, d, m, .30, -1.10, .0, .07, -.11)
    return u
# ---------- s12-s13 kilas balik minyak
def _cermin_set(lens, **k):
    a = dict(buka=0, lampu=0, isian=.9, tanpa=('depan', 'kanan')); a.update(k); K = Kamar('rena', **a); cr = PR.cermin(-1.475, 2.36, 1.42, 90, warna=(.11, .07, .04), ukuran=(.52, .74)); r = rena(jurai=False); b = botol(0, 0, 0, 1, True, tinggi=.17); return K, r, b, Cam(lens)
def _olesi(r, b, t, k='l'):
    """Rena mengoleskan minyak dari botol di tangan kanan ke lehernya dengan tangan kiri."""
    upd(); q = titik(r, 'spine_03', False); p = q + arah(r, (-.17, -.27, -.05)); b.location = p; b.rotation_euler = (0, 0, r.r.rotation_euler.z); genggam_tegak(r, 'r', p + UP * .05, siku=arah(r, (-.8, .1, -.8))); w = sin(t * 2.3); N_ = titik(r, 'neck_01', False); l, f = arah(r, (1, 0, 0)), arah(r, (0, -1, 0)); tgn(r, k, N_ + l * (.115 + .015 * w) + f * .075 + UP * (-.045 + .030 * w), -l * .62 - f * .05 + UP * .72, -f * .55 - l * .75, siku=l * .9 - UP * .5 + f * .2); r.jari(k, 20, 14)
def s12a():
    K, r, b, c = _cermin_set(43); isi((-1.25, 1.75, 1.9), (-.95, 2.36, 1.3), 5.0, KG, .35); isi((-.2, 1.9, 2.1), (-.9, 2.36, 1.3), 5, BU, .5); isi((-1.35, 2.95, 1.7), (-.95, 2.36, 1.35), 3.2, KG, .3)
    def u(t, d): siap(r, t * .4, -.88, 2.36, -pi / 2); _olesi(r, b, t); r.kepala(x=-3, z=6 * sin(t * 1.1), y=-5); r.ekspresi(senyum=.35, kedip=kd(t)); r.rambut(t, 0); kam(c, t, d, (.10, 1.42, 1.62), (-1.22, 2.42, 1.36), (-.06, .05, 0), .003)
    return u
def s12b():
    K, r, b, c = _cermin_set(54, tanpa=(), isian=.7, bulan=.35); isi((-1.35, 1.9, 1.7), (-.88, 2.36, 1.4), 1.3, KG, .3); isi((-1.3, 3.05, 1.6), (-.8, 2.36, 1.4), 1.5, KG, .35)
    def u(t, d): T = t + 3; siap(r, T * .4, -.72, 2.36, -pi / 2); _olesi(r, b, T); q = ease((t - .4) / 1.2); r.kepala(x=-6 * q, z=16 - 8 * q, y=-8 * q); lirik(r, .0006, .0003); r.ekspresi(senyum=.35 + .35 * q, kedip=max(.15, kd(t))); r.rambut(T, 0); dekat(c, t, d, r, -.58, .70, .02, .08, -.11)
    return u
def s13a():
    K = Kamar('rena', isian=.75, tanpa=('depan',)); b = botol(.13, 2.95, K.mj.atas, 1, True, tinggi=.17); L = light('POINT', (.52, 2.62, .90), 3.4, KG, .05, gl=True); isi((.5, 2.2, 1.2), (.12, 2.95, .55), 4.0, BU, .25); light('AREA', (-.16, 3.06, .70), 2.2, BH, .10, target=(.13, 2.95, .53), gl=True); c = Cam(70)
    def u(t, d): g = ease(t / d); L.location = (.56 - .40 * g, 2.50 + .05 * sin(t * 2), .90); L.data.energy = 3.4 * (1 + .14 * sin(t * 11) + .08 * sin(t * 17)); kam(c, t, d, (.62, 2.28, .92), (.125, 2.95, K.mj.atas + .085), (-.16, .10, -.05), .002)
    return u
def s13b():
    K = _kamar_rena(buka=78, isian=.7, bulan=1.3); sembunyi_luar(); b = Badan(K); k = KuyangM(1.0); isi((.2, .6, 2.1), (.2, 2.6, 1.1), 15, BU, .6); light('AREA', (.9, 2.0, 2.2), 7, BH, .6, target=(.2, 2.9, 1.5), gl=False); c = Cam(36)
    def u(t, d): b.napas(t); q = ease((t + .1) / (d * .95)); a = Vector((.88, 2.72, .88)); m = Vector((.35, 2.55, 1.66)); e = Vector((XJ, 3.75, 1.62)); p = (a * (1 - q) ** 2 + m * 2 * q * (1 - q) + e * q * q); v = ((m - a) * 2 * (1 - q) + (e - m) * 2 * q) * .45; k.di(t, p, atan2_(v), 4, 8 * sin(t * 1.5), tuple(v)); k.n.tiup = tuple(-v * 1.1); k.rambut(t, .7); kam(c, t, d, (.10, -.75, 1.60), (.10, 2.6, 1.22), (.0, .22, 0), .004)
    return u
def atan2_(v): return math.atan2(v[0], -v[1])
# ---------- s14 mencari botol
def _cari_set(lens, tanpa=(), **k): a = dict(kosong=6, penuh=0, isian=.9); a.update(k); S = Rumah('malam', tanpa=tanpa, **a); return S, Berantakan(), Cam(lens)
def s14a():
    S, B_, c = _cari_set(30); m = marni(); lp = LampuM(kuat=1.25); isi((-.1, .5, 2.0), (-1.6, .9, .7), 9, BH, .6)
    def u(t, d): S.api(t); x = ease(t / 1.1); siap(m, t * .5, -1.18, 1.46 - .10 * x, -pi / 2 + .15); m.putar('spine_01', 12); m.putar('spine_02', 10); bawa_lampu(m, lp, t, 'l', maju=.24, turun=.16, luar=.10, dz=.27); q = .18 + .12 * ease(t / .5) - .06 * ease((t - 1.2) / .4); B_.tarik(0, q); tgn(m, 'r', (-1.98 + q + .19 + .115, 1.60, .70), (-.9, .1, -.25), (-.2, .1, -1), siku=(.3, .8, -.3)); m.jari('r', 40, 26); m.kepala(x=16, z=10 * sin(t * 2)); m.ekspresi(sedih=.3, kedip=kd(t)); m.rambut(t, .05); kam(c, t, d, (.86, .30, 1.62), (-1.52, 1.10, .74), (-.10, .05, -.02), .005)
    return u
def s14b():
    S, B_, c = _cari_set(50); m = marni(); lp = LampuM(kuat=.9); isi((-1.55, .5, 1.6), (-1.0, 1.2, 1.3), 3.6, KG, .3); isi((-.5, .3, 1.7), (-1.0, 1.2, 1.3), 4, BH, .4)
    def u(t, d): S.api(t); siap(m, t * .5, -1.02, 1.22, -.65); bawa_lampu(m, lp, t, 'l', maju=.22, turun=.18, luar=.06, dz=.27); q = ease((t - .3) / .8); m.kepala(x=4 + 14 * q, z=-14); lirik(m, 0, -.0006); m.ekspresi(sedih=.3 + .35 * q, kedip=max(.2, .85 * q * (1 - ease((t - 1.5) / .4)), kd(t))); m.rambut(t, 0); h = kepala_(m, 0); x, z = shake(t, .003); c.at((h.x + .34 + x, h.y - .92, h.z + .04 + z), (h.x, h.y, h.z - .12))
    return u
# ---------- s15 sebelum matahari terbit
def s15a():
    K, m, c = _marni_kamar(50, tanpa=()); isi((-.8, 1.9, 1.7), (.14, 1.72, 1.4), 4.0, BU, .4); isi((-.3, .7, 1.6), (.14, 1.72, 1.4), 3.4, KG, .4)
    def u(t, d): siap(m, t * .4, .14, 1.72, -1.25); q = ease((t - .5) / .6); m.kepala(x=2, z=-34 * q); lirik(m, -.0012 * q, 0); ucap_tokoh(m, MT, 's15a', t, sedih=.55); m.rambut(t, 0); h = kepala_(m, 0); x, z = shake(t, .003); e = 1 - .06 * ease(t / d); c.at((h.x - .62 * e + x, h.y - .84 * e, h.z + .02 + z), (h.x, h.y, h.z - .11))
    return u
def _elus(n, b, t):
    """Nadia berdiri di samping kasur, telapaknya di atas perut Rena."""
    siap(n, t * .3, .22, 1.72, pi / 2 + .30); [n.putar(a, v) for a, v in (('spine_01', 21), ('spine_02', 18), ('spine_03', 8))]; upd(); q = .5 - .5 * cos(t * 2 * pi / 3.4); x, y = b.cp; v = V3(b.s.o); i = np.argmin((v[:, 0] - x + .05) ** 2 + (v[:, 1] - y) ** 2); zt = float(v[i][2]); tgn(n, 'l', (x - .135, y - .030, zt + .030), (.95, .18, -.16), (.05, 0, -1), siku=(-.2, .9, -.1)); n.jari('l', 6, 6); tgn(n, 'r', (x - .22, y - .25, zt - .02), (.9, .3, -.25), (.05, 0, -1), siku=(-.3, -.8, -.1)); n.jari('r', 10, 8)
def s15b():
    K = pecah_sisa(_tutup(tanpa=('depan', 'plafon'))); b = Badan(K); n = nadia(); isi((.2, .9, 2.0), (.85, 1.85, .7), 6, KG, .4); isi((.0, 2.5, 2.0), (.85, 1.85, .7), 5, BU, .4); c = Cam(47)
    def u(t, d): b.napas(t); _elus(n, b, t); n.rambut(t, 0); kam(c, t, d, (1.30, 1.40, 1.78), (.66, 1.90, .74), (-.05, .03, -.05), .003)
    return u
def s15c():
    K = pecah_sisa(_tutup(tanpa=())); b = Badan(K); n = nadia(); air_mata(n); isi((1.2, 1.5, 1.7), (.25, 1.75, 1.2), 3.6, KG, .4); isi((1.0, 2.6, 1.7), (.25, 1.75, 1.2), 3.6, BU, .4); c = Cam(54)
    def u(t, d): b.napas(t + 2); _elus(n, b, t + 2); n.kepala(x=6, z=-4); lirik(n, 0, -.0007); n.ekspresi(sedih=.8, takut=.35, kedip=kd(t)); n.rambut(t, 0); h = kepala_(n, 0); x, z = shake(t, .003); c.at((h.x + .92 + x, h.y - .36, h.z - .02 + z), (h.x, h.y, h.z - .09))
    return u
# ---------- s16 jam dinding
def _jam(S, pukul='04:00'): j = P.jam(-1.18, 4.185, 1.86, 0, gaya='bandul', warna=(.10, .055, .030), pukul=pukul, ukuran=.34); [o.__setitem__('tempel', 1) for o in j.e.children_recursive]; return j
def ayun(j, t): j.bandul.rotation_euler.y = .16 * sin(t * 2 * pi / 1.0)
def s16a():
    S, B_, c = _cari_set(43, tanpa=()); j = _jam(S); n = nadia(); lp = LampuM(kuat=.9); isi((-.95, 3.5, 1.9), (-.3, 2.9, 1.4), 4.5, KG, .4); isi((.5, 3.9, 1.8), (-.3, 2.9, 1.4), 4, BH, .5)
    def u(t, d): S.api(t); ayun(j, t); q = ease((t - .25) / .7); siap(n, t * .4, -.20, 2.78, pi / 2 + .7 + .75 * q); bawa_lampu(n, lp, t, 'r', maju=.25, turun=.20, luar=.05, dz=.27); n.kepala(z=34 * q, x=-8 * q); lirik(n, .0010 * q, .0003 * q); n.ekspresi(takut=.5, kaget=.35 * q, kedip=kd(t) if q < .1 else 0); n.rambut(t, .1); kam(c, t, d, (.42, 3.98, 1.52), (-.22, 2.84, 1.32), (-.03, -.05, 0), .004)
    return u
def s16b():
    S, B_, c = _cari_set(43); j = _jam(S, '03:59'); isi((-.6, 3.1, 1.3), (-1.18, 4.15, 1.75), 6, KG, .4); isi((-1.7, 3.2, 2.2), (-1.18, 4.15, 1.75), 4, BH, .4); te = W('s16b', 'empat', .7)
    def u(t, d): S.api(t); ayun(j, t); q = ease((t - te) / .22); j.setel(3 + (59.0 + 1.0 * q + .12 * sin(pi * min(1, max(0, (t - te) / .5))) * (t > te)) / 60); kam(c, t, d, (-.78, 2.86, 1.06), (-1.16, 4.15, 1.74), (-.05, .12, .03), .003)
    return u
# ---------- s17 mengitari atap
def _atap(lens, terang): H = Halaman('malam', kuat=1.3, rumput=700, bulan=None); fajar(.02); k = KuyangM(terang, 2000); return H, k, Cam(lens)
def _putar_atap(k, t, R_=2.7, T=5.2, z=5.05, f0=0): a = f0 + t * 2 * pi / T; w = 2 * pi / T; p = Vector((.0 + R_ * cos(a), 8.6 + 1.9 * sin(a), z + .22 * sin(t * 1.9))); v = Vector((-R_ * w * sin(a), 1.9 * w * cos(a), 0)); k.di(t, p, atan2_(v), 6, 10 * sin(t), tuple(v * .55)); k.n.tiup = tuple(-v * .45); return p, v
def s17a():
    H, k, c = _atap(40, 10); isi((-2.5, 2.0, 5.5), (0, 8.5, 4.6), 130, BU, 1.6)
    def u(t, d): H.angin(t, 1); _putar_atap(k, t, R_=2.2, f0=-pi); k.n.ekspresi(sedih=.9, teriak=.25); k.rambut(t, .9); kam(c, t, d, (-1.8, -.6, 1.5), (.0, 8.6, 3.95), (.35, .5, .1), .005)
    return u
def s17b():
    H, k, c = _atap(50, 2.4); air_mata(k.n)
    def u(t, d): H.angin(t, 1); p, v = _putar_atap(k, t, R_=2.4, T=8.5, f0=3.9); f = v.normalized(); k.n.ekspresi(sedih=1, teriak=.20 + .10 * sin(t * 5), kedip=max(.25, kd(t))); k.rambut(t, .8); x, z = shake(t, .010); l = Vector((f.y, -f.x, 0)); C = p + f * .95 + l * 1.05; c.at((C.x + x, C.y, p.z + .10 + z), (p.x - f.x * .05, p.y - f.y * .05, p.z - .16))
    return u
# ---------- s18 pilihan
def s18a():
    S, B_, c = _cari_set(50); n = nadia(); air_mata(n); lp = LampuM(kuat=.9); isi((-1.0, 2.2, 1.7), (-.55, 1.15, 1.35), 3.8, KG, .4) if 0 else isi((-1.5, .6, 1.6), (-.85, 1.10, 1.35), 3.8, KG, .4); isi((-.5, .2, 1.7), (-.85, 1.1, 1.35), 4, BU, .4)
    def u(t, d): S.api(t); siap(n, t * .5, -.85, 1.12, -.55); bawa_lampu(n, lp, t, 'l', maju=.24, turun=.20, luar=.06, dz=.27); a = sin(max(0, t - .2) * 2.3); n.kepala(z=-14 + 16 * a, x=2); lirik(n, -.0008 + .0008 * a, 0); n.ekspresi(takut=.65, kaget=.3, kedip=kd(t)); n.rambut(t, .1); h = kepala_(n, 0); x, z = shake(t, .004); c.at((h.x + .16 + x, h.y - 1.10 if h.y > 1.15 else .02, h.z + .02 + z), (h.x, h.y, h.z - .12))
    return u
def s18b():
    S, B_, c = _cari_set(37); n = nadia(); lp = LampuM((-1.30, .30, 0), 1.0); isi((-.9, .9, 1.5), (-1.9, 1.35, .6), 8, KG, .4); isi((-.8, 1.9, 1.5), (-1.9, 1.3, .6), 6, BH, .5)
    def u(t, d): S.api(t); lp.api(t); siap(n, t * .4, -1.28, 2.02, -pi / 2 - .75); [n.putar(a, v) for a, v in (('spine_01', 20), ('spine_02', 16), ('spine_03', 8))]; q = ease(t / .9); w = sin(t * 3.2) * q; tgn(n, 'l' if 0 else 'l', Vector((-1.50, 1.66, .86)).lerp(Vector((-1.79 + .02 * w, 1.62 + .05 * w, .735)), q), (-.88, -.15 + .2 * w, -.50), (-.45, 0, -.9), siku=(.5, -.5, .4)); n.jari('l', 20 + 12 * w, 18); n.rambut(t, 0); kam(c, t, d, (-.84, .98, 1.40), (-1.76, 1.60, .66), (-.08, .04, -.05), .004)
    return u
def s18c():
    K = pecah_sisa(_tutup(tanpa=('depan', 'kanan'), isian=1.0)); k_ = [RambutAmbang(N=150)]; g = np.random.default_rng(3); k_[0].x = XJ + .01 + g.normal(0, .014, 150); k_[0].gr = g.normal(0, .05, 150); isi((-.1, 2.3, 1.9), (XJ, 3.15, 1.45), 6.5, KG, .35); isi((-1.15, 2.3, 1.8), (XJ, 3.15, 1.45), 5.5, BU, .4); c = Cam(54)
    def u(t, d): r_ = sin(t * 38) * (.5 + .5 * sin(t * 3.1) ** 2); K.j.buka(.45 + .45 * r_); k_[0].maju(t * 3, .9); kam(c, t, d, (XJ + .22, 1.95, 1.56), (XJ, 3.18, 1.40), (-.04, .14, 0), .003 + .002 * abs(r_))
    return u
# ---------- sampul
def s90c():
    K = _tutup(tanpa=('depan',), isian=1.1, bulan=1.0); sembunyi_luar(); b = Badan(K); m = marni_luka(); k = KuyangM(3.0); isi((-1.0, .3, 2.0), (.1, 1.6, 1.2), 9, KG, .5); isi((.9, .2, 2.0), (.3, 1.8, 1.1), 6, BH, .6); c = Cam(31)
    def u(t, d): b.napas(1.7); _rentang(m, 0, .16, 1.92, pi + .95, 1, .02); m.kepala(z=14, x=-3); m.ekspresi(marah=.7, takut=.3, kedip=0); m.rambut(0, 0); p = Vector((-.86, 3.34, 1.66)); k.di(1, p, .10, 4, 8, (0, 0, 0)); k.n.tiup = (.2, .5, .2); k.n.ekspresi(marah=1, teriak=.75); k.rambut(1, .8); c.at((-.62, .12, 1.58), (-.33, 2.5, 1.44))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
