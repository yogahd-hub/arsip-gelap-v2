"""Gaya HD: bahan bertekstur padat, kulit dan rajutan, satu sumber cahaya, kamera berfokus dangkal, semua frame asli + buram gerak.
Tidak mengubah berkas lama; dipakai hanya oleh set yang mengimpornya. Contoh: hd_contoh.py"""
import bpy, math, bmesh, cv2, numpy as np
from mathutils import Vector
import kit
from kit import mat, link
from tekstur import peta
def _gbr(p, warna): i = bpy.data.images.load(p, check_existing=True); i.colorspace_settings.name = 'sRGB' if warna else 'Non-Color'; return i
def _p(m): return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
def tekstur(m, jenis, uk=2.0, kuat=1.0, timbul=.012, kasar=(.55, .95), kali=False, orco=None, putar=(0, 0, 0), geser=(0, 0, 0), **k):
    """Tempel tekstur ke bahan m. uk = lebar satu ulangan (m), timbul = tinggi relief (m), kali = kalikan dengan warna yang ada (kulit)."""
    d, h = peta(jenis, **k); nt = m.node_tree; N, L = nt.nodes, nt.links; p = _p(m); tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = putar; mp.inputs['Location'].default_value = geser; mp.inputs['Scale'].default_value = tuple(q / uk for q in orco) if orco else (1 / uk,) * 3; L.new(tc.outputs['Generated' if orco else 'Object'], mp.inputs[0]); T = []
    for f, w in ((d, 1), (h, 0)): t = N.new('ShaderNodeTexImage'); t.image = _gbr(f, w); t.projection = 'BOX'; t.projection_blend = .18; L.new(mp.outputs[0], t.inputs[0]); T.append(t)
    q = p.inputs['Base Color']
    if kali:
        g = N.new('ShaderNodeMix'); g.data_type = 'RGBA'; g.blend_type = 'MULTIPLY'; g.clamp_result = False; g.inputs[0].default_value = kuat; s = N.new('ShaderNodeVectorMath'); s.operation = 'SCALE'; s.inputs['Scale'].default_value = 1.72; L.new(T[0].outputs[0], s.inputs[0]); L.new(s.outputs[0], g.inputs[7]); L.new(q.links[0].from_socket, g.inputs[6]) if q.links else g.inputs[6].__setattr__('default_value', q.default_value); L.new(g.outputs[2], q)
    else: L.new(T[0].outputs[0], q)
    r = N.new('ShaderNodeMapRange'); r.inputs[3].default_value, r.inputs[4].default_value = kasar[1], kasar[0]; L.new(T[1].outputs[0], r.inputs[0]); L.new(r.outputs[0], p.inputs['Roughness']); b = N.new('ShaderNodeBump'); b.inputs['Distance'].default_value = timbul; b.inputs['Strength'].default_value = 1; L.new(T[1].outputs[0], b.inputs['Height']); L.new(b.outputs[0], p.inputs['Normal']); return m
def bahan(nama, jenis, **k):
    if nama in bpy.data.materials: return bpy.data.materials[nama]
    return tekstur(mat(nama, (.5, .5, .5), .8), jenis, **k)
def kulit_hd(n, merah=1.0):
    """Pipi, hidung, telinga lebih merah; bibir alami; alis; pori dan belang halus; cahaya menembus kulit."""
    o = n.o['kulit']; m = o.data.materials[0]; p = _p(m); c = o.data.color_attributes['col']; k = len(o.data.vertices); C = np.empty(k * 4, np.float32); c.data.foreach_get('color', C); C = C.reshape(-1, 4); v = np.empty(k * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); h, s = n.m, n.m['hS']; X, Y, Z = np.abs(v[:, 0]) / s, v[:, 1], v[:, 2]; dp = Y < h['cy'] - h['b'] * .25; g = lambda x, z, a, b: np.exp(-((X - x) / a) ** 2 - ((Z - z) / (b * s)) ** 2) * dp
    r = np.clip(.75 * g(.044, h['ez'] - .040 * s, .022, .018) + .7 * g(0, h['ez'] - .038 * s, .014, .012) + .30 * g(.030, h['ez'] - .012 * s, .016, .006), 0, 1) * merah; C[:, 0] *= 1 + .03 * r; C[:, 1] *= 1 - .20 * r; C[:, 2] *= 1 - .20 * r; c.data.foreach_set('color', C.ravel()); tekstur(m, 'kulit', uk=.34, kali=True, timbul=.00045, kasar=(.36, .52), orco=tuple(o.dimensions)); p.inputs['Subsurface Weight'].default_value = .22; p.inputs['Coat Weight'].default_value = .10; p.inputs['Coat Roughness'].default_value = .35
def rambut_hd(n, tebal=1.45):
    for h in n.hr:
        a = h['ob'].data.attributes['radius']; w = np.empty(len(a.data), np.float32); a.data.foreach_get('value', w); a.data.foreach_set('value', w * tebal)
        for m in h['ob'].data.materials: p = _p(m); p.inputs['Roughness'].default_value = .30; p.inputs['Coat Weight'].default_value = .35; p.inputs['Coat Roughness'].default_value = .22
def kain_hd(n, bagian, jenis, uk=.35, **k): o = n.o[bagian]; tekstur(o.data.materials[0], jenis, uk=uk, orco=tuple(o.dimensions), **{**dict(timbul=.0016, kasar=(.80, .98)), **k})
def kardigan(n, warna=(150, 104, 52), tebal=.011, bukaan=.050, turun=.075):
    """Kardigan rajut terbuka di depan, dibuat dari baju tokoh (berlengan panjang) dan ikut semua geraknya."""
    s = n.o['baju']; o = s.copy(); o.data = s.data.copy(); link(o, None); o.parent = s.parent; o.matrix_parent_inverse = s.matrix_parent_inverse.copy(); o.name = n.n + '.kardigan'; me = o.data
    if me.shape_keys: o.shape_key_clear()
    b = bmesh.new(); b.from_mesh(me); b.normal_update(); S = n.S; z1 = max(v.co.z for v in b.verts); z0 = min(v.co.z for v in b.verts); pg = n.r.data.bones['pelvis'].head_local.z; D = [f for f in b.faces if (lambda c: c.y < -.01 and abs(c.x) < (bukaan + .030 * max(0, (c.z - pg - .25 * S)) / (.25 * S)) * S and c.z < z1)(f.calc_center_median())]; bmesh.ops.delete(b, geom=D, context='FACES'); b.verts.ensure_lookup_table(); bmesh.ops.delete(b, geom=[v for v in b.verts if not v.link_faces], context='VERTS')
    for _ in range(2): bmesh.ops.smooth_vert(b, verts=[v for v in b.verts if v.is_boundary and abs(v.co.x) < .14 * S], factor=.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    b.normal_update()
    for v in b.verts:
        f = max(0, min(1, (pg + .16 * S - v.co.z) / (.16 * S))) if abs(v.co.x) < .24 * S else 0; v.co += v.normal * (tebal * (1 + .7 * f)); v.co.z -= turun * f * (1 if v.co.z < pg + .1 * S else 0) * S
    b.to_mesh(me); b.free(); me.shade_smooth(); me.materials.clear(); M = mat(n.n + '_kardigan', (.5, .5, .5), .95); d = tuple(o.dimensions) if o.dimensions.length else tuple(s.dimensions); me.materials.append(tekstur(M, 'rajut', uk=.33, warna=warna, timbul=.004, kasar=(.86, 1), orco=tuple(s.dimensions))); _p(M).inputs['Sheen Weight'].default_value = .12
    for q in list(o.modifiers):
        if q.type == 'SOLIDIFY': q.thickness = .006; q.offset = 1
    MR = mat(n.n + '_rusuk', (.5, .5, .5), .95); tekstur(MR, 'rajut', uk=.33, warna=tuple(int(q * .86) for q in warna), rusuk=True, timbul=.005, kasar=(.86, 1), orco=tuple(s.dimensions)); me.materials.append(MR); lo = min(v.co.z for v in me.vertices); T = {g.index: g.name for g in o.vertex_groups}; hd = {k: n.r.data.bones['hand_' + k].head_local for k in 'lr'}
    for f in me.polygons:
        c = f.center; f.material_index = int((c.z < lo + .07 * S and abs(c.x) < .24 * S) or min((c - q).length for q in hd.values()) < .085 * S or (c.y < -.01 and abs(c.x) < (bukaan + .050) * S and c.z < z1))
    n.o['kardigan'] = o; n.rambut(0); t = o.copy(); link(t, None); t.parent = o.parent; t.hide_render = True; t.name = n.n + '.tabrak'; [t.modifiers.remove(q) for q in list(t.modifiers) if q.type == 'SOLIDIFY']; q = t.modifiers.new('luar', 'DISPLACE'); q.strength = .007; q.mid_level = 0; n.tabrak.append(t); return o   # rambut jatuh di luar kardigan
def siap_render(w=720, sampel=24, exposure=.9):
    S = bpy.context.scene; r, c = S.render, S.cycles; r.engine = 'CYCLES'; r.resolution_x = w; r.resolution_y = w * 16 // 9; c.device = 'CPU'; c.samples = sampel; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'FAST'; c.denoising_quality = 'BALANCED'; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 24; c.min_transparent_bounces = 24; c.sample_clamp_indirect = 2; c.sample_clamp_direct = 6; c.caustics_reflective = c.caustics_refractive = False; c.use_light_tree = True; S.world.cycles.sampling_method = 'NONE'; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = exposure; r.image_settings.file_format = 'PNG'; r.use_persistent_data = True
_dis = None
def alir(A, B):
    global _dis; _dis = _dis or cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); g = [cv2.resize(cv2.cvtColor(x, cv2.COLOR_BGR2GRAY), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for x in (A, B)]; F = _dis.calc(cv2.LUT(g[0], _L), cv2.LUT(g[1], _L), None); return cv2.resize(cv2.GaussianBlur(F, (0, 0), 2), (A.shape[1], A.shape[0])) * 2
_L = np.clip(255 * (np.arange(256) / 255) ** .5, 0, 255).astype(np.uint8)
def buram(A, B, rana=.5, n=9):
    """Buram gerak: A disapu sepanjang arah geraknya ke frame berikut B (rana 180 derajat = .5)."""
    if B is None: return A
    F = alir(A, B); m = np.hypot(F[..., 0], F[..., 1])
    if np.percentile(m, 99) < 1.2: return A
    h, w = A.shape[:2]; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); s = np.zeros(A.shape, np.float32)
    for u in np.linspace(-rana / 2, rana / 2, n): s += cv2.remap(A, X - F[..., 0] * float(u), Y - F[..., 1] * float(u), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return np.clip(s / n, 0, 255).astype(np.uint8)
def warnai(im, f=0, pijar=.35, vinyet=.45, butir=2.6, tajam=.35):
    """Pijar di sekitar cahaya, vinyet, butir film, sedikit penajaman."""
    x = im.astype(np.float32); h, w = im.shape[:2]; k = np.clip(x - 150, 0, 255); k = cv2.resize(cv2.GaussianBlur(cv2.resize(k, (w // 4, h // 4), interpolation=cv2.INTER_AREA), (0, 0), w / 90), (w, h)); x = x + (cv2.GaussianBlur(x, (0, 0), 1.1) - x) * -tajam; Y, X = np.mgrid[-1:1:h * 1j, -1:1:w * 1j]; x *= (1 - vinyet * np.clip((X ** 2 * .8 + Y ** 2 * .7) - .25, 0, 1))[..., None]; x += k * pijar * 1.6; g = np.random.default_rng(f).normal(0, butir, (h // 1, w // 1, 1)); return np.clip(x + g, 0, 255).astype(np.uint8)
def alis(n, warna=(.012, .008, .006), banyak=420, tebal=1.0, naik=0.0):
    """Alis dari helai rambut yang menempel di kulit, jadi ikut ekspresi. Kembalikan fungsi: panggil tiap frame sesudah n.rambut()."""
    from mathutils.bvhtree import BVHTree
    o = n.o['kulit']; me = o.data; h, s = n.m, n.m['hS']; V = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); T = BVHTree.FromPolygons(V.tolist(), [tuple(p.vertices) for p in me.polygons]); g = np.random.default_rng(4); R, D, I, B = [], [], [], []; K = 4; PV = [tuple(p.vertices) for p in me.polygons]
    for sx in (-1, 1):
        for _ in range(banyak):
            u = g.random() ** .9; x = (.013 + .040 * u) * s; z = h['ez'] + (.0215 + naik + .0042 * math.sin(min(1, u * 1.35) * math.pi * .62) - .0060 * max(0, u - .62) / .38) * s; z += g.uniform(-1, 1) * (.0040 * (1 - .75 * max(0, u - .35) / .65) * (.55 + .45 * min(1, u / .18))) * s * tebal; q = T.ray_cast(Vector((sx * x, h['cy'] - h['b'] * 2, z)), Vector((0, 1, 0)))
            if q[0] is None: continue
            nm = q[1]; nm = nm if nm.y < 0 else -nm; f = PV[q[2]]; w = np.array([1 / ((Vector(V[i]) - q[0]).length + 1e-5) for i in f][:3]); w /= w.sum(); d = Vector((sx * (.35 + .9 * u), 0, .85 - 1.15 * u)) + Vector(g.normal(0, .12, 3)); d -= nm * d.dot(nm); d = d.normalized() * float(g.uniform(.0050, .0085)) * s; R.append(tuple(q[0] + nm * .0002)); D.append([tuple(d * a + nm * (.0009 * math.sin(a * 2.4))) for a in np.linspace(0, 1, K)]); I.append(f[:3]); B.append(w)
    R, D, I, B = np.array(R), np.array(D), np.array(I), np.array(B); of = R - (V[I] * B[..., None]).sum(1); hc = bpy.data.hair_curves.new('alis'); hc.add_curves([K] * len(R)); ob = link(bpy.data.objects.new(n.n + '.helai_alis', hc), None, mat(n.n + '_alis', warna, .5)); hc.attributes.new('radius', 'FLOAT', 'POINT').data.foreach_set('value', np.tile(np.array([.00028, .00026, .00018, .00005]) * s * tebal, len(R)).astype(np.float32))
    def ikut():
        bpy.context.view_layer.update(); mo = [q for q in o.modifiers if q.type == 'SUBSURF']; st = [q.show_viewport for q in mo]; [setattr(q, 'show_viewport', False) for q in mo]; bpy.context.view_layer.update(); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m2 = e.to_mesh(); W = np.empty(len(m2.vertices) * 3, np.float32); m2.vertices.foreach_get('co', W); W = W.reshape(-1, 3); e.to_mesh_clear(); [setattr(q, 'show_viewport', v) for q, v in zip(mo, st)]
        if len(W) != len(V): return
        M = np.array(o.matrix_world); b = n.r.pose.bones['head']; H = np.array((n.r.matrix_world @ b.matrix @ b.bone.matrix_local.inverted()).to_3x3()); P = (W[I] * B[..., None]).sum(1) @ M[:3, :3].T + M[:3, 3] + of @ H.T; hc.attributes['position'].data.foreach_set('vector', (P[:, None] + D @ H.T).astype(np.float32).ravel()); hc.update_tag()
    ikut(); return ikut
