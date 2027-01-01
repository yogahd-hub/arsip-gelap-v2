"""Syal Ibu Mertua Part 5 (tamat). Memakai sim1-sim4. Baru di sini: Kepala (kepala Rena yang sudah sadar: bisa tergeletak, digendong; rambut menyebar di lantai), Api (api tungku), Matahari (garis cahaya yang merayap), RenaKasur (badan utuh berselimut, napas bisa berhenti), BayiB (bayi di kasur, bedong dibuka), syal terhampar."""
import sys, os
import importlib.util as _iu
_B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _muat_(nm, f):
    if nm not in sys.modules: q = _iu.spec_from_file_location(nm, f); m = _iu.module_from_spec(q); sys.modules[nm] = m; q.loader.exec_module(m)
    return sys.modules[nm]
S4 = _muat_('sim4_s', _B + '/sim4/scenes.py'); globals().update({k: v for k, v in vars(S4).items() if not k.startswith('__') and not (k[:1] == 's' and k[1:3].isdigit())})
_D = os.path.dirname(os.path.abspath(__file__)); muat(_D); DUR = rencana(os.path.basename(_D)); PAGI = (1, .66, .34)
# ---------- alat baru
class Kepala(Kuyang):
    """Kepala Rena yang sudah sadar. di(t, p, rz, tunduk, miring); rambut(t, lantai=z) menyebarkan rambutnya di lantai."""
    def __init__(s, sisi=(-1, 1), tutup=False):
        n = s.n = orang('rena'); tutup and poni(n, 2600, (.13, .20), 2); sisi and juraian(n, N=1700, sisi=sisi, pj=.50); [setattr(o, 'hide_render', True) for k, o in n.o.items() if k in ('baju', 'bawahan')]; topeng_kulit(n, ('head', 'neck_01'), True); n.tabrak = []; z0 = n.r.data.bones['neck_01'].head_local.z; _sela(n.o['kulit'], (.006, .004, .004), lambda q, v: q.m('MINIMUM', 1, q.m('MAXIMUM', 0, q.m('DIVIDE', q.m('SUBTRACT', z0 + .060, q.xyz(v)[2]), .040)))); s.lm = []; s.t = None; s.ob = [(h['ob'], h['K']) for h in n.hr if h['j'] == 'kepala'] + ([(n.jurai, 18)] if sisi else [])
    def rambut(s, t, angin=.0, lantai=None, kipas=0):
        n = s.n; n.rambut(t, angin); upd()
        if lantai is None: return
        for o, K in s.ob:
            a = o.data.attributes['position'].data; v = np.empty(len(a) * 3, np.float32); a.foreach_get('vector', v); v = v.reshape(-1, K, 3); M = np.array(o.matrix_world); W_ = v @ M[:3, :3].T + M[:3, 3]; g = np.random.default_rng(3); N = len(W_); dz = np.maximum(0, lantai + .006 - W_[..., 2]); ar = W_[:, K // 3, :2] - np.array([s.p.x, s.p.y]); ar = ar / (np.linalg.norm(ar, axis=1)[:, None] + 1e-6) + g.normal(0, .35, (N, 2)); ar /= np.linalg.norm(ar, axis=1)[:, None]; an = g.normal(0, 1.0, N) * kipas; ar = np.stack([ar[:, 0] * np.cos(an) - ar[:, 1] * np.sin(an), ar[:, 0] * np.sin(an) + ar[:, 1] * np.cos(an)], 1); W_[..., :2] += ar[:, None] * (dz * (.85 - .45 * kipas))[..., None]; W_[..., 0] += .012 * np.sin(dz * 30 + g.uniform(0, 6, N)[:, None]) * (dz > 0); W_[..., 2] = np.where(dz > 0, lantai + .004 + .016 * g.uniform(0, 1, N)[:, None] * np.exp(-dz * 4), W_[..., 2]); Mi = np.linalg.inv(M); v = W_ @ Mi[:3, :3].T + Mi[:3, 3]; a.foreach_set('vector', v.astype(np.float32).ravel()); o.data.update_tag()
class Api:
    """Lidah api: update(t, q) q = tinggi 0..1+."""
    def __init__(s, p, r=.10, h=.42, N=70, kuat=26, seed=2):
        s.p = Vector(p); g = random.Random(seed); M = [mat(f'api_t{i}', (.004, .001, .001), 1, emit=c, power=w, fog=False, alpha=al) for i, c, w, al in ((1, (1, .060, .003), .50, .72), (2, (1, .17, .008), .62, .78), (3, (1, .36, .035), .90, .85))]; s.L = []
        for i in range(N):
            an = g.uniform(0, 2 * pi); rr = r * math.sqrt(g.random()); o = empty('lidah', tuple(s.p + Vector((rr * cos(an), rr * sin(an), 0)))); k = 1 - rr / r * .55; H = h * g.uniform(.55, 1.05) * k; w = g.uniform(.022, .042) * (1 + .4 * k) * (r / .085) ** .8; K = Rakit(o); K.p(M[2 if rr < r * .35 else i % 2], [(0, 0, -.02), (0, .004, H * .22), (w * .9 * sin(i), .008, H * .5), (w * 1.6 * sin(i * 2.3), .010, H * .78), (w * .8 * sin(i * 1.7), .006, H)], w, .0008, 9); [q.__setitem__('tempel', 1) or setattr(q, 'visible_shadow', False) for q in K.jadi('lidah')]; s.L.append((o, g.uniform(0, 6.28), g.uniform(.8, 1.3), an))
        s.l = light('POINT', tuple(s.p + Vector((.12, 0, h * .5))), kuat, (1, .42, .12), .10, gl=False); s.k = kuat
    def update(s, t, q=1.0):
        for o, f, v, an in s.L: k = max(.02, q * (.85 + .30 * sin(t * 11 * v + f) + .12 * sin(t * 23 * v + f * 2))); w = min(1.4, .55 + .5 * q); o.scale = (w, w, k); o.rotation_euler = (.20 * sin(t * 6 * v + f), .24 * sin(t * 5 * v + f * 1.7), an)
        s.l.data.energy = s.k * q * (1 + .16 * sin(t * 13) + .09 * sin(t * 21 + 1))
class Matahari:
    """Sinar pagi lewat jendela kamar: arah(az, el) derajat; az + = ke arah kasur."""
    def __init__(s, k=5.0, w=PAGI): d = bpy.data.lights.new('surya', 'SUN'); d.energy = k; d.color = w; d.angle = .012; s.o = bpy.data.objects.new('surya', d); bpy.context.scene.collection.objects.link(s.o); s.k = k; s.arah(8, 36); [setattr(o, 'visible_shadow', False) for o in bpy.context.scene.objects if o.name.startswith('langit')]
    def arah(s, az, el, k=1.0): a, e = math.radians(az), math.radians(el); s.o.rotation_euler = Vector((sin(a) * cos(e), -cos(a) * cos(e), -sin(e))).to_track_quat('-Z', 'Y').to_euler(); s.o.data.energy = s.k * k
def langit_pagi(q=.6, c=(.62, .44, .30)):
    for m in bpy.data.materials:
        if m.name.startswith('langit_m') and m.node_tree:
            for n in m.node_tree.nodes:
                if 'Emission Strength' in n.inputs: n.inputs['Emission Color'].default_value = (*c, 1); n.inputs['Emission Strength'].default_value = q
def _pagi(q=.6, **k): a = dict(buka=.02, isian=.9, bulan=.5); a.update(k); K = pecah_sisa(_kamar_rena(**a)); langit_pagi(q); sembunyi_luar(); next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND').inputs[0].default_value = (.40, .31, .24, 1); return K
class RenaKasur(Badan):
    """Rena utuh berbaring, selimut sampai dada, rambut menutup leher. napas(t, k): k 0 = berhenti."""
    def __init__(s, K, hamil=True):
        n = s.n = rena(hamil=hamil, jurai=False); juraian(n, N=1300, pj=.27); s.K = K; s.tg = True; s.baring(0); y0, x0 = K.ks.e.location.y, K.ks.e.location.x; s.s = Selimut_([n], x0 - .52, x0 + .52, y0 - 1.0, y0 + s.batas(), K.ks.atas - .02, (.115, .040, .042), (.27, .17, .11)); v = V3(s.s.o); v[:, 2] += .040 * np.clip((y0 - .45 - v[:, 1]) / .15, 0, 1) * (np.abs(v[:, 0] - x0) < .40); tulis(s.s.o, v); s.V0 = v.copy(); p = titik(n, 'spine_01', False); s.cp = np.array([p.x, p.y - .04]); s.napas(0)
class BayiB:
    """Bayi tidur telentang di kasur, berbaju, bagian bawah terbungkus bedong. buka(q): lipatan bedong terbuka 0..1. garis=True: garis merah tipis di leher."""
    def __init__(s, x, y, z, garis=True, k=.80):
        n = s.n = orang('bayi'); s.k = k; n.r.scale = (k,) * 3; sembunyi(n, 'celana'); sikap(n, 'berdiri', 0); n.r.rotation_mode = 'QUATERNION'; H = n.m; upd(); z0 = n.r.data.bones['neck_01'].head_local.z; s.z0 = z0
        if garis:
            zg = z0 + .016 * n.S
            def f(q, v): X = q.xyz(v); w = q.m('MULTIPLY', q.m('SINE', q.m('MULTIPLY', X[0], 90)), .0012); d = q.m('ABSOLUTE', q.m('SUBTRACT', X[2], q.m('ADD', zg, q.m('ADD', w, q.m('MULTIPLY', X[1], .15))))); return q.m('MULTIPLY', q.m('MINIMUM', 1, q.m('MAXIMUM', 0, q.m('DIVIDE', q.m('SUBTRACT', .0019, d), .0009))), q.m('LESS_THAN', q.m('ABSOLUTE', X[0]), .075))
            _sela(n.o['kulit'], (.44, .060, .050), f)
        [tgn_b(n, kk, g) for kk, g in (('l', 1), ('r', -1))]; M = Matrix(((1, 0, 0), (0, 0, 1), (0, -1, 0))); M = Matrix((Vector((1, 0, 0)), Vector((0, 0, 1)), Vector((0, -1, 0)))); s.M = M; n.r.rotation_quaternion = M.to_quaternion(); bk = max(V3(n.o['baju'])[:, 1].max(), H['cy'] + H['b']) * k; n.r.location = (x, y - (z0 - .0) * k, z + bk - .012); upd(); s.x, s.yl, s.z = x, y, z; m = mat('bedong', (.46, .42, .30), .95, color2=(.36, .33, .24), nscale=14, bump=.5, bscale=60); V = []; NU, NV = 40, 26
        for i in range(NV):
            f = i / (NV - 1); yy = y - .150 - .30 * f; rx = np.interp(f, [0, .1, .4, .8, 1], [.098, .104, .100, .072, .012]); rz = rx * .80
            for a in np.linspace(0, 2 * pi, NU, endpoint=False): q = 1 + .035 * sin(a * 3 + f * 14) + .02 * sin(f * 36 + a); V.append((x + rx * q * cos(a), yy, z + .075 * (1 - .25 * f) + rz * q * sin(a)))
        o = mesh('bedong_b', V, [(i * NU + j, (i + 1) * NU + j, (i + 1) * NU + (j + 1) % NU, i * NU + (j + 1) % NU) for i in range(NV - 1) for j in range(NU)], m); o['tempel'] = 1; s.kn = []
        for g in (1, -1): kk = Kain((.46, .42, .30), f'lipat_{g}', 26, 15, .006); kk.o.data.materials[0] = m; kk.o['tempel'] = 1; s.kn.append(kk)
        a_ = Kain((.46, .42, .30), 'alas_b', 20, 15, .004); a_.o.data.materials[0] = m; a_.o['tempel'] = 1; a_.set([(x - .15, y - .10, z + .008), (x - .05, y - .10, z + .010), (x + .05, y - .10, z + .010), (x + .15, y - .10, z + .008)], (0, 1, 0), .30, 3, rapat=([0, 1], [1, 1])); s.buka(1)
    def buka(s, q, q2=None):
        x, y, z = s.x, s.yl, s.z
        for i, (kk, g) in enumerate(zip(s.kn, (1, -1))):
            w = q if i == 0 or q2 is None else q2; tt = [(.105, .020), (.118, .085), (.085, .150 + .010 * i), (.010, .172 + .010 * i), (-.060, .150 + .010 * i)]; bb = [(.105, .016), (.150, .016), (.205, .014), (.262, .012), (.318, .012)]; T = []
            for (a0, h0), (a1, h1) in zip(tt, bb): a = a0 + (a1 - a0) * w; h = h0 + (h1 - h0) * w + .085 * sin(pi * w) * (a > .12 or w > .2); T.append((x + g * a, y - .105, z + h))
            kk.set(T, (0, 1, 0), .205, .5 * i, rapat=([0, 1], [1, .96]))
    def ujung(s, i, q): g = (1, -1)[i]; a = -.060 + .378 * q; return Vector((s.x + g * a, s.yl - .105, s.z + .150 + .01 * i - .138 * q + .085 * sin(pi * q)))
    def tidur(s, t): s.n.ekspresi(kedip=1, senyum=.12); s.n.rambut(t, 0)
def tgn_b(n, k, g): n.r.pose.bones['upperarm_' + k].rotation_mode = 'QUATERNION'; upd(); q = titik(n, 'pelvis', False); tgn(n, k, q + Vector((g * .125, -.02, .02)), (0, -.1, -1), (-g, 0, 0), siku=(g * .8, .4, -.2))
def syal_hampar(x, y, z, lebar=.50, naik=.185):
    """Syal cokelat yang sudah dijahit, terhampar longgar melintang di dada bayi (bukan di leher)."""
    w = (.115, .058, .026); m = mat('syal_marni', w, .95, color2=tuple(q * .5 for q in w), nscale=60, stretch=(1, 1, 5), bump=.9, bscale=170); k = Kain(w, 'syal_h', 46, 12, .007); k.o.data.materials[0] = m; k.o['tempel'] = 1; k.set([(x - lebar * .72, y - .05, z + .034), (x - .20, y - .01, z + .038), (x - .115, y + .0, z + .085), (x - .05, y + .005, z + naik - .012), (x + .03, y - .005, z + naik - .008), (x + .112, y - .015, z + .090), (x + .20, y - .04, z + .038), (x + lebar * .66, y - .10, z + .034)], (0, 1, 0), .095, 1, rapat=([0, 1], [1, 1])); jh = mat('jahit_s', (.30, .17, .08), .8); [tube([(x + .045 + .006 * (i % 2), y - .050 + .0125 * i, z + naik + .004 - .004 * abs(i - 4) / 4), (x + .062, y - .045 + .0125 * i, z + naik + .001 - .004 * abs(i - 4) / 4)], .0013, jh, None, 5).__setitem__('tempel', 1) for i in range(8)]; return k
def _dapur(lens, tanpa=(), berantakan=True, **k):
    a = dict(kosong=5, penuh=2, isian=1.0); a.update(k); S = Rumah(a.pop('hari', 'malam'), tanpa=tanpa, **a); B_ = Berantakan() if berantakan else None; return S, B_, Cam(lens)
def lepas_rambut(n):
    """Rambut Rena diikat kuncir."""
    for h in n.hr:
        if h['j'] == 'kepala': h['gy'] = 'kuncir'
# ---------- s01-s03 mencari
def s01a():
    S, B_, c = _dapur(50); j = _jam(S, '05:14'); isi((-.6, 3.1, 1.3), (-1.18, 4.15, 1.75), 6, KG, .4); isi((-1.7, 3.2, 2.2), (-1.18, 4.15, 1.75), 4, BH, .4)
    def u(t, d): S.api(t); ayun(j, t); q = ease((t - .35) / .15); j.setel(5 + (14 + q) / 60); kam(c, t, d, (-.92, 3.02, 1.42), (-1.17, 4.15, 1.80), (-.04, .08, .03), .003)
    return u
def s01b():
    S, B_, c = _dapur(40); n = nadia(); lp = LampuM((-1.30, .30, 0), 1.0); isi((-.9, .9, 1.5), (-1.9, 1.35, .6), 9, KG, .4); isi((-.8, 1.9, 1.5), (-1.9, 1.3, .6), 7, BH, .5)
    def u(t, d): S.api(t); lp.api(t); siap(n, t * .4, -1.30, 2.00, -pi / 2 - .70); [n.putar(a, v) for a, v in (('spine_01', 20), ('spine_02', 16), ('spine_03', 8))]; q = .04 + .21 * ease((t - .15) / .45); B_.tarik(0, q); xh = -1.98 + q + .19 + .016; w = ease((t - .8) / .5); p = Vector((xh + .085, 1.66, .675)).lerp(Vector((-1.76, 1.64, .745)), w) + UP * .10 * sin(pi * w); tgn(n, 'l', p, (-.90, -.35, -.20 - .3 * w), (-.2, .05, -.95), siku=(.5, .6, .2)); n.jari('l', 46 - 24 * w, 30); n.rambut(t, 0); kam(c, t, d, (-.86, 1.02, 1.40), (-1.74, 1.60, .66), (-.05, .03, -.04), .005)
    return u
def s02a():
    S, B_, c = _dapur(27); m, n = marni_luka(), nadia(); lp, l2 = LampuM(kuat=1.1), LampuM(kuat=1.1); isi((.5, 4.0, 2.2), (-.4, 1.8, .9), 16, BH, .8)
    def u(t, d): S.api(t); siap(m, t * .5, -1.16, .78, -pi / 2 + .1); m.putar('spine_01', 16); m.putar('spine_02', 12); bawa_lampu(m, lp, t, 'l', maju=.22, turun=.14, luar=.10, dz=.27); b = titik(m, 'upperarm_r', False); w = sin(t * 4.2); tgn(m, 'r', b + Vector((-.34, .06 + .09 * w, -.28)), (-.9, .1, -.4), (0, 0, -1), siku=(.2, .8, -.5)); m.kepala(x=18, z=12 * sin(t * 1.8)); m.rambut(t, .05); sikap(n, 'jalan', t + .2, dari=(.62, 3.30), ke=(.20, 2.50), detik=2.6); bawa_lampu(n, l2, t, 'r', maju=.28, turun=.14, luar=.06, dz=.27); n.kepala(x=8, z=-26 * sin(t * 1.7)); n.ekspresi(takut=.6, kedip=kd(t)); n.rambut(t, .15); kam(c, t, d, (.34, 4.75, 1.74), (-.30, 1.7, .92), (-.02, -.12, 0), .006)
    return u
def s02b():
    S, B_, c = _dapur(44); n = nadia(); air_mata(n); lp = LampuM(kuat=.9); isi((1.0, 1.0, 1.7), (.2, 2.6, 1.3), 5, KG, .4); isi((-.6, 1.2, 1.8), (.2, 2.6, 1.3), 5, BU, .5)
    def u(t, d): S.api(t); siap(n, t * .5, .30, 2.62, .05); bawa_lampu(n, lp, t, 'r', maju=.26, turun=.20, luar=.06, dz=.27); q = sin(t * 3.0); n.kepala(z=22 * q, x=4); lirik(n, .0012 * q, -.0003); n.ekspresi(takut=.7, sedih=.3, kedip=kd(t)); n.rambut(t, .1); kam(c, t, d, (.60, 1.24, 1.50), (.27, 2.6, 1.32), (-.02, .06, 0), .005)
    return u
def _kamar_bongkar(tanpa):
    """Kamar Bu Marni yang sudah dibongkar: lemari terbuka, kain dan bantal di lantai."""
    K = Kamar('marni', tanpa=tanpa, isian=1.3, bulan=1.2); P.lemari(-1.20, 2.42, 0, 90, gaya='kecil', warna=(.090, .055, .034), ukuran=(.8, .42, .95), buka=(95, 100)) if 0 else None; g = random.Random(3); W_ = [(.16, .13, .10), (.10, .15, .16), (.24, .20, .13), (.19, .08, .07), (.25, .25, .21)]
    for i, (x, y, r) in enumerate(((-.62, .62, 20), (-.15, 1.02, -40), (-.72, 1.75, 70), (-.10, 1.72, 10), (.05, .45, 55), (-.55, 2.35, -15))): Berantakan.gumpal(None, x, y, 0, W_[i % 5], r)
    L = [P.bantal(-.32, 1.38, 0, 35, warna=(.19, .12, .07)), P.bantal(-.90, 1.20, 0, -50, warna=(.25, .22, .17)), P.bantal(-.30, 2.55, 0, 80, guling=True, warna=(.20, .15, .10))]; PR.kardus(.10, 2.35, 0, 20, ukuran=(.30, .24, .18), terbuka=True); return K, L
def s03a():
    K, L = _kamar_bongkar(('depan', 'plafon')); m = marni_luka(); b = P.bantal(0, 0, 0, 0, warna=(.21, .17, .12)); isi((-.3, 1.4, 2.4), (-.3, 1.5, 0), 20, KG, .8); isi((.6, .6, 2.2), (-.3, 1.5, 0), 12, BU, .7); c = Cam(33)
    def u(t, d): siap(m, t * .5, -.86 + .0, 1.42, pi / 2 + .3) if 0 else siap(m, t * .5, .22, 1.30, -.9); [m.putar(a, 16) for a in ('spine_01', 'spine_02')]; m.rambut(t, 0); q = min(1, max(0, t - .35) / .55); b.e.location = (-.02 - .58 * q, 1.12 + .72 * q, .62 * (1 - q) + .55 * q * (1 - q) * 2 + .02); b.e.rotation_euler = (2.2 * (1 - q), .9 * (1 - q), 1.1 + 2 * q); upd(); bb = titik(m, 'upperarm_r', False); tgn(m, 'r', bb + Vector((-.24, .14 + .14 * q, -.34)), (-.7, .5, -.5), (0, 0, -1), siku=(-.2, -.8, -.3)); tgn(m, 'l', titik(m, 'upperarm_l', False) + Vector((-.24, .05 + .16 * q, -.36)), (-.7, .5, -.5), (0, 0, -1), siku=(.6, .6, -.3)); kam(c, t, d, (-.34, .66, 2.86), (-.30, 1.48, 0), (.0, .12, -.10), .004)
    return u
def s03b():
    K, L = _kamar_bongkar(()); m = marni_luka(); lp = LampuM((-.20, .85, 0), 1.0); isi((-.4, .5, 1.6), (.2, 1.6, 1.2), 7, KG, .5); isi((-1.1, 2.6, 1.9), (.1, 1.7, 1.2), 7, BU, .5); c = Cam(37)
    def u(t, d): lp.api(t); siap(m, t * .5, .05, 1.66, -.42); q = ease((t - .3) / 1.0); m.putar('spine_02', 6 * q); m.putar('spine_03', 6 * q); m.kepala(x=4 + 16 * q, z=16 - 26 * q); lirik(m, 0, -.0005); m.ekspresi(sedih=.6, kedip=max(.2, kd(t))); m.rambut(t, 0); kam(c, t, d, (-.62, .14, 1.40), (.0, 1.64, 1.02), (.05, .08, 0), .004)
    return u
# ---------- s04-s05 botol cuka
def s04a():
    S, B_, c = _dapur(50); n = nadia(); air_mata(n); lp = LampuM(kuat=.9); isi((1.5, 2.1, 1.7), (.55, 2.55, 1.35), 4.5, KG, .4); isi((.4, 1.5, 1.8), (.55, 2.55, 1.35), 4, BU, .4)
    def u(t, d): S.api(t); siap(n, t * .4, .55, 2.55, .55); bawa_lampu(n, lp, t, 'r', maju=.24, turun=.22, luar=.05, dz=.27); q = ease((t - .55) / .45); n.kepala(z=-14 + 46 * q, x=8 - 6 * q); lirik(n, .0014 * ease((t - .45) / .25), -.0004); n.ekspresi(kaget=.15 + .45 * q, takut=.3, kedip=0 if t > .4 else kd(t)); n.rambut(t, .05); h = kepala_(n, 0); x, z = shake(t, .003); e = ease(t / d); c.at((h.x + .62 - .03 * e + x, h.y - .98 + .06 * e, h.z + .01 + z), (h.x, h.y, h.z - .10))
    return u
def s04b():
    u0 = S1_s06a(); c = bpy.context.scene.camera
    def u(t, d): u0(t + .15, d); x, z = shake(t, .002); e = ease(t / d); CC_.at((.02 - .05 * e + x, .86 + .05 * e, 1.16 + z), (-.34, 1.72, .87))
    return u
S1_ = _muat_('sim1_s', _B + '/sim1/scenes.py'); muat(_D); S1_s06a = S1_.s06a
class _CC:
    def at(s, p, q): o = bpy.context.scene.camera; o.location = p; o.rotation_euler = (Vector(q) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
CC_ = _CC()
def _deret(S):
    """Botol di meja dapur: daftar (objek, x, y) urut dari ujung belakang ke depan, botol minyak terakhir."""
    return S.bt
def s05a():
    S, B_, c = _dapur(38, tanpa=('plafon', 'kanan'), berantakan=False); n = nadia(); bt = S.bt; isi((2.9, 3.4, 2.0), (1.9, 3.2, .9), 10, KG, .5); Y = [b.location.y for b in bt]; isi((1.1, 2.7, 1.9), (1.95, 3.3, .9), 8, KG, .4); isi((1.5, 4.0, 1.9), (1.95, 3.3, .9), 5, BH, .4); za = S.md.atas
    def u(t, d):
        S.api(t); siap(n, t * .4, 1.40, 3.14 + .12 * (.5 - t / d), pi / 2); [n.putar(a, v) for a, v in (('spine_01', 10), ('spine_02', 8))]; upd(); q = min(.999, max(0, t - .12) / (d - .10)) * 5.0; i = int(q); f = ease((q - i) / .8)
        for j, b in enumerate(bt): w = 1 if j < i else f if j == i else 0; b.location.y = Y[j] + .035 * w * (1 if j < 7 else 0); b.location.x = 1.98 + .025 * (j % 2) + .030 * w; b.rotation_euler.x = .05 * sin(pi * w)
        y = Y[i] + (Y[min(i + 1, 6)] - Y[i]) * max(0, (q - i - .8) / .2); tip = Vector((1.955 + .030 * f * (q - i < .8), y - .020, za + .20)); F = Vector((.72, .30, -.60)).normalized(); tgn(n, 'r', tip - F * .172, F, (.45, .1, -.9), siku=(-.5, -.8, -.1), gaya='tunjuk'); n.kepala(x=18, z=6); n.rambut(t, 0); kam(c, t, d, (2.62, 2.66, 1.74), (1.92, 3.30, za + .10), (-.03, .03, -.05), .003)
    return u
def s05b():
    S, B_, c = _dapur(60, tanpa=('plafon', 'kanan'), berantakan=False); n = nadia(); za = S.md.atas; mk = S.minyak; M0 = mk.location.copy(); isi((2.7, 2.4, 1.6), (2.0, 2.95, .95), 7, KG, .3); light('AREA', (2.42, 3.34, 1.25), 1.6, BH, .12, target=tuple(M0 + Vector((0, 0, .08))), gl=True); light('AREA', (2.36, 2.62, 1.00), 1.2, KG, .10, target=tuple(M0 + Vector((0, 0, .08))), gl=True); tk = W('s05b', 'hitam', 1.6); S.bt[6].location.x += .02; bt5 = S.bt[6]; B0 = bt5.location.copy()
    def u(t, d): S.api(t); siap(n, t * .4, 1.42, 2.80, pi / 2 + .05); [n.putar(a, v) for a, v in (('spine_01', 10), ('spine_02', 8))]; upd(); q = ease(t / .7); bt5.location = B0 + Vector((.0, .085 * q, 0)); w = ease((t - .8) / .5); tip = (B0 + Vector((-.035, -.020 + .085 * q, .15))).lerp(M0 + Vector((-.030, .004, .125)), w) + Vector((-.06, 0, .03)) * sin(pi * w); F = Vector((.80, .34, -.40)).normalized(); tgn(n, 'r', tip - F * .172, F, (.35, .1, -.9), siku=(-.5, -.8, -.1), gaya='tunjuk'); n.rambut(t, 0); e = ease((t - tk + .1) / .9); kam(c, t, d, (2.66 - .10 * e, 2.46 + .08 * e, 1.18), (2.02, 2.98, za + .095), (0, 0, 0), .002)
    return u
# ---------- s06-s07 dia tahu
def s06a():
    H = Halaman('malam', kuat=1.3, rumput=700, bulan=None); fajar(.10); k = KuyangM(6, 2000); isi((-2.5, 1.0, 5.5), (-.3, 7, 5), 120, BU, 1.6); c = Cam(37)
    def u(t, d): H.angin(t, 1); q = ease(t / .45); w = max(0, t - .45) / (d - .4); w = w * w; p = Vector((.9, 7.6, 5.55)).lerp(Vector((-.55, 3.6, 2.5)), w); k.di(t, p, pi * (1 - q) * .9 - .25, 4 + 26 * w, 22 * sin(pi * q) + 6 * sin(t * 4), (-.3 * w, -1.5 * w, -1.1 * w)); k.n.tiup = (.3, 1.2 * w + .2, .9 * w); k.n.ekspresi(marah=1, teriak=.3 + .6 * w); k.rambut(t, .9); g = Vector((.9, 7.6, 5.4)).lerp(p, .75); kam(c, t, d, (-.9, -.6, 1.5), (g.x, g.y, g.z - .25), (0, 0, 0), .008)
    return u
def s06b():
    S, B_, c = _dapur(28); n = nadia(); db = [DebuPlafon(lambda a, i=i: -.9 + .55 * i + .5 * sin(a * 2 + i), y=2.1 + .55 * (i % 2), z=2.66, N=120, lama=2.4) for i in range(4)]; isi((-.9, 1.6, 1.0), (0, 2.4, 2.7), 22, KG, .7); isi((.9, 3.3, .9), (0, 2.4, 2.7), 16, BU, .7); pl = [o for o in bpy.context.scene.objects if o.name.startswith('plafon') and o.type == 'MESH']; P0 = [o.location.copy() for o in pl]
    def u(t, d): S.api(t); g = .5 + .5 * math.exp(-t * .8); [setattr(o, 'location', p + Vector((.004 * sin(t * 71), .004 * sin(t * 83), .012 * g * sin(t * 62)))) for o, p in zip(pl, P0)]; [b.update(t + .25) for b in db]; S.L1.e.rotation_euler = (.16 * sin(t * 9) * g, .12 * sin(t * 7.3), 0); siap(n, t * .4, -.55, 2.95, .35); n.putar('spine_02', 6); n.kepala(x=-30); upd(); [(tgn(n, k, titik(n, 'head', False) + Vector((q * .17, -.16, .16)), (-q * .7, .1, .7), (0, -.3, 1) if 0 else (0, .6, -.5), siku=(q * .9, -.1, -.3)), n.jari(k, 20, 14)) for k, q in (('l', 1), ('r', -1))]; n.ekspresi(takut=.9, kaget=.5, kedip=.3); n.rambut(t, .3); kam(c, t, d, (.28, .92, .62), (-.22, 2.66, 2.05), (0, .03, .02), .004 + .018 * g)
    return u
def _jendela_dapur(sh, lens, t0=0):
    """Wajah Rena di jendela dapur sebelah kanan (x 2.2, y 1.15), daunnya terbuka."""
    S, B_, c = _dapur(lens, tanpa=('depan',), berantakan=False); j = S.R.jendela[0]; j.buka(86); balok_([(5.5, 1.15, 1.6, .05, 6, 5)], mat('langit_d', (.01, .02, .035), 1, emit=(.050, .085, .140), power=.30, fog=False), 'langit_d'); k = KuyangM(1.15); light('AREA', (3.1, 1.9, 2.3), 9, BH, .5, target=(2.3, 1.15, 1.5), gl=False); return S, k, c
def s07a():
    S, k, c = _jendela_dapur('s07a', 52)
    def u(t, d): S.api(t); q = ease(t / .3); p = Vector((2.42 - .16 * q, 1.15 + .02 * sin(t * 2), 1.60 + .02 * sin(t * 3))); k.di(t, p, -pi / 2 + .42, 6, 8 * sin(t * 5), (-.1, 0, 0)); k.n.tiup = (.6, .15 * sin(t * 2), .1); lirik(k.n, .0008, 0); ucap_tokoh(k.n, 'RENA', 's07a', t, marah=.95, teriak=.12); k.rambut(t, .8); kam(c, t, d, (1.02, .82, 1.56), (2.24, 1.15, 1.52), (.10, .02, 0), .007)
    return u
def s07b():
    S, k, c = _jendela_dapur('s07b', 62)
    def u(t, d): S.api(t); T = t + 2; p = Vector((2.24, 1.15 + .02 * sin(T * 2), 1.60 + .015 * sin(T * 3))); k.di(T, p, -pi / 2 + .40, 8, 10 + 5 * sin(T * 3), (-.05, 0, 0)); k.n.tiup = (.5, .15 * sin(T * 2), .1); lirik(k.n, .0008, 0); ucap_tokoh(k.n, 'RENA', 's07b', t, marah=.35, sedih=.9); k.rambut(T, .7); kam(c, t, d, (1.12, 1.52, 1.52), (2.22, 1.15, 1.54), (.08, -.02, 0), .004)
    return u
# ---------- s08 minyak dibakar
TB = Vector((-1.78, 3.59, .66))
def _tungku(lens, **k): S, B_, c = _dapur(lens, tanpa=(), berantakan=False, **k); a = Api(TB + Vector((0, 0, -.03)), .085, .46, kuat=24); b = [Api((-1.40, y, .11), .060, .17, 16, 7, seed=i + 4) for i, y in enumerate((3.15, 3.57))]; return S, c, a, b
def s08a():
    S, c, a, b = _tungku(40); n = nadia(); bt = botol(0, 0, 0, 1, True, tinggi=.17, label=False); [setattr(o, 'hide_render', True) for o in bt.children_recursive if 'sumbat' in (o.data.materials[0].name if o.type == 'MESH' and o.data.materials else '')]; al = tube([(0, 0, 0), (.004, 0, .5), (0, 0, 1)], .0050, mat('minyak_t', (.008, .006, .005), .05, coat=1), None, 10); al['tempel'] = 1; isi((-.9, 2.3, 1.9), (-1.35, 3.4, 1.1), 7, KG, .5); isi((-.5, 3.9, 1.9), (-1.35, 3.4, 1.1), 4, BU, .5)
    def u(t, d):
        S.api(t); siap(n, t * .4, -1.06, 3.56, -pi / 2); n.putar('spine_02', 8); upd(); q = ease((t - .05) / .4); an = math.radians(35 + 85 * q); ax = Vector((-sin(an), 0, cos(an))); mu = TB + Vector((.035, 0, .46)); bt.rotation_mode = 'QUATERNION'; bt.rotation_quaternion = ax.to_track_quat('Z', 'Y'); bt.location = mu - ax * .168; g = bt.location + ax * .055; F = Vector((-.25, -.95, .15)); F = (F - ax * F.dot(ax)).normalized(); N = ax.cross(F) * -1; tgn(n, 'r', g - F * .074 - N * .034, F, N, siku=(.3, .8, -.5)); n.jari('r', 46, 30)
        b_ = titik(n, 'upperarm_l', False); tgn(n, 'l', b_ + Vector((-.14, -.06, -.34)), (-.6, .3, .6), (-.6, 0, -.3)); w = max(0, t - .38); al.hide_render = bool(w <= 0); L = min(.44, 4.9 * w * w * 3 + .02); al.location = (mu.x - .004, mu.y, mu.z - L); al.scale = (1 + .2 * sin(t * 40), 1, L); k = ease((t - .62) / .5); a.update(t, .22 + .35 * k); [x.update(t, .7 + .3 * k) for x in b]; n.kepala(x=10, z=-6); n.ekspresi(marah=.5, takut=.4, kedip=0); n.rambut(t, .1); kam(c, t, d, (-.52, 2.16, 1.52), (-1.42, 3.52, 1.06), (-.03, .05, 0), .004)
    return u
def s08b():
    S, c, a, b = _tungku(33); n = nadia(); isi((-.5, 2.3, 1.9), (-1.0, 3.4, 1.1), 4, BU, .5)
    def u(t, d): S.api(t); q = ease(t / .35); w = ease((t - .2) / .5); siap(n, t * .4, -1.06 + .22 * w, 3.56, -pi / 2); n.putar('spine_02', 8 - 20 * w); upd(); [(tgn(n, k, titik(n, 'head', False) + Vector((-.24, g * -.12, .04 - .05 * (1 - w))), (-.1, g * .55, .8), (1 if 0 else -1, 0, .1), siku=(-.1, -g * .8, -.6)), n.jari(k, 10, 8)) for k, g in (('l', 1), ('r', -1))]; n.kepala(x=-6, z=14 * w); n.ekspresi(kaget=.8, takut=.6, kedip=.5 * w); a.update(t, .55 + 1.9 * q + .15 * sin(t * 9)); a.l.data.energy *= .55; [x.update(t, 1 + .8 * q) for x in b]; n.rambut(t, .3); kam(c, t, d, (-.34, 1.92, 1.42), (-1.38, 3.52, 1.16), (-.02, .0, .02), .006 + .010 * (1 - q))
    return u
# ---------- s09-s11 kepala jatuh
LT = (-.52, 2.72)
def s09a():
    S, c, a, b = _tungku(24); n = nadia(); k = Kepala(None, True); isi((.2, 3.9, 2.1), (-.6, 2.8, .7), 12, KG, .7); isi((-.2, 1.2, 2.1), (-.5, 2.7, .6), 10, BU, .7); tj = max(.45, W('s09a', 'jatuh', .7)); ut = Untaian(); ut.o.hide_render = True
    def u(t, d):
        S.api(t); a.update(t, .8); [x.update(t, 1) for x in b]; siap(n, t * .4, -1.06, 3.24, .35); n.putar('spine_02', 8 * ease((t - tj) / .3)); n.kepala(x=-8 + 34 * ease((t - tj + .1) / .25), z=-6); n.ekspresi(kaget=.9, takut=.5, kedip=0); n.rambut(t, .1); T = t - tj; h0 = 1.72; tf = math.sqrt(2 * (h0 - .125) / 9.8); s0 = -tf
        if T < s0: z, rot, r_ = h0 + .03 * sin(t * 2), 0, 0
        elif T < 0: q = T - s0; z, rot, r_ = h0 - 4.9 * q * q, 60 * q / tf, 0
        else: z = .125 + .16 * abs(sin(min(pi * 2, T * 8.5))) * math.exp(-T * 5); r_ = ease(T / 1.3); rot = 60 + 150 * r_
        p = Vector((-.72 + .08 * r_, 2.32 + .22 * r_, z)); k.di(t, p, .55, 10 + rot, 14 * sin(t * 2), (0, 0, 0)); k.n.tiup = (0, 0, .5 if s0 < T < 0 else 0); k.n.ekspresi(kedip=1, sedih=.4); k.rambut(t, .2, lantai=0, kipas=1); kam(c, t, d, (.72, 4.02, 1.34), (-.80, 2.84, .78), (-.05, -.05, -.05), .005 + .016 * math.exp(-max(0, T) * 5) * (T > 0))
    return u
def s09b():
    S, c, a, b = _tungku(43); n = nadia(); k = Kepala(None, True); isi((-.1, 1.7, 1.2), (-.6, 2.8, .1), 8, KG, .5); isi((.3, 3.4, 1.2), (-.6, 2.8, .1), 8, BU, .5)
    def u(t, d): S.api(t); a.update(t, .8); siap(n, t * .3, -.92, 3.18, .45); n.rambut(t, 0); q = ease(t / .9); w = .10 * math.exp(-max(0, t - .9) * 3) * sin(max(0, t - .9) * 9); p = Vector((.16, 3.02, .122)).lerp(Vector((LT[0], LT[1], .128)), q); k.di(t, p, -.45, 60 - 330 * (1 - q) + math.degrees(w), 10, (0, 0, 0)); k.n.ekspresi(kedip=1); k.rambut(t, 0, lantai=0, kipas=1); kam(c, t, d, (.02, 1.76, .52), (-.52, 2.78, .16), (-.04, .08, -.02), .003)
    return u
def _jongkok(n, t, di=(-1.12, 2.62), rz=pi / 2): sikap(n, 'berlutut', t, di=di, rz=rz); [n.putar(a, v) for a, v in (('spine_01', 12), ('spine_02', 10), ('spine_03', 6))]; upd()
def _sadar(k, t, sh=None, **e):
    """Kepala Rena tergeletak telentang miring, wajah ke arah Nadia."""
    k.di(t, (LT[0], LT[1], .128), -.45, 60, 10 + 3 * sin(t * .9), (0, 0, 0)); ucap_tokoh(k.n, 'RENA', sh, t, **e) if sh else k.n.ekspresi(**e)
def s10a():
    S, c, a, b = _tungku(40); k = Kepala(); air_mata(k.n); n = nadia(); isi((-.9, 2.1, .9), (LT[0], LT[1], .15), 3.2, KG, .35); isi((-.1, 2.2, 1.0), (LT[0], LT[1], .15), 3.0, BU, .4); tk = W('s10a', 'kebuka', .6)
    def u(t, d): S.api(t); a.update(t, .7); q = ease((t - tk + .15) / .35); _sadar(k, t, sedih=.7, takut=.15, kedip=1 - .92 * q); lirik(k.n, -.0008, .0002); k.rambut(t, 0, lantai=0); _jongkok(n, t); n.rambut(t, 0); kam(c, t, d, (-.36, 2.25, .62), (LT[0] - .01, LT[1] + .01, .14), (-.03, .05, -.03), .003)
    return u
def s10b():
    S, c, a, b = _tungku(48); n = nadia(); air_mata(n); k = Kepala(); isi((-.3, 2.2, 1.3), (-.95, 2.6, 1.0), 4.0, KG, .4); isi((-.2, 3.0, 1.5), (-.95, 2.6, 1.0), 4.0, BU, .4)
    def u(t, d): S.api(t); a.update(t, .7); _sadar(k, t, sedih=.7, kedip=kd(t)); k.rambut(t, 0, lantai=0); _jongkok(n, t); q = ease((t - .6) / 1.0); [(tgn(n, kk, titik(n, 'spine_03', False) + arah(n, (g * .10, -.22 - .08 * q, .02 - .12 * q)), (-g * .3, -.5, -.2 + .5 * (1 - q)), (-g * .6, 0, -.6)), n.jari(kk, 24, 18)) for kk, g in (('l', 1), ('r', -1))]; n.kepala(x=12, z=-4); lirik(n, 0, -.0007); n.ekspresi(sedih=.85 - .25 * q, senyum=.25 * q, kaget=.2, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-.06, 2.20, .78), (-.96, 2.60, .98), (-.03, .03, 0), .003)
    return u
def _takut(sh, lens, cam, t0=0):
    S, c, a, b = _tungku(lens); k = Kepala(); air_mata(k.n); n = nadia(); isi((-.9, 2.2, 1.2), (LT[0], LT[1], .15), 4.0, KG, .4); isi((.0, 2.6, 1.3), (LT[0], LT[1], .15), 4.0, BU, .4)
    def u(t, d):
        S.api(t); a.update(t, .7); T = t + t0; _sadar(k, T, sh, sedih=.85, takut=.35); lirik(k.n, -.0010 if t0 == 0 else -.0010 * cos(t * 1.6), .0003); k.rambut(T, 0, lantai=0); _jongkok(n, T, (-1.04, 2.68) if t0 else (-1.12, 2.62)); t0 and [n.putar(a_, v_) for a_, v_ in (('spine_01', 20), ('spine_02', 18), ('spine_03', 10))]; upd()
        if t0: q = ease((t - .9) / .9); [(tgn(n, kk, Vector((LT[0], LT[1], .15)) + Vector((-.22, .0, .20)) * (1 - q) + Vector((-.155, g * .085 + .02, .055)), (.88, -g * .22, -.30), (.25, -g * .5, -.8), siku=(-.3, g * .8, .3)), n.jari(kk, 18, 14)) for kk, g in (('l', 1), ('r', -1))]
        n.rambut(T, 0); kam(c, t, d, *cam, (.02, .03, -.05), .003)
    return u
def s11a(): return _takut('s11a', 50, ((-.36, 2.08, 1.10), (LT[0] - .01, LT[1] + .02, .12)))
def s11b(): return _takut('s11b', 42, ((-.30, 2.06, 1.16), (LT[0] - .05, LT[1] + .03, .13)), 3)
# ---------- s12 digendong
def _peluk_kepala(n, k, t, q=1.0, **e):
    """Kepala Rena dipeluk di dada Nadia, pipinya menempel, rambutnya menutup leher."""
    upd(); s_ = titik(n, 'spine_03', False); f, l = arah(n, (0, -1, 0)), arah(n, (1, 0, 0)); p = s_ + f * .255 + l * .015 + UP * (.055 - .10 * (1 - q)) + f * .07 * (1 - q) + UP * .004 * sin(t * 2); k.di(t, p, n.r.rotation_euler.z + .95, 8, -10, (0, 0, 0)); k.n.ekspresi(**(e or dict(sedih=.6, kedip=.75))); k.n.tiup = (0, 0, 0); k.rambut(t, .05)
    tgn(n, 'r', p - l * .125 + f * .045 - UP * .075, (l * .62 + f * .10 + UP * .62), (l * .7 - f * .5 + UP * .1), siku=-l * .8 - UP * .8); n.jari('r', 24, 18); tgn(n, 'l', p + l * .060 + f * .125 - UP * .145, (-l * .80 + UP * .35 - f * .05), (-f * .85 + UP * .35), siku=l * .9 - UP * .7); n.jari('l', 20, 16)
def s12a():
    S, c, a, b = _tungku(50); n = nadia(); air_mata(n); k = Kepala(); isi((-.4, 1.7, 1.6), (-.62, 2.75, 1.25), 4.2, KG, .4); isi((-1.3, 1.8, 1.7), (-.62, 2.75, 1.25), 3.8, BU, .4)
    def u(t, d): S.api(t); a.update(t, .7); q = ease(t / .7); siap(n, t * .4, -.62, 2.75, .12); n.putar('spine_02', 8 - 4 * q); _peluk_kepala(n, k, t, q); n.kepala(x=18 - 6 * q, z=8); lirik(n, 0, -.0006); n.ekspresi(sedih=.75, takut=.25, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-.34, 1.34, 1.36), (-.60, 2.72, 1.20), (-.03, .07, 0), .003)
    return u
def s12b():
    S = Rumah('malam', tanpa=(), lorong=.8, kosong=6, penuh=0); n = nadia(); air_mata(n); k = Kepala(); c = Cam(37); isi((.3, 8.6, 1.8), (0, 6.8, 1.2), 5, BU, .5)
    cl = mat('celah_pagi', (1, .6, .3), 1, emit=(1, .62, .30), power=5.0, fog=False); [(balok_([(-.846, y, 1.28 + .1 * (i % 2), .004, .007, 1.7)], cl, 'celah_p'), light('AREA', (-.80, y, 1.3), 5.0, PAGI, .05, target=(.6, y + .05, .8), sy=1.5, gl=False)) for i, y in enumerate((4.75, 6.45, 7.35, 8.15))]
    def u(t, d): S.api(t); sikap(n, 'jalan', t + .2, dari=(-.02, 4.7), ke=(.04, 7.9), detik=3.3); _peluk_kepala(n, k, t); n.kepala(x=4, z=3 * sin(t * 3)); n.ekspresi(takut=.5, sedih=.5, marah=.2, kedip=kd(t)); n.rambut(t, .3); y = n.r.location.y; kam(c, t, d, (-.12, min(8.8, y + 2.15), 1.36), (.02, y, 1.06), (0, 0, 0), .010)
    return u
# ---------- s13-s15 matahari masuk
def _tembus_plafon(K):
    """Plafon tetap menahan sinar matahari tetapi tidak terlihat kamera."""
    [setattr(o, 'visible_camera', False) for o in bpy.context.scene.objects if o.name.startswith('plafon') and o.type == 'MESH']
def s13a():
    K = _pagi(.8, tanpa=()); _tembus_plafon(K); b = Badan(K); mh = Matahari(5.5); g = mat('debu_m', (1, .8, .5), 1, emit=(1, .75, .45), power=.8); R = random.Random(4); D = [(ball((0, 0, 0), (.0022,) * 3, g, None, 1), R.uniform(-.9, .2), R.uniform(1.2, 2.9), R.uniform(.3, 1.6), R.uniform(0, 6)) for _ in range(60)]; [o.__setitem__('tempel', 1) for o, *_ in D]; c = Cam(28)
    def u(t, d): b.napas(t); q = ease(t / d); mh.arah(-8 + 14 * q, 50 - 13 * q, .55 + .45 * ease(t / .8)); [setattr(o, 'location', (x + .05 * sin(t * .8 + f), y, z + .04 * sin(t * .6 + f))) for o, x, y, z, f in D]; kam(c, t, d, (-.55, .55, 2.95), (-.30, 1.62, 0), (.04, .05, -.08), .003)
    return u
def s13b():
    K = _pagi(.8, tanpa=()); _tembus_plafon(K); b = Badan(K); mh = Matahari(5.5); c = Cam(33)
    def u(t, d): b.napas(t + 2); q = ease(t / d); mh.arah(10 + 22 * q, 36 - 1 * q); kam(c, t, d, (-.50, .32, 2.20), (.30, 1.75, .30), (.10, .06, -.05), .003)
    return u
def _halangi(lens, tanpa): K = _pagi(1.0, tanpa=tanpa); m = marni_luka(); mh = Matahari(7.0); mh.arah(14, 34); light('AREA', (-.62, 3.6, 1.8), 30, PAGI, .9, target=(-.5, 2.0, 1.0), gl=False); return K, m, mh, Cam(lens)
def s14a():
    K, m, mh, c = _halangi(32, ('depan',)); b = Badan(K); isi((-.2, .5, 1.9), (-.5, 2.7, 1.2), 9, BH, .6)
    def u(t, d): b.napas(t); q = ease(t / .5); mh.arah(14 + 3 * t, 34); _rentang(m, t, XJ, 2.76 - .15 * (1 - q), .05, q, .05); m.kepala(x=-2, z=10 * ease((t - 1.2) / .5)); m.ekspresi(marah=.5, takut=.35, kedip=.35); m.rambut(t, .1); kam(c, t, d, (-.18, -.80, 1.56), (-.18, 2.6, 1.10), (.0, .26, 0), .005)
    return u
def s14b():
    K, m, mh, c = _halangi(56, ('depan',)); isi((-.9, 1.6, 1.6), (XJ, 2.76, 1.4), 3.6, BH, .4); isi((-.1, 1.7, 1.5), (XJ, 2.76, 1.4), 2.4, KG, .4)
    def u(t, d): mh.arah(20, 34); _rentang(m, t, XJ, 2.76, .05, 1, .05); m.kepala(z=26, x=-3); lirik(m, .0010, 0); ucap_tokoh(m, MT, 's14b', t, marah=.6, takut=.4, teriak=.15); m.rambut(t, .1); dekat(c, t, d, m, -.20, -1.16, .02, .08, -.10)
    return u
def _rapatkan(n, r, t, q=1.0):
    """Nadia membungkuk di kepala kasur, dua telapak di pipi Rena."""
    siap(n, t * .3, .22, 2.52, pi / 2 + .35); [n.putar(a, v) for a, v in (('spine_01', 30), ('spine_02', 26), ('spine_03', 12))]; upd(); h = titik(r.n, 'head', False) + Vector((0, .045, .055)); [(tgn(n, kk, h + Vector((g_x - .03 * (1 - q), g_y, .035 + .03 * (1 - q))), F, N, siku=(-.3, sk, .2)), n.jari(kk, 16, 12)) for kk, g_x, g_y, F, N, sk in (('l', -.135, .105, (.90, -.25, -.20), (.35, -.1, -.9), .8), ('r', -.160, -.075, (.90, .30, -.20), (.35, .1, -.9), -.8))]
def s15a():
    K = _pagi(.9, tanpa=()); _tembus_plafon(K); r = RenaKasur(K); n = nadia(); mh = Matahari(4.5); mh.arah(26, 36); isi((.1, 2.3, 2.1), (.9, 2.75, .6), 13, KG, .5); isi((.9, 1.6, 2.2), (.9, 2.7, .6), 10, BU, .5); c = Cam(43); H0 = r.n.r.location.copy()
    def u(t, d): r.napas(t, 1); q = ease((t - .2) / 1.3); mh.arah(26 + 2 * t, 36); pb = r.n.r.pose.bones['head']; pb.location = (0, .055 * (1 - q), 0); r.n.ekspresi(kedip=1, sedih=.3); r.n.rambut(t, 0); _rapatkan(n, r, t, q); n.rambut(t, 0); kam(c, t, d, (1.30, 2.12, 1.86), (.92, 2.80, .60), (-.03, .04, -.12), .003)
    return u
def s15b():
    K = _pagi(.9, tanpa=('depan',)); r = RenaKasur(K); n = nadia(); air_mata(n); mh = Matahari(4.5); mh.arah(24, 35); isi((-.6, 1.2, 1.9), (.5, 2.4, .9), 6, KG, .5); isi((.9, .6, 2.0), (.6, 2.3, .8), 6, BU, .6); c = Cam(37); ts = max(.5, W('s15b', 'berhenti', .9))
    def u(t, d): q = 1 - ease((t - .15) / (ts - .1)); T = min(t, ts + .1); r.napas(1.7 - .9 * (1 - q), q); r.n.ekspresi(kedip=1, sedih=.15); r.n.rambut(0, 0); _rapatkan(n, r, 0 * t); g = ease((t - ts) / .5); n.putar('spine_03', -8 * g); n.kepala(x=6 - 4 * g, z=-16 * g); lirik(n, -.0010 * g, -.0005); n.ekspresi(kaget=.2 + .55 * g, takut=.4 + .3 * g, sedih=.4, kedip=kd(t) if g < .1 else 0); n.rambut(0, 0); kam(c, t, d, (-.35, .52, 1.52), (.62, 2.28, .84), (.05, .12, -.02), .002)
    return u
# ---------- s16-s17 bangun
def _panggil(sh, lens, ax, ay, t0):
    K = _pagi(.9, tanpa=()); r = RenaKasur(K); n = nadia(); air_mata(n); mh = Matahari(4.0); mh.arah(24, 35); isi((1.25, 2.3, 1.5), (.45, 2.6, 1.0), 6.5, KG, .4); isi((1.1, 1.4, 1.6), (.45, 2.6, 1.0), 6.0, BU, .5); c = Cam(lens)
    def u(t, d): T = t + t0; r.napas(0, 0); r.n.ekspresi(kedip=1); _rapatkan(n, r, 0); g = .5 - .5 * cos(T * 4.4); n.putar('spine_03', 3 * g); upd(); rk = r.n; rk.kepala(z=3 * sin(T * 4.4)); rk.rambut(0, 0); n.kepala(x=-26, z=-8 + 1.2 * sin(T * 11)); lirik(n, 0, -.0006); ucap_tokoh(n, NAD, sh, t, sedih=.95, takut=.25); n.rambut(T, 0); h = kepala_(n, 0); x, z = shake(T, .004); e = 1 - .06 * ease(t / d); c.at((min(1.40, h.x + ax * e) + x, h.y + ay * e, h.z - .10 + z), (h.x + .03, h.y, h.z - .10))
    return u
def s16a(): return _panggil('s16a', 48, .88, -.42, 0)
def s16b(): return _panggil('s16b', 54, .90, -.16, 3)
def s17a():
    K = _pagi(1.1, tanpa=('depan',)); r = RenaKasur(K); n = nadia(); air_mata(n); mh = Matahari(5); mh.arah(28, 34); isi((-.3, 1.4, 1.8), (.8, 2.5, .8), 9, KG, .5); isi((.6, .8, 2.0), (.8, 2.4, .8), 6, BU, .6); c = Cam(44); tb = max(.35, W('s17a', 'batuk', .6))
    def u(t, d):
        T = t - tb; q = ease((T + .10) / .22); b = (math.exp(-max(0, T) * 2.2) * abs(sin(max(0, T) * 9))) * (T > 0); w = ease((T - .9) / .6); rk = r.n; r.baring(0); rk.putar('spine_03', 5 * q + 5 * b); rk.putar('neck_01', 10 * q + 6 * b); upd(); y, x = r.cp[1], r.cp[0]; v = r.V0; i = np.argmin((v[:, 0] - x - .02) ** 2 + (v[:, 1] - y) ** 2); zt = float(v[i][2]); tgn(rk, 'r', Vector((x - .30, y + .28, zt - .10)).lerp(Vector((x - .09, y + .085, zt + .035)), w), (.75, -.55, .05), (.1, -.1, -1), siku=(-.9, .2, -.1)); rk.jari('r', 10, 8); rk.kepala(x=8 * q + 10 * b, z=-10 * w); rk.ekspresi(kedip=1 - q + .6 * b, kaget=.5 * q * (1 - w), teriak=.55 * b + .25 * q * (1 - w), sedih=.35 * w); r.napas(t * 2.2, q); rk.rambut(t, 0)
        siap(n, t * .4, -.22, 2.42, pi / 2 + .1); n.putar('spine_01', 10); n.putar('spine_02', 8); upd(); [(tgn(n, kk, titik(n, 'spine_03', False) + arah(n, (g * .09, -.20, .06)), (-g * .4, -.1, .9), (0, .9, .2)), n.jari(kk, 26, 20)) for kk, g in (('l', 1), ('r', -1))]; n.kepala(x=12); n.ekspresi(kaget=.7 * q * (1 - w), sedih=.5, senyum=.45 * w, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-.12, 1.86, 1.58), (.78, 2.58, .74), (.05, .08, -.02), .004)
    return u
def s17b():
    K = Kamar('rena', hari='siang', tanpa=('depan',), buka=70, isian=1.0); langit_pagi(1.6, (.80, .66, .46)); sembunyi_luar(); r = RenaKasur(K, hamil=False); m = marni_luka(); b = Bayi(); n = nadia(); mh = Matahari(6); mh.arah(22, 34); light('AREA', (-.62, 3.0, 1.9), 40, PAGI, .9, target=(0, 1.6, .8), gl=False); isi((-.9, .1, 1.9), (-.1, 1.8, 1.2), 22, PG, .7); c = Cam(29)
    def u(t, d): r.napas(t, .6); r.n.kepala(z=34, x=-4); r.n.ekspresi(senyum=.55, kedip=max(.3, kd(t))); r.n.rambut(t, 0); siap(m, t * .5, .0, 1.62, .55 + .05 * sin(t)); gendong(m, b, t); m.kepala(x=16, z=20); lirik(m, 0, -.0005); m.ekspresi(senyum=.55, sedih=.15, kedip=kd(t)); m.rambut(t, 0); siap(n, t * .5, -.66, 2.35, .95); n.kepala(x=10, z=10); n.ekspresi(senyum=.6, kedip=kd(t, 1)); n.rambut(t, 0); kam(c, t, d, (-.30, -.82, 1.56), (.18, 2.1, 1.00), (.04, .28, 0), .003)
    return u
# ---------- s18 sebulan kemudian
def teko(p):
    """Teko seng kecil bercerat; asal = alas."""
    e = empty('teko', p); K = Rakit(e); m = bahan('besi', (.30, .31, .30), metal=.5); K.b(m, [(0, 0), (.062, 0), (.072, .012), (.070, .070), (.052, .105), (.040, .112), (0, .114)], n=36); K.b(m, [(0, .112), (.038, .113), (.030, .124), (.008, .130), (.010, .142), (0, .144)], n=28); K.p(m, [(-.064, 0, .030), (-.100, 0, .058), (-.122, 0, .104)], .013, .008, 12); K.p(m, [(.060, 0, .096), (.098, 0, .098), (.108, 0, .060), (.072, 0, .026)], .0070, n=10); K.jadi('teko'); [o.__setitem__('tempel', 1) for o in e.children]; return e
def s18a():
    S = Rumah('siang', tanpa=('depan',), kosong=0, penuh=2, isian=1.15); m = marni_luka(.38); C = Vector((*S.mj.di(-.22, .02)[:2], S.mj.atas)); gl = P.gelas(*C, gaya='bening', isi='teh'); P.gelas(*S.mj.di(.22, .10)[:2], S.mj.atas, gaya='bening', isi='teh'); tk = teko((0, 0, 0)); al = tube([(0, 0, 0), (0, 0, 1)], .0035, mat('teh_t', (.30, .13, .03), .05, coat=1), None, 8); al['tempel'] = 1; isi((-.6, .7, 1.8), (-.2, 2.3, 1.2), 5, PG, .6); c = Cam(43); S.minyak.location.z = -5
    def u(t, d):
        S.api(t); siap(m, t * .5, .02, 2.40, .10); m.putar('spine_02', 8); upd(); q = ease((t - .3) / .5) * (1 - ease((t - 2.2) / .5)); an = math.radians(46 * q); R = Matrix.Rotation(-an, 3, 'Y'); mu = C + Vector((.004, 0, .215)); o = mu - R @ Vector((-.122, 0, .104)) + Vector((.05, 0, .03)) * (1 - q); tk.location = o; tk.rotation_euler = (0, -an, 0); g = o + R @ Vector((.108, 0, .078)); tgn(m, 'l', g + Vector((.030, .070, .012)), (-.35, -.9, -.1), (-.9, .3, 0), siku=(.9, .3, -.4)); m.jari('l', 58, 36); tgn(m, 'r', C + Vector((-.10, .17, .05)), (.75, -.6, 0), (.5, .5, -.3), siku=(-.9, .3, -.4)); m.jari('r', 24, 18); al.hide_render = bool(q < .75); al.location = (mu.x - .004, mu.y, C.z + .05); al.scale = (1, 1, mu.z - C.z - .055)
        m.kepala(x=10 - 12 * ease((t - 2.1) / .5), z=-6 + 16 * ease((t - 2.1) / .5)); lirik(m, 0, -.0004); m.ekspresi(senyum=.45, kedip=kd(t)); m.rambut(t, 0); kam(c, t, d, (-.36, .84, 1.46), (-.06, 2.3, 1.13), (.03, .07, 0), .003)
    return u
def s18b():
    S = Rumah('siang', tanpa=('depan',), kosong=0, penuh=2, isian=1.15); r = rena(hamil=False, jurai=False); lepas_rambut(r); m = marni_luka(.38); P.gelas(*S.mj.di(-.34, .0)[:2], S.mj.atas, gaya='bening', isi='teh'); teko((*S.mj.di(.10, .10)[:2], S.mj.atas)); isi((-.4, .5, 1.9), (-.8, 1.75, 1.1), 1.5, PG, .6); c = Cam(33); S.minyak.location.z = -5
    def u(t, d): S.api(t); PO.duduk_tepi(r, 'sitting-idle', t * .6, -.98, 1.75, S.k1.atas if hasattr(S.k1, 'atas') else .45, pi / 2, tepi=.21); g = abs(sin(t * 7)) * (.6 + .4 * sin(t * 2)); r.putar('spine_02', -2 - 3 * g); upd(); tgn(r, 'l', titik(r, 'spine_03', False) + arah(r, (-.02, -.20, .02)), (-.1, -.8, .6), (-.6, .2, 0), siku=(.5, .8, -.5)); tgn(r, 'r', titik(r, 'thigh_r', False) + arah(r, (.02, -.20, .09)), arah(r, (.3, -.9, 0)), (0, 0, -1)); r.kepala(x=-8 - 3 * g, z=-38 + 5 * sin(t * 2), y=5); r.ekspresi(senyum=.7, tertawa=.12 + .28 * g, kedip=max(.15 + .3 * g, kd(t))); r.rambut(t, .1); siap(m, t * .5, -.42, 2.66, -.35); m.kepala(x=6, z=-14); m.ekspresi(senyum=.5, kedip=kd(t, 1)); m.rambut(t, 0); kam(c, t, d, (.06, .02, 1.34), (-.80, 1.78, 1.00), (-.03, .07, 0), .003)
    return u
# ---------- s19-s22 garis di leher bayi
BX, BY = .84, 2.34
def _bayi_set(lens, tanpa=(), syal=False, garis=True, **k):
    K = Kamar('rena', hari='siang', tanpa=tanpa, isian=.85, bulan=.8, **k); b = BayiB(BX, BY, K.ks.atas + .010, garis); syal and syal_hampar(BX, BY - .135, K.ks.atas + .010); return K, b, Cam(lens)
def _buka_bedong(n, b, t, qa, qb):
    siap(n, t * .3, .18, BY - .14, pi / 2); [n.putar(a, v) for a, v in (('spine_01', 26), ('spine_02', 22), ('spine_03', 10))]; upd(); b.buka(qa, qb)
    for k, i, q, sk in (('r', 0, qa, -.8), ('l', 1, qb, .8)):
        p = b.ujung(i, q); p = p.lerp(Vector((BX - .10, BY - .26, b.z + .30)), ease((q - .22) / .35)) if i == 0 else p; F = Vector((.86, .22 * (1 if k == 'r' else -1), -.45)).normalized(); tgn(n, k, p - F * .105 + UP * .035 + Vector((0, -.05 if k == 'r' else .05, 0)), F, (.4, 0, -.9), siku=(-.3, sk, .3)); n.jari(k, 26, 22)
def s19a():
    K, b, c = _bayi_set(40, ('depan', 'plafon')); n = nadia(); isi((.2, 1.4, 2.2), (BX, BY, .5), 7, PG, .7)
    def u(t, d): b.tidur(t); _buka_bedong(n, b, t, .05 * ease(t), .0); n.kepala(x=10); n.ekspresi(senyum=.5); n.rambut(t, 0); kam(c, t, d, (1.12, 1.66, 1.86), (.84, 2.27, .55), (.02, .04, -.06), .003)
    return u
def s19b():
    K, b, c = _bayi_set(47, ('depan', 'plafon'), garis=False); n = nadia(); isi((.2, 1.4, 2.2), (BX, BY, .5), 7, PG, .7)
    def u(t, d): b.tidur(t + 2); _buka_bedong(n, b, t, ease((t - .1) / .9), ease((t - .8) / .9)); n.rambut(t, 0); kam(c, t, d, (1.10, 1.70, 1.74), (.85, 2.28, .57), (.02, .03, -.06), .003)
    return u
def s20a():
    K, b, c = _bayi_set(54, ()); n = nadia(); isi((1.2, 2.5, 1.6), (.2, 2.2, 1.1), 4.6, PG, .5); isi((1.2, 1.5, 1.5), (.2, 2.2, 1.1), 3.0, BU, .5)
    def u(t, d): b.tidur(t); siap(n, t * .3, .10, BY - .14, pi / 2); q = ease((t - .1) / .5); [n.putar(a, v) for a, v in (('spine_01', 18), ('spine_02', 14), ('spine_03', 6))]; upd(); [(tgn(n, kk, Vector((BX - .25, BY - .12 + g * .13, .68)), (.8, 0, -.5), (.3, 0, -.9), siku=(-.3, g * .8, .2)), n.jari(kk, 20, 16)) for kk, g in (('l', 1), ('r', -1))]; w = ease((t - 2.2) / .6); n.kepala(x=4 - 8 * w, z=-8 + 2 * w); lirik(n, -.0003, -.0007 * (1 - .4 * w)); ucap_tokoh(n, NAD, 's20a', t, takut=.30 + .25 * w, kaget=.25 + .2 * w, sedih=.2); n.rambut(t, 0); h = kepala_(n, 0); x, z = shake(t, .003); e = 1 - .10 * ease(t / d); c.at((h.x + .86 * e + x, h.y - .50 * e, h.z + .0 + z), (h.x + .01, h.y, h.z - .09))
    return u
def s21a():
    K = Kamar('rena', hari='siang', tanpa=('kiri', 'depan'), isian=.9, bulan=.8, pintu=86); m = marni_luka(.38); isi((.3, .5, 1.8), (1.3, .7, 1.4), 8, PG, .5); isi((.4, 1.6, 1.7), (1.3, .7, 1.4), 5, BU, .5); c = Cam(46)
    def u(t, d): siap(m, t * .4, 1.34, .70, -pi / 2 + .05); q = ease((t - .35) / .7); m.kepala(x=4, z=-26 + 4 * q); lirik(m, -.0006, -.0003); m.ekspresi(senyum=.8 * (1 - q), sedih=.55 * q, kaget=.15 * q, kedip=kd(t)); upd(); [(tgn(m, k, titik(m, 'spine_01', False) + arah(m, (g * .05, -.19, .04)), (-g * .85, -.2, -.2), (0, .8, -.3) if 0 else arah(m, (0, 1, -.3)), siku=arah(m, (g * .8, .1, -.6))), m.jari(k, 26, 20)) for k, g in (('l', 1), ('r', -1))]; m.rambut(t, 0); kam(c, t, d, (-.02, .96, 1.44), (1.28, .72, 1.24), (.08, -.02, 0), .003)
    return u
def s21b():
    S = Rumah('siang', tanpa=('depan',), kosong=0, penuh=2, isian=1.0); m = marni_luka(.38); G = Vector((-.70, 4.165, 1.52)) if 0 else Vector((1.16, 4.17, 1.50)); w_ = (.115, .058, .026); ms = mat('syal_marni', w_, .95, color2=tuple(q * .5 for q in w_), nscale=60, stretch=(1, 1, 5), bump=.9, bscale=170); k = Kain(w_, 'gantung', 50, 12, .008); k.o.data.materials[0] = ms; k.o['tempel'] = 1; tube([(G.x, 4.20, G.z), (G.x, 4.12, G.z + .004), (G.x, 4.11, G.z + .025)], .006, bahan('besi', (.14, .12, .10), metal=.5), None, 8); isi((1.5, 3.0, 1.9), (G.x, 4.1, 1.35), 5, PG, .4); isi((.9, 2.9, 1.8), (G.x, 4.1, 1.35), 3, BU, .4); c = Cam(46); S.minyak.location.z = -5
    def u(t, d):
        S.api(t); siap(m, t * .4, G.x - .40, 3.62, pi - .50); q = ease((t - .15) / .45); w = ease((t - .85) / .9); p = Vector((G.x + .015, 4.085, G.z - .01)) + Vector((-.06 * w, -.20 * w, .05 * sin(pi * min(1, w * 1.5)) - .22 * w)); h = p + Vector((-.16, -.20, -.14)) * (1 - q); tgn(m, 'r', h + Vector((-.030, -.105, -.010)), (.15, .95, .15), (.6, .1, -.7), siku=(-.5, -.4, -.8)); m.jari('r', 18 + 36 * ease((t - .5) / .3), 26); z = p.z; s_ = .02 * sin(t * 3) * w; k.set([(p.x - .055 + s_, p.y + .012, z - .52), (p.x - .050, p.y + .010, z - .25), (p.x - .030, p.y + .006, z - .05), (p.x, p.y, z + .012), (p.x + .030, p.y - .006, z - .05), (p.x + .055, p.y - .010, z - .22), (p.x + .062 + s_, p.y - .012, z - .40)], (1, .15, 0) if 0 else (.35, 1, 0), .085, 1, rapat=([0, .5, 1], [1, .7, 1])); m.kepala(x=-4, z=-14); m.ekspresi(sedih=.6, kedip=kd(t)); m.rambut(t, 0); kam(c, t, d, (1.44, 2.86, 1.56), (G.x - .08, 4.0, 1.34), (-.04, .05, 0), .003)
    return u
def s22a():
    K, b, c = _bayi_set(50, ()); m = marni_luka(.38); n = nadia(); am = air_mata(m); isi((1.1, 2.7, 1.6), (-.1, 2.0, 1.4), 7.5, PG, .5); isi((1.0, 1.4, 1.6), (-.1, 2.0, 1.4), 4, BU, .5); w_ = (.115, .058, .026); k = Kain(w_, 'pegang_s', 40, 12, .008); k.o.data.materials[0] = mat('syal_marni', w_, .95, color2=tuple(q * .5 for q in w_), nscale=60, stretch=(1, 1, 5), bump=.9, bscale=170); k.o['tempel'] = 1
    def u(t, d): b.tidur(t); siap(m, t * .4, -.12, 1.96, pi / 2 - .35); upd(); s_ = titik(m, 'spine_03', False); f, l = arah(m, (0, -1, 0)), arah(m, (1, 0, 0)); p = s_ + f * .25 - UP * .0; [(tgn(m, kk, p + l * g * .10 - f * .07 - UP * .035, f * .75 - l * g * .35 + UP * .25, UP * .9 - l * g * .2, siku=l * g * .8 - UP * .7), m.jari(kk, 30, 22)) for kk, g in (('l', 1), ('r', -1))]; k.set([p + l * .17 - UP * .24 + f * .01, p + l * .15 - UP * .05 + f * .02, p + l * .09 + UP * .025, p + UP * .018 + f * .01, p - l * .09 + UP * .025, p - l * .15 - UP * .05 + f * .02, p - l * .17 - UP * .22 + f * .01], tuple(f + UP * .2), .085, 1, rapat=([0, 1], [1, 1])); m.kepala(x=4, z=-26); lirik(m, -.0010, 0); ucap_tokoh(m, MT, 's22a', t, sedih=.8); m.rambut(t, 0); siap(n, t * .4, .18, 1.05, pi - .25); n.rambut(t, 0); kam(c, t, d, (.86, .92, 1.52), (-.08, 1.94, 1.24), (-.05, .05, 0), .003)
    return u
def s22b():
    K, b, c = _bayi_set(50, ('depan', 'plafon'), syal=True); isi((.3, 1.7, 2.0), (BX, BY, .5), 4.5, PG, .6); isi((1.2, 1.8, 1.9), (BX, BY, .5), 2.5, BU, .5)
    def u(t, d): b.buka(1, 1); q = .5 - .5 * cos(t * 2 * pi / 2.4); b.n.r.location.z += 0; b.tidur(t); b.n.kepala(z=8 - 4 * ease(t / d), x=-7); b.n.rambut(t, 0); e = ease(t / d); x, z = shake(t, .002); c.at((BX - .06 + x, BY - .44 + .16 * e, 1.66 - .34 * e + z), (BX, BY - .01 + .0 * e, .58))
    return u
# ---------- sampul
def s90c():
    K = _pagi(1.0, tanpa=('depan',)); n = nadia(); air_mata(n); k = Kepala(); mh = Matahari(6.0); mh.arah(6, 38); light('AREA', (-.62, 3.4, 1.9), 34, PAGI, .9, target=(-.35, 1.9, .9), gl=False); isi((-.9, .5, 1.3), (-.35, 1.8, .9), 18, KG, .5); isi((.5, .5, 1.5), (-.35, 1.8, .9), 12, BH, .5); c = Cam(40)
    def u(t, d): sikap(n, 'berlutut', 0, di=(-.40, 1.92), rz=.08); n.putar('spine_02', 6); _peluk_kepala(n, k, 0, sedih=.5, kedip=.7); n.kepala(x=16, z=10); n.ekspresi(sedih=.8, takut=.2, kedip=.25); n.rambut(0, 0); c.at((-.24, .05, 1.18), (-.42, 1.95, 1.13))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
