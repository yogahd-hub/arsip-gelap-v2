"""Jangan Lihat Punggungnya: set dasar. Lorong kos (x -1..1, y 0..9, cermin di y=9), ruang tengah (x -1..3.2, y -3.6..0), kamar 3x3 (pintu di y=0, jendela di y=3), halaman depan.
Tokoh: nisa, sekar, dewi, yuli, ratmi. bolong(n) = lubang punggung dengan bercak darah kering."""
import os, sys, math, json, random, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DJ = os.path.join(B, 'jlp1'); TJ = DJ + '/tokoh.blend'
def _muat(nama, set_):
    if nama not in sys.modules: sp = importlib.util.spec_from_file_location(nama, f'{B}/{set_}/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules[nama] = m_; sp.loader.exec_module(m_)
    return sys.modules[nama]
IP5 = _muat('ibu_p5', 'ibupulang5'); sisir = IP5.P1.sisir; rebah = IP5.P1.rebah; from ibu_p5 import W, ucap, ucap_tokoh, lirik, muka, muka_k, arah, cengkeram, paha, lutut_tangan, tutup_mulut_t, isi, kd, yaw, tegak, longgar, titik, KN, BR, BU, muat, bk, air, gantung, pegang_dua, MU, M, jalan_t, _muat as _m0
import kit, bpy, bmesh, numpy as np; from kit import *; from alat import *; from manusia import Manusia; from mathutils import Vector, Matrix; from mathutils.bvhtree import BVHTree
import perabot as P; from pose import gerak, jalan, duduk_di, duduk_tepi, lepas, laju; from prop import kabut_bahan
pi, sin, cos = math.pi, math.sin, math.cos; balok, bidang, suasana = M.balok, M.bidang, M.suasana; UP = Vector((0, 0, 1)); PGJ = (.86, .93, .95)
def upd(): bpy.context.view_layer.update()
def rencana(set_):
    p = os.path.join(B, set_, 'rencana.json'); D = {x['id']: x['n'] / 30 for x in json.load(open(p))['shots']} if os.path.exists(p) else {}; return lambda nm, lain=3.0: D.get(nm, lain)
# ---------- tokoh
def nisa(loc=(0, 0, 0), rz=0): n = Manusia(TJ, 'nisa', loc, rz, warna={'baju': (.42, .245, .040), 'celana': (.050, .052, .058)}); longgar(n, .008, .005); return n
def sekar(loc=(0, 0, 0), rz=0, lubang=1): 
    n = Manusia(TJ, 'sekar', loc, rz, warna={'baju': (.200, .026, .024), 'bawahan': (.200, .026, .024)}); batik_m(n, ('baju', 'bawahan', 'gaun')); lubang and bolong(n); return n
def dewi(loc=(0, 0, 0), rz=0, lubang=0): n = Manusia(TJ, 'dewi', loc, rz, warna={'baju': (.165, .170, .178), 'celana': (.016, .016, .018)}); longgar(n, .010, .004); lubang and bolong(n, darah=.22, dalam=.15); sisir(n); poni_panjang(n); ritsleting(n); return n
def poni_panjang(n, M_=1500, turun=.105):
    """Rambut depan yang lolos dari ikatan: jatuh dari belahan, lewat pelipis, sampai rahang."""
    H = n.m; c = np.array([0, H['cy'], H['ez'] + .008 * H['hS']]); E = np.array([H['a'], H['b'], H['top'] - c[2] + .004]); g = np.random.default_rng(12); K = 18; u = np.linspace(0, 1, K); s2 = np.where(np.arange(M_) % 2, 1, -1); v = np.minimum(1, u / .62); w = np.clip((u - .62) / .38, 0, 1); p1 = np.radians(g.normal(66, 8, M_)); ph = np.radians(g.uniform(3, 26, M_))[:, None] * (1 - v) ** 1 + p1[:, None] * v ** .75; t0 = np.radians(g.uniform(18, 40, M_)); th = t0[:, None] + (np.radians(92) - t0[:, None]) * v ** 1.15; S = np.stack([np.sin(th) * np.sin(ph), -np.sin(th) * np.cos(ph), np.cos(th)], -1); P = c + E * S * (1.05 + .055 * np.sin(v * pi * .5) + g.uniform(0, .035, M_)[:, None] * v)[..., None]; P[..., 0] *= s2[:, None]; P[..., 2] -= w * turun * g.uniform(.55, 1.1, M_)[:, None]; P[..., 0] -= s2[:, None] * w ** 2 * .012
    hc = bpy.data.hair_curves.new('poni'); hc.add_curves([K] * M_); o = link(bpy.data.objects.new(n.n + '.helai_poni', hc)); hc.materials.append(n.hr[0]['ob'].data.materials[0]); a_ = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); a_.data.foreach_set('value', (np.tile(np.linspace(1, .45, K), M_) * .00066).astype(np.float32)); hc.attributes['position'].data.foreach_set('vector', P.astype(np.float32).ravel()); o['tempel'] = 1; asli = n.rambut
    def f_(t=0, angin=.3): asli(t, angin); upd(); tempel(n, 'head', o)
    n.rambut = f_
def ritsleting(n, w=.0075):
    """Ritsleting logam di tengah depan jaket, mengikuti kainnya."""
    me = n.o['baju'].data; m = me.materials[0].copy(); me.materials[0] = m; nt = m.node_tree; N, L = nt.nodes, nt.links; p = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); q0 = p.inputs['Base Color']; s0 = q0.links[0].from_socket if q0.links else None; me.use_auto_texspace = False; ts, tl = me.texspace_size, me.texspace_location
    def mt(op, a, b): q = N.new('ShaderNodeMath'); q.operation = op; [L.new(x, q.inputs[i]) if hasattr(x, 'node') else q.inputs[i].__setattr__('default_value', x) for i, x in enumerate((a, b))]; return q.outputs[0]
    tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sx.inputs[0]); X = mt('ADD', mt('MULTIPLY', sx.outputs[0], 2 * ts[0]), tl[0] - ts[0]); dp = mt('LESS_THAN', sx.outputs[1], .5); A = mt('ABSOLUTE', X, 0); k = mt('MULTIPLY', mt('LESS_THAN', A, w * 1.9), dp); j = mt('MULTIPLY', mt('LESS_THAN', A, w * .55), dp)
    for f, c in ((k, (.045, .046, .052, 1)), (j, (.36, .36, .37, 1))): x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(f, x.inputs[0]); L.new(s0, x.inputs[6]) if s0 else x.inputs[6].__setattr__('default_value', q0.default_value); x.inputs[7].default_value = c; s0 = x.outputs[2]
    L.new(s0, q0)
def yuli(loc=(0, 0, 0), rz=0): n = Manusia(TJ, 'yuli', loc, rz, warna={'baju': (.52, .49, .41), 'bawahan': (.135, .078, .042)}); longgar(n, .006, .004) if 'celana' in n.o else None; sisir(n); poni_panjang(n, 1200, .045); return n
def ratmi(loc=(0, 0, 0), rz=0):
    n = Manusia(TJ, 'ratmi', loc, rz, warna={'baju': (.170, .098, .055), 'bawahan': (.110, .062, .034), 'kancing': (.45, .33, .12)}); batik_m(n, ('bawahan',), (.30, .19, .085), (.050, .026, .014)); sisir(n); H = n.m; e = empty('sanggul'); e['tempel'] = 1; mm = mat('sanggul_m', (.15, .145, .14), .5, color2=(.085, .082, .08), nscale=40, stretch=(1, 6, 1), bump=.5, bscale=60); c = Vector((0, H['cy'] + H['b'] * .98, H['ez'] + .020)); ball(tuple(c), (.050, .036, .046), mm, e, 4); [torus(.034 + .006 * i, .009, mm, e, (0, c.y + .012 + .008 * (2 - i), c.z), 'Y', 32, 10) for i in range(2)]; asli = n.rambut
    def f(t=0, angin=.3): asli(t, angin); upd(); tempel(n, 'head', e)
    n.rambut = f; return n
def batik_m(n, kk, c2=(.330, .120, .062), c3=(.070, .010, .012)):
    for k in kk:
        if k not in n.o: continue
        m = n.o[k].data.materials[0]; nt = m.node_tree; N, L = nt.nodes, nt.links
        if 'btk' in N: continue
        p = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); s0 = p.inputs['Base Color'].links[0].from_socket; tc = N.new('ShaderNodeTexCoord'); v = N.new('ShaderNodeTexVoronoi'); v.name = 'btk'; v.inputs['Scale'].default_value = 11; v.inputs['Randomness'].default_value = .35; L.new(tc.outputs['Object'], v.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; E = r.color_ramp.elements; E[0].position = 0; E[0].color = (1, 1, 1, 1); E[1].position = .10; E[1].color = (0, 0, 0, 1)
        for x, q in ((.22, .75), (.27, 0), (.46, .45), (.50, 0)): e = E.new(x); e.color = (q, q, q, 1)
        L.new(v.outputs['Distance'], r.inputs[0]); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(r.outputs[0], x.inputs[0]); L.new(s0, x.inputs[6]); x.inputs[7].default_value = (*c2, 1); L.new(x.outputs[2], p.inputs['Base Color'])
def _lub(x, z, c, rx, rz): 
    a = np.arctan2(z - c[1], x - c[0]); return np.hypot((x - c[0]) / rx, (z - c[1]) / rz) * (1 + .070 * np.sin(3 * a + .7) + .055 * np.sin(7 * a + 2.1) + .035 * np.sin(13 * a))
def bolong(n, dalam=.12, darah=1.0, rx=.082, rz=.120, naik=0, turun=1.0):
    """Rongga oval gelap di punggung (pose diam: punggung = +y). Kainnya didorong masuk, tepinya tidak rata, bercak darah kering meresap di sekelilingnya dan melebar ke bawah."""
    Bn = n.r.data.bones; z0 = Bn['spine_03'].head_local.z + naik - .035; c = (0.0, z0); y0 = Bn['spine_03'].head_local.y; S = n.S; rx, rz = rx * S / .9, rz * S / .9; n.lub = dict(c=c, rx=rx, rz=rz, y0=y0)
    for k, o in n.o.items():
        if k not in ('baju', 'gaun', 'bawahan', 'kulit'): continue
        me = o.data; me.use_auto_texspace = False; ts, tl = me.texspace_size.copy(), me.texspace_location.copy(); b = bmesh.new(); b.from_mesh(me); R = lambda v: float(_lub(v.co.x, v.co.z, c, rx, rz)) if v.co.y > y0 + .01 else 9
        if k == 'kulit': D = [v for v in b.verts if R(v) < 1.7]; bmesh.ops.delete(b, geom=D, context='VERTS') if D else None; b.to_mesh(me); b.free(); continue
        bv = BVHTree.FromBMesh(b)
        for _ in range(2): E = [e for e in b.edges if min(R(v) for v in e.verts) < 1.35 and e.calc_length() > .006]; E and bmesh.ops.subdivide_edges(b, edges=E, cuts=1, use_grid_fill=True)
        LY = list(b.verts.layers.shape.values()); ada = 0
        for v in b.verts:
            r = R(v)
            if r < 1: h_ = bv.ray_cast(v.co - Vector((0, .012, 0)), Vector((0, -1, 0)))[3]; d = min(dalam, max(.02, (h_ or .16) - .045)) * min(1, (1 - r ** 3) * 1.6); v.co.y -= d; ada = 1; [v.__setitem__(y, v[y] - Vector((0, d, 0))) for y in LY]
        b.to_mesh(me); b.free(); me.shade_smooth()
        if not ada: continue
        me.texspace_size, me.texspace_location = ts, tl; m = me.materials[0].copy(); m.name = 'kain_bolong_' + n.n; me.materials[0] = m; nt = m.node_tree; N, L = nt.nodes, nt.links; p = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); q0 = p.inputs['Base Color']; s0 = q0.links[0].from_socket if q0.links else None
        def mt(op, a, b_=None, c_=None):
            q = N.new('ShaderNodeMath'); q.operation = op
            for i, x in enumerate((a, b_, c_)):
                if x is not None: L.new(x, q.inputs[i]) if hasattr(x, 'node') else q.inputs[i].__setattr__('default_value', x)
            return q.outputs[0]
        def ramp(x, a, b_): q = N.new('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; L.new(x, q.inputs[0]); q.inputs[1].default_value = a; q.inputs[2].default_value = b_; q.inputs[3].default_value = 1; q.inputs[4].default_value = 0; return q.outputs[0]
        tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sx.inputs[0]); X, Y, Z = (mt('MULTIPLY_ADD', sx.outputs[i], 2 * ts[i], tl[i] - ts[i]) for i in range(3)); dx, dz = mt('SUBTRACT', X, c[0]), mt('SUBTRACT', Z, c[1]); a = mt('ARCTAN2', dz, dx); r = mt('POWER', mt('ADD', mt('POWER', mt('ABSOLUTE', mt('DIVIDE', dx, rx)), 2), mt('POWER', mt('ABSOLUTE', mt('DIVIDE', dz, rz)), 2)), .5)
        g = 1
        for w, ph, am in ((3, .7, .070), (7, 2.1, .055), (13, 0, .035)): g = mt('ADD', g, mt('MULTIPLY', mt('SINE', mt('MULTIPLY_ADD', a, w, ph)), am))
        r = mt('MULTIPLY', r, g); blk = mt('GREATER_THAN', Y, y0 + .01 - dalam * 1.1); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 26; nz.inputs['Detail'].default_value = 4; L.new(tc.outputs['Object'], nz.inputs['Vector']); n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 9; n2.inputs['Detail'].default_value = 2; L.new(tc.outputs['Object'], n2.inputs['Vector'])
        bw = mt('MULTIPLY', mt('MAXIMUM', mt('MULTIPLY', dz, -1), 0), 3.2 * turun); jr = mt('ADD', mt('ADD', r, mt('MULTIPLY', mt('SUBTRACT', nz.outputs[0], .5), 1.5)), mt('MULTIPLY', mt('SUBTRACT', n2.outputs[0], .5), 1.2)); jr = mt('SUBTRACT', jr, bw); T1 = mt('MULTIPLY', mt('MULTIPLY', ramp(jr, 1.02 + .20 * darah, 1.25 + .45 * darah), min(1, .25 + .80 * darah)), blk); depan = mt('GREATER_THAN', Y, y0 + .005); T1 = mt('MULTIPLY', T1, mt('MAXIMUM', depan, ramp(r, .9, 1.0)))
        x1 = N.new('ShaderNodeMix'); x1.data_type = 'RGBA'; L.new(T1, x1.inputs[0]); L.new(s0, x1.inputs[6]) if s0 else x1.inputs[6].__setattr__('default_value', q0.default_value); x1.inputs[7].default_value = (.026, .0052, .0040, 1); x2 = N.new('ShaderNodeMix'); x2.data_type = 'RGBA'; L.new(mt('MULTIPLY', ramp(r, .58, 1.0), blk), x2.inputs[0]); L.new(x1.outputs[2], x2.inputs[6]); x2.inputs[7].default_value = (.0011, .0008, .0008, 1); L.new(x2.outputs[2], q0); [p.inputs[w].__setattr__('default_value', v) for w, v in (('Specular IOR Level', .12),) if w in p.inputs]
    return n
def sibak_rambut(n, lebar=1.10, sisa=0.0):
    """Rambut terputus di tepi lubang (seperti tertarik masuk) supaya lubangnya terbaca. Panggil sesudah n.rambut()."""
    if not getattr(n, 'lub', None): return
    for h in n.hr:
        if h['j'] != 'kepala': continue
        ob = h['ob']; K = h['K']; v = np.empty(len(ob.data.points) * 3, np.float32); ob.data.attributes['position'].data.foreach_get('vector', v); V = v.reshape(-1, K, 3); L_ = n.lub; upd(); b = n.r.pose.bones['spine_03']; Mi = np.array((b.matrix @ b.bone.matrix_local.inverted()).inverted()); Q = V @ Mi[:3, :3].T + Mi[:3, 3]; r = np.hypot((Q[..., 0] - L_['c'][0]) / (L_['rx'] * lebar), (Q[..., 2] - L_['c'][1]) / (L_['rz'] * lebar)); kena = np.maximum.accumulate(((r < 1) | ((Q[..., 2] < L_['c'][1] + L_['rz'] * 1.75) & (np.abs(Q[..., 0]) < .22))) & (Q[..., 1] > L_['y0'] - .03), axis=1); kena[:int(len(kena) * sisa)] = False; a = ob.data.attributes['radius']
        if 'rad0' not in h: w = np.empty(len(a.data), np.float32); a.data.foreach_get('value', w); h['rad0'] = w
        w = h['rad0'].reshape(-1, K).copy(); w[kena] = 0; a.data.foreach_set('value', w.ravel()); ob.data.update_tag()
def tarik_rambut(n, k=1.0, t=0):
    """Ujung rambut punggung tertarik angin ke arah lubang."""
    upd(); L_ = n.lub; b = n.r.pose.bones['spine_03']; M_ = np.array(b.matrix @ b.bone.matrix_local.inverted()); Mi = np.linalg.inv(M_)
    for h in n.hr:
        if h['j'] != 'kepala': continue
        ob = h['ob']; K = h['K']; v = np.empty(len(ob.data.points) * 3, np.float32); A = ob.data.attributes['position'].data; A.foreach_get('vector', v); Q = v.reshape(-1, 3) @ Mi[:3, :3].T + Mi[:3, 3]; u = np.tile(np.linspace(0, 1, K), len(Q) // K); f = np.repeat(np.sin(np.arange(len(Q) // K) * 1.7 + t * 9) * .25 + .75, K); w = np.clip((u - .45) / .55, 0, 1) ** 1.6 * k * f * (Q[:, 1] > L_['y0'] - .06); T = np.array([L_['c'][0], L_['y0'] + .075, L_['c'][1] + .05]); Q = Q + (T - Q) * w[:, None] * .75; Q[:, 1] += .035 * np.sin(w * 3.1) ; A.foreach_set('vector', (Q @ M_[:3, :3].T + M_[:3, 3]).astype(np.float32).ravel()); ob.data.update_tag()
# ---------- bahan kos
def tegel():
    m = mat('tegel_kos', (.30, .28, .22), .32, coat=.25, bump=.06, bscale=60); nt = m.node_tree; N, L = nt.nodes, nt.links
    if 'tgl' in N: return m
    f = DJ + '/tegel.png'
    if not os.path.exists(f):
        from PIL import Image, ImageDraw
        S = 512; A = (150, 138, 108); C1 = (74, 92, 82); C2 = (118, 62, 44); im = Image.new('RGB', (S * 2, S * 2), A); d = ImageDraw.Draw(im)
        for i in (0, 1):
            for j in (0, 1):
                x, y = i * S, j * S; d.rectangle((x, y, x + S, y + S), fill=A if (i + j) % 2 else (134, 124, 98)); [d.pieslice((x + a * S - 190, y + b * S - 190, x + a * S + 190, y + b * S + 190), 0, 360, fill=C1) for a in (0, 1) for b in (0, 1)] ; [d.ellipse((x + a * S - 120, y + b * S - 120, x + a * S + 120, y + b * S + 120), fill=A) for a in (0, 1) for b in (0, 1)]; d.polygon([(x + S / 2, y + 90), (x + S - 90, y + S / 2), (x + S / 2, y + S - 90), (x + 90, y + S / 2)], fill=C2); d.ellipse((x + S / 2 - 70, y + S / 2 - 70, x + S / 2 + 70, y + S / 2 + 70), fill=A)
        for i in range(3): d.line((i * S, 0, i * S, 2 * S), fill=(52, 48, 40), width=9); d.line((0, i * S, 2 * S, i * S), fill=(52, 48, 40), width=9)
        im.save(f)
    p = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / .5,) * 3; t = N.new('ShaderNodeTexImage'); t.name = 'tgl'; t.image = bpy.data.images.load(f); L.new(tc.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], t.inputs[0]); h = N.new('ShaderNodeHueSaturation'); h.inputs['Value'].default_value = .62; L.new(t.outputs[0], h.inputs['Color']); L.new(h.outputs[0], p.inputs['Base Color']); return m
def bhn(): return dict(hj=mat('dinding_hijau', (.165, .255, .190), .86, color2=(.105, .175, .130), nscale=1.6, bump=.25, bscale=18), pn=mat('panel_kos', (.120, .066, .034), .55, color2=(.066, .036, .020), nscale=4, stretch=(5, 5, .6), bump=.3, bscale=24, coat=.15), pf=mat('plafon_kos', (.30, .30, .26), .9, color2=(.21, .21, .18), nscale=2), ky=mat('lantai_kayu_k', (.165, .092, .046), .5, color2=(.092, .050, .026), nscale=5, stretch=(6, .8, 1), bump=.3, bscale=22, coat=.2), gl=mat('bilik_gelap', (.10, .115, .095), .9), kr=mat('dinding_kamar', (.300, .315, .250), .88, color2=(.215, .235, .185), nscale=1.5, bump=.25, bscale=18), kd=mat('dinding_dewi', (.265, .205, .170), .88, color2=(.180, .140, .118), nscale=1.5, bump=.25, bscale=18), kt=mat('dinding_ratmi', (.235, .185, .105), .88, color2=(.160, .125, .072), nscale=1.5, bump=.25, bscale=18), ks=mat('kaca_kusam', (.05, .055, .05), .3))
def malam_k_(k=.006): suasana(k, (.008, .014, .015), (.012, .020, .034))
def siang_k_(k=.004): suasana(k, (.030, .040, .038), (.115, .140, .138))
PL = {5: (-1, 6.9), 3: (-1, 4.3), 1: (-1, 1.7), 4: (1, 5.6), 2: (1, 3.0)}      # letak pintu bernomor
class Lorong:
    """buka = {nomor: derajat}, bilik = {nomor: kuat lampu di dalam kamar itu}, kain 0 = cermin tertutup .. 1 = kain sudah di lantai, None = tanpa kain."""
    def __init__(s, malam=True, buka=None, bilik=None, kain=0, lampu=1.0, tanpa=(), rt=True, paku=False):
        m = s.m = bhn(); malam_k_() if malam else siang_k_(); buka, bilik = buka or {}, bilik or {}; s.p = {}; W_ = []; PN = []; LB = .945
        for sd in (-1, 1):
            Y = sorted(y for x, y in PL.values() if x == sd); a = 0.0
            for y in Y + [None]:
                b = 9.0 if y is None else y - LB / 2; W_.append((sd * 1.05, (a + b) / 2, 1.35, .10, b - a, 2.7)); PN += [(sd * .989, q, .47, .022, .110, .94) for q in np.arange(a + .058, b - .04, .116)]; PN.append((sd * .984, (a + b) / 2, .955, .034, b - a, .035)); a = None if y is None else y + LB / 2
                if y is not None: W_.append((sd * 1.05, y, 2.41, .10, LB, .58))
            if f'sisi{sd}' in tanpa: W_ = [w for w in W_ if w[0] * sd < 0]; PN = [w for w in PN if w[0] * sd < 0]
        for n_, (x, y) in PL.items():
            if f'sisi{x}' in tanpa: continue
            q = P.pintu(x * 1.05, y, 0, putar=90 if x < 0 else -90, gaya='panel', warna=(.150, .082, .042), nomor=n_, ayun='luar', buka=buka.get(n_, 0)); s.p[n_] = q
        balok(W_, m['hj'], None, 'dinding_lorong'); balok(PN, m['pn'], None, 'panel_l'); balok([(0, 4.5, -.03, 2.2, 9.0, .06)], tegel(), None, 'lantai_l')
        if 'plafon' not in tanpa: balok([(0, 4.5, 2.73, 2.2, 9.0, .06)], m['pf'], None, 'plafon_l')
        balok([(0, 9.05, 1.35, 2.2, .10, 2.7)], m['hj'], None, 'dinding_ujung'); [balok([(sd * .75, 8.989, .47, .46, .022, .94)], m['pn'], None, 'panel_u') for sd in (-1, 1)]
        for n_, (x, y) in PL.items():
            if n_ in buka or n_ in bilik:
                balok([(x * 2.65, y, 1.35, .08, 3.0, 2.7), (x * 1.86, y + 1.5, 1.35, 1.6, .08, 2.7), (x * 1.86, y - 1.5, 1.35, 1.6, .08, 2.7)], m['kr'], None, 'bilik'); balok([(x * 1.86, y, 2.73, 1.6, 3.0, .06)], m['pf'], None, 'plafon_b'); balok([(x * 1.86, y, -.03, 1.52, 3.0, .06)], m['ky'], None, 'lantai_b'); k = bilik.get(n_, .35); s.__dict__.setdefault('lb', {})[n_] = light('POINT', (x * 1.95, y, 2.2), 30 * k, KN, .08, gl=False)
        # cermin
        balok([(q * .47, 8.955, 1.10, .07, .05, 2.02) for q in (-1, 1)] + [(0, 8.955, z, 1.01, .05, .07) for z in (.12, 2.08)], m['pn'], None, 'bingkai_c', .006); k = mat('cermin', (.80, .85, .84), .012, metal=1, fog=False); s.cermin = mesh('cermin_k', [(-.44, 8.945, .15), (.44, 8.945, .15), (.44, 8.945, 2.05), (-.44, 8.945, 2.05)], [(0, 1, 2, 3)], k, None, False); s.cermin['tempel'] = 1
        s.kn = None
        if kain is not None: s.siap_kain(paku); s.kain(kain)
        s.lp = P.lampu(0, 4.6, 2.70, gaya='bohlam', kuat=(.85 if malam else .40) * lampu); s.lx = [light('AREA', (0, 8.0, 2.55), (14 if malam else 18) * lampu, BR, .6, target=(0, 8.2, 0), gl=False), light('AREA', (0, 1.4, 2.55), (13 if malam else 48) * lampu, BR if malam else PGJ, .9, target=(0, 2.0, 0), gl=False)]
        if not malam: light('AREA', (0, 5.6, 2.55), 36, PGJ, .9, target=(0, 6.3, 0), gl=False)
        if rt: s.tengah(malam, tanpa)
    def siap_kain(s, paku=False):
        s.U, s.V = 44, 60; mk = mat('kain_cokelat', (.150, .088, .050), .95, color2=(.092, .052, .030), nscale=5, bump=.35, bscale=90); s.kn = mesh('kain_cermin', np.zeros((s.U * s.V, 3)), [(i * s.V + j, (i + 1) * s.V + j, (i + 1) * s.V + j + 1, i * s.V + j + 1) for i in range(s.U - 1) for j in range(s.V - 1)], mk); s.kn['tempel'] = 1; q = s.kn.modifiers.new('tebal', 'SOLIDIFY'); q.thickness = .004
        if paku: s.pk = [ball((x, 8.888, z), (.0072, .0045, .0072), mat('paku_b', (.42, .42, .43), .3, metal=.8), None, 3) for x, z in [(x, 2.115) for x in np.linspace(-.50, .50, 9)] + [(q * .515, z) for q in (-1, 1) for z in np.arange(.30, 2.0, .21)]]; [o.__setitem__('tempel', 1) for o in s.pk]
    def kain(s, q, sudut=0, t=0, tarik=None):
        """q 0..1 jatuh; sudut 0..1 = pojok kiri atas (x-) terlepas; tarik = (x, z, kuat) kain ditarik jari."""
        x, v = np.meshgrid(np.linspace(-.545, .545, s.U), np.linspace(0, 1, s.V), indexing='ij'); z = 2.135 - 2.03 * v; y = 8.918 - .012 * np.sin(x * 34 + 2 * np.sin(v * 5)) - .010 * np.sin(x * 19 + v * 4) - .012 * v
        if sudut: w = np.clip(1.15 - np.hypot(x + .545, (v) * 1.6) / .62, 0, 1) ** 1.3 * sudut; z = z - .30 * w; y = y - .13 * w * (1 + .2 * np.sin(x * 20)); x = x + .10 * w
        if tarik: w = np.exp(-((x - tarik[0]) ** 2 + (z - tarik[1]) ** 2) / .018) * tarik[2]; y = y - .05 * w
        if q > 0:
            zt = z - 2.35 * q * q - .25 * q * (.5 - x) * 1.2; d = np.clip(-(zt - .03), 0, None); f = d > 0; r = .10 + .19 * np.sin(np.minimum(d, 2.2) * 5.1 + x * 7) * .5; zb = .018 + .030 * np.abs(np.sin(d * 9 + x * 11)) + .05 * np.exp(-((x) ** 2) * 6) * np.minimum(1, d); y = np.where(f, 8.80 - r - .16 * np.minimum(1, d) - .10 * np.sin(x * 9 + d * 3), y - .10 * np.sin(q * pi) - .05 * q); x = np.where(f, x * (1 - .12 * np.minimum(1, d)) + .03 * np.sin(d * 13), x); z = np.where(f, zb, zt)
        s.kn.data.vertices.foreach_set('co', np.stack([x, y, z], -1).astype(np.float32).ravel()); s.kn.data.update()
    def tengah(s, malam, tanpa):
        """Ruang tengah: meja makan, tiga kursi, sudut dapur, pintu depan."""
        m = s.m; balok([(1.1, -1.8, -.03, 4.3, 3.6, .06)], tegel(), None, 'lantai_t'); W_ = {'t_kiri': (-1.05, -1.8, 1.35, .10, 3.7, 2.7), 't_kanan': (3.25, -1.8, 1.35, .10, 3.7, 2.7), 't_atas': (2.15, .05, 1.35, 2.2, .10, 2.7)}; [balok([v], m['hj'], None, 'dinding_t') for k, v in W_.items() if k not in tanpa]
        if 't_bawah' not in tanpa: balok([(-.555, -3.65, 1.35, 1.09, .10, 2.7), (2.235, -3.65, 1.35, 2.13, .10, 2.7), (.58, -3.65, 2.41, 1.18, .10, .58)], m['hj'], None, 'dinding_t'); s.pd = P.pintu(.58, -3.65, 0, putar=180, gaya='panel', warna=(.120, .062, .032), ukuran=(1.05, 2.05), ayun='dalam')
        if 't_kanan' not in tanpa: balok([(3.189, q, .47, .022, .110, .94) for q in np.arange(-3.54, -.04, .116)], m['pn'], None, 'panel_t')
        if 'plafon' not in tanpa: balok([(1.1, -1.8, 2.73, 4.3, 3.6, .06)], m['pf'], None, 'plafon_t')
        s.mj = P.meja(2.02, -1.75, 0, putar=90, gaya='kayu', warna='jati', ukuran=(1.25, .72, .74)); s.k1 = P.kursi(2.90, -1.75, 0, putar=-90, gaya='makan'); s.k2 = P.kursi(1.20, -1.75, 0, putar=90, gaya='makan'); s.k3 = P.kursi(2.02, -.72, 0, putar=0, gaya='makan'); s.dp = P.meja(-.68, -2.55, 0, putar=90, gaya='dapur', ukuran=(1.7, .56, .82)); P.kompor(-.68, -2.95, s.dp.atas, putar=90); P.rak(-.86, -2.2, 1.55, putar=90, gaya='dinding', isi=True); P.galon(-.70, -1.35, 0, putar=90)
        s.lt = P.lampu(2.0, -1.75, 2.70, gaya='bohlam', kuat=.75 if malam else .35); light('AREA', (.4, -2.3, 2.55), 14 if malam else 62, BR if malam else PGJ, 1.0, target=(.6, -2.0, 0), gl=False)
class Kamar:
    """Kamar 3x3: x -1.5..1.5, y 0..3. Pintu di dinding y=0 (x -.75), membuka ke dalam. gaya 'nisa' | 'dewi' | 'ratmi' (dicerminkan, perabot dan warna lain)."""
    def __init__(s, gaya='nisa', malam=True, buka=0, lampu=1.0, tanpa=(), kosong=False, luar_=1.0, tirai=0):
        m = s.m = bhn(); malam_k_(.004) if malam else siang_k_(.003); q = s.q = 1 if gaya == 'nisa' else -1; s.gaya = gaya; W_ = m[{'nisa': 'kr', 'dewi': 'kd', 'ratmi': 'kt'}[gaya]]; X = -.75 * q; s.XP = X; LB = .945
        if 'depan' not in tanpa: a, b = X - LB / 2, X + LB / 2; balok([((a - 1.5) / 2, -.05, 1.35, a + 1.5, .10, 2.7), ((b + 1.5) / 2, -.05, 1.35, 1.5 - b, .10, 2.7), (X, -.05, 2.41, LB, .10, .58)], W_, None, 'dinding_d')
        if 'belakang' not in tanpa: balok([(-1.08, 3.05, 1.35, .84, .10, 2.7), (1.08, 3.05, 1.35, .84, .10, 2.7), (0, 3.05, .45, 1.32, .10, .90), (0, 3.05, 2.41, 1.32, .10, .58)], W_, None, 'dinding_b')
        [balok([(k * 1.55, 1.5, 1.35, .10, 3.2, 2.7)], W_, None, 'dinding_s') for k, nm in ((-1, 'kiri'), (1, 'kanan')) if nm not in tanpa]
        if 'plafon' not in tanpa: balok([(0, 1.5, 2.73, 3.2, 3.2, .06)], m['pf'], None, 'plafon_k')
        balok([(-1.5 + .15 * i + .075, 1.5, -.03, .146, 3.0, .062) for i in range(20)], m['ky'], None, 'lantai_k'); s.p = P.pintu(X, -.05, 0, putar=180, gaya='polos', warna=(.150, .082, .042), ayun='dalam', buka=buka, engsel='kiri' if q > 0 else 'kanan') if 'depan' not in tanpa else None
        if 'belakang' not in tanpa: s.j = P.jendela(0, 3.05, 0, putar=0, gaya='kaca', warna=(.130, .072, .038), sengkang=.95); s.g = P.gorden(0, 2.955, .82, lebar=1.45, tinggi=1.36, warna={'nisa': 'krem', 'dewi': 'abu', 'ratmi': 'merah tua'}[gaya], buka=tirai)
        s.XK = .95 * q; s.ZK = .42
        if 'kasur' not in tanpa: s.ks = P.kasur(s.XK, 1.93, 0, gaya='dipan', ukuran=(1.02, 1.98, s.ZK), sprei={'nisa': (.30, .36, .36), 'dewi': (.16, .19, .27), 'ratmi': (.34, .22, .15)}[gaya], jumlah_bantal=1); s.ZK = s.ks.atas
        if not kosong: P.lemari(-1.22 * q, 2.38, 0, putar=90 * q, gaya='kecil' if gaya == 'nisa' else 'kayu', warna={'nisa': 'jati', 'dewi': 'cokelat tua', 'ratmi': 'jati'}[gaya], ukuran=(.72, .44, 1.15 if gaya == 'nisa' else 1.75)); s.kr = P.kursi(-1.18 * q, 1.35, 0, putar=90 * q, gaya='makan')
        if gaya == 'dewi': P.alas(-.15, 1.4, 0, gaya='karpet', warna=(.17, .075, .065), ukuran=(1.0, 1.3))
        s.kp = empty('kipas', (0, 1.5, 2.42)); s.kp['tempel'] = 1; lg = mat('kipas_l', (.16, .14, .11), .4, metal=.3); tube([(0, 0, .28), (0, 0, .02)], .014, lg, s.kp, 10); ball((0, 0, 0), (.085, .085, .05), lg, s.kp, 3); s.kb = empty('baling', (0, 0, -.02), s.kp); s.kb['tempel'] = 1
        for i in range(4): e = empty('bilah', (0, 0, 0), s.kb); e.rotation_euler.z = i * pi / 2; o = balok([(.34, 0, 0, .50, .115, .010)], mat('bilah_k', (.060, .034, .018), .5), e, 'bilah_b', .004); o.rotation_euler.x = .16
        s.lp = P.lampu(.55 * -q, 1.1, 2.70, gaya='bohlam', kuat=(.55 if malam else .22) * lampu) if lampu > 0 else None
        if malam: light('AREA', (.3, 4.6, 2.6), 130 * luar_, BU, .8, target=(0, 1.6, .4), gl=False); light('AREA', (0, 1.6, 2.6), 9 * luar_, BR, 1.2, target=(0, 1.6, 0), gl=False)
        else: light('AREA', (.3, 4.6, 2.6), 300 * luar_, PGJ, 1.2, target=(0, 1.4, .4), gl=False); light('AREA', (0, 1.6, 2.62), 34 * luar_, PGJ, 1.6, target=(0, 1.6, 0), gl=False)
    def update(s, t, laju_=1.0): s.kb.rotation_euler.z = t * 5.2 * laju_
class Depan:
    """Halaman depan kos: rumah di y=0 menghadap -y, gerbang besi di y=-7."""
    def __init__(s, malam=False, gerbang=80, pintu=0, lampu=1.0):
        m = s.m = bhn(); suasana(.018, (.0105, .0195, .0250), (.0130, .0230, .0360)) if malam else suasana(.008, (.150, .170, .168), (.205, .238, .246)); MU.tanah(-8, 8, -13, .1, lambda x, y: abs(x) < .85 or y > -1.7 or y < -7.0, 5, 4200); cd = mat('dinding_kos', (.235, .315, .240), .88, color2=(.150, .215, .165), nscale=1.3, bump=.3, bscale=16); gt = mat('genteng_k', (.150, .070, .044), .85, color2=(.066, .042, .032), nscale=3, bump=.5, bscale=14)
        balok([(-2.62, .05, 1.45, 4.2, .12, 2.9), (2.62, .05, 1.45, 4.2, .12, 2.9), (0, .05, 2.52, 1.06, .12, .76)], cd, None, 'dinding_r'); balok([(q * (.60 + .118 * i), -.022, .45, .110, .022, .90) for q in (-1, 1) for i in range(34)], m['pn'], None, 'panel_r'); s.p = P.pintu(0, .05, 0, putar=180, gaya='panel', warna=(.120, .062, .032), ukuran=(.95, 2.05), ayun='dalam', buka=0)
        for x in (-2.3, 2.3): P.jendela(x, .0, 0, putar=180, gaya='kaca', warna=(.110, .060, .032), sengkang=.98, tirai='krem', cahaya='sore' if malam and lampu else None)
        balok([(0, -.85, .035, 6.6, 1.7, .07)], tegel(), None, 'lantai_teras'); balok([(x, -1.6, 1.3, .12, .12, 2.6) for x in (-3.1, -1.05, 1.05, 3.1)], m['pn'], None, 'tiang_t'); V, F = [], []
        for i in range(34): x = -5.0 + i * .305; j = len(V); V += [(x + a * .150, -2.0 if b < 0 else 2.6, (2.62 if b < 0 else 4.7) + .035 * (1 - a * a)) for b in (-1, 1) for a in (-1, -.5, 0, .5, 1)]; F += [(j + k, j + k + 1, j + k + 6, j + k + 5) for k in range(4)]
        mesh('atap', V, F, gt); balok([(0, -2.0, 2.60, 10.2, .05, .14)], m['pn'], None, 'lis_a'); P.kursi(-1.9, -.40, .07, putar=0, gaya='bangku', warna='cokelat tua'); P.pot(1.45, -1.35, .07, tanaman='lidah mertua'); P.pot(-2.85, -1.35, .07, tanaman='puring', seed=3)
        s.pg = P.pagar(0, -7.0, 0, gaya='besi', panjang=13, tinggi=1.7, gerbang=1.7, buka=gerbang); s.ph = [P.pohon(-5.2, -4.2, gaya='pisang', seed=2), P.pohon(5.4, -5.0, gaya='rindang', seed=4, tinggi=5.0), P.pohon(-5.8, 5.5, gaya='rindang', seed=7, tinggi=6.5)]; s.tn = balok([(0, 0, 1.55, .9, .030, .26)], mat('papan_nama', (.32, .27, .18), .7), None, 'papan_nama'); s.tn.location = (2.1, -6.94, .25); q = teks('KOS PUTRI', .13, mat('cat_n', (.05, .10, .07), .6), None, (2.1, -6.962, 1.80)); q['tempel'] = 1
        if malam: light('AREA', (6, -13, 10), 1050, BU, 3.5, target=(0, -4, .8), gl=False); light('AREA', (-5, -9, 9), 520, BU, 4, target=(0, -4, .5), gl=False); P.lampu(0, -.9, 2.62, gaya='bohlam', kuat=.30 * lampu)
        else: light('AREA', (-6, -11, 10), 1700, (.92, .96, 1), 5, target=(0, -3, .8), gl=False); light('AREA', (6, -9, 8), 700, (.78, .87, .96), 5, target=(0, -3, 1), gl=False)
    def update(s, t): [p.angin(t, .5) for p in s.ph]
def koper():
    e = empty('koper'); e['tempel'] = 1; k = mat('koper_b', (.060, .100, .135), .45, bump=.2, bscale=90, coat=.2); h = mat('koper_h', (.02, .02, .022), .4); balok([(0, 0, .33, .38, .22, .54)], k, e, 'koper_k', .035); balok([(0, q * .112, z, .30, .006, .018) for q in (-1, 1) for z in (.20, .46)], h, e, 'koper_g', .002); [ball((a * .15, b * .07, .030), (.018, .028, .030), h, e, 3) for a in (-1, 1) for b in (-1, 1)]; [tube([(q * .10, 0, .58), (q * .10, 0, .86)], .008, h, e, 8) for q in (-1, 1)]; tube([(-.115, 0, .865), (.115, 0, .865)], .013, h, e, 10); return e
def kunci_cincin(n=4):
    e = empty('kunci_c'); e['tempel'] = 1; m = mat('kuningan_k', (.55, .38, .12), .3, metal=.8); torus(.024, .0024, m, e, (0, 0, 0), 'Y', 28, 8)
    for i in range(n): a = -.9 + 1.8 * i / max(1, n - 1); q = empty('ank', (0, 0, 0), e); q.rotation_euler.y = a * .55; torus(.0085, .0028, m, q, (0, 0, -.034), 'Y', 20, 8); tube([(0, 0, -.042), (0, 0, -.082)], .0026, m, q, 8); balok([(.005, 0, -.070, .009, .002, .006), (.005, 0, -.079, .009, .002, .006)], m, q, 'gigi_k', .0005)
    return e
def duduk_k(n, t, k, nm='sitting-idle', maju=0): p = k.e.location; duduk_tepi(n, nm, t, p.x, p.y, k.duduk, math.radians(k.putar), tepi=k.tepi); maju and n.putar('spine_02', maju); upd()
def tepi_kasur(n, t, K, y=1.5): """Duduk di tepi kasur menghadap tengah kamar."""; q = K.q; duduk_tepi(n, 'sitting-idle', t, K.XK - q * (.51 - .23), y, K.ZK + .025, -q * pi / 2, tepi=.23); upd()
def pangkuan(n): [paha(n, k) for k in 'lr']
