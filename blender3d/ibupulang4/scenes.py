"""Ibu Pulang Part 4. Rumah, pintu jebol, makam, tokoh, pocong dari ibupulang3; Bu Narti dan teras siang dari ibupulang1.
Baru: bungkusan batik berisi papan (tulisan hanya ada di model s16b), biru sampai dagu Bapak, lengan kanan lemas, lemari kecil di pintu kamar, pelukan dari belakang."""
import os, sys, math, json, random, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _muat(nama, set_):
    if nama not in sys.modules: sp = importlib.util.spec_from_file_location(nama, f'{B}/{set_}/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules[nama] = m_; sp.loader.exec_module(m_)
    return sys.modules[nama]
IP3 = _muat('ibu_p3', 'ibupulang3'); from ibu_p3 import *; P1 = IP3.P1; IP2 = IP3.IP2; muat(os.path.join(B, 'ibupulang4'))
import kit, bpy, bmesh, numpy as np; from kit import *; from alat import *; from mathutils import Vector, Matrix; from mathutils.bvhtree import BVHTree
from pose import gerak, jalan, duduk_di, duduk_tepi, lepas, laju
pi, sin, cos = math.pi, math.sin, math.cos; UP = Vector((0, 0, 1)); PGR = (.84, .92, .96)
def DUR(nm, lain=3.0):
    p = os.path.join(B, 'ibupulang4', 'rencana.json'); return next((x['n'] / 30 for x in json.load(open(p))['shots'] if x['id'] == nm), lain) if os.path.exists(p) else lain
def upd(): bpy.context.view_layer.update()
# ---------- bahan dan benda baru
def batik():
    m = mat('batik', (.12, .06, .028), .85, bump=.25, bscale=70); nt = m.node_tree; N, L = nt.nodes, nt.links
    if 'motif' in N: return m
    p = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); tc = N.new('ShaderNodeTexCoord'); v = N.new('ShaderNodeTexVoronoi'); v.name = 'motif'; v.inputs['Scale'].default_value = 17; v.inputs['Randomness'].default_value = .25; L.new(tc.outputs['Object'], v.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; E = r.color_ramp.elements; E[0].position = 0; E[0].color = (.42, .29, .14, 1); E[1].position = .13; E[1].color = (.060, .026, .012, 1)
    for x, c in ((.26, (.36, .23, .10, 1)), (.33, (.105, .046, .020, 1)), (.47, (.27, .15, .062, 1)), (.53, (.085, .038, .017, 1))): q = E.new(x); q.color = c
    L.new(v.outputs['Distance'], r.inputs[0]); L.new(r.outputs[0], p.inputs['Base Color']); return m
def papan_datar(e, nama=None):
    """Papan makam rebah: panjang di x (puncak +x), muka ke +z."""
    b = empty('papan4', (-.30, 0, 0), e); b.matrix_local = Matrix(((0, 0, 1, -.30), (-1, 0, 0, 0), (0, -1, 0, 0), (0, 0, 0, 1))); papan(b)
    if nama: t = teks(nama, .078, mat('cat_h', (.012, .011, .010), .6), b, (0, -.0145, .37)); t['tempel'] = 1
    return b
def simpul(e, z=.036):
    m = batik(); [ball((x, y, z), (.030, .024, .018), m, e, 3) for x, y in ((-.012, 0), (.014, .006))]; [tube([(0, 0, z), (.035 * a, .030 * b, z + .024), (.075 * a, .055 * b, z + .004), (.105 * a, .070 * b, z - .010)], .0105, m, e, 10, [1, 1.3, 1.5, .5]) for a, b in ((1, 1), (-1, 1), (1, -1), (-1, -1))]
def _pw(x, k): return np.sign(x) * np.abs(x) ** k
def Bungkus():
    """Papan terbungkus rapat; hanya puncak kayunya yang terlihat. Asal di tengah, panjang di x."""
    e = empty('bungkusan'); e['tempel'] = 1; papan_datar(e)
    def f(S, T): X = -.312 + .555 * S; k = np.clip(np.minimum(S / .05, (1 - S) / .05), 0, 1) ** .5; w = 1 + .035 * np.sin(X * 60 + T * 3) * np.sin(T * 5); return np.stack([X, (.040 + .110 * k) * _pw(np.cos(T), .45) * w, (.010 + .018 * k) * _pw(np.sin(T), .55) * w + .003 * np.sin(X * 90 + T * 2)], -1).reshape(-1, 3)
    lathe('kain_b', f, 72, 60, batik(), e, .003); lathe('ikat_b', lambda S, T: np.stack([-.018 + .036 * S + .004 * np.sin(T * 4), .160 * _pw(np.cos(T), .45), .034 * _pw(np.sin(T), .55)], -1).reshape(-1, 3), 72, 4, batik(), e, .003); simpul(e); return e
class Buka_:
    """Papan rebah di atas kain batik; tutup = lembar kain yang menutup bagian bertulisan (x > -.02)."""
    def __init__(s, nama=None):
        s.e = empty('bukaan'); s.e['tempel'] = 1; papan_datar(s.e, nama); g = np.random.default_rng(4); U, V = 60, 44; X, Y = np.meshgrid(np.linspace(-.40, .37, U), np.linspace(-.29, .27, V), indexing='ij'); s.F = [(i * V + j, (i + 1) * V + j, (i + 1) * V + j + 1, i * V + j + 1) for i in range(U - 1) for j in range(V - 1)]; Z = -.018 + .006 * np.sin(X * 27 + Y * 11) * np.sin(Y * 23 - X * 7) * (np.maximum(np.abs(X), np.abs(Y) * 1.6) > .26) + .003; X = X + .012 * np.sin(Y * 19); Y = Y + .012 * np.sin(X * 17); o = mesh('kain_alas', np.stack([X, Y, Z], -1).reshape(-1, 3), s.F, batik(), s.e); o['tempel'] = 1; s.U, s.V = 56, 34; s.G = [(i * s.V + j, (i + 1) * s.V + j, (i + 1) * s.V + j + 1, i * s.V + j + 1) for i in range(s.U - 1) for j in range(s.V - 1)]
        s.t = mesh('kain_tutup', np.zeros((s.U * s.V, 3)), s.G, batik(), s.e); s.t['tempel'] = 1; q = s.t.modifiers.new('tebal', 'SOLIDIFY'); q.thickness = .003; s.b = mesh('kain_bawah', np.zeros((s.U * s.V, 3)), s.G, batik(), s.e); s.b['tempel'] = 1; q = s.b.modifiers.new('tebal', 'SOLIDIFY'); q.thickness = .003; s.tutup(0); s.bawah(0)
    def _isi(s, o, P): o.data.vertices.foreach_set('co', P.astype(np.float32).ravel()); o.data.update()
    def _lembar(s, X0, X1, q):
        """Kain dilipat ke arah -y: bagian yang sudah tersibak (dari tepi +y) menggulung ke belakang."""
        x, v = np.linspace(X0, X1, s.U), np.linspace(-.215, .200, s.V); X, Y = np.meshgrid(x, v, indexing='ij'); Z = .0165 + .0035 * np.sin(X * 41 + Y * 13) * np.sin(Y * 29) - .030 * np.clip((np.abs(Y) - .137) / .05, 0, 1); lp = .200 - .62 * q + .016 * np.sin(X * 21) * min(1, q * 6); d = np.maximum(0, Y - lp); R = .017; a = np.minimum(d / R, pi); Yn = np.where(d > 0, lp + R * np.sin(a) - np.maximum(0, d - pi * R), Y); Zn = np.where(d > 0, np.maximum(Z, .0165) + R * (1 - np.cos(a)) + .004 * np.sin(X * 37 + d * 30), Z); t = np.clip((-.137 - Yn) / .06, 0, 1) if q > .02 else 0; return np.stack([X, Yn, Zn - .030 * t * (d > 0)], -1).reshape(-1, 3)
    def tutup(s, q): s._isi(s.t, s._lembar(-.045, .335, q))
    def bawah(s, q): s._isi(s.b, s._lembar(-.350, -.030, q))
def lemari_k(x=1.215, y=2.12):
    """Lemari kecil pengganjal pintu kamar; muka ke +x."""
    m = bh(); e = empty('lemari_k', (x, y, 0)); balok([(0, 0, .47, .33, .70, .82), (0, 0, .895, .36, .74, .035)], m['kj'], e, 'lemari_kb', .008); balok([(a * .13, b * .31, .03, .045, .045, .06) for a in (-1, 1) for b in (-1, 1)], m['kg'], e, 'kaki_lk', .004); balok([(.170, q * .168, .47, .014, .320, .72) for q in (-1, 1)], m['kp'], e, 'pintu_lk', .006); balok([(.180, q * .168, .47, .008, .200, .56) for q in (-1, 1)], m['kj'], e, 'panel_lk', .006); [ball((.190, q * .035, .50), .012, m['kn'], e, 3) for q in (-1, 1)]; return e
def bantal(x, y, z=.215):
    e = empty('bantal4', (x, y, z)); e['tempel'] = 1
    def f(S, T): r = np.sin(np.clip(S, .001, .999) * pi) ** .35; return np.stack([-.30 + .60 * S, .205 * r * _pw(np.cos(T), .6), .058 * r * _pw(np.sin(T), .8) + .004 * np.sin(S * 23 + T * 2)], -1).reshape(-1, 3)
    lathe('bantal_l', f, 48, 36, bh()['pu'], e, .003); return e
def tanpa_bantal(): [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith('bantal') and not o.name.startswith('bantal_l')]
# ---------- tokoh
def biru_dagu(n, kuat=1.0):
    """Biru merata dari pangkal leher sampai dagu, tepinya tidak rata."""
    o = n.o['kulit']; me = o.data; ts, tl = me.texspace_size.copy(), me.texspace_location.copy(); m = o.data.materials[0].copy(); m.name = 'kulit_dagu'; o.data.materials[0] = m; nt = m.node_tree; N, L = nt.nodes, nt.links; p = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); s0 = p.inputs['Base Color'].links[0].from_socket
    def mt(op, a, b_=None, c=None):
        q = N.new('ShaderNodeMath'); q.operation = op
        for i, x in enumerate((a, b_, c)):
            if x is not None: L.new(x, q.inputs[i]) if hasattr(x, 'node') else q.inputs[i].__setattr__('default_value', x)
        return q.outputs[0]
    tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sx.inputs[0]); X, Z = (mt('MULTIPLY_ADD', sx.outputs[i], 2 * ts[i], tl[i] - ts[i]) for i in (0, 2)); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 34; nz.inputs['Detail'].default_value = 3; L.new(tc.outputs['Generated'], nz.inputs['Vector']); Z = mt('ADD', Z, mt('MULTIPLY', mt('SUBTRACT', nz.outputs[0], .5), .040)); r = N.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; L.new(Z, r.inputs[0]); r.inputs[1].default_value = n.m['mz'] - .026; r.inputs[2].default_value = n.m['mz'] - .002; r.inputs[3].default_value = 1; r.inputs[4].default_value = 0; f = mt('MULTIPLY', r.outputs[0], mt('LESS_THAN', mt('ABSOLUTE', X), .16)); f = mt('MULTIPLY', f, mt('MULTIPLY_ADD', nz.outputs[0], .30, .68 * kuat)); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(f, x.inputs[0]); L.new(s0, x.inputs[6]); x.inputs[7].default_value = (.022, .030, .110, 1); L.new(x.outputs[2], p.inputs['Base Color'])
def bapak4(loc=(0, 0, 0), rz=0): n = bapak(loc, rz); leher(n); biru_dagu(n); kerah(n, 1.1); return n
BL = (-2.05, 1.75)      # Bapak terbaring: kepala ke +y
def baring(n, t, x=BL[0], y=BL[1]):
    gerak(n, 'laytoidle', 0, _f=0); n.r.rotation_euler = (0, 0, 0); n.r.location.x, n.r.location.y = x, y; g = n.__dict__.get('alas_b')
    if g is None:
        n.r.location.z = 0; upd(); dg = bpy.context.evaluated_depsgraph_get(); lo = 9
        for q in ('kulit', 'baju', 'bawahan'): o = n.o[q].evaluated_get(dg); me = o.to_mesh(); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); W_ = np.array(o.matrix_world); lo = min(lo, float(np.percentile(v.reshape(-1, 3) @ W_[2, :3] + W_[2, 3], .4))); o.to_mesh_clear()
        g = n.alas_b = .012 - lo
    n.r.location.z = g; w = .5 + .5 * sin(t * 2.4); n.putar('spine_03', -3.2 * w); n.kepala(x=10 + 2.0 * w, z=0); [n.rileks(k, .6) for k in 'lr']; n.ekspresi(kedip=1, sedih=.25); n.rambut(t, 0)
def selimut_b(n): n.o['celana'] = n.o['bawahan']; S = Kain([n], BL[0] - .52, BL[0] + .52, BL[1] - 1.05, BL[1] + .62, .012); n.o.pop('celana'); S.atas(BL[1] + .42); return S
def tikar(): o = balok([(BL[0], BL[1] - .02, .004, .98, 1.95, .008)], mat('tikar', (.27, .21, .11), .8, color2=(.17, .13, .07), nscale=30, stretch=(1, 8, 1), bump=.5, bscale=90), None, 'tikar'); o['tempel'] = 1; o = balok([(BL[0], BL[1] + .73, .035, .46, .28, .055)], bh()['pu'], None, 'bantal_l', .024); o['tempel'] = 1
def lemas(n): n.rileks('r', .25)
BD, LB = (-.10, .36), (.47, .40); LBr = yaw((*LB, 0), (-.10, .24, 0))
def duduk_b(p, t, rz=pi): gerak(p, 'sit-ground-idle', t); p.r.rotation_euler = (0, 0, rz); p.r.location.x, p.r.location.y = BD; p.putar('spine_02', -3)
def jongkok_l(n, t, cond=26, at=None): n.diam(t); berlutut(n, *(at or LB), LBr, cond); [n.rileks(k) for k in 'lr']
def berdua(k=.55, laras_=True, **a):
    H, f = jebol(k=k, **a); p = bapak3((0, 0, 0), pi); n = laras3((*LB, 0), LBr) if laras_ else None; isi((-1.6, 1.9, 1.7), (.05, .4, .6), 13, KN, .6); isi((-.4, 2.3, 1.9), (.1, .4, .6), 9, BR, .7); return H, f, p, n
def pegang_bahu(n, p, t, k=1.0):
    """Dua tangan Laras di bahu kanan dan lengan atas kanan Bapak."""
    upd(); S = titik(p, 'upperarm_r', False); E = titik(p, 'lowerarm_r', False); n.letak('r', S + Vector((.030, .035, .062)), (-.75, -.60, -.12), (-.15, -.10, -1), siku=(-.2, .6, -.9)); n.jari('r', 26 + 6 * k, 18); n.letak('l', S.lerp(E, .45) + Vector((.062, .030, .0)), (-.35, -.85, .20), (-1, .1, 0), siku=(.9, .3, -.5)); n.jari('l', 30, 20)
# ---------- pelukan
LP, YP = 2.44, 1.62
def panjang_lengan(m, k=1.55):
    for q in 'lr':
        for b in ('upperarm_', 'lowerarm_'): m.r.pose.bones[b + q].scale = (1, k, 1); m.r.data.bones[b + q].inherit_scale = 'NONE'
        m.r.data.bones['hand_' + q].inherit_scale = 'NONE'; m.tg[q]['l1'] *= k; m.tg[q]['l2'] *= k
class Peluk:
    """Laras duduk di tepi kasur menghadap pintu (-x); Dimas berlutut di belakangnya, dua lengan melingkar di pinggang, jari bertaut di perut."""
    def __init__(s, kb=.32, kuat=1.0, lem=True, **a):
        s.R = malam_k(kb, **a); pintu_kamar(0); s.lm = lemari_k() if lem else None; s.n = laras3((LP, YP, .16), -pi / 2); s.m = dimas((LP + .3, YP, .16), -pi / 2); panjang_lengan(s.m); s.P = None; isi((1.65, .45, 1.8), (2.45, 1.6, .6), 8 * kuat, KN, .5); isi((1.5, 2.6, 1.9), (2.45, 1.6, .6), 7 * kuat, BR, .6)
    def laras(s, t, x=12, z=0, y=0, condong=12):
        n = s.n; duduk_k(n, t * .25, LP, YP, -pi / 2); n.putar('spine_01', condong * .5); n.putar('spine_02', condong * .5); n.kepala(x=x, z=z, y=y); [lutut_tangan(n, k) for k in 'lr']; n.rileks('r', .3)
    def dimas(s, t, naik=0, sisi=-.035, erat=0, x=8, z=0, y=0, rebah_=0):
        """naik 0 = kepala rendah di punggung, 1 = dagu di bahu kiri Laras. erat = jari mengencang."""
        n, m = s.n, s.m; upd(); sp = titik(n, 'spine_03', False)
        if s.P is None:
            dg = bpy.context.evaluated_depsgraph_get(); s.T = []
            for q in ('baju', 'celana'): o = n.o[q].evaluated_get(dg); me = o.to_mesh(); s.T.append(BVHTree.FromPolygons([o.matrix_world @ v.co for v in me.vertices], [tuple(f.vertices) for f in me.polygons])); o.to_mesh_clear()
            z0 = titik(n, 'pelvis', False).z + .165; hit = lambda y_, z_, dr=1: next((q[0].x for q in [s.T[0].ray_cast(Vector((2.45 - dr * 1.0, y_, z_)), Vector((dr, 0, 0)))] if q[0] is not None), 2.45); s.P = [Vector((min(hit(YP + d, z0 + e), hit(YP, z0 + e)), YP + d, z0 + e)) for d, e in ((.030, -.022), (-.030, .022))]; s.bk = hit(YP, sp.z + .06, -1)
        m.diam(0); a = 20 - 12 * naik; ln = 12 + 6 * naik
        for q, g in (('l', 1), ('r', -1)): m.putar('thigh_' + q, -a, 7 * g); m.putar('calf_' + q, 88 + a - 4); m.putar('foot_' + q, 55)
        m.putar('spine_01', ln * .4); m.putar('spine_02', ln * .35); m.putar('spine_03', ln * .25); m.kepala(x=x - ln * .9, z=z, y=y); m.r.rotation_euler.z = -pi / 2; m.r.location = (0, 0, 0); upd(); kn = min(titik(m, 'calf_' + q, False).z for q in 'lr'); c = titik(m, 'spine_03', False); hs = m.r.location; m.r.location = (s.bk + .135 - .045 * naik - c.x, YP + sisi - c.y, .16 + .058 - kn); upd()
        for (q, g), P in zip((('r', 1), ('l', -1)), s.P): m.letak(q, P + Vector((-.030 + .004 * erat, 0, 0)), (-.30 + .1 * erat, -g, -.10 * g), (1, -.15 * g, 0), siku=(.35, g, -.25)); m.jari(q, 14 + 20 * erat, 12)
        return m
# ---------- s01-s04 malam Kamis
def s01a():
    H, f, p, n = berdua(tanpa=('kiri',)); c = Cam(40)
    def u(t, d): f(t); g = sin(t * 9.5) * (.55 + .45 * sin(t * 2.1)); duduk_b(p, t * .3); p.putar('spine_03', 3.5 * g, 0, 5 * g); p.kepala(x=20 - 5 * g, z=6 * g); upd(); [lutut_tangan(p, k) for k in 'lr']; p.ekspresi(sedih=.6, takut=.4, kedip=kd(t, 2)); jongkok_l(n, 0); n.putar('spine_03', 2.5 * g); n.kepala(x=10, z=-6); pegang_bahu(n, p, t); n.ekspresi(marah=.45, takut=.45, sedih=.3, kedip=kd(t)); p.rambut(t, 0); n.rambut(t, .25); a, b = shake(t, .006); e = ease(t / d); c.at((-1.72 + .08 * e + a, 1.72 - .05 * e, 1.02 + b), (.12, .46, .56))
    return u
def s01b():
    H, f, p, _ = berdua(laras_=False); muka(p, 6, (-.6, .5, .3), KN); c = Cam(58)
    def u(t, d): f(t); duduk_b(p, t * .3); p.kepala(x=16 + 3 * ease(t / 1.2), z=0); lirik(p, 0, -.0022); p.ekspresi(bicara=.10 + .07 * sin(t * 23) * sin(t * 7), sedih=.65, takut=.45, kedip=.25); p.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); muka_k(c, p, pi, 52, 1.30 - .10 * e, -.06 + b, .02, (a, 0))
    return u
def s02a():
    H, f, p, n = berdua(tanpa=('sekat',)); muka(p, 5, (-.3, .6, .35), KN); c = Cam(50)
    def u(t, d): f(t); duduk_b(p, t * .3); q = ease((t - .1) / .5); p.kepala(x=4, z=-58 * q); upd(); [lutut_tangan(p, k) for k in 'lr']; ucap_tokoh(p, 'BAPAK', 's02a', t, sedih=.7, takut=.35); p.rambut(t, 0); jongkok_l(n, t * .3); n.kepala(x=6, z=-6); pegang_bahu(n, p, t); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); h = titik(p, 'head', False); c.at((.78 + a, 1.55 - .05 * e, 1.10 + b), (h.x + .13, h.y, h.z - .06))
    return u
def s02b():
    H, f, p, n = berdua(k=.45); c = Cam(33)
    def u(t, d): f(t); H.R.p.rotation_euler.z = 1.38 + .11 * sin(t * 2.0); duduk_b(p, t * .3); p.kepala(x=6, z=-40); p.rambut(t, 0); jongkok_l(n, t * .3); n.kepala(x=0, z=-34 * ease((t - .3) / .7)); pegang_bahu(n, p, t); n.rambut(t, .2); e = ease(t / d); c.at((-.10 - .06 * e, 3.55 - .30 * e, 1.40), (-.42, .1, .92))
    return u
def s02c():
    H, f, p, _ = berdua(laras_=False); muka(p, 6, (.5, .6, .3), KN); c = Cam(60)
    def u(t, d): f(t); duduk_b(p, t * .3); p.kepala(x=8 + 6 * ease((t - .9) / .6), z=-34); lirik(p, -.0012, -.0010); ucap_tokoh(p, 'BAPAK', 's02c', t, sedih=.8, takut=.35); p.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); muka_k(c, p, pi, 22, 1.26 - .10 * e, .02 + b, .02, (a, 0))
    return u
def s03a():
    H, f, p, n = berdua(); isi((-.3, 1.2, 1.3), (.05, .25, .6), 4, (.86, .92, 1), .3); c = Cam(56)
    def u(t, d): f(t); duduk_b(p, t * .3); p.kepala(x=18); p.rambut(t, 0); jongkok_l(n, t * .3); pegang_bahu(n, p, t); g = ease((t - .4) / .6); n.jari('r', 20 + 16 * g + 2 * sin(t * 31), 14 + 8 * g); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); w = titik(n, 'hand_r', False); c.at((w.x - .40 + .06 * e + a, w.y + .52, w.z + .36 + b), (w.x - .02, w.y - .03, w.z - .02))
    return u
def s03b():
    H, f = jebol(tanpa=('belakang_t',), k=.7); noda_lantai(JJ); isi((-2.0, 3.4, 2.0), (-.6, 1.2, .6), 10, BU, .9); isi((.2, 3.4, 1.9), (-.6, 1.2, .8), 9, KN, .7); c = Cam(33)
    def u(t, d): f(t); H.R.p.rotation_euler.z = 1.45 + .06 * sin(t * 1.7); e = ease(t / d); c.at((-.95 + .75 * e, 4.35 - .25 * e, 1.75), (-.72 + .55 * e, .95 + .35 * e, .72))
    return u
def s04a():
    H, f, p, n = berdua(); muka(n, 6, (-.6, .4, .3), KN); c = Cam(56); psi = LBr
    def u(t, d): f(t); duduk_b(p, t * .3); p.kepala(x=6, z=-40); p.rambut(t, 0); jongkok_l(n, t * .3, 20); n.kepala(x=4, z=-4); pegang_bahu(n, p, t); ucap(n, 's04a', t, takut=.45, marah=.30, sedih=.2); n.rambut(t, .1); a, b = shake(t, .005); e = ease(t / d); muka_k(c, n, psi, -56, 1.34 - .10 * e, .02 + b, .04, (a, 0))
    return u
def s04b():
    H, f, p, _ = berdua(laras_=False); muka(p, 8, (.2, .6, .25), KN); c = Cam(92)
    def u(t, d): f(t); duduk_b(p, t * .3); q = ease((t - .25) / .7); p.kepala(x=6, z=-8 - 12 * q); lirik(p, .0010 - .0052 * q, 0); p.ekspresi(takut=.75, sedih=.4, kedip=1 if .12 < t < .22 else 0); p.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, p, pi, 30, 1.12 - .06 * e, .03 + b, .055, (a, 0))
    return u
def s04c():
    H, f, p, n = berdua(tanpa=('kiri',)); c = Cam(40); P0 = Vector((BD[0], .29, .10))
    def u(t, d):
        f(t); q = min(1, max(0, (t - .15) / .75)); q = q * q * (1.4 - .4 * q); g = .05 * math.exp(-max(0, t - .9) * 6) * sin(max(0, t - .9) * 18); duduk_b(p, 0); p.putar('spine_02', 6 * q, -7 * q); p.kepala(x=16 * q, z=-10, y=-18 * q); th = math.radians(52 * q) * (1 - g); M_ = Matrix.Translation(P0 + Vector((-.11 * q, .04 * q, .125 * q))) @ Matrix.Rotation(th, 4, 'Y') @ Matrix.Translation(-P0) @ Matrix.Translation((BD[0], BD[1], p.r.location.z)) @ Matrix.Rotation(pi, 4, 'Z') @ Matrix.Diagonal((*p.r.scale, 1)); p.r.matrix_world = M_; upd(); p.ekspresi(kedip=min(1, .3 + q), sedih=.4); bn = p.r.pose.bones['head']; h = p.r.matrix_world @ bn.matrix @ bn.bone.matrix_local.inverted() @ Vector((0, p.m['cy'], p.m['ez'])); jongkok_l(n, 0, 24 - 8 * q, (LB[0] + .10 * q, LB[1] + .05 * q)); n.kepala(x=12 + 10 * q, z=-6); upd(); w = ease((t - .25) / .5)
        pegang_bahu(n, p, t); b0 = {k: n.ambil(k) for k in 'lr'}; n.letak('r', h + Vector((.055, .040, -.105)), (-.75, -.55, .1), (0, 0, 1), siku=(.1, .8, -.5)); n.jari('r', 20, 14); n.letak('l', h + Vector((.020, -.030, .120)), (-.9, .1, -.1), (0, 0, -1), siku=(.4, -.8, .2)); n.jari('l', 20, 14); [n.pasang_pose(k, b0[k], n.ambil(k), w) for k in 'lr']; n.ekspresi(kaget=.6 * q, takut=.7, kedip=0); p.rambut(t, 0); n.rambut(t, .3); a, b = shake(t, .007); e = ease(t / d); c.at((-1.55 + .08 * e + a, 1.95, 1.10 + b), (.15, .42, .46))
    return u
# ---------- s05 Bapak terbaring
def s05a():
    H, f = jebol(k=.55); tikar(); p = bapak4(); isi((-1.3, 2.9, 1.3), (-2.05, 2.4, .1), 4, KN, .4); isi((-1.0, 1.7, 1.4), (-2.05, 2.3, .1), 5, (.80, .90, 1), .5); c = Cam(56)
    def u(t, d): f(t); baring(p, t); a, b = shake(t, .003); e = ease(t / d); h = titik(p, 'neck_01', True); c.at((h.x + .86 - .08 * e + a, h.y - .28, .66 + b), (h.x + .02, h.y - .06, .13))
    return u
def s05b():
    H, f = jebol(k=.7, tanpa=('plafon',)); tikar(); p = bapak4(); baring(p, 0); S = selimut_b(p); x0 = BL[0] + .53; n = laras3((x0, 1.95, 0), -pi / 2); isi((-1.0, 2.6, 2.2), (-1.8, 1.9, .3), 12, KN, .6); isi((-1.7, .9, 2.0), (-1.9, 1.8, .3), 8, BR, .6); c = Cam(43)
    def u(t, d): f(t); baring(p, t); q = ease((t - .1) / 1.3); y = BL[1] + .02 + .40 * q; S.atas(y); jongkok(n, 0, x0, 1.72 + .28 * q, -pi / 2 - .15); n.putar('spine_02', 14); n.kepala(x=12, z=-8); upd(); T1, T2 = S.tepi(BL[0] + .34), S.tepi(BL[0] + .16); n.letak('l', T1 + Vector((0, -.02, .040)), (-.85, .10, -.25), (0, 0, -1), siku=(.3, -.8, .2)); n.jari('l', 34, 26); n.letak('r', T2 + Vector((.02, -.01, .045)), (-.90, .1, -.2), (0, 0, -1), siku=(.3, .8, .3)); n.jari('r', 34, 26); n.ekspresi(sedih=.7, takut=.4); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((-1.50 + .04 * e + a, 1.45, 2.30 - .06 * e + b), (-1.78, 1.93, .1))
    return u
# ---------- s06 Jumat pagi
def pagi_t(**a): R = pagi(tamu=.6, isi_=False, pintu=1.45, grendel=0, **a); return R
def s06a():
    R = pagi_t(kasur=False); kursi(*KBp, 0); n = laras3((0, 0, 0)); isi((-1.7, 1.7, 2.0), (-.1, 3.1, .8), 23, PG, .8); isi((.7, 1.5, 1.9), (-.1, 3.1, 1.0), 8, KN, .6); c = Cam(42); tj = min(DUR('s06a', 3.6) - .9, 2.3)
    def u(t, d):
        duduk_tepi(n, 'sitting-idle', t * .4, *KBp, .43, 0); n.putar('spine_02', 6); n.kepala(x=20 - 4 * ease((t - tj) / .3), z=-10); upd(); r0 = titik(n, 'calf_r', False).lerp(titik(n, 'thigh_r', False), .45) + Vector((-.01, 0, .115)); q = ease((t - .2) / 1.1); k = max(0, t - tj); jt = min(1, 4.9 * k * k / .26) if k else 0; h = .26 * q * (1 - jt) + (.018 * abs(sin(k * 16)) * math.exp(-k * 7) if jt >= 1 else 0)
        def kanan(h_): n.letak('r', r0 + Vector((.03 * h_ / .26, .02 * h_ / .26, h_)), (.30, -.80, -.55 * min(1, h_ / .1) - .05), (0, -.25, -1), siku=(-.9, .3, -.5)); n.rileks('r', .55)
        kanan(.26 * q if jt or k else h); upd(); cengkeram(n, 'l', n, 'r', (.35, -.45, -.85), q=.70, tebal=.050); L_ = n.ambil('l'); kanan(h); n.pasang_pose('l', L_); n.jari('l', 34 - 20 * ease(k / .15), 22); n.ekspresi(takut=.5 + .2 * jt, sedih=.5, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-1.12 + .06 * e + a, 1.86 + .05 * e, 1.24 + b), (-.10, 3.18, .86))
    return u
def s06b():
    R = pagi_t(tanpa=('kiri',)); kursi(*KBp, 0); n = laras3((0, 0, 0)); psi = yaw((1.02, 2.12, 0), (-.1, 3.3, 0)); m = dimas((1.02, 2.12, 0), -pi / 2 - .3); isi((-.5, 1.4, 1.7), (1.0, 2.1, .9), 14, PG, .5); isi((-1.9, 2.0, 2.1), (-.1, 3.2, .9), 22, PG, .8); c = Cam(35)
    def u(t, d): duduk_tepi(n, 'sitting-idle', t * .4, *KBp, .43, 0); n.putar('spine_03', 0, 0, 16 * ease((t - .6) / .7)); n.kepala(x=4, z=46 * ease((t - .5) / .7)); upd(); paha(n, 'l'); paha(n, 'r'); n.rileks('r', .3); n.ekspresi(takut=.45, sedih=.35, kedip=kd(t)); n.rambut(t, 0); tegak(m, t * .3); m.kepala(x=-3, z=-34); m.ekspresi(kedip=0); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-2.45 + .22 * e + a, 1.70 + .04 * e, 1.30 + b), (.42, 2.72, .88))
    return u
# ---------- s07-s08 teras Jumat pagi, mendung
def teras4(**a):
    H = Halaman(siang=True, pintu=1.45, tamu=.8, kamar=0, grendel=0, **a); suasana(.010, (.135, .152, .152), (.180, .208, .214)); isi((-1.6, -2.3, 1.9), (-.9, -.7, 1.3), 8, (.88, .94, .97), .9); return H
def bk_bungkus(P, rz=0, x=0, y=0): return Matrix.Translation(Vector(P)) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(x, 4, 'X') @ Matrix.Rotation(y, 4, 'Y')
def s07a():
    H = teras4(); n = laras3((-.90, -.46, 0), 0); m = P1.narti((-.98, -1.42, 0), pi); g = Bungkus(); c = Cam(33)
    def u(t, d):
        q = ease((t - .15) / .8); w = ease((t - .75) / .5); tegak(n, t * .3); tegak(m, t * .3 + 1); n.kepala(x=12, z=0); m.kepala(x=4, y=2); m.putar('spine_02', 3 + 4 * q); P = Vector((-.96, -1.13 + .16 * q, .98 + .02 * q)); g.matrix_world = bk_bungkus(P, 0, .10); upd(); [(m.letak(k, P + Vector((-s_ * .17, -.02, -.055)), (-s_ * .25, .95, .05), (0, 0, 1), siku=(-s_ * .8, -.4, -1)), m.jari(k, 24, 14)) for k, s_ in (('l', 1), ('r', -1))]; b0 = n.ambil('l'); n.letak('l', P + Vector((.10, .175, .010)), (-.25, -.92, .0), (-.1, -.2, -1), siku=(.8, .3, -1)); n.jari('l', 28, 20); n.pasang_pose('l', b0, n.ambil('l'), w); lemas(n); n.ekspresi(sedih=.35, takut=.15, kedip=kd(t)); m.ekspresi(sedih=.55, kedip=kd(t, 5)); n.rambut(t, .15); a, b = shake(t, .005); e = ease(t / d); c.at((-2.72 + .10 * e + a, -1.76 + .05 * e, 1.36 + b), (-.98, -.92, 1.06))
    return u
def s07b():
    H = teras4(); n = laras3((-.90, -.46, 0), 0); g = Bungkus(); isi((-1.5, -1.4, 1.8), (-.95, -.9, 1.0), 5, (.90, .95, 1), .4); c = Cam(45)
    def u(t, d): q = ease((t - .1) / .7); tegak(n, t * .3); n.kepala(x=20); P = Vector((-.93, -.90 + .07 * q, .95 + .015 * sin(t * 2.3) * q)); g.matrix_world = bk_bungkus(P, .10, .20 - .14 * q, .03 * sin(t * 2.0)); upd(); b0 = n.ambil('l'); n.letak('l', P + Vector((.02, .150, -.008)), (-.42, -.86, .12), (.1, .1, 1), siku=(.8, .4, -1)); n.jari('l', 22, 10); lemas(n); n.rambut(t, .1); a, b = shake(t, .003); e = ease(t / d); c.at((P.x - .26 + .05 * e + a, P.y - .66, P.z + .70 - .06 * e + b), (P.x + .085, P.y + .03, P.z))
    return u
def s08a():
    H = teras4(); n = laras3((-.60, -.50, 0), .10); m = P1.narti((-1.02, -1.46, 0), pi); k_ = dimas((-1.08, .06, 0), .05); g = Bungkus(); isi((-1.35, -.9, 1.7), (-1.08, .06, 1.0), 5, (.90, .95, 1), .4); c = Cam(47)
    def u(t, d): tegak(n, t * .3); n.kepala(x=4, z=-30); lirik(n, -.0016, 0); P = Vector((-.52, -.79, .98)); g.matrix_world = bk_bungkus(P, 1.45, 0, .12); upd(); n.letak('l', P + Vector((.03, .10, -.045)), (-.35, -.90, .1), (.1, 0, 1), siku=(.8, .4, -1)); n.jari('l', 26, 12); lemas(n); n.rambut(t, .15); tegak(m, t * .3); w = ease((t - .7) / .5); m.kepala(x=4 - 2 * w, z=16 - 18 * w); m.putar('spine_03', -3 * w); tegak(k_, t * .2); k_.kepala(x=-14, z=-4); k_.ekspresi(kedip=0); k_.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-.52 - .05 * e + a, -2.72 + .22 * e, 1.52 + b), (-1.00, -.10, 1.10))
    return u
def s08b():
    H = teras4(); m = P1.narti((-1.02, -1.46, 0), pi); muka(m, 7, (-.55, .5, .3), (.90, .95, 1)); c = Cam(56)
    def u(t, d): tegak(m, t * .3); q = ease((t - .15) / .4); w = ease((t - .35) / .5); m.putar('spine_02', -4 * q); m.kepala(x=6 - 4 * q, z=6); lirik(m, .0006, -.0014); upd(); b0 = m.ambil('r'); IP2.tutup_rendah(m); m.pasang_pose('r', b0, m.ambil('r'), w); m.ekspresi(kaget=.75 * q, takut=.65 * q, kedip=0); a, b = shake(t, .005); e = ease(t / d); muka_k(c, m, pi, 56, 1.34 - .14 * e, .02 + b, .04, (a, 0))
    return u
def s08c():
    H = Halaman(siang=True, gerbang=1.35, pintu=1.45, tamu=0, kamar=0, kasur=False, grendel=0); suasana(.010, (.135, .152, .152), (.180, .208, .214)); m = P1.narti((-.95, -2.2, 0), 0); isi((1.2, -6.4, 2.4), (-.9, -4.2, 1.3), 14, (.90, .95, .97), .9); c = Cam(38)
    def u(t, d): jalan(m, 'walk', (-.95, -2.05), (-1.0, -5.55), t, detik=max(1.9, min(2.4, d + .1))); m.kepala(x=12, z=0); m.ekspresi(takut=.8, kaget=.2, kedip=kd(t)); a, b = shake(t, .009); y = m.r.location.y; e = ease(t / d); c.at((1.45 + a, y - 2.25, 1.44 + b), (-.86, y + .12, 1.02))
    return u
# ---------- s09-s10
def laras_kursi(n, t, x=20, z=0): duduk_tepi(n, 'sitting-idle', t * .4, *KBp, .43, 0); n.putar('spine_02', 5); n.kepala(x=x, z=z); upd()
def pangku(n, g, t): P = titik(n, 'pelvis', False) + Vector((.01, -.345, .185)); g.matrix_world = bk_bungkus(P, .04, .06); return P
def s09a():
    R = pagi_t(kasur=False); kursi(*KBp, 0); n = laras3((0, 0, 0)); m = dimas((.9, 3.0, 0), -pi / 2); g = Bungkus(); isi((-1.7, 1.6, 2.0), (0, 3.1, .8), 24, PG, .8); isi((1.0, 1.4, 1.9), (.1, 3.1, 1.0), 8, KN, .6); c = Cam(41); T = min(1.6, DUR('s09a', 3.6) * .5); t0 = max(.4, W('s09a', 'Dimas', 1.6) - 1.0)
    def u(t, d):
        q = ease((t - t0 - T + .4) / .5); laras_kursi(n, t, 24 - 14 * q, 34 * q); P = pangku(n, g, t); paha(n, 'r'); n.rileks('r', .3); s_ = sin(t * 5) * (1 - q); n.letak('l', P + Vector((.045 + .006 * s_, -.02, .078)), (-.75, -.45, -.35), (-.15, .1, -1), siku=(.9, .3, -.4)); n.jari('l', 38 + 6 * s_, 30); n.ekspresi(kaget=.35 * q, takut=.25 + .3 * q, kedip=kd(t)); n.rambut(t, 0)
        u_ = max(0, min(T, t - t0)); jalan(m, 'walk', (.80, 2.26), (.52, 3.06), u_, detik=T); u_ >= T - .22 and gerak(m, 'walk', T, ke=('idle-subtle', t, ease((t - t0 - T + .22) / .4))); m.r.rotation_euler.z = -2.80 + 1.05 * ease((t - t0 - T + .55) / .6); m.kepala(x=12, z=4); m.ekspresi(kedip=0); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-.62 + .08 * e + a, 1.42 + .05 * e, 1.28 + b), (.10, 3.15, .88))
    return u
def s09b():
    R = pagi_t(kasur=False); m = dimas((.50, 3.16, 0), -pi / 2 - .15); muka(m, 7, (-.6, -.5, .35), PG); isi((.9, 2.2, 1.7), (.5, 3.1, 1.0), 4, KN, .4); c = Cam(60)
    def u(t, d): tegak(m, t * .2); m.kepala(x=17, z=2 + 3 * ease((t - .6) / .8)); lirik(m, 0, -.0016); ucap_tokoh(m, 'DIMAS', 's09b', t); m.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); muka_k(c, m, -pi / 2 - .15, 50, 1.34 - .14 * e, -.03 + b, .03, (a, 0))
    return u
BT = (2.16, 2.47)
def selip(n, g, bt, q, w=0): """q = bungkusan masuk ke bawah bantal."""; P = Vector((1.80 + .36 * q, BT[1] - .02, .200)); g.matrix_world = bk_bungkus(P, 0, 0, 0); bt.location = (BT[0], BT[1], .225 + .070 * min(1, q * 4) - .014 * w); bt.rotation_euler.y = -.05 * (1 - w); return P
def s10a():
    R = kasur_pagi(tanpa=('plafon',)); tanpa_bantal(); bt = bantal(*BT); g = Bungkus(); n = laras3((1.38, 2.05, 0), pi / 2); isi((1.6, 1.6, 2.1), (2.1, 2.4, .2), 6, PG, .5); c = Cam(47)
    def u(t, d): q = ease((t - .25) / max(1.2, d - 1.3)); P = selip(n, g, bt, q); jongkok(n, 0, 1.36 + .10 * q, 2.22, pi / 2 + .25); n.putar('spine_01', 10 + 6 * q); n.putar('spine_02', 14); n.kepala(x=18, z=6); upd(); S = titik(n, 'upperarm_r', False); n.letak('r', S + Vector((.06, -.05, -.44)), (.1, 0, -1), (0, 1, 0), siku=(-.6, -.6, 0)); lemas(n); n.letak('l', Vector((min(P.x - .10, 1.98), P.y + .03, .272 - .012 * q)), (.93, .1, -.12), (0, 0, -1), siku=(-.3, .8, .3)); n.jari('l', 14, 10); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((2.62 - .04 * e + a, 1.62 + .04 * e, 1.42 - .05 * e + b), (1.90, 2.40, .24))
    return u
def s10b():
    R = kasur_pagi(); tanpa_bantal(); bt = bantal(*BT); g = Bungkus(); n = laras3((1.42, 1.98, 0), 2.7); muka(n, 5, (.3, -.8, .5), PG); isi((1.9, .7, 1.7), (1.5, 2.0, .8), 9, PG, .6); c = Cam(45)
    def u(t, d): selip(n, g, bt, 1, 1); q = ease((t - .25) / .45); jongkok(n, t * .3, 1.46, 2.46, .12); n.putar('spine_02', 6, 0, -4 * q); n.putar('spine_03', 0, 0, -8 * q); n.kepala(x=8 - 5 * q, z=26 - 72 * q); lirik(n, -.0024 * q, 0); upd(); S = titik(n, 'upperarm_r', False); n.letak('r', S + Vector((-.06, -.04, -.44)), (0, -.1, -1), (1, 0, 0), siku=(-.6, .6, 0)); lemas(n); n.letak('l', (1.88, 2.42, .300), (.90, -.30, -.10), (0, 0, -1), siku=(.3, .8, .4)); n.rileks('l', .6); n.ekspresi(takut=.6, kaget=.15, kedip=1 if .2 < t < .3 else 0); n.rambut(t, .2 * q); a, b = shake(t, .004); e = ease(t / d); c.at((2.32 - .05 * e + a, .62 + .04 * e, 1.18 + b), (1.55, 2.02, .72))
    return u
# ---------- s11-s13 malam Jumat
def tamu4(k=.16, tanpa=('belakang_t',), kuat=1.0, noda=0):
    """Ruang tamu gelap: pintu depan menganga, cahaya bulan masuk, Bapak berselimut."""
    H, f = jebol(k=k, tanpa=tanpa); tikar(); p = bapak4(); baring(p, 0); S = selimut_b(p); isi((-1.2, 1.5, 2.2), (-2.0, 1.8, .2), 15 * kuat, (.62, .78, 1), .7); isi((-.2, 3.5, 2.2), (-1.2, 1.6, .4), 16 * kuat, BR, .9); light('AREA', (-1.0, -2.4, 3.0), 130 * kuat, BU, .6, target=(-.8, 1.3, 0), gl=False); return H, f, p, S
def s11a():
    H, f, p, S = tamu4(); c = Cam(33)
    def u(t, d): f(t); H.R.p.rotation_euler.z = 1.40 + .10 * sin(t * 1.8); baring(p, t); S.o.scale.z = 1 + .035 * (.5 + .5 * sin(t * 2.4)); e = ease(t / d); c.at((-1.05 - .10 * e, 4.70 - .30 * e, 1.72), (-1.52, 1.05, .62))
    return u
def s11b():
    R = malam_k(.55, tanpa=('kanan', 'depan_k')); pintu_kamar(0); lm = lemari_k(); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith(('lemari', 'pintu_l')) and o.parent is not lm]; n = laras3((1.22, .9, 0), pi); m = dimas((2.62, 2.0, .16), 0); isi((2.6, .3, 1.9), (1.4, 1.6, .8), 14, BR, .6); isi((3.4, 1.5, 1.8), (2.5, 1.9, .7), 7, KN, .5); c = Cam(31); T = max(1.6, DUR('s11b', 3.2) - .5); a0 = 1.42
    def u(t, d):
        g = min(1, t / T); q = .5 * ease(min(1, g * 2)) + .5 * ease(max(0, g * 2 - 1)); y = a0 + (2.12 - a0) * q; lm.location.y = y + .003 * sin(t * 40) * (g < 1); gerak(n, 'push', t * .55); n.r.rotation_euler.z = pi + .10; n.r.location.x, n.r.location.y = 1.31, y - .86; n.kepala(x=14, z=-6); upd(); S = titik(n, 'upperarm_r', False); n.letak('r', S + Vector((.05, -.06, -.45)), (0, -.1, -1), (-1, 0, 0), siku=(.6, -.6, 0)); lemas(n); n.letak('l', (1.16, y - .385, .84), (.15, .25, .95), (0, 1, 0), siku=(-.7, -.5, -.6)); n.rileks('l', .4); n.ekspresi(takut=.55, marah=.35, kedip=kd(t)); n.rambut(t, .2); r = yaw((2.62, 2.0, 0), (1.3, 1.6, 0)); duduk_k(m, t * .3, 2.62, 2.0, r); [lutut_tangan(m, k) for k in 'lr']; m.kepala(x=-4, z=-6 - 8 * q); m.ekspresi(kedip=0); m.rambut(t, 0); a, b = shake(t, .005); e = ease(t / d); c.at((4.62 - .10 * e + a, .62 + .05 * e, 1.52 + b), (1.90, 1.60, .60))
    return u
def s12a():
    H, f = jebol(k=.35); p = Ibu_((-1.0, .2, 0), pi); isi((-2.0, 1.5, 1.4), (-.9, .9, .2), 9, (.76, .86, 1), .5); isi((.2, 1.6, 1.0), (-.9, .9, .2), 5, BR, .5); c = Cam(48); t1 = max(.55, min(1.4, W('s12a', 'bunyinya', 1.0))); mt = [t1, t1 + 1.25, t1 + 2.5]; A, Z = Vector((-1.0, .02, 0)), Vector((-.88, 1.10, 0)); D_ = [Debu(A.lerp(Z, (i + 1) / 3)) for i in range(2)]; noda_lantai([(-1.0, .15)])
    def u(t, d): f(t); p.update(t, mt, A, Z); p.r.rotation_euler.z = pi - .18; [g.update(t - m) for g, m in zip(D_, mt)]; b = .008 * sum(math.exp(-(t - m) * 9) * sin((t - m) * 40) for m in mt if t > m); e = ease(t / d); c.at((.38 - .06 * e, 1.42 + .06 * e, .34 + b), (-.90, .52, .28 + b))
    return u
JP = [Vector(v) for v in ((-1.0, .30, 0), (-.80, 1.00, 0), (-.58, 1.45, 0), (-.28, 1.80, 0))]
def s12b():
    H, f, p, S = tamu4(.30, ('belakang_t', 'plafon')); i_ = Ibu_(JP[0], pi); noda_lantai(JJ[:3]); c = Cam(28); D_ = DUR('s12b', 3.6); mt = [.22 * D_, .52 * D_, .82 * D_]
    def u(t, d): f(t); baring(p, t); S.o.scale.z = 1 + .035 * (.5 + .5 * sin(t * 2.4)); i = min(2, sum(t > m for m in mt)); u_ = max(0, min(1, (t - mt[i] + .42) / .42)); q = JP[i].lerp(JP[i + 1], ease(u_)); i_.update(t, mt); z = i_.r.location.z; i_.r.location = (q.x, q.y, z); dv = JP[i + 1] - JP[i]; i_.r.rotation_euler.z = math.atan2(dv.x, -dv.y); e = ease(t / d); c.at((-.95 + .08 * e, 4.95 - .10 * e, 1.66), (-1.18 + .10 * e, 1.35, .72))
    return u
def s13a():
    H, f = jebol(tanpa=('belakang_t', 'kiri'), k=.40); pintu_kamar(0); p = Ibu_((-.2, 1.9, 0), pi / 2); noda_lantai(JJ[3:7]); isi((-.6, .9, 1.5), (.6, 2.1, .4), 8, (.76, .86, 1), .5); isi((-.9, 3.2, 1.6), (.7, 2.1, .7), 7, KN, .5); c = Cam(33); th = max(.55, W('s13a', 'berhenti', .5)); mt = [th]; G = Debu((.50, 2.12, 0))
    def u(t, d): f(t); p.update(t, mt, (-.08, 2.02, 0), (.50, 2.12, 0)); p.r.rotation_euler.z = pi / 2; G.update(t - th); e = ease(t / d); b = .008 * math.exp(-max(0, t - th) * 9) * sin(max(0, t - th) * 40); c.at((-1.30 + .10 * e, 1.02 + .06 * e, .30 + b), (.66, 2.10, .62 + b))
    return u
def s13b():
    R = malam_k(.50); D_ = pintu_kamar(0); lm = lemari_k(); isi((2.6, .8, 1.7), (1.2, 2.1, .8), 9, KN, .5); isi((2.5, 2.7, 1.8), (1.2, 2.1, .9), 7, BR, .5); c = Cam(43); balok([(1.18, 2.02, .950, .12, .09, .075)], bh()['kg'], lm, 'kotak_k', .006).location = (-1.215, -2.12, 0); v = lathe('gelas_l', lambda S, T: np.stack([1.24 - 1.215 + .030 * np.cos(T), 2.28 - 2.12 + .030 * np.sin(T), .913 + .10 * S], -1).reshape(-1, 3), 32, 6, mat('kaca_g2', (.40, .47, .49), .04, coat=1, alpha=.30), lm, .0026)
    def u(t, d): g = guncang(t, 0); D_.rotation_euler.z = .008 * abs(g); lm.location = (1.215 + .010 * abs(g), 2.12 + .003 * g, .002 * abs(g)); lm.rotation_euler = (.004 * g, .014 * abs(g), .004 * g); a, b = shake(t, .003); e = ease(t / d); c.at((2.95 - .12 * e + a, 1.42 + .04 * e, 1.30 + .003 * g + b), (1.10, 2.10, .92 + .002 * g))
    return u
# ---------- s14-s19 pelukan
def s14a():
    G = Peluk(.36); c = Cam(43)
    def u(t, d): q = ease((t - .15) / .5); G.laras(t, x=4 + 3 * q, z=-20, condong=10 - 4 * q); G.n.ekspresi(takut=.65, kaget=.35 * q, kedip=kd(t)); G.dimas(t, naik=.35, erat=.5 * q, z=-14, x=6, sisi=-.135); lirik(G.m, -.0012, 0); G.m.ekspresi(kedip=0); G.m.rambut(t, 0); G.n.rambut(t, .05); a, b = shake(t, .004); e = ease(t / d); c.at((1.42 + .05 * e + a, .22 + .05 * e, 1.02 + b), (2.46, 1.58, .55))
    return u
def cu_tangan(lens, cam, erat): 
    G = Peluk(.36); isi((1.7, 1.2, 1.3), (2.4, 1.62, .45), 2.6, (.86, .92, 1), .3); c = Cam(lens)
    def u(t, d): G.laras(t, x=20, z=0, condong=6); G.dimas(t, naik=.15, erat=erat(t)); G.m.rambut(t, 0); G.n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = (titik(G.m, 'middle_01_l', False) + titik(G.m, 'middle_01_r', False)) / 2; c.at((h.x + cam[0] + .05 * e + a, h.y + cam[1], h.z + cam[2] + b), tuple(h))
    return u
def s14b(): return cu_tangan(56, (-.42, -.16, .42), lambda t: .15 + .75 * ease((t - .4) / .7))
def s17b(): return cu_tangan(66, (-.30, .06, .56), lambda t: .1 + .5 * ease((t - .3) / .3) + .5 * ease((t - 1.1) / .4))
def s15a():
    R = malam_k(.45, tanpa=('plafon',)); tanpa_bantal(); bt = bantal(2.12, 2.44); g = Bungkus(); lemari_k(); isi((1.6, 1.6, 2.1), (1.9, 2.4, .2), 7, BR, .5); isi((2.7, 1.7, 1.9), (2.0, 2.4, .2), 6, KN, .5); c = Cam(43); tk = max(.25, W('s15a', 'kegeser', .8) - .35)
    def u(t, d): k = max(0, t - tk); q = ease(k / .55); s_ = .9 * max(0, k - .30) ** 2 + .10 * q; x = 2.06 - s_; bt.location = (2.12 + .13 * q, 2.44 + .05 * q, .292 - .070 * ease((s_ - .1) / .25)); bt.rotation_euler.z = -.22 * q; over = max(0, min(1, (1.80 - x + .06) / .30)); g.matrix_world = bk_bungkus((max(x, 1.60), 2.36, .200 - .135 * over ** 2), .35 * q, 0, -.75 * over * (1 - .3 * over)); a, b = shake(t, .003); e = ease(t / d); c.at((1.92 - .06 * e + a, 1.96, 2.02 + b), (1.90 - .05 * e, 2.30, .15))
    return u
BJ = Vector((1.60, 2.10, .021))
def lantai_jatuh(kb=.5, nama=None, lem=False): R = malam_k(kb); pintu_kamar(0); lem and lemari_k(); K = Buka_(nama); return R, K
def s15b():
    R, K = lantai_jatuh(.55, lem=True); g = Bungkus(); isi((1.5, 1.2, 1.5), (1.6, 2.1, 0), 5, KN, .4); isi((2.2, 2.9, 1.4), (1.6, 2.1, 0), 4, BR, .5); c = Cam(43); tj = max(.22, W('s15b', 'jatuh', .5)); tb = max(tj + .45, W('s15b', 'kebuka', 1.6) - .35); D_ = [Debu((BJ.x, BJ.y, 0), 7)]
    def u(t, d):
        k = t - tj; h = max(0, 4.9 * (.24 ** 2 - (t - tj + .24) ** 2)) if k < 0 else .030 * abs(sin(min(pi, k * 13))) * math.exp(-k * 5); h = .28 if t < tj - .24 else h; q = ease((t - tb) / .8); rz = pi / 2; dekat = t < tb - .02; g.matrix_world = bk_bungkus((BJ.x, BJ.y, .030 + h), rz, 0, -.5 * min(1, h / .2)); [o.__setattr__('hide_render', bool(not dekat)) for o in g.children_recursive if o.type == 'MESH']; K.e.matrix_world = bk_bungkus((BJ.x, BJ.y, BJ.z), rz); [o.__setattr__('hide_render', bool(dekat)) for o in K.e.children_recursive if o.type == 'MESH']; K.bawah(.92 * q); K.tutup(0); D_[0].update(k); b = .006 * math.exp(-max(0, k) * 9) * sin(max(0, k) * 40); e = ease(t / d); c.at((1.52 + .04 * e, 1.12 + .05 * e, .82 - .04 * e + b), (BJ.x, BJ.y - .02, .03 + b))
    return u
def s16a():
    R, K = lantai_jatuh(.5); n = laras3((2.22, 1.62, .16), -pi / 2); isi((1.35, 1.3, 1.5), (1.6, 2.0, 0), 5, KN, .4); isi((2.3, 2.8, 1.7), (1.7, 2.0, .1), 6, BR, .5); c = Cam(36); isi((1.3, 2.8, 1.5), (1.62, 2.0, .5), 4, KN, .4); K.e.matrix_world = bk_bungkus((1.60, 2.20, BJ.z), pi / 2); panjang_lengan(n, 1.35)
    def u(t, d): q = ease((t - .7) / max(1.0, d - 1.3)); K.bawah(.92); K.tutup(.16 * q); jongkok(n, 0, 1.66, 1.72, pi - .04); n.putar('spine_02', 20); n.kepala(x=16, z=4); upd(); S = titik(n, 'upperarm_r', False); n.letak('r', S + Vector((.10, .04, -.44)), (0, .1, -1), (-1, 0, 0), siku=(.6, .3, 0)); lemas(n); K0 = Vector((1.45, 2.20, .052)).lerp(Vector((1.51, 2.20, .070)), q); g0 = ease((t - .1) / .5); n.letak('l', K0 + Vector((.10, -.08, .16)) * (1 - g0), (-.10, .75, -.60), (.25, -.1, -1), siku=(-.9, 0, .1)); n.jari('l', 22 + 20 * g0, 14 + 16 * g0); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((1.24 + .03 * e + a, 2.88 - .03 * e, 1.02 + b), (1.60, 2.08, .24))
    return u
def s16b():
    R, K = lantai_jatuh(.30, 'DIMAS'); L_ = isi((1.25, 1.5, 1.1), (1.6, 2.1, 0), 5, KN, .25); isi((2.2, 2.8, 1.4), (1.6, 2.1, 0), 3, BR, .5); c = Cam(56); K.e.matrix_world = bk_bungkus(BJ, pi / 2 - .06); K.bawah(.92); K.tutup(.92)
    def u(t, d): L_.location = (1.25 + .22 * sin(t * 1.9), 1.5 + .12 * sin(t * 1.3), 1.1); L_.data.energy = 5 * (1 + .16 * sin(t * 7.3) * sin(t * 3.1)); a, b = shake(t, .003); e = ease(t / d); c.at((1.60 + a, 1.62 + .03 * e, .92 - .10 * e + b), (1.60, 2.145, .02))
    return u
def s16c():
    M_ = Makam(); c = Cam(32); [bpy.data.objects.remove(o) for o in list(M_.p2.children_recursive)]
    def u(t, d): M_.update(t); e = ease(t / d); c.at((.62 - .10 * e, -5.05 + .55 * e, 2.05 + .10 * e), (.57, -.30, .22))
    return u
def s17a():
    G = Peluk(.36); muka(G.n, 4.5, (-.5, -.6, .2), KN); c = Cam(56)
    def u(t, d): q = ease((t - .3) / .9); G.laras(t, x=10 + 20 * q, z=0, condong=8); lirik(G.n, .0004, -.0022 * q); G.n.ekspresi(takut=.85, sedih=.3, kedip=1 if 1.5 < t < 1.6 else 0); G.dimas(t, naik=.05, erat=.6, x=10, sisi=.03); G.m.rambut(t, 0); G.n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); h = titik(G.n, 'head', False); c.at((h.x - .55 + a, h.y - 1.12 + .08 * e, h.z - .02 + b), (h.x - .02, h.y, h.z + .02))
    return u
def s18a():
    R = malam_k(.50); m = dimas((XB, 1.95, 0)); rebah(m, XB, 1.95, -38); S = Kain([m], 2.44, 3.30, .84, 2.02); isi((2.1, 1.5, 1.4), (2.85, 2.3, .3), 5, KN, .4); isi((2.2, 2.7, 1.3), (2.85, 2.3, .3), 3, BR, .4); c = Cam(50)
    def u(t, d): rebah(m, XB, 1.95, -38); m.putar('spine_03', -1.5 * sin(t * 1.7)); m.kepala(z=-30, x=-2, y=0); lirik(m, -.0016, 0); m.ekspresi(kedip=1 if 1.1 < t < 1.22 else 0, senyum=.05); m.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(m, 'head', False); c.at((h.x - .62 + .06 * e + a, h.y - .98, h.z + .62 + b), (h.x - .02, h.y - .04, h.z))
    return u
def s18b():
    G = Peluk(.34); isi((1.9, .7, .9), (2.6, 1.5, .8), 2.5, (.80, .88, 1), .3); c = Cam(52)
    def u(t, d): G.laras(t, x=4, z=-8, condong=6); G.n.ekspresi(takut=.8, sedih=.25, kedip=kd(t)); q = ease((t - .5) / 1.2); G.dimas(t, naik=.05, erat=.6, z=-6, x=10 + 6 * q, y=-8 * q, sisi=-.075); lirik(G.m, -.0016, 0); G.m.ekspresi(kedip=0); G.m.rambut(t, 0); G.n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((1.62 + .05 * e + a, .62 + .04 * e, .42 + b), (2.55, 1.54, .74))
    return u
def s19a():
    G = Peluk(.34); isi((1.9, .8, 1.2), (2.6, 1.5, .85), 3, KN, .3); c = Cam(66)
    def u(t, d): q = ease((t - .2) / .9); G.laras(t, x=8, z=-4, condong=6); G.n.ekspresi(takut=.85, kedip=kd(t)); G.dimas(t, naik=q, erat=.7, z=4, x=2, sisi=-.135); lirik(G.m, -.0016, 0); G.m.ekspresi(kedip=0); G.m.rambut(t, 0); G.n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(G.m, 'head', False); c.at((1.92 + .05 * e + a, .55, .92 + b), (h.x * .5 + 2.60 * .5, 1.54, .80 + .02 * q))
    return u
def s19b():
    G = Peluk(.34); isi((1.9, .8, 1.2), (2.6, 1.5, .85), 3, KN, .3); c = Cam(72)
    def u(t, d): q = ease((t - .5) / .6); G.laras(t, x=10, z=8 * q, condong=6); G.n.ekspresi(takut=.8, sedih=.5, kedip=q); G.dimas(t, naik=1, erat=.7, z=-16, x=0, sisi=-.135); ucap_tokoh(G.m, 'DIMAS BISIK', 's19b', t); G.m.rambut(t, 0); G.n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(G.m, 'head', False); c.at((2.12 + .04 * e + a, .50, .94 + b), ((h.x + 2.58) / 2, 1.54, .84))
    return u
# ---------- s20 pilihan
def s20a():
    R = malam_k(.45); pintu_kamar(0); lm = lemari_k(); n = laras3((1.72, 1.36, 0), 2.6); isi((2.5, 1.0, 1.7), (1.3, 1.8, .8), 7, KN, .4); isi((2.4, 2.5, 1.7), (1.3, 1.9, .8), 5, BR, .5); c = Cam(47)
    def u(t, d): tegak(n, t * .3); n.r.location.x, n.r.location.y = 1.42, 1.36; n.r.rotation_euler.z = pi - .05; n.kepala(x=20); n.putar('spine_02', 6); upd(); g = .0024 * sin(t * 41); n.letak('l', (1.24 + g, 1.708, .80 + g), (-.10, .25, .95), (0, 1, 0), siku=(-.6, -.6, -.5)); n.jari('l', 10 + 5 * sin(t * 37), 8); lemas(n); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((2.28 - .05 * e + a, 1.30, 1.18 + b), (1.24, 1.74, .74))
    return u
def s20b():
    G = Peluk(.36); isi((1.9, .7, 1.2), (2.6, 1.5, .8), 3, KN, .3); c = Cam(48)
    def u(t, d): G.laras(t, x=8, z=-10, condong=6); G.n.ekspresi(takut=.8, sedih=.4, kedip=kd(t)); G.dimas(t, naik=.95, erat=.7, z=2, x=2, sisi=-.135); lirik(G.m, -.0014, 0); G.m.ekspresi(kedip=0); G.m.rambut(t, 0); G.n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((1.72 + .04 * e + a, .42, .96 + b), (2.62, 1.55, .66))
    return u
# ---------- sampul
def s90c():
    H = teras4(); n = laras3((-.72, -.95, 0), .10); k_ = dimas((-1.02, .06, 0), -.05); g = Bungkus(); isi((-1.7, -1.3, 1.7), (-1.05, 0, 1.0), 7, (.90, .95, 1), .4); c = Cam(43)
    def u(t, d): tegak(n, 0); n.kepala(x=22, z=-4); P = Vector((-.74, -1.29, .98)); g.matrix_world = bk_bungkus(P, .12, .35); upd(); n.letak('l', P + Vector((.06, .125, -.040)), (-.35, -.90, .1), (.1, 0, 1), siku=(.8, .4, -1)); n.jari('l', 26, 12); lemas(n); n.ekspresi(takut=.4, sedih=.3); n.rambut(0, 0); tegak(k_, 0); k_.kepala(x=8, z=4); k_.ekspresi(kedip=0); k_.rambut(0, 0); c.at((-1.72, -2.62, 1.52), (-.92, -.62, 1.10))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
