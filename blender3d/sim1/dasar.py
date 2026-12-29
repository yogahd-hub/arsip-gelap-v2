"""Syal Ibu Mertua: set dasar semua part.
Tokoh (sim1/tokoh.blend, jangan dibuat ulang): nadia(), rena(), marni(syal=True), tetangga(), bayi().
Kuyang(muka=False) = kepala Rena yang terbang: di(t, p, rz, tunduk, laju) lalu rambut(t). muka=False: wajah tertutup rambut (Part 1-2). Untaian = satu kelas untuk semua shot.
Badan(K) = badan Rena tanpa kepala di kasur, berselimut; napas(t).
Rumah(hari) (A: dapur x -2.2..2.2, y 0..4.2; lorong x -.85..85, y 4.2..9; pintu Rena di ujung, pintu Nadia kiri y 5.6, pintu Bu Marni kanan y 7.1), Kamar(siapa) (B), Halaman(hari) (C).
Marni: n.syal.longgar(q) melonggarkan syal; bekas(n) = bekas luka lama melingkar."""
import os, sys, math, random, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DS_ = os.path.join(B, 'sim1')
def _muat(nama, set_, berkas='scenes'):
    if nama not in sys.modules: sp = importlib.util.spec_from_file_location(nama, f'{B}/{set_}/{berkas}.py'); m_ = importlib.util.module_from_spec(sp); sys.modules[nama] = m_; sp.loader.exec_module(m_)
    return sys.modules[nama]
JB = _muat('dasar_jbn', 'jbn1', 'dasar')
from dasar_jbn import _sela, _Nd, Kain, batik, rz_, _nm
from jd1_dasar import ucap, ucap_tokoh, lirik, muka, arah, kd, yaw, titik, muat, KN, BR, BU, PG, UP, upd, rencana, kepala_, tgn, siap, balok_, Selimut_, gbr_mat
import jd1_dasar as JD
import kit, bpy, numpy as np; from kit import *; from alat import *; from mathutils import Vector, Matrix, Quaternion
import perabot as P, properti as PR, tempat as TP, ruang as P_R, pose as PO, hantu as HT; from orang import orang as _orang; from pose import sikap, tatap, wajah, gerak, jalan, lepas
from hantu import pasang, cekung, noda, _bobot, sembunyi, topeng_kulit, tanpa_rambut, poni; from perabot import bahan, Rakit; from ruang import suasana
pi, sin, cos = math.pi, math.sin, math.cos; KG = (1, .72, .40); BH = (.36, .66, .74)
def W(s, k, d=1.0): return JD.W(s, k.lower().replace('-', ''), d)
def isi(p, tgt, k, w=BR, sz=.7): return JD.isi(p, tgt, k * (.62 if w is PG else .85), w, sz)
def kam(c, t, d, a, tj, dorong=(0, 0, 0), g=.004): x, y = shake(t, g); e = ease(t / d); c.at((a[0] + x + dorong[0] * e, a[1] + dorong[1] * e, a[2] + y + dorong[2] * e), tj)
def dekat(c, t, d, n, ax, ay, dz=0, maju=0, tz=-.06, g=.003, tx=0):
    """Kamera ikut kepala n: (ax, ay) = letak kamera dari kepala."""
    h = kepala_(n, 0); x, z = shake(t, g); e = 1 - maju * ease(t / d); c.at((h.x + ax * e + x, h.y + ay * e, h.z + dz + z), (h.x + tx, h.y, h.z + tz))
def V3(o): v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); return v.reshape(-1, 3)
def tulis(o, v): o.data.vertices.foreach_set('co', np.asarray(v, np.float32).ravel()); o.data.update()
# ---------- tokoh
def orang(nama, loc=(0, 0, 0), rz=0, **k): return _nm(_orang(nama, loc, rz, berkas=DS_, **k))
def nadia(loc=(0, 0, 0), rz=0, **k): return orang('nadia', loc, rz, **k)
def _hamil(n, kuat=.175):
    """Perut hamil besar: menggembungkan daster (dan kulit) di depan."""
    s = n.S / .936; c = np.array([0, -.085, 1.02]) * [1, 1, s]
    for k in ('baju', 'bawahan'):
        if k not in n.o: continue
        v = V3(n.o[k]); d = v - c; r = np.sqrt((d[:, 0] / .150) ** 2 + (d[:, 2] / .165) ** 2); w = np.where(r < 1.9, np.cos(np.clip(r / 1.9, 0, 1) * pi / 2) ** 1.5, 0) * np.clip((-v[:, 1] + .015) / .06, 0, 1); lk = v[:, 0] * w * .22; v[:, 1] -= w * kuat * s; v[:, 0] += lk; bw = np.clip((c[2] - .10 - v[:, 2]) / .5, 0, 1) * (v[:, 2] < c[2] - .10); tulis(n.o[k], v)
    v = V3(n.o['bawahan']) if 'bawahan' in n.o else None
def _bunga(o, warna, uk=.075):
    """Motif bunga kecil di daster."""
    def f(q, v): X = q.xyz(v); a = q.m('MULTIPLY', q.m('ARCTAN2', X[0], q.m('MULTIPLY', X[1], -1)), .20); d = lambda x, o_: q.m('SUBTRACT', q.m('FRACT', q.m('ADD', q.m('MULTIPLY', x, 1 / uk), o_)), .5); r = lambda oa, ob: q.m('LESS_THAN', q.m('ADD', q.m('POWER', d(a, oa), 2), q.m('POWER', d(X[2], ob), 2)), .017); return q.m('MULTIPLY', q.m('MAXIMUM', r(0, 0), r(.5, .5)), .75)
    _sela(o, warna, f)
def juraian(n, N=1500, sisi=(-1, 1), pj=.56):
    """Rambut yang jatuh ke depan bahu dan menutupi leher, ikut kepala."""
    H = n.m; g = np.random.default_rng(8); K = 18; hS = H['hS']; vb = V3(n.o['baju']); zs = np.linspace(vb[:, 2].min(), vb[:, 2].max(), 40); dp = np.array([vb[(abs(vb[:, 2] - z) < .03) & (abs(vb[:, 0]) < .11)][:, 1].min(initial=0) for z in zs]); P_ = []
    for q in sisi:
        a = g.uniform(0, 1, N); x0 = q * H['a'] * (1.00 + .22 * g.uniform(0, 1, N)); y0 = H['cy'] - H['b'] * (-.15 + .40 * a); z0 = H['ez'] - .012 * hS - g.uniform(0, .030, N); x1 = q * (-.006 + .125 * g.uniform(0, 1, N) ** 1.25); L = pj * g.uniform(.55, 1.05, N) * hS; u = np.linspace(0, 1, K)[None]; z = z0[:, None] - u * L[:, None]; k = np.clip((H['ez'] - z) / (H['ez'] - H['leh'] + .02), 0, 1); k = k * k * (3 - 2 * k); x = x0[:, None] * (1 - k) + x1[:, None] * k + q * .030 * np.clip((H['leh'] - z) / .2, 0, 1); yl = H['leher'][2] - H['leher'][1] - .012; yd = np.interp(z, zs, dp) - .014; y = y0[:, None] * (1 - k) + np.where(z < H['leh'], np.minimum(yd, yl), yl) * k - .006 * a[:, None]; P_.append(np.stack([x + g.normal(0, .0015, (N, 1)), y + g.normal(0, .003, (N, 1)), z], -1))
    P_ = np.concatenate(P_); hc = bpy.data.hair_curves.new('jurai'); hc.add_curves([K] * len(P_)); o = link(bpy.data.objects.new(n.n + '.helai_jurai', hc), None, n.hr[0]['ob'].data.materials[0]); hc.attributes['position'].data.foreach_set('vector', P_.astype(np.float32).ravel()); r = np.tile(np.linspace(1, .45, K) * .00095, len(P_)); (hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT')).data.foreach_set('value', r.astype(np.float32)); o['tempel'] = 1; n.jurai = o; X = P_.reshape(-1, 3); w = np.clip((H['leh'] + .035 - X[:, 2]) / .10, 0, 1)[:, None]; w = w * w * (3 - 2 * w); asli = n.rambut
    def tr(b): pb = n.r.pose.bones[b]; T = np.array(pb.matrix @ pb.bone.matrix_local.inverted()); return X @ T[:3, :3].T + T[:3, 3]
    def f(t=0, angin=.3): asli(t, angin); V = tr('head') * (1 - w) + tr('spine_03') * w; o.data.attributes['position'].data.foreach_set('vector', V.astype(np.float32).ravel()); o.data.update_tag()
    o.parent = n.r; n.rambut = f; f() if 0 else None; return o
def rena(loc=(0, 0, 0), rz=0, hamil=True, jurai=True, **k):
    n = orang('rena', loc, rz, **k); hamil and _hamil(n); [_bunga(n.o[q], (.40, .43, .44)) for q in ('baju', 'bawahan') if q in n.o]; jurai and juraian(n); return n
def tetangga(loc=(0, 0, 0), rz=0, **k): n = orang('tetangga', loc, rz, **k); [_bunga(n.o[q], (.30, .30, .12), .09) for q in ('baju', 'bawahan') if q in n.o]; return n
def kerut(n, kuat=.62):
    """Kerutan wajah tua: dahi, sudut mata, kantung mata, lipatan pipi dan mulut."""
    H = n.m; s = H['hS']; ez, mz, cy = H['ez'], H['mz'], H['cy']
    def f(q, v):
        X = q.xyz(v); x = q.m('ABSOLUTE', X[0]); z = X[2]; dep = q.m('LESS_THAN', X[1], cy + .02); m = q.m; F = []
        def garis(dz, w, batas): F.append(m('MULTIPLY', m('SUBTRACT', 1, m('SMOOTH_MIN', m('DIVIDE', m('ABSOLUTE', dz), w), 1, .3)), batas))
        for i, (h, lb) in enumerate(((.040, .040), (.050, .046), (.060, .040))): zz = m('SUBTRACT', z, m('ADD', ez + h * s, m('MULTIPLY', m('SINE', m('ADD', m('MULTIPLY', X[0], 95), i * 1.7)), .0016))); garis(zz, .0019, m('LESS_THAN', x, lb * s))
        for i, a in enumerate((-.55, -.15, .30, .70)): dx = m('SUBTRACT', x, .043 * s); garis(m('SUBTRACT', m('SUBTRACT', z, ez - .002), m('MULTIPLY', dx, a)), .0015, q.antara(x, .0455 * s, .062 * s))
        for r, w in ((.0165, .0017), (.0215, .0015)): d = m('SQRT', m('ADD', m('POWER', m('SUBTRACT', x, .031 * s), 2), m('POWER', m('MULTIPLY', m('SUBTRACT', z, ez), 1.25), 2))); garis(m('SUBTRACT', d, r * s), w, m('MULTIPLY', m('LESS_THAN', z, ez - .006 * s), q.antara(x, .014 * s, .046 * s)))
        zt = m('DIVIDE', m('SUBTRACT', ez - .034 * s, z), .046 * s); lx = m('ADD', .0165 * s, m('MULTIPLY', m('POWER', m('MAXIMUM', zt, 0), .8), .0165 * s)); garis(m('SUBTRACT', x, lx), .0022, m('MULTIPLY', m('GREATER_THAN', zt, 0), m('LESS_THAN', zt, 1.15)))
        zt = m('DIVIDE', m('SUBTRACT', mz - .002, z), .024 * s); garis(m('SUBTRACT', x, m('ADD', .0265 * s, m('MULTIPLY', zt, .003))), .0018, q.antara(zt, 0, 1))
        o = F[0]
        for k in F[1:]: o = m('MAXIMUM', o, k)
        return m('MULTIPLY', m('MULTIPLY', o, dep), kuat)
    _sela(n.o['kulit'], tuple(q * .30 for q in H['kulit']), f)
def beruban(n, bagian=.42, warna=(.40, .39, .37)):
    """Sebagian helai rambut putih, sisanya abu gelap: terlihat sebagai rambut, bukan topi."""
    for m in {h['ob'].data.materials[0] for h in n.hr}:
        nt = m.node_tree; N, L = nt.nodes, nt.links; b = next((x for x in N if x.type in ('BSDF_PRINCIPLED', 'BSDF_HAIR_PRINCIPLED')), None); i = b.inputs.get('Base Color') or b.inputs.get('Color'); src = i.links[0].from_socket if i.links else None; hi = N.new('ShaderNodeHairInfo'); lt = N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = bagian; L.new(hi.outputs['Random'], lt.inputs[0]); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(lt.outputs[0], x.inputs[0]); L.new(src, x.inputs[6]) if src else x.inputs[6].__setattr__('default_value', tuple(i.default_value)); x.inputs[7].default_value = (*warna, 1); L.new(x.outputs[2], i)
class Syal:
    """Syal rajut cokelat melilit leher tiga kali + dua ujung menjuntai di dada. longgar(q): 0 rapat .. 1 melorot sampai leher terlihat."""
    def __init__(s, n, warna=(.115, .058, .026)):
        s.n = n; H = n.m; na, nb, ny, _ = H['leher']; S = n.S; z0 = n.r.data.bones['neck_01'].head_local.z; zt = H['mz'] - .052 * H['hS']; m = mat('syal_' + n.n, warna, .95, color2=tuple(q * .5 for q in warna), nscale=60, stretch=(1, 1, 5), bump=.9, bscale=170); s.e = empty('syal'); s.c = Vector((0, ny, z0)); L = []; NU, NV = 72, 14
        for i, (z, r, h, mr, ph) in enumerate(((z0 - .008, 1.62, .034, .16, .3), (z0 + .022, 1.52, .032, -.13, 2.2), (min(zt, z0 + .052), 1.40, .028, .10, 4.0))):
            V = []
            for a in np.linspace(0, 2 * pi, NU, endpoint=False):
                rr = (na * r + .008 + .004 * sin(3 * a + ph)); rb = (nb * r * 1.18 + .012 + .004 * cos(2 * a + ph)); cx, cy_ = rr * cos(a), ny + .004 + rb * sin(a); zz = z + mr * .10 * sin(a + ph) - .016 * max(0, -sin(a)) * (i == 0)
                for b in np.linspace(0, 2 * pi, NV, endpoint=False): k = 1 + .10 * sin(b * 3 + a * 5 + ph); V.append((cx + .015 * k * cos(b) * cos(a), cy_ + .015 * k * cos(b) * sin(a), zz + h * .62 * k * sin(b)))
            o = mesh('lilit_s', V, [(i_ * NV + j, ((i_ + 1) % NU) * NV + j, ((i_ + 1) % NU) * NV + (j + 1) % NV, i_ * NV + (j + 1) % NV) for i_ in range(NU) for j in range(NV)], m, s.e); o['tempel'] = 1; L.append(o)
        vb = V3(n.o['baju']); dp = lambda z, x: vb[(abs(vb[:, 2] - z) < .025) & (abs(vb[:, 0] - x) < .04)][:, 1].min(initial=ny - nb * 1.6); s.u = []
        for x0, x1, pj, sd in ((.034, .052, .25, 1), (.006, .000, .19, 2)):
            k = Kain(warna, f'ujung_{n.n}_{sd}', 26, 9, .006); k.o.data.materials[0] = m; zs = np.linspace(z0 + .012, z0 - pj * S, 6); T_ = [(x0 + (x1 - x0) * j / 5, min(dp(z, x0 + (x1 - x0) * j / 5), ny - nb * 1.55) - .020 - .003 * (sd == 1), z) for j, z in enumerate(zs)]; k.set(T_, (1, 0, 0), .070, sd, rapat=([0, .15, 1], [.75, .9, 1.05])); k.o.parent = s.e; s.u.append(k.o)
        ball((.030, ny - nb * 1.55 - .024, z0 + .008), (.026, .018, .022), m, s.e, 3); s.q = 0; n.nempel.append(('neck_01', s.e)); s.e['tempel'] = 1; s.asli = [(o, V3(o).copy()) for o in L]; upd(); tempel(n, 'neck_01', s.e)
    def longgar(s, q, tarik=(0, 0, 0)):
        for i, (o, v) in enumerate(s.asli): w = v.copy(); k = 1 + q * (.30 + .10 * i); w[:, 0] = v[:, 0] * k; w[:, 1] = s.c.y + (v[:, 1] - s.c.y) * k - .012 * q; w[:, 2] = v[:, 2] - q * (.040 + .026 * i) - .02 * q * np.clip(-(v[:, 1] - s.c.y) / .06, 0, 1); f = np.clip(v[:, 0] / .08, 0, 1)[:, None]; w += np.array(tarik) * f; tulis(o, w)
def bekas(n, kuat=1.0):
    """Bekas luka lama yang kering: garis kemerahan melingkar di leher, tidak rata, tanpa darah."""
    H = n.m; z0 = n.r.data.bones['neck_01'].head_local.z + .050 * n.S
    def f(q, v):
        X = q.xyz(v); N, L = q.nt.nodes, q.nt.links; nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 38; L.new(v, nz.inputs['Vector']); d = q.m('SUBTRACT', X[2], q.m('ADD', z0, q.m('ADD', q.m('MULTIPLY', q.m('SUBTRACT', nz.outputs[0], .5), .016), q.m('MULTIPLY', X[1], .20)))); g = q.m('SUBTRACT', 1, q.m('MINIMUM', q.m('DIVIDE', q.m('ABSOLUTE', d), .0115), 1)); return q.m('MULTIPLY', q.m('MULTIPLY', q.m('POWER', g, .55), q.m('LESS_THAN', q.m('ABSOLUTE', X[0]), .10)), kuat)
    _sela(n.o['kulit'], (.30, .030, .024), f)
def marni(loc=(0, 0, 0), rz=0, syal=True, **k):
    n = orang('marni', loc, rz, **k); H = n.m; beruban(n); kerut(n); e = empty('sanggul'); m = mat('sanggul_m', (.085, .083, .080), .5, color2=(.34, .33, .31), nscale=80, stretch=(1, 9, 1), bump=.7, bscale=130); y, z = H['cy'] + H['b'] * .98, H['ez'] - .002; ball((0, y + .014, z), (.034, .026, .030), m, e, 4); [torus(.024 - .007 * i, .0085, m, e, (0, y + .026 + .008 * i, z), 'Y', 28, 9) for i in range(2)]; tube([(-.045, y + .018, z + .004), (.045, y + .024, z + .010)], .0022, mat('tusuk', (.12, .06, .03), .4), e, 8); DSk(n, e); batik(n.o['bawahan'], (.17, .105, .060), .070); n.syal = Syal(n) if syal else None; return n
def DSk(n, e): e['tempel'] = 1; [c.__setitem__('tempel', 1) for c in e.children]; pasang(n, 'head', e)
class Bayi:
    """Bayi dibedong kain; kepala dari tokoh 'bayi'. di(p, arah_kepala, muka_): letak kepala."""
    def __init__(s, pucat=0):
        n = s.n = orang('bayi'); s.k = .80; n.r.scale = (s.k,) * 3; sembunyi(n, 'baju', 'celana'); topeng_kulit(n, ('head', 'neck_01'), True); sikap(n, 'berdiri', 0); pucat and _sela(n.o['kulit'], (.42, .40, .36), lambda q, v: q.m('ADD', pucat, 0.0)); H = n.m; z = H['leh']; m = mat('bedong', (.46, .42, .30), .95, color2=(.36, .33, .24), nscale=14, bump=.5, bscale=60); s.e = empty('bedong'); V = []; NU, NV = 40, 30
        for i in range(NV):
            f = i / (NV - 1); zz = z + .020 - .46 * f; rx = np.interp(f, [0, .06, .18, .5, .85, 1], [.040, .066, .092, .090, .062, .012]); ry = rx * .82
            for a in np.linspace(0, 2 * pi, NU, endpoint=False): k = 1 + .035 * sin(a * 3 + f * 16) + .02 * sin(f * 40 + a); V.append((rx * k * cos(a), H['leher'][2] + ry * k * sin(a), zz))
        mesh('bedong', V, [(i * NU + j, i * NU + (j + 1) % NU, (i + 1) * NU + (j + 1) % NU, (i + 1) * NU + j) for i in range(NV - 1) for j in range(NU)], m, s.e)['tempel'] = 1; ball((0, H['cy'] + .012, H['ez'] + .012), (H['a'] * 1.22, H['b'] * 1.16, (H['top'] - H['ez']) * 1.22), m, s.e, 4) if 0 else None; s.e.parent = n.r; s.ph = Vector((0, H['cy'], H['ez']))
    def di(s, p, kepala, muka_):
        """p = tengah kepala; kepala = arah dari kaki ke kepala; muka_ = arah wajah."""
        z = Vector(kepala).normalized(); y = -Vector(muka_); y = (y - z * y.dot(z)).normalized(); x = y.cross(z); M = Matrix((x, y, z)).transposed(); s.n.r.rotation_mode = 'QUATERNION'; s.n.r.rotation_quaternion = M.to_quaternion(); s.n.r.location = Vector(p) - M @ (s.ph * s.k); upd()
# ---------- kuyang
class Untaian:
    """Untaian gelap seperti akar basah di bawah leher. ikut(t, p, bawah, laju): p = pangkal, bawah = arah jatuh, laju = kecepatan kepala (m/dtk) sehingga untaian tertinggal."""
    def __init__(s, N=34, pj=(.30, .92), seed=5, tebal=.0105):
        g = np.random.default_rng(seed); s.N, s.K, s.M = N, 22, 8; s.L = g.uniform(*pj, N); s.L[:4] = pj[1] * g.uniform(.8, 1.0, 4); s.r = tebal * g.uniform(.45, 1.0, N); s.r[:4] = tebal * 1.7; a = g.uniform(0, 2 * pi, N); q = .034 * np.sqrt(g.uniform(0, 1, N)); s.o0 = np.stack([q * np.cos(a), q * np.sin(a)], 1); s.sb = np.stack([np.cos(a), np.sin(a)], 1) * g.uniform(.03, .16, N)[:, None]; s.ph = g.uniform(0, 6.28, (N, 3)); m = mat('untaian', (.046, .0085, .0078), .26, color2=(.018, .004, .004), nscale=12, coat=.5, bump=.5, bscale=50); F = [(n * s.K * s.M + i * s.M + j, n * s.K * s.M + i * s.M + (j + 1) % s.M, n * s.K * s.M + (i + 1) * s.M + (j + 1) % s.M, n * s.K * s.M + (i + 1) * s.M + j) for n in range(N) for i in range(s.K - 1) for j in range(s.M)]; s.o = mesh('untaian', np.zeros((N * s.K * s.M, 3)), F, m); s.o['tempel'] = 1; s.kn = g.uniform(2, 5, N)
    def ikut(s, t, p, bawah=(0, 0, -1), laju=(0, 0, 0), kuat=1.0):
        b = Vector(bawah).normalized(); x = b.cross(Vector((0, 1, 0))); x = x.normalized() if x.length > .1 else Vector((1, 0, 0)); y = b.cross(x); b, x, y = (np.array(q) for q in (b, x, y)); u = np.linspace(0, 1, s.K)[None]; L = s.L[:, None]; w = u ** 1.5; sw = lambda i, f, k: np.sin(t * f + s.ph[:, i, None] - u * k)
        ox = s.o0[:, :1] * (1 - .3 * u) + s.sb[:, :1] * w + kuat * w * (.075 * sw(0, 1.5, 3.2) + .025 * sw(2, 3.3, 7)) * L / .6; oy = s.o0[:, 1:] * (1 - .3 * u) + s.sb[:, 1:] * w + kuat * w * (.060 * sw(1, 1.25, 3.0) + .022 * sw(0, 2.9, 6)) * L / .6; C = np.array(p) + ox[..., None] * x + oy[..., None] * y + (u * L)[..., None] * b - np.array(laju) * (w * L * .55)[..., None]; C[..., 2] -= (np.linalg.norm(laju) * 0)
        d = np.gradient(C, axis=1); d /= np.linalg.norm(d, axis=2)[..., None] + 1e-9; e1 = np.cross(d, y); e1 /= np.linalg.norm(e1, axis=2)[..., None] + 1e-9; e2 = np.cross(d, e1); a = np.linspace(0, 2 * pi, s.M, endpoint=False); r = s.r[:, None] * (1 - .82 * u ** 1.4) * (1 + .22 * np.sin(u * s.kn[:, None] * 7 + s.ph[:, :1])); V = C[:, :, None] + r[..., None, None] * (np.cos(a)[None, None, :, None] * e1[:, :, None] + np.sin(a)[None, None, :, None] * e2[:, :, None]); tulis(s.o, V.reshape(-1, 3))
class Kuyang:
    """Kepala Rena yang terbang. di(t, p, rz, tunduk, miring, laju) = p pusat kepala; rambut(t, angin) terakhir."""
    def __init__(s, muka=False, gelap=0, lebat=2600, cahaya=85):
        n = s.n = orang('rena'); [setattr(o, 'hide_render', True) for k, o in n.o.items() if k in ('baju', 'bawahan')]; topeng_kulit(n, ('head', 'neck_01'), True); n.tabrak = []; s.muka = muka; H = n.m; _sela(n.o['kulit'], (.37, .36, .33), lambda q, v: q.m('ADD', .62, 0.0)); cekung(n, (.045, .030, .032), .72, 1.05); z0 = n.r.data.bones['neck_01'].head_local.z; _sela(n.o['kulit'], (.012, .005, .005), lambda q, v: q.m('MINIMUM', 1, q.m('MAXIMUM', 0, q.m('DIVIDE', q.m('SUBTRACT', z0 + .055, q.xyz(v)[2]), .045))))
        if not muka: poni(n, lebat, (.50, .74), 2); _sela(n.o['kulit'], (.004, .004, .005), lambda q, v: q.m('ADD', .985, 0.0)); sembunyi(n, 'mata', 'iris', 'pupil', 'gigi', 'bulumata')   # wajah tidak boleh terlihat sebelum Part 3 s18
        s.ut = Untaian(); e = empty('pangkal_u'); m = bpy.data.materials['untaian']; g = random.Random(2); [ball((g.uniform(-.030, .030), H['leher'][2] + g.uniform(-.022, .022), z0 + g.uniform(-.012, .022)), (.026, .022, .026), m, e, 3) for _ in range(9)]; pasang(n, 'neck_01', e); s.t = None; s.lm = [(light('AREA', (0, 0, 0), cahaya * k_, w_, .7, target=(0, 0, -.3), gl=False), Vector(o_)) for k_, w_, o_ in ((1, BU, (-1.5, .7, .9)), (.8, BH, (1.4, -.9, .2)))] if cahaya and not gelap else []
        if gelap: m = mat('siluet_k', (.004, .005, .006), 1); [o.data.materials.__setitem__(0, m) for o in [*n.o.values(), s.ut.o] if o.data.materials]
    def di(s, t, p, rz=0, tunduk=0, miring=0, laju=(0, 0, 0)):
        n = s.n; lepas(n); [setattr(b, 'rotation_quaternion', (1, 0, 0, 0)) for b in n.r.pose.bones]; n.r.pose.bones['pelvis'].location = (0, 0, 0); n.r.rotation_euler = (math.radians(-tunduk), math.radians(miring), rz); upd(); H = n.m; M = n.r.matrix_world.to_3x3(); n.r.location = Vector(p) - M @ Vector((0, H['cy'], H['ez'])); upd(); s.p = Vector(p); s.laju = Vector(laju); n.tiup = tuple(-v * .9 for v in laju); s.t = t
        for L_, o_ in s.lm: L_.location = s.p + o_; L_.rotation_euler = (Vector((0, 0, -.3)) - o_).to_track_quat('-Z', 'Y').to_euler()
    def rambut(s, t, angin=.8):
        n = s.n; n.rambut(t, angin); upd(); q = titik(n, 'neck_01', False); b = (q - s.p).normalized() * .35 - UP; s.ut.ikut(t, q + UP * .008, b, s.laju)
# ---------- badan tanpa kepala (Part 3-5)
class Badan:
    """Badan Rena tanpa kepala di kasur K.ks, berselimut sampai dada. Ujung leher halus dan tenggelam dalam gelap."""
    def __init__(s, K, tangan=True):
        n = s.n = rena(jurai=False); topeng_kulit(n, ('head',)); sembunyi(n, 'mata', 'iris', 'pupil', 'gigi', 'bulumata'); tanpa_rambut(n); H = n.m; na, nb, ny, _ = H['leher']; z = n.r.data.bones['neck_01'].head_local.z; e = empty('leher_h'); K_ = Rakit(e); ml = mat('leher_k', H['kulit'], .5, sss=.1); K_.b(ml, [(na * 1.06, -.030), (na * 1.07, .000), (na * 1.06, .025), (na * 1.03, .050), (na * .96, .066), (na * .80, .080), (na * .50, .089), (.001, .092)], (0, ny, z), 40, lonjong=nb / na * 1.05); o = K_.jadi('leher')[0]; gl = lambda q, v: q.m('MINIMUM', 1, q.m('MAXIMUM', 0, q.m('DIVIDE', q.m('SUBTRACT', q.xyz(v)[2], z + .004), .052))); _sela(o, (.0035, .0030, .0032), gl); _sela(n.o['kulit'], (.0035, .0030, .0032), gl); [q.inputs['Coat Weight'].__setattr__('default_value', 0) for x in (o, n.o['kulit']) for q in x.data.materials[0].node_tree.nodes if q.type == 'BSDF_PRINCIPLED']; pasang(n, 'neck_01', e); s.K = K; s.tg = tangan; s.baring(0); y0 = K.ks.e.location.y; x0 = K.ks.e.location.x; s.s = Selimut_([n], x0 - .52, x0 + .52, y0 - 1.0, y0 + s.batas(), K.ks.atas - .02, (.115, .040, .042), (.27, .17, .11)); v = V3(s.s.o); v[:, 2] += .040 * np.clip((y0 - .45 - v[:, 1]) / .15, 0, 1) * (np.abs(v[:, 0] - x0) < .40); tulis(s.s.o, v); s.V0 = v.copy(); p = titik(n, 'spine_01', False); s.cp = np.array([p.x, p.y - .04]); s.napas(0)
    def batas(s): return titik(s.n, 'spine_03', False).y - s.K.ks.e.location.y + .10
    def baring(s, t):
        n = s.n; sikap(n, 'tidur', 0, kasur=s.K.ks); upd(); q = titik(n, 'pelvis', False)
        for k, g in (('l', 1), ('r', -1)): tgn(n, k, (q.x + g * .275, q.y + .10, s.K.ks.atas + .045), (g * .06, -1, -.05), (0, 0, -1), siku=(g * .9, .2, -.1)); n.jari(k, 8, 8)
        n.rambut(0, 0)
    def napas(s, t, k=1.0): q = .5 - .5 * cos(t * 2 * pi / 3.4); v = s.V0.copy(); d = np.hypot((v[:, 0] - s.cp[0]) / .24, (v[:, 1] - s.cp[1]) / .28); v[:, 2] += .034 * k * q * np.exp(-d ** 2); tulis(s.s.o, v)
# ---------- benda kecil
def botol(x, y, z, isi_=1.0, hitam=False, putar=0, tinggi=.25, label=True):
    """Botol cuka bening (isi_ 0 = kosong) atau botol minyak hitam."""
    e = empty('botol', (x, y, z)); e.rotation_euler.z = putar; K = Rakit(e); k = tinggi / .25; g = bahan('kaca', (.16, .20, .18)) if not hitam else mat('kaca_hitam', (.010, .008, .007), .12, coat=1); K.b(g, [(.0, .0), (.032 * k, 0), (.034 * k, .006), (.034 * k, .150 * k), (.026 * k, .178 * k), (.0135 * k, .200 * k), (.0135 * k, .238 * k), (.016 * k, .240 * k), (.016 * k, .248 * k), (.012 * k, .250 * k)], n=26)
    isi_ > .02 and not hitam and K.b(mat('cuka', (.34, .33, .24), .08, coat=1), [(0, .004), (.0305 * k, .005), (.0305 * k, .005 + .15 * k * isi_), (0, .006 + .15 * k * isi_)], n=24)
    K.b(mat('gabus', (.30, .19, .10), .9) if not hitam else mat('sumbat_h', (.10, .02, .018), .7), [(0, .236 * k), (.0115 * k, .236 * k), (.0125 * k, .262 * k), (0, .263 * k)], n=16)
    if label and not hitam:
        a = np.linspace(-.95, .95, 12) - pi / 2; r = .0348 * k; mesh('label', [(r * cos(b), r * sin(b), h) for h in (.050 * k, .115 * k) for b in a], [(i, i + 1, i + 13, i + 12) for i in range(11)], mat('kertas_l', (.44, .40, .28), .8), e); teks('CUKA', .017 * k, mat('tinta_l', (.05, .07, .16), .8), e, (0, -r - .0006, .083 * k))
    K.jadi('botol'); [o.__setitem__('tempel', 1) for o in e.children_recursive]; return e
class Kunci:
    """Kunci besi besar. Titik asal = tengah batang, mata kunci ke +Y, gelang di -Y."""
    def __init__(s, loc=(0, 0, 0), skala=1.0):
        s.e = empty('kunci', loc); s.e.scale = (skala,) * 3; K = Rakit(s.e); m = bahan('besi', (.17, .145, .11), metal=.55); K.p(m, [(0, -.055, 0), (0, .075, 0)], .0062, n=12, halus=False); K.p(m, [(.026 * cos(a), -.080 + .026 * sin(a), 0) for a in np.linspace(0, 2 * pi, 25)], .0052, n=10, halus=False); K.k(m, .014, .062, 0, .024, .020, .006); K.k(m, .017, .042, 0, .018, .008, .006); K.p(m, [(0, -.050, 0), (0, -.040, 0)], .0095, n=12, halus=False); K.jadi('kunci'); s.e['tempel'] = 1; [c.__setitem__('tempel', 1) for c in s.e.children]
    def di(s, p, maju, atas=(0, 0, 1)): y = Vector(maju).normalized(); z = Vector(atas); z = (z - y * z.dot(y)).normalized(); k = s.e.scale.x; M = Matrix((y.cross(z), y, z)).transposed().to_4x4(); s.e.matrix_world = Matrix.Translation(p) @ M @ Matrix.Scale(k, 4)
def pegang_kunci(n, k, kc, p, maju, atas=(0, 0, 1), siku=None):
    """Tangan k menjepit gelang kunci; p = tengah batang kunci."""
    y = Vector(maju).normalized(); kc.di(p, y, atas); g = Vector(p) - y * .080 * kc.e.scale.x; q = 1 if k == 'l' else -1; s_ = arah(n, (-q, 0, 0)); F = (y * .85 + s_ * .25).normalized(); z = Vector(atas); N = y.cross(z) * -q; tgn(n, k, g - F * .036 - N * .006, F, N, siku=siku or arah(n, (q * .7, .4, -.8)), gaya='rileks'); n.tekuk(k, 'index', 38, 52, 30); n.tekuk(k, 'middle', 52, 60, 34); n.tekuk(k, 'ring', 60, 66, 36); n.tekuk(k, 'pinky', 64, 66, 36); n.jempol(k, 44, 22)
class LampuM:
    """Lampu minyak kecil bergagang (dibawa Nadia). di(p) = titik gagang; api(t)."""
    def __init__(s, p=(0, 0, 0), kuat=1.0): s.L = P.lampu(0, 0, 0, gaya='lentera', kuat=.5 * kuat); s.e = s.L.e; s.e.location = p; bpy.context.view_layer.update(); s.e['tempel'] = 1; [o.__setitem__('tempel', 1) for o in s.e.children_recursive]; [setattr(o, 'visible_shadow', False) for o in s.e.children_recursive if o.type == 'MESH']
    def api(s, t): s.L.api(t) if hasattr(s.L, 'api') else None
def bawa_lampu(n, lp, t, k='r', maju=.26, turun=.24, luar=.10, dz=.30):
    """Lentera tergantung di tangan k."""
    upd(); q = 1 if k == 'l' else -1; b = titik(n, 'upperarm_' + k, False); f = arah(n, (0, -1, 0)); s_ = arah(n, (q, 0, 0)); p = b + f * maju - UP * turun + s_ * luar; tgn(n, k, p, f * .75 - UP * .35 - s_ * .2, -s_ * .8 + UP * -.2, siku=arah(n, (.5 * q, .5, -1))); n.jari(k, 62, 36); T = n.telapak(k).translation + f * .035; lp.e.location = (T.x, T.y, T.z - dz); lp.e.rotation_euler = (.05 * sin(t * 2.3), .05 * sin(t * 1.9), n.r.rotation_euler.z); lp.api(t); upd(); return lp.e.location
# ---------- tempat A
def _papan_dinding(K, m, a, b, z0, z1, x=None, y=None, t=.05, lb=.17):
    n = max(1, round((b - a) / lb)); w = (b - a) / n
    for i in range(n): c = a + (i + .5) * w; K.k(m, *((x, c) if x is not None else (c, y)), (z0 + z1) / 2, *((t, w - .005) if x is not None else (w - .005, t)), z1 - z0, bv=.003)
class Rumah:
    """hari 'malam' | 'siang' | 'sore'. tanpa: dinding yang dibuka untuk kamera. kosong = jumlah botol cuka kosong di meja dapur; pintu_r / pintu_m = derajat pintu Rena / Bu Marni."""
    XL, Y0, Y1 = .85, 4.2, 9.0
    def __init__(s, hari='malam', tanpa=('depan',), lampu=1.0, isian=1.0, kosong=1, penuh=4, pintu_r=0, pintu_m=0, lorong=1.0, sekat=(1, 1), benda=True, dalam=True):
        ml = hari == 'malam'; wr = (.165, .128, .088); s.R = R = P_R.Ruang(4.4, 9.0, 2.7, dinding='papan', warna=wr, lantai='papan', warna_lantai=(.120, .078, .046), plafon='papan', warna_kayu=(.090, .060, .036), pintu=[dict(di='belakang', pos=0, gaya='tua', warna=(.105, .070, .042), ukuran=(.84, 2.0), ayun='luar', gelap=False)], jendela=[dict(di='kanan', pos=1.15, gaya='kotak', ukuran=(1.0, 1.0), sengkang=1.05, warna=(.085, .055, .034), cahaya={'malam': 'malam'}.get(hari, hari)), dict(di='kiri', pos=1.15, gaya='kotak', ukuran=(1.0, 1.0), sengkang=1.05, warna=(.085, .055, .034), cahaya={'malam': 'malam'}.get(hari, hari))], lampu=None, isian=.8 * isian, hari='malam', tanpa=tanpa); s.pr = R.pintu[0] if R.pintu else None; s.pr and s.pr.buka(pintu_r); K = Rakit(empty('sekat')); m = bahan('kayuy' if 0 else 'kayu', wr); s.pt = {}
        for q, y, nm in ((-1, 5.6, 'n'), (1, 7.1, 'm')):
            if not sekat[0 if q < 0 else 1]: continue
            x = q * (s.XL + .03); _papan_dinding(K, m, s.Y0, y - .475, 0, 2.7, x=x); _papan_dinding(K, m, y + .475, s.Y1, 0, 2.7, x=x); _papan_dinding(K, m, y - .475, y + .475, 2.065, 2.7, x=x); s.pt[nm] = P.pintu(x, y, 0, 90 if q < 0 else -90, gaya='tua', warna=(.105, .070, .042), ukuran=(.82, 2.0), ayun='luar', buka=pintu_m if nm == 'm' else 0, tebal=.06)
            _papan_dinding(K, m, min(q * s.XL, q * 2.2), max(q * s.XL, q * 2.2), 0, 2.7, y=s.Y0 + .03)
        K.jadi('sekat'); dalam and balok_([(0, 9.9, 1.3, 1.6, .05, 2.8)] + ([(1.75, 7.1, 1.3, .05, 1.6, 2.7)] if pintu_m else []), mat('gelap_s', (.022, .018, .014), .95), 'gelap')
        kx = bahan('besi', (.12, .10, .075), metal=.45); K = Rakit(empty('rumah_kunci')); K.k(kx, -.30, 8.985 - .035, 1.02, .11, .030, .15); K.k(mat('lubang_k', (.004, .004, .004), .9), -.30, 8.985 - .052, 1.00, .009, .004, .026); K.o(mat('lubang_k', (.004, .004, .004), .9), (-.30, 8.985 - .051, 1.015), (.008, .003, .008), 12); K.k(kx, 0, 8.93, 1.32, .92, .018, .05) if 0 else None; s.kc = Vector((-.30, 8.985 - .055, 1.012)); s.ku = K.jadi('rumah_kunci')
        if s.pr: upd(); [setattr(o, 'parent', s.pr.daun[0][0] if hasattr(s.pr.daun[0], '__len__') else s.pr.daun[0]) or setattr(o, 'matrix_parent_inverse', o.parent.matrix_world.inverted()) for o in s.ku] if hasattr(s.pr, 'daun') and s.pr.daun else None
        s.L1 = P.lampu(.0, 2.0, 2.7, gaya='bohlam', kuat=.95 * lampu if ml else .12, cahaya=KG, panjang=.45); s.L2 = P.lampu(-.82, 6.6, 1.72, 90, gaya='dinding', kuat=.40 * lorong if ml else .10) if sekat[0] else None
        if ml: light('AREA', (0, 5.3, 2.6), 10 * lorong, KG, .9, target=(0, 7.4, .6), gl=False); light('AREA', (0, 8.2, 2.5), 7 * lorong, BH, .8, target=(0, 8.6, .4), gl=False); light('AREA', (1.4, .4, 2.5), 22 * isian, BH, 1.2, target=(-.4, 2.4, .5), gl=False)
        else: w = PG if hari == 'siang' else (1, .74, .48); isian *= .46 if hari == 'siang' else .80; light('AREA', (1.9, 1.15, 1.9), 95 * isian, w, 1.0, target=(-.8, 2.2, .6), gl=False); light('AREA', (-1.9, 1.15, 1.9), 60 * isian, w, 1.0, target=(.8, 2.4, .6), gl=False); light('AREA', (0, 5.0, 2.5), 30 * isian, w, 1.0, target=(0, 7.6, .7), gl=False)
        if benda: s._isi(kosong, penuh)
    def _isi(s, kosong, penuh):
        K = Rakit(empty('tungku', (-1.78, 3.35, 0))); t = bahan('tembikar', (.150, .085, .058)); K.k(t, 0, 0, .30, .74, .92, .60, bv=.03); gl = mat('gelap_t', (.006, .004, .003), 1); K.k(gl, .355, -.20, .22, .05, .26, .24, bv=.03); K.k(gl, .355, .22, .22, .05, .26, .24, bv=.03); K.b(t, [(.10, .60), (.14, .605), (.135, .66), (.10, .66)], (0, -.20, 0), 24); K.b(t, [(.10, .60), (.14, .605), (.135, .66), (.10, .66)], (0, .24, 0), 24); [K.p(bahan('kulit', (.12, .08, .05)), [(.28 + .22 * i * .3, -.20 + .05 * i, .10), (.62, -.24 + .09 * i, .05)], .022, .018, 9, False) for i in range(3)]; K.jadi('tungku'); s.bara = mat('bara', (.3, .05, .01), 1, emit=(1, .22, .03), power=2.5, fog=False); [ball((-1.43, 3.12 + .05 * i, .13 + .02 * (i % 2)), (.025, .03, .022), s.bara, None, 2) for i in range(4)]; s.lb = light('POINT', (-1.32, 3.15, .24), 2.2, (1, .36, .10), .08, gl=False); s.panci = Vector((-1.78, 3.15, .66)); K = Rakit(empty('panci', tuple(s.panci))); b = bahan('besi', (.10, .10, .10), metal=.4); K.b(b, [(0, 0), (.13, 0), (.150, .02), (.152, .150), (.160, .152), (.150, .156), (.143, .150), (.140, .025), (0, .022)], n=36); K.b(mat('kuah', (.20, .12, .05), .1, coat=1), [(0, .110), (.143, .110)], n=30); [K.p(b, [(q * .150, -.03, .12), (q * .185, 0, .125), (q * .150, .03, .12)], .008) for q in (-1, 1)]; K.jadi('panci')
        s.mj = P.meja(.10, 1.75, 0, 0, gaya='kayu', warna=(.120, .075, .045), ukuran=(1.35, .80, .74)); s.k1 = P.kursi(-.98, 1.75, 0, 90, gaya='kayu', warna=(.105, .066, .040)); s.k2 = P.kursi(1.18, 1.75, 0, -90, gaya='kayu', warna=(.105, .066, .040)); s.md = P.meja(1.88, 3.10, 0, -90, gaya='dapur', warna=(.115, .075, .046), ukuran=(1.5, .55, .82)); s.bt = []
        for i in range(kosong + penuh): y = 3.70 - .115 * i; s.bt.append(botol(1.98 + .025 * (i % 2), y, s.md.atas, 0 if i < kosong else 1.0, putar=-pi / 2 + .15 * sin(i * 2)))
        s.minyak = botol(2.045, 3.70 - .115 * (kosong + penuh - 1) - .055, s.md.atas, 1, True, tinggi=.17); P.rak(-1.99, 2.15, 1.45, 90, gaya='dinding', ukuran=(.8, .2, .5), isi=True) if 0 else None; s.paku = Vector((-2.165, 2.62, 1.50)); tube([(-2.20, 2.62, 1.50), (-2.14, 2.62, 1.515)], .004, bahan('besi', (.14, .12, .10), metal=.5), None, 8)
    def api(s, t): k = 1 + .15 * sin(t * 9) + .1 * sin(t * 5.3); hasattr(s, 'lb') and setattr(s.lb.data, 'energy', 2.2 * k); s.L2 and hasattr(s.L2, 'api') and s.L2.api(t)
# ---------- tempat B
WK = dict(nadia=((.10, .20, .20), (.24, .30, .26), (.30, .33, .20)), rena=((.22, .26, .33), (.115, .040, .042), (.30, .22, .24)), marni=((.17, .12, .08), (.10, .065, .045), (.19, .12, .07)))
class Kamar:
    """Kamar papan x -1.5..1.5, y 0..3.2. siapa = 'nadia' | 'rena' | 'marni': kain, perabot, sisi ditukar. buka = derajat jendela (0 = tertutup, kaca bersinar bulan)."""
    XK, YK = .90, 2.12
    def __init__(s, siapa='nadia', tanpa=('depan',), hari='malam', buka=0, isian=1.0, lampu=.0, pintu=0, gorden=0, bulan=1.0, bantal=1):
        c = WK[siapa]; ml = hari == 'malam'; wr = {'nadia': (.170, .134, .094), 'rena': (.160, .128, .096), 'marni': (.135, .100, .068)}[siapa]; s.R = R = P_R.Ruang(3.0, 3.2, 2.55, dinding='papan', warna=wr, lantai='papan', warna_lantai=(.120, .078, .046), plafon='papan', warna_kayu=(.090, .060, .036), pintu=[dict(di='kanan', pos=.70, gaya='tua', warna=(.105, .070, .042), ukuran=(.80, 2.0), ayun='luar')], jendela=[dict(di='belakang', pos=-.62, gaya='kaca', ukuran=(1.0, 1.10), sengkang=.98, warna=(.085, .055, .034), tirai=c[2] if siapa != 'rena' else None, cahaya=None if buka else ('malam' if ml else 'siang'))], lampu=None, isian=.85 * isian, hari='malam', tanpa=tanpa); s.j = R.jendela[0] if R.jendela else None; s.p = R.pintu[0] if R.pintu else None; s.p and pintu and s.p.buka(pintu)
        if s.j: s.j.buka(buka); s.j.sibak(gorden)
        s.ks = P.kasur(s.XK, s.YK, 0, 0, gaya='dipan', warna=(.095, .060, .036), ukuran=(1.05, 1.96, .46), sprei=c[0], jumlah_bantal=bantal); P.lemari(-1.22, 1.15, 0, 90, gaya='kayu', warna=(.100, .064, .040), ukuran=(.95, .48, 1.75)) if siapa != 'marni' else P.lemari(-1.22, 1.25, 0, 90, gaya='kecil', warna=(.090, .055, .034), ukuran=(.8, .45, 1.1)); s.mj = P.meja(.12, 2.98, 0, 0, gaya='nakas', warna=(.105, .066, .040), ukuran=(.34, .32, .46)); s.lp = P.lampu(.12, 2.98, .46, gaya='teplok', kuat=.42 * lampu) if lampu else None
        if ml: light('AREA', (-.62, 3.02, 2.05), 26 * bulan, BU, .8, target=(.45, 1.7, .4), gl=False); light('AREA', (.1, .7, 2.45), 6.5 * isian, BH, 1.1, target=(.4, 2.0, .4), gl=False)
        else: light('AREA', (-.62, 3.0, 2.05), 24 * bulan, PG, .8, target=(.35, 1.6, .5), gl=False); light('AREA', (0, .5, 2.4), 9 * isian, PG, 1.2, target=(.3, 2.0, .5), gl=False)
        if buka: s.langit = mesh('langit', [(-6, 9, -2), (6, 9, -2), (6, 9, 7), (-6, 9, 7)], [(0, 1, 2, 3)], mat('langit_m', (.01, .02, .035), 1, emit=(.045, .085, .150), power=.42, fog=False)); a = P.pohon(-1.9, 6.6, gaya='pisang', seed=4, tinggi=3.2); PR.salin(a, .7, 7.6, -.6, 80, 1.1)
    def api(s, t): s.lp and hasattr(s.lp, 'api') and s.lp.api(t)
# ---------- tempat C
class RumahPapan:
    """Rumah panggung papan beratap seng dilihat dari luar, muka -Y. jendela Nadia (x -2.35), pintu (x -.55), jendela Rena (x 2.15)."""
    def __init__(s, x=0, y=8.0, hari='malam', nyala=1.0, buka_r=0, buka_p=0, buka_n=0):
        s.x, s.y = x, y; e = empty('rumah_p', (x, y, 0)); K = Rakit(e); m = bahan('kayu', (.165, .128, .088)); mk = bahan('kayu', (.085, .055, .034)); z = .42; H = 2.6; w, d = 7.2, 4.6; s.z = z; [K.k(mk, a, b, z / 2, .16, .16, z) for a in np.linspace(-w / 2 + .1, w / 2 - .1, 6) for b in (.1, d - .1)]; K.k(mk, 0, d / 2, z - .04, w + .1, d + .1, .08); s.xn, s.xp, s.xr = -2.35, -.55, 2.15; L = [(-w / 2, s.xn - .565), (s.xn + .565, s.xp - .505), (s.xp + .505, s.xr - .565), (s.xr + .565, w / 2)]
        for a, b in L: _papan_dinding(K, m, a, b, z, z + H, y=0, lb=.19)
        for a in (s.xn, s.xr): _papan_dinding(K, m, a - .565, a + .565, z, z + .93, y=0, lb=.19); _papan_dinding(K, m, a - .565, a + .565, z + 2.12, z + H, y=0, lb=.19)
        _papan_dinding(K, m, s.xp - .505, s.xp + .505, z + 2.07, z + H, y=0, lb=.19); [_papan_dinding(K, m, 0, d, z, z + H, x=q * w / 2, lb=.19) for q in (-1, 1)]; [K.k(mk, s.xp, -.28 - .30 * i, .30 - .15 * i, 1.3, .32, .06) for i in range(2)]; [K.k(mk, s.xp + q * .6, -.42, .16, .06, .62, .32) for q in (-1, 1)]
        sg = bahan('besi', (.155, .150, .140), metal=.35); n_ = 60; X = np.linspace(-w / 2 - .45, w / 2 + .45, n_)
        for y0, z0, y1, z1 in ((-.75, z + H - .18, d / 2, z + H + 1.25), (d + .75, z + H - .18, d / 2, z + H + 1.25)): V = [(a, yy, zz + .022 * (i % 2) + dz) for dz in (0, .02) for yy, zz in ((y0, z0), (y1, z1)) for i, a in enumerate(X)]; F = [[i, i + 1, n_ + i + 1, n_ + i] for i in range(n_ - 1)]; K.m(sg, V, [[a + 2 * n_ for a in f] for f in F] + [f[::-1] for f in F])
        for q in (-1, 1): K.m(m, [(q * w / 2, 0, z + H), (q * w / 2, d, z + H), (q * w / 2, d / 2, z + H + 1.20)], [[0, 1, 2] if q > 0 else [2, 1, 0]])
        K.jadi('rumah_p'); ck = 'malam' if hari == 'malam' else None; wk = (.085, .055, .034); s.jn = P.jendela(x + s.xn, y, z, 180, gaya='kaca', ukuran=(1.0, 1.05), sengkang=1.0, warna=wk, buka=buka_n); s.jr = P.jendela(x + s.xr, y, z, 180, gaya='kaca', ukuran=(1.0, 1.05), sengkang=1.0, warna=wk, buka=buka_r); s.pt = P.pintu(x + s.xp, y, z, 0, gaya='tua', warna=(.105, .070, .042), ukuran=(.88, 2.0), ayun='luar', buka=buka_p); balok_([(x, y + 1.6, z + 1.3, w - .2, .04, 2.6), (x, y + .8, z + .01, w - .2, 1.6, .03)], mat('gelap_r', (.030, .023, .016), .95), 'dalam_r')
        nyala and [light('POINT', (x + a, y + .9, z + 1.9), k * nyala, KG, .12, gl=False) for a, k in ((s.xn, 16), (s.xp, 20), (s.xr, 9))]
class Halaman:
    """Halaman rumah papan (muka rumah y 8), rumah tetangga x 9.2, kebun pisang, bulan. hari 'malam' | 'sore' | 'siang'."""
    def __init__(s, hari='malam', kuat=1.0, seed=7, tetangga_=True, bulan=(-9, 46, 21), rumput=2600, rumah=True, nyala=1.0, **k):
        ml = hari == 'malam'; suasana(hari); s.bl = TP._bulan(hari, (0, 6, 0)); s.bl.data.energy *= kuat * (1.0 if ml else .42 if hari == 'siang' else .95); TP._tanah(-20, 24, -10, 34, rumput=rumput, bersih=lambda x, y: (abs(x + .4) < .8 + .2 * sin(y) and y < 8) or (7.0 < y < 13 and abs(x) < 3.8) or (6.5 < y < 8.2 and abs(x) < 3.9), benih=seed, dekat=11); s.r = RumahPapan(0, 8.0, hari, nyala if ml or hari == 'sore' else 0, **k) if rumah else None
        if tetangga_: s.t = PR.rumah_luar(9.4, 10.6, 0, 14, warna=(.30, .33, .27), ukuran=(5.4, 4.6, 2.7), atap='seng', cahaya='sore' if ml or hari == 'sore' else 'mati', kayu=(.10, .07, .045), seed=3); ml and light('POINT', (8.4, 7.4, 2.2), 26, KG, .2, gl=False)
        a = [P.pohon(-5.4, 6.4, gaya='pisang', seed=2, tinggi=3.3), P.pohon(-6.6, 9.4, gaya='pisang', seed=5, tinggi=3.9), P.pohon(5.0, 12.8, gaya='rindang', seed=seed, tinggi=6.2)]; s.a = a; g = random.Random(seed); [PR.salin(a[i % 3], x, y, 0, g.uniform(0, 360), g.uniform(.85, 1.25)) for i, (x, y) in enumerate(((-8.2, 7.2), (-7.6, 12), (-3.5, 17), (-9.6, 9.8), (-10.5, 14.5), (3.5, 19), (14.2, 8.5), (13.5, 13.5), (11, 19), (-12.5, 8), (-13, 12), (-1, 21), (15.5, 11), (8, 17.5), (-6.2, 15), (-15, 16), (18, 16)))]; s.pg = P.pagar(4.95, 6.3, 0, 90, gaya='bambu', panjang=5.0, tinggi=1.05)
        if ml and bulan: s.bln = ball(bulan, (1.9, 1.9, 1.9), mat('bulan_m', (.6, .62, .6), 1, emit=(.78, .86, .92), power=1.5, fog=False), None, 5); s.bln.visible_shadow = False
        if ml: light('AREA', (-6, .5, 6.5), 300 * kuat, BH, 2.6, target=(1, 8, 1.4), gl=False); light('AREA', (6, 20, 8), 280 * kuat, BU, 2.4, target=(2, 11, 3.6), gl=False)
    def angin(s, t, k=1.0): [a.angin(t, k) for a in s.a]
