"""Benda siap pakai lintas video: HP bersenter, permukaan air beriak, bahan kabut."""
import bpy, math, random
import numpy as np
from mathutils import Vector, Matrix
from kit import *
from alat import *
PT = (1, .90, .74)
class HP:
    """Ponsel bersenter di tangan k; sorot mengikuti arah target."""
    def __init__(s, m, k='r', kuat=120, sudut=44):
        b = dict(hp=mat('hp_hitam', (.012, .012, .014), .25, coat=.5)); s.m, s.k = m, k; s.e = empty('hp', (0, 0, 0)); s.e['tempel'] = 1; box((0, 0, 0), (.074, .152, .009), b['hp'], s.e, .006, seg=3); s.led = mat('led', (1, 1, 1), .3, emit=PT, power=90); ball((.022, .058, -.0055), (.0052, .0052, .002), s.led, s.e, 2); mesh('layar', [(x, y, .0050) for x, y in ((-.034, -.071), (.034, -.071), (.034, .071), (-.034, .071))], [(0, 1, 2, 3)], mat('layar', (.1, .2, .3), .2, emit=(.4, .6, .9), power=.8), s.e, False); d = bpy.data.lights.new('sorot', 'SPOT'); d.energy = kuat; d.color = PT; d.spot_size = math.radians(sudut); d.spot_blend = .45; d.shadow_soft_size = .012; s.l = bpy.data.objects.new('sorot', d); bpy.context.scene.collection.objects.link(s.l); s.l.parent = s.e; s.l.location = (.022, .058, -.012); s.kuat = kuat
    def ikut(s, target, k=1):
        bpy.context.view_layer.update(); p = titik(s.m, 'middle_01_' + s.k, True); d = (Vector(target) - p).normalized(); y = Vector((0, 0, 1)) - d * d.z; y = y.normalized() if y.length > .05 else Vector((0, 1, 0)); x = y.cross(-d); s.e.matrix_world = Matrix((x, y, -d)).transposed().to_4x4(); s.e.matrix_world.translation = p + d * .014 + y * .02; s.l.data.energy = s.kuat * k
def genggam(m, k): m.jari(k, 38); [m.putar(f'thumb_{n}_{k}', 0, 0, (18 if k == 'l' else -18)) for n in ('02', '03')]
def kabut_bahan(k=.05):
    n = 'uap_s'
    if n in bpy.data.materials: return bpy.data.materials[n]
    um = bpy.data.materials.new(n); nt = um.node_tree; N = nt.nodes; L = nt.links; out = next(q for q in N if q.type == 'OUTPUT_MATERIAL'); tr = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (.42, .55, .80, 1); em.inputs[1].default_value = .34; lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; pw = N.new('ShaderNodeMath'); pw.operation = 'MULTIPLY_ADD'; pw.inputs[1].default_value = -k * 1.7; pw.inputs[2].default_value = k; pw.use_clamp = True; mx = N.new('ShaderNodeMixShader'); L.new(lw.outputs['Facing'], pw.inputs[0]); L.new(pw.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0]); return um
class Air:
    """Permukaan air dengan riak: update(t, [(x, y, mulai, kuat)])."""
    def __init__(s, R, loc, warna=(.004, .007, .010), N=70):
        a = np.linspace(-1, 1, N); X, Y = np.meshgrid(a, a, indexing='ij'); r = np.maximum(np.abs(X), np.abs(Y)); q = np.hypot(X, Y) + 1e-9; s.X, s.Y = X * r / q * R, Y * r / q * R; s.N = N; s.o = mesh('air', np.stack([s.X, s.Y, 0 * X], -1).reshape(-1, 3), [(i * N + j, (i + 1) * N + j, (i + 1) * N + j + 1, i * N + j + 1) for i in range(N - 1) for j in range(N - 1)], mat('air', warna, .035, coat=1)); s.o.location = loc; s.o['tempel'] = 1
    def update(s, t, riak=(), tenang=.0006):
        z = tenang * (np.sin(s.X * 23 + t * 2) + np.sin(s.Y * 19 - t * 1.7))
        for x, y, m, k in riak:
            u = t - m
            if u > 0: d = np.hypot(s.X - x, s.Y - y); z = z + k * np.sin(d * 70 - u * 15) * np.exp(-d * 3.2 - u * .8) * np.clip((u * .42 - d) / .05, 0, 1)
        s.o.data.vertices.foreach_set('co', np.stack([s.X, s.Y, z], -1).astype(np.float32).ravel()); s.o.data.update()
