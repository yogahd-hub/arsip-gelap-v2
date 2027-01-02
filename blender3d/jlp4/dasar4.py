"""Tokoh dan benda baru Part 4-5: sundel bolong, Sekar bergaun putih (wajah biasa), Rara, foto, kamar Bu Ratmi."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'jlp1'))
from dasar import *; from dasar import _muat
P2 = _muat('jlp2_sc', 'jlp2'); P3 = _muat('jlp3_sc', 'jlp3'); from jlp2_sc import siap, mata, tuas, celah, layar_hp, Ponsel, gemetar, badan_kibar; from jlp3_sc import helai_tarik, lorong_luar, lorong_tiga
D4 = os.path.join(B, 'jlp4'); T4 = D4 + '/tokoh.blend'; PTH = (.300, .285, .245)
def tirai(n, M_=2600, buka=1, panjang=.40, lebar=78):
    """Rambut menutupi muka, sebagian jatuh sampai dada. buka 1 = satu mata terlihat di sela rambut, 0 = tertutup rapat."""
    H = n.m; c = np.array([0, H['cy'], H['ez'] + .008 * H['hS']]); E = np.array([H['a'], H['b'], H['top'] - c[2] + .004]); g = np.random.default_rng(21); K = 22; u = np.linspace(0, 1, K); ph = np.radians(g.uniform(-lebar, lebar, M_)); mt_ = (ph > math.radians(5)) & (ph < math.radians(36)) & (g.uniform(size=M_) < .93 * buka); ph[mt_] = np.radians(np.where(g.uniform(size=mt_.sum()) < .5, g.uniform(-18, 4, mt_.sum()), g.uniform(37, 62, mt_.sum())))
    v = np.minimum(1, u / .48); w = np.clip((u - .48) / .52, 0, 1); t0 = np.radians(g.uniform(8, 26, M_)); th = t0[:, None] + (np.radians(94) - t0[:, None]) * v; f = ph[:, None] * (.35 + .65 * v ** .6); S = np.stack([np.sin(th) * np.sin(f), -np.sin(th) * np.cos(f), np.cos(th)], -1); dp = np.cos(ph)[:, None]; r = 1.045 + (.050 + .13 * dp ** 3) * np.sin(v * pi * .5) + g.uniform(0, .05, M_)[:, None] * v; P = c + E * S * r[..., None]; L = (panjang * g.uniform(.55, 1.0, M_))[:, None]; P[..., 2] -= w * L; P[..., 1] -= .030 * w * dp; P[..., 0] += .012 * np.sin(w * 5 + ph[:, None] * 9) * w
    hc = bpy.data.hair_curves.new('tirai'); hc.add_curves([K] * M_); o = link(bpy.data.objects.new(n.n + '.helai_tirai', hc)); hc.materials.append(n.hr[0]['ob'].data.materials[0]); a_ = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); a_.data.foreach_set('value', (np.tile(np.linspace(1, .4, K), M_) * .00085).astype(np.float32)); A = hc.attributes['position'].data; A.foreach_set('vector', P.astype(np.float32).ravel()); o['tempel'] = 1; asli = n.rambut; W_ = w[None] ** 1.4; fa = g.uniform(0, 6, M_)[:, None]; n.sibak_ = 0
    def f_(t=0, angin=.3):
        asli(t, angin); Q = P.copy(); k = angin * .028; Q[..., 0] += W_ * k * (np.sin(t * 3.1 + fa * .25) + .5 * np.sin(t * 5.3 + fa)); Q[..., 1] -= W_ * k * .5 * np.sin(t * 2.3 + fa * .3)
        if n.sibak_: Q[..., 0] += np.sign(Q[..., 0] - .012) * n.sibak_ * .075 * np.clip(u / .4, 0, 1)[None]; Q[..., 1] += n.sibak_ * .06 * np.clip(u / .5, 0, 1)[None]
        A.foreach_set('vector', Q.astype(np.float32).ravel()); hc.update_tag(); o.data.update_tag(); upd(); tempel(n, 'head', o)
    n.rambut = f_
def kusam(n):
    """Gaun putih kusam: noda tua di bagian bawah."""
    for k in ('gamis', 'gaun', 'bawahan', 'baju'):
        if k not in n.o: continue
        m = n.o[k].data.materials[0]; nt = m.node_tree; N, L = nt.nodes, nt.links; p = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); q0 = p.inputs['Base Color']; s0 = q0.links[0].from_socket if q0.links else None; tc = N.new('ShaderNodeTexCoord'); z = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], z.inputs[0]); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 7; nz.inputs['Detail'].default_value = 4; L.new(tc.outputs['Object'], nz.inputs['Vector']); a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; L.new(nz.outputs[0], a.inputs[0]); a.inputs[1].default_value = .55; L.new(z.outputs[2], a.inputs[2]); r = N.new('ShaderNodeMapRange'); L.new(a.outputs[0], r.inputs[0]); r.inputs[1].default_value = .22; r.inputs[2].default_value = .72; r.inputs[3].default_value = .85; r.inputs[4].default_value = 0; x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(r.outputs[0], x.inputs[0]); L.new(s0, x.inputs[6]) if s0 else x.inputs[6].__setattr__('default_value', q0.default_value); x.inputs[7].default_value = (.085, .070, .048, 1); L.new(x.outputs[2], q0)
def mata_hitam(n):
    for k in ('mata', 'sklera', 'iris', 'pupil', 'bola'):
        if k in n.o: m = n.o[k].data.materials[0].copy(); n.o[k].data.materials[0] = m; p = next(q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); q0 = p.inputs['Base Color']; [m.node_tree.links.remove(l) for l in list(q0.links)]; q0.default_value = (.004, .003, .003, 1); p.inputs['Roughness'].default_value = .12
def sampai_lantai(n, z0=.55, tur=.085, lebar=.16):
    """Ujung gaun menyentuh lantai dan sedikit melebar."""
    me = n.o['bawahan'].data; Z = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', Z); V = Z.reshape(-1, 3); mn = V[:, 2].min(); q = np.clip((z0 - V[:, 2]) / (z0 - mn), 0, 1); V[:, 2] -= q * tur; V[:, 0] *= 1 + q * lebar; V[:, 1] *= 1 + q * lebar; me.vertices.foreach_set('co', V.ravel()); me.update()
def sundel(loc=(0, 0, 0), rz=0, lubang=0, buka=1, panjang=.40): n = Manusia(T4, 'sundel', loc, rz, warna={'baju': PTH, 'bawahan': PTH}); kusam(n); sampai_lantai(n); mata_hitam(n); lubang and bolong(n, darah=1.35, turun=.75); tirai(n, buka=buka, panjang=panjang); return n
def sekar_p(loc=(0, 0, 0), rz=0, lubang=0): n = Manusia(T4, 'sekar_p', loc, rz, warna={'baju': PTH, 'bawahan': PTH}); kusam(n); sampai_lantai(n); lubang and bolong(n, darah=1.35, turun=.75); return n
def rara(loc=(0, 0, 0), rz=0): n = Manusia(T4, 'rara', loc, rz, warna={'baju': (.42, .150, .185), 'celana': (.040, .070, .125), 'sepatu': (.50, .50, .48), 'sol': (.42, .42, .40)}); longgar(n, .006, .004); sisir(n); ritsleting(n, .0055); return n
def ratmi_m(loc=(0, 0, 0), rz=0):
    """Bu Ratmi waktu masih muda, hanya untuk foto."""
    import dasar as D; a, D.TJ = D.TJ, T4; b = D.Manusia; D.Manusia = lambda T, nm, *q, **k: b(T, 'ratmi_m', *q, **k)
    try: return D.ratmi(loc, rz)
    finally: D.TJ, D.Manusia = a, b

def lorong_r(K): lorong_luar(K); balok([(K.XP, -1.0, 2.73, 3.6, 2.0, .06)], K.m['pf'], None, 'plafon_l2'); [balok([(K.XP + q * 1.75, -1.0, 1.35, .06, 2.0, 2.7)], K.m['hj'], None, 'sisi_l2') for q in (-1, 1)]
