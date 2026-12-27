"""Ibu Pulang Part 2. Tempat, tokoh, pocong, dan lampu dari ibupulang1. Yang baru: bekas jari biru di pergelangan kanan Laras, wajah Ibu, kaca jendela.
Mulut Laras diam di semua shot; Bapak dan Dimas bicara hanya di s04a, s07, s13b, s18c."""
import os, sys, math, json, random, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _muat(nama, set_):
    if nama not in sys.modules: sp = importlib.util.spec_from_file_location(nama, f'{B}/{set_}/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules[nama] = m_; sp.loader.exec_module(m_)
    return sys.modules[nama]
P1 = _muat('ibu_p1', 'ibupulang1'); from ibu_p1 import *; muat(os.path.join(B, 'ibupulang2'))
import kit, bpy, bmesh, numpy as np; from kit import *; from alat import *; from mathutils import Vector, Matrix
from pose import gerak, jalan, duduk_di, duduk_tepi, lepas, laju
pi, sin, cos = math.pi, math.sin, math.cos
# ---------- bekas jari biru
def biru(n, kuat=1.0, k='r', penuh=0):
    """Bekas empat jari kecil melingkar di pergelangan k. Dihitung di shader dari posisi badan diam, jadi ikut tangan. Lengan baju kanan digulung sedikit di atasnya."""
    Bn = n.r.data.bones; w = Bn['hand_' + k].head_local.copy(); e = Bn['lowerarm_' + k].head_local.copy(); ax = (e - w).normalized(); o = n.o['kulit']; me = o.data; ts, tl = me.texspace_size.copy(), me.texspace_location.copy()
    rad = lambda c: (c - w) - ax * (c - w).dot(ax); b = bmesh.new(); b.from_mesh(me); b.verts.ensure_lookup_table(); E = [q for q in b.edges if q.is_boundary and all((v.co - w).length < .14 and (v.co - w).dot(ax) > .02 for v in q.verts)]; LY = list(b.verts.layers.shape.values())
    def geser(V, f):
        for v in V:
            d = f(v.co) - v.co; v.co += d
            for y in LY: v[y] = v[y] + d
    tepi = list({v for q in E for v in q.verts}); ct = sum((rad(v.co) for v in tepi), Vector()) / max(1, len(tepi)); r0 = sorted(rad(v.co).length for v in tepi)[len(tepi) // 2] if tepi else .02
    geser(tepi, lambda c: w + ax * .050 + ct + (rad(c) - ct).normalized() * (.55 * (rad(c) - ct).length + .45 * r0))
    for i in range(5):
        G = bmesh.ops.extrude_edge_only(b, edges=E)['geom']; V = [x for x in G if isinstance(x, bmesh.types.BMVert)]; E = [x for x in G if isinstance(x, bmesh.types.BMEdge)]; geser(V, lambda c: c + ax * .019 + (rad(c) - ct) * .045)
    bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free()
    me.use_auto_texspace = False; me.texspace_size, me.texspace_location = ts, tl
    b = bmesh.new(); b.from_mesh(n.o['baju'].data); bmesh.ops.delete(b, geom=[v for v in b.verts if (v.co - w).length < .12 and (v.co - w).dot(ax) < .080], context='VERTS')
    for v in b.verts:
        t = (v.co - w).dot(ax)
        if (v.co - w).length < .20 and 0 < t < .165: v.co = w + ax * t + rad(v.co) * (.70 + .30 * min(1, max(0, (t - .09) / .07)))
    b.to_mesh(n.o['baju'].data); b.free()
    m = o.data.materials[0].copy(); m.name = 'kulit_biru'; o.data.materials[0] = m; nt = m.node_tree; N, L = nt.nodes, nt.links; p = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); s0 = p.inputs['Base Color'].links[0].from_socket
    def vm(op, a, b_): q = N.new('ShaderNodeVectorMath'); q.operation = op; L.new(a, q.inputs[0]); q.inputs[1].default_value = b_; return q
    def mt(op, a, b_=None, c=None):
        q = N.new('ShaderNodeMath'); q.operation = op
        for i, x in enumerate((a, b_, c)):
            if x is None: continue
            if hasattr(x, 'links') or hasattr(x, 'node'): L.new(x, q.inputs[i])
            else: q.inputs[i].default_value = x
        return q.outputs[0]
    tc = N.new('ShaderNodeTexCoord'); P = vm('MULTIPLY', tc.outputs['Generated'], tuple(2 * x for x in ts)).outputs[0]; d = vm('ADD', P, tuple(l - t - q for l, t, q in zip(tl, ts, w))).outputs[0]; s = vm('DOT_PRODUCT', d, tuple(ax)).outputs['Value']; j = N.new('ShaderNodeVectorMath'); j.operation = 'LENGTH'; L.new(d, j.inputs[0])
    dp = -n.tg[k]['N']; dp = (dp - ax * dp.dot(ax)).normalized(); sm = ax.cross(dp); u = mt('ARCTAN2', vm('DOT_PRODUCT', d, tuple(sm)).outputs['Value'], vm('DOT_PRODUCT', d, tuple(dp)).outputs['Value'])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 95; nz.inputs['Detail'].default_value = 2; L.new(P, nz.inputs['Vector']); s = mt('ADD', s, mt('MULTIPLY', mt('SUBTRACT', nz.outputs[0], .5), .0035)); s = mt('ADD', s, mt('MULTIPLY', u, .0022)); T = None
    ua = mt('ABSOLUTE', u)
    for c, lebar, ujung in ((.006, .0056, 1.75), (.0205, .0062, 2.15), (.035, .0060, 2.0), (.0485, .0052, 1.55)):
        a = mt('DIVIDE', mt('SUBTRACT', s, c), lebar); a = mt('POWER', 2.718, mt('MULTIPLY', mt('MULTIPLY', a, a), -1)); q = N.new('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; L.new(ua, q.inputs[0]); q.inputs[1].default_value = ujung - .45; q.inputs[2].default_value = ujung + .25; q.inputs[3].default_value = 1; q.inputs[4].default_value = .06; a = mt('MULTIPLY', a, q.outputs[0]); T = a if T is None else mt('ADD', T, a)
    dekat = mt('LESS_THAN', j.outputs['Value'], .085); f = mt('MULTIPLY', mt('MULTIPLY', mt('MINIMUM', T, 1), dekat), .94 * kuat)
    if penuh: q = N.new('ShaderNodeMapRange'); L.new(s, q.inputs[0]); q.inputs[1].default_value = .048; q.inputs[2].default_value = .068; q.inputs[3].default_value = 1; q.inputs[4].default_value = 0; f = mt('MAXIMUM', f, mt('MULTIPLY', mt('MULTIPLY', q.outputs[0], mt('LESS_THAN', j.outputs['Value'], .26)), mt('MULTIPLY_ADD', nz.outputs[0], .25, .70 * penuh)))
    x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(f, x.inputs[0]); L.new(s0, x.inputs[6]); x.inputs[7].default_value = (.016, .020, .088, 1); L.new(x.outputs[2], p.inputs['Base Color'])
_dimas = dimas
def dimas(loc, rz=0):
    n = _dimas(loc, rz); [q.__setattr__('strength', .003) for q in n.o['baju'].modifiers if q.type == 'DISPLACE']; return n
def laras2(loc, rz=0): n = laras(loc, rz); biru(n); return n
# ---------- wajah Ibu
class IbuW(Ibu_):
    """Pocong dengan wajah orang di foto (tokoh 'ibu'), pucat kelabu, mata terbuka."""
    def __init__(s, loc=PC, rz=RP):
        super().__init__(loc, rz, buka=(.066, .102)); s.gm.hide_render = True; n = Manusia(TI, 'ibu', (0, 0, 0), 0); n.diam(0); n.ekspresi(sedih=.22, kaget=.22); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); s.w = empty('wajah_ibu', (0, -.026, -.004), s.p.hd); s.w.scale = (1.02,) * 3; s.mt = []; c = Vector((0, n.m['cy'], n.m['ez'] - .022)); jk = Vector((0, .030, 0))
        for k in ('kulit', 'mata', 'iris', 'pupil', 'bulumata', 'gigi'):
            o = n.o[k]; me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); b = bmesh.new(); b.from_mesh(me); bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.z < 1.285 or v.co.y > -.045 or abs(v.co.x) > .074], context='VERTS'); [v.co.__isub__(c - jk) for v in b.verts]; b.to_mesh(me); b.free(); q = bpy.data.objects.new('ibu_' + k, me); bpy.context.scene.collection.objects.link(q); q.parent = s.w; q['tempel'] = 1; me.materials.clear(); M_ = o.data.materials[0]
            if k == 'kulit':
                M_ = M_.copy(); M_.name = 'kulit_mayat'; nt = M_.node_tree; N, L = nt.nodes, nt.links; p = next(x for x in N if x.type == 'BSDF_PRINCIPLED'); a = p.inputs['Base Color'].links[0].from_socket; h = N.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = .22; h.inputs['Value'].default_value = 1.05; L.new(a, h.inputs['Color']); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[0].default_value = .22; L.new(h.outputs[0], x.inputs[6]); x.inputs[7].default_value = (.30, .335, .345, 1); L.new(x.outputs[2], p.inputs['Base Color'])
            me.materials.append(M_); me.shade_smooth()
            if k in ('iris', 'pupil'): s.mt.append(q)
        for o in list(n.o.values()) + [h['ob'] for h in n.hr] + list(getattr(n, 'tabrak', [])): bpy.data.objects.remove(o)
        bpy.data.objects.remove(n.r); ball((0, .055, -.01), (.086, .052, .118), mat('gelap_muka', (.0012, .0012, .0014), .95), s.p.hd, 4)
    def lirik(s, x=0, z=0): [o.__setattr__('location', (x, (x * x + z * z) / .024, z)) for o in s.mt]
# ---------- tempat
def tembus(m, k=.6):
    """Kain tipis: cahaya dari belakang tembus, jadi bayangan jatuh di gorden."""
    nt = m.node_tree; N, L = nt.nodes, nt.links; p = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); ke = [l.to_socket for l in p.outputs[0].links]; t = N.new('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value = (.62, .60, .52, 1); x = N.new('ShaderNodeMixShader'); x.inputs[0].default_value = k; L.new(p.outputs[0], x.inputs[1]); L.new(t.outputs[0], x.inputs[2]); [L.new(x.outputs[0], q) for q in ke]
def kaca():
    m = bh(); g = mat('kaca_j', (.55, .62, .66), .04, coat=1, alpha=.045); o = mesh('kaca_jendela', [(2.03, -.060, .93), (3.07, -.060, .93), (3.07, -.060, 1.945), (2.03, -.060, 1.945)], [(0, 1, 2, 3)], g, None, False); o.visible_shadow = False; o['tempel'] = 1; balok([(2.785, -.055, 1.435, .042, .036, 1.02), (2.05, -.055, 1.435, .036, .036, 1.02), (2.40, -.055, .94, .74, .036, .036), (2.40, -.055, 1.93, .74, .036, .036)], m['kj'], None, 'sayap_j', .004)
    s = empty('gerendel_j', (2.785, -.030, 1.17)); balok([(0, 0, 0, .026, .010, .075)], m['kn'], s, 'plat_j', .003); q = empty('tuas_j', (0, .014, 0), s); tube([(0, -.012, 0), (0, .006, 0)], .008, m['kn'], q, 12); tube([(0, .006, 0), (-.022, .010, 0), (-.075, .010, 0)], .0062, m['kn'], q, 12); return q
def pagi(tamu=.55, kamar=.35, **a):
    suasana(.0035, (.016, .022, .024), (.085, .110, .118)); R = Rumah(tamu=tamu, kamar=kamar, **a); g = bpy.data.materials.get('gorden_d')
    if g: p = next(q for q in g.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); p.inputs['Emission Color'].default_value = (.70, .82, .86, 1); p.inputs['Emission Strength'].default_value = .30
    return R
PG = (.84, .94, 1)
def kasur_pagi(**a): R = pagi(isi_=False, **a); isi((2.55, .35, 1.7), (2.4, 1.6, .7), 15, PG, .9); isi((1.4, 2.5, 1.9), (2.4, 1.5, .7), 5, KN, .6); return R
def duduk_k(n, t, x, y, rz=0): gerak(n, 'sit-ground-idle', t); [n.putar('clavicle_' + q) for q in 'lr']; n.r.rotation_euler = (0, 0, rz); n.r.location.x, n.r.location.y = x, y; bpy.context.view_layer.update()
LK, LR = (2.16, 1.42), .55      # Laras duduk di kasur, serong ke Dimas
def pamer(n, t, q=0, tinggi=.40, maju=.27, sisi=.02):
    """Tangan kanan diangkat di depan dada, pergelangan diputar pelan (q derajat)."""
    bpy.context.view_layer.update(); f, l = arah(n, (0, -1, 0)), arah(n, (1, 0, 0)); T = titik(n, 'pelvis', False) + f * maju + l * sisi + Vector((0, 0, tinggi)); a = math.radians(q); F = (l * .86 + Vector((0, 0, .40)) + f * .16).normalized(); N0 = (-f - F * (-f).dot(F)).normalized(); N = N0 * cos(a) + F.cross(N0) * sin(a); n.letak('r', T, F, N, siku=-l * .8 - f * .1 + Vector((0, 0, -1))); n.rileks('r', .8); bpy.context.view_layer.update(); return titik(n, 'hand_r', False).lerp(titik(n, 'lowerarm_r', False), .10)
def lutut_tangan(n, k): bpy.context.view_layer.update(); q = 1 if k == 'l' else -1; p = titik(n, 'calf_' + k, False); n.letak(k, p + arah(n, (0, -.01, 0)) + Vector((0, 0, .075)), arah(n, (-.2 * q, -1, -.35)), arah(n, (0, -.3, -1)), siku=arah(n, (.8 * q, .3, -.5))); n.rileks(k, .7)
# ---------- s01-s04 pagi di kasur
def s01a():
    R = kasur_pagi(); n = laras2((*LK, .16), LR); c = Cam(60)
    def u(t, d): duduk_k(n, t * .5, *LK, LR); n.kepala(x=20, z=-6); w = pamer(n, t, -62 + 80 * ease((t - .2) / max(1.6, d - .8))); lutut_tangan(n, 'l'); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); f = arah(n, (0, -1, 0)); l = arah(n, (1, 0, 0)); c.at(tuple(w + f * (.42 - .05 * e) + l * (.02 + a) + Vector((0, 0, .15 + b))), tuple(w + Vector((0, 0, .012)))); return w
    return u
def s02a():
    R = kasur_pagi(); n = laras2((*LK, .16), LR); c = Cam(40)
    def u(t, d): duduk_k(n, t * .5, *LK, LR); q = ease((t - .4) / .9); n.kepala(x=18 + 8 * q, z=-6); pamer(n, t, -30 + 24 * sin(t * 1.3)); lutut_tangan(n, 'l'); n.ekspresi(sedih=.35, takut=.30, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((1.34 + .05 * e + a, .16 + .05 * e, 1.10 + b), (2.18, 1.34, .68))
    return u
def s02b(): return P1.s01b()
def s03a():
    R = kasur_pagi(); n = laras2((*LK, .16), LR); c = Cam(62)
    def u(t, d):
        duduk_k(n, t * .5, *LK, LR); n.kepala(x=22, z=-6); w = pamer(n, t, -20); h = titik(n, 'hand_r', False); e_ = titik(n, 'lowerarm_r', False); ax = (e_ - h).normalized(); f, l = arah(n, (0, -1, 0)), arah(n, (1, 0, 0)); g = sin(t * 6.2); L_ = Vector((0, 0, 1)); L_ = (L_ - ax * L_.dot(ax)).normalized(); F = ax.cross(L_); F = F if F.dot(f) > 0 else -F; n.letak('l', h + ax * (.060 + .026 * g) + L_ * .046 - F * .022, F, -L_, siku=l * .9 + Vector((0, 0, .1))); n.jari('l', 42, 20); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at(tuple(w + f * (.44 - .04 * e) - l * (.10 - a) + Vector((0, 0, .16 + b))), tuple(w + Vector((0, 0, .008))))
    return u
def s03b():
    R = kasur_pagi(); n = laras2((*LK, .16), LR); c = Cam(50)
    def u(t, d):
        duduk_k(n, t * .5, *LK, LR); q = ease((t - .1) / .6); g = q * (.6 + .4 * sin(t * 2.1)); n.putar('spine_02', 5 * q + .9 * sin(t * 41) * g); n.putar('spine_03', 4 * q + .8 * sin(t * 47 + 1) * g); n.kepala(x=16 + .8 * sin(t * 43) * g, z=-8); bpy.context.view_layer.update(); f, l = arah(n, (0, -1, 0)), arah(n, (1, 0, 0)); T = titik(n, 'spine_03', False) + f * (.185 - .035 * q) + Vector((0, 0, .130)); n.letak('r', T + l * .035, l * .55 + Vector((0, 0, .85)), -f, siku=-l * .8 + Vector((0, 0, -1))); n.rileks('r', 1.1); n.letak('l', T + f * .050 - l * .030 - Vector((0, 0, .055)), -l * .85 + Vector((0, 0, .45)), -f, siku=l * .8 + Vector((0, 0, -1))); n.rileks('l', .9); n.ekspresi(takut=.45, sedih=.35, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); muka_k(c, n, LR, 40, 1.42 - .10 * e, .02 + b, -.13, (a, 0))
    return u
DK = (2.92, 2.10); DR = yaw((*DK, 0), (*LK, 0)); LD = yaw((*LK, 0), (*DK, 0))
def s04a():
    R = kasur_pagi(); n = laras2((*LK, .16), LR); m = dimas((*DK, .16), DR); muka(m, 6, (-.5, -.7, .35), PG); c = Cam(52)
    def u(t, d): duduk_k(n, t * .5, *LK, 1.15); n.kepala(x=2, z=math.degrees(LD - 1.15) * .8); n.rambut(t, 0); duduk_k(m, t * .5, *DK, DR); [lutut_tangan(m, k) for k in 'lr']; m.kepala(x=-4 + 3 * ease((t - .3) / .6), z=-9); ucap_tokoh(m, 'DIMAS', 's04a', t, takut=.08); m.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); g = Vector((sin(LD), -cos(LD), 0)); s_ = Vector((cos(LD), sin(LD), 0)); h = titik(m, 'head', False); q = Vector((*LK, 0)) - g * (.98 - .06 * e) - s_ * (.17 + a); c.at((q.x, q.y, 1.10 + b), (h.x - .02, h.y, h.z + .02))
    return u
def s04b():
    R = kasur_pagi(); n = laras2((*LK, .16), LR); c = Cam(64)
    def u(t, d): duduk_k(n, t * .5, *LK, .1); [lutut_tangan(n, k) for k in 'lr']; q = ease((t - .55) / .28); n.putar('spine_03', 0, 0, 14 - 36 * q); n.kepala(x=2, z=58 - 122 * q); lirik(n, -.0014 * q, 0); n.ekspresi(takut=.35 + .45 * q, kaget=.35 * q, kedip=1 if .50 < t < .60 else 0); n.rambut(t, .2 * q); a, b = shake(t, .004); e = ease(t / d); h = titik(n, 'head', False); c.at((h.x - .50 + a, h.y - 1.28 + .06 * e, h.z + .10 + b), (h.x, h.y, h.z + .04))
    return u
def s04c():
    malam_r(); R = Rumah(tamu=.85, kamar=.40, isi_=False, tanpa=('kanan',)); suasana(.0035, (.016, .022, .024), (.05, .07, .075)); isi((2.4, .5, 1.8), (1.0, 2.1, 1.0), 14, PG, .7); isi((2.6, 2.7, 1.6), (1.0, 2.1, .9), 3, KN, .5); c = Cam(36)
    def u(t, d): e = ease(t / d); a, b = shake(t, .004); c.at((3.15 - .55 * e + a, 1.86 + .06 * e, 1.10 + b), (1.0, 2.12, 1.04))
    return u
# ---------- s05
def s05a():
    R = pagi(tanpa=('kiri',)); n = laras2((.55, 2.10, 0), 0); isi((-2.4, .6, 2.1), (-.4, 1.4, 1.0), 22, PG, .9); isi((-1.5, 3.4, 2.1), (-.3, 1.5, 1.0), 12, KN, .7); c = Cam(33); a0, a1 = (.72, 2.12), (-.88, .60); T = 1.75; a_ = 2.2 / (T * laju(n, 'walk-female'))
    def u(t, d): jalan(n, 'walk-female', a0, a1, t, detik=T); q = ease((t - T + .22) / .4); q and gerak(n, 'walk-female', min(t, T) * a_, ke=('idle-subtle', t, q)); n.r.rotation_euler.z = yaw((*a0, 0), (*a1, 0)) * (1 - q * .85); n.kepala(x=4 + 8 * q, z=4); n.ekspresi(takut=.45, kedip=kd(t)); n.rambut(t, .3 * (1 - q)); a, b = shake(t, .007); e = ease(t / d); c.at((-2.95 + .10 * e + a, 1.62 - .10 * e, 1.42 + b), (-.55 - .20 * e, 1.42 - .72 * e, 1.02))
    return u
def s05b():
    R = pagi(tanpa=('kiri', 'sekat')); n = laras2((-.88, .42, 0), .10); isi((-1.35, .35, 1.8), (-.7, 0, 1.2), 5, KN, .35); isi((-.1, .9, 1.4), (-.7, 0, 1.2), 6, PG, .4); c = Cam(46)
    def u(t, d): tegak(n, t * .2); n.kepala(x=16); g = max(0, sin((t - .35) * 5.2)) if t > .35 else 0; [o.location.__setattr__('x', .030) for o in R.gr]; R.gr[1].location.x = .030 - .003 * g; K = Vector((-.710 + .030, .026, 1.18)); bpy.context.view_layer.update(); n.letak('r', K + Vector((-.030 - .005 * g, .046, .026)), (.80, -.55, .10), (.25, -.60, -.75), siku=(-.9, .4, -.7)); n.jari('r', 40 + 10 * g, 34); n.letak('l', (-.72, .028, .98), (-.25, 0, 1), (0, -1, 0), siku=(.9, .5, -.7)); n.rileks('l', .35); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-1.40 + .05 * e + a, .34, 1.46 + b), (-.72, .06, 1.20))
    return u
# ---------- s06-s08 Bapak
def bapak_kursi(**a):
    R = pagi(kasur=False, isi_=False, **a); kursi(*KBp, 0); p = bapak((0, 0, 0)); isi((-1.7, 1.7, 2.0), (-.1, 3.1, 1.0), 16, PG, .8); isi((.7, 1.5, 1.9), (-.1, 3.1, 1.0), 9, KN, .6)
    def f(t): duduk_tepi(p, 'sitting-idle', t, *KBp, .43, 0); p.putar('spine_02', 5); bpy.context.view_layer.update(); [paha(p, k) for k in 'lr']
    return R, p, f
def s06a():
    R, p, f = bapak_kursi(tanpa=('kiri',)); n = laras2((-.30, 2.36, 0), yaw((-.30, 2.36, 0), (-.10, 3.45, 0))); c = Cam(33); rz = yaw((-.30, 2.36, 0), (-.10, 3.45, 0))
    def u(t, d):
        f(t); q = ease((t - .25) / .6); w = ease((t - .8) / .5); p.kepala(x=4 + 16 * w, z=-4); p.ekspresi(takut=.45 * w, sedih=.3, kedip=kd(t, 2)); p.rambut(t, 0); tegak(n, t * .3); n.putar('spine_02', 6 * q); n.kepala(x=16, z=0); b0 = n.ambil('r'); g = arah(n, (0, -1, 0)); l = arah(n, (1, 0, 0)); T = n.r.location + g * .40 + l * .02 + Vector((0, 0, 1.03)); n.letak('r', T, g * .9 + l * .2 + Vector((0, 0, .25)), Vector((0, 0, 1)) + l * .5, siku=-l * .8 + Vector((0, 0, -1))); n.rileks('r', .8); n.pasang_pose('r', b0, n.ambil('r'), q); n.ekspresi(takut=.35, sedih=.25, kedip=kd(t)); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-2.42 + .12 * e + a, 2.32 + .05 * e, 1.34 + b), (-.24, 2.84, .98))
    return u
def manset(n, k):
    """Ujung lengan kemeja yang bisa ditarik menutupi pergelangan."""
    e = empty('manset'); e['tempel'] = 1; m = mat('manset_b', (.170, .098, .052), .86, pola=('kotak', (.060, .034, .020), .046), bump=.28, bscale=38); o = lathe('manset_k', lambda S, T: np.stack([(.037 + .004 * np.sin(T * 3 + S * 5) + .003 * np.cos(S * 30)) * np.cos(T), (.031 + .003 * np.sin(T * 2 + S * 8)) * np.sin(T), S * .13], -1).reshape(-1, 3), 48, 20, m, e, .003); o['tempel'] = 1
    def u(geser): bpy.context.view_layer.update(); a, b = titik(n, 'hand_' + k, False), titik(n, 'lowerarm_' + k, False); z = (b - a).normalized(); x = Vector((0, 0, 1)); x = (x - z * z.dot(x)).normalized(); M_ = Matrix((x, z.cross(x), z)).transposed().to_4x4(); M_.translation = a + z * geser; e.matrix_world = M_; return a, z
    return u
def s06b():
    R, p, f = bapak_kursi(); m = manset(p, 'r'); isi((-1.0, 2.5, 1.5), (-.15, 3.0, .75), 5, PG, .4); c = Cam(58)
    def u(t, d):
        f(t); p.putar('spine_02', 9); p.kepala(x=22); bpy.context.view_layer.update(); g, l = arah(p, (0, -1, 0)), arah(p, (1, 0, 0)); P = titik(p, 'pelvis', False) + g * .36 - l * .06 + Vector((0, 0, .235)); p.letak('r', P, g * .75 + l * .55 + Vector((0, 0, -.05)), l * .5 + Vector((0, 0, -1)), siku=-l * .9 + g * .1 + Vector((0, 0, -.5))); p.rileks('r', 1.1); q = ease((t - .35) / .9); s = .045 - .075 * q; w, z = m(s); K = w + z * (s + .022); p.letak('l', K + Vector((0, 0, .052)) + l * .030 - z * .0, -l * .80 + g * .25 + Vector((0, 0, -.18)), Vector((0, 0, -1)) - l * .2, siku=l * .9 + Vector((0, 0, -.3))); p.jari('l', 44, 40); p.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((P.x - .44 + .04 * e + a, P.y - .60, P.z + .46 + b), (P.x + .01, P.y + .04, P.z + .01))
    return u
def s07a():
    R, p, f = bapak_kursi(); c = Cam(52); psi = yaw((*KBp, 0), (-.55, 2.36, 0))
    def u(t, d): f(t); q = ease((t - .1) / .5); p.kepala(x=-12 + 3 * q, z=math.degrees(psi) * q); ucap_tokoh(p, 'BAPAK', 's07a', t, sedih=.45, takut=.30); p.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); muka_k(c, p, psi, 42, 1.36 - .08 * e, .02 + b, .02, (a, 0))
    return u
def ambang(rz=-pi / 2, x=1.02, y=2.12, kuat=1.0): R = pagi(tanpa=('kiri',), isi_=False, kasur=True); m = dimas((x, y, 0), rz); isi((-.5, 1.5, 1.6), (1.0, 2.1, .9), 9 * kuat, PG, .5); isi((-.3, 3.0, 1.5), (1.0, 2.1, .9), 4 * kuat, KN, .5); return R, m
def s07b():
    R, m = ambang(); psi = yaw((1.02, 2.12, 0), (-.10, 3.40, 0)); c = Cam(60)
    def u(t, d): tegak(m, t * .3); m.r.rotation_euler.z = -pi / 2 - .25; m.kepala(x=-9, z=math.degrees((psi - (-pi / 2 - .25) + pi) % (2 * pi) - pi) * .8); ucap_tokoh(m, 'DIMAS', 's07b', t); m.o['bulumata'] and [q.__setattr__('value', 0) for o in (m.o['kulit'], m.o['bulumata']) if o.data.shape_keys for q in o.data.shape_keys.key_blocks if q.name == 'kedip']; m.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(m, 'head', False); c.at((h.x - 1.40 + .14 * e + a, h.y - .22 + .02 * e, h.z + .03 + b), (h.x, h.y, h.z + .01))
    return u
def s07c():
    R = pagi(kasur=False, isi_=False); L0 = (-.55, 2.36, 0); psi = yaw(L0, (*KBp, 0)); n = laras2(L0, psi); isi((-1.9, 3.3, 1.8), (-.55, 2.36, 1.35), 8, PG, .5); isi((-1.7, 1.6, 1.6), (-.55, 2.36, 1.35), 4, KN, .5); c = Cam(64)
    def u(t, d): tegak(n, t * .3); q = ease((t - .9) / .6); n.kepala(x=12 - 6 * q, z=-2 - 12 * q); lirik(n, -.0024 * ease((t - .65) / .4), 0); n.ekspresi(sedih=.35, takut=.30 + .15 * q, kedip=1 if .8 < t < .92 else 0); n.rambut(t, .05); a, b = shake(t, .004); e = ease(t / d); h = titik(n, 'head', False); c.at((h.x - 1.05 + a, h.y + .92 - .07 * e, h.z + .05 + b), (h.x, h.y, h.z + .04))
    return u
def s08a():
    R, p, f = bapak_kursi(tanpa=('plafon',)); c = Cam(46)
    def u(t, d):
        f(t); q = ease((t - .1) / .5); p.putar('spine_01', 8 * q); p.putar('spine_02', 6 + 9 * q); p.kepala(x=8 + 30 * q); bpy.context.view_layer.update(); g, l = arah(p, (0, -1, 0)), arah(p, (1, 0, 0)); P = titik(p, 'pelvis', False) + g * .42 + Vector((0, 0, .250)); w = sin(t * 4.6); p.letak('r', P - l * .012 + g * .008 * w, g * .55 + l * .80, l * .1 + Vector((0, 0, 1)), siku=-l * .9 + Vector((0, 0, -.5))); p.jari('r', 34 + 8 * w, 22); p.letak('l', P + l * .014 + Vector((0, 0, .048)) - g * .010 * w, g * .55 - l * .80, Vector((0, 0, -1)), siku=l * .9 + Vector((0, 0, -.5))); p.jari('l', 38 - 8 * w, 26); p.ekspresi(sedih=.8, takut=.3, kedip=.6 * q); p.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((-.52 + .05 * e + a, 1.98 + .06 * e, 2.12 + b), (-.11, 3.13, .82))
    return u
def tarik_baju(dekat):
    R, p, f = bapak_kursi(tanpa=('depan_t',)); n = laras2((.12, 2.02, 0), pi / 2); m = dimas((.62, 2.02, 0), -pi / 2); c = Cam(56 if dekat else 35); isi((.2, .2, 1.9), (.4, 2.0, .9), 10, PG, .7)
    def u(t, d):
        f(t); p.putar('spine_02', 12); p.kepala(x=30); p.rambut(t, 0); q = ease((t - .15) / .5); w = ease((t - .8) / 1.6); j = .22 * w + .02 * sin(t * 4) * q; tegak(n, t * .3); n.r.location.x = .12 + j * .8; n.r.rotation_euler.z = pi / 2 - .1; n.langkah(j * .8, 0, .1) if 0 < w < 1 else None; n.putar('spine_02', 0, -3 * q, 14 * q); n.kepala(x=6, z=62 * ease((t - .5) / .6)); [n.rileks(k) for k in 'lr']; bpy.context.view_layer.update(); n.letak('r', n.r.location + Vector((.20, -.02, 1.10)), (.10, .55, .75), (-1, 0, .1), siku=(-.3, -.8, -1)); n.rileks('r', .8); n.ekspresi(sedih=.4, takut=.25, kedip=kd(t)); n.rambut(t, 0)
        tegak(m, t * .3); m.r.location.x = .52 + j; m.langkah(-j, 0, .1) if 0 < w < 1 else None; m.putar('spine_01', -7 * q); m.kepala(x=-16, z=0); bpy.context.view_layer.update(); T = Vector((n.r.location.x + .128, 1.99, .775)); m.letak('r', T + Vector((.015, 0, 0)), (-.75, -.1, -.5), (.1, -1, -.1), siku=(.5, .8, -1)); m.jari('r', 56, 44); m.letak('l', T + Vector((.02, -.05, -.03)), (-.75, .1, -.5), (.1, 1, -.1), siku=(.5, -.8, -1)); m.jari('l', 56, 44); m.ekspresi(kedip=0); m.rambut(t, 0); a, b = shake(t, .005); e = ease(t / d)
        if dekat: c.at((T.x + .02 + a, T.y - 1.02 + .06 * e, 1.02 + b), (T.x + .02, T.y, .83))
        else: c.at((.30 + .05 * e + a, -.52 + .10 * e, 1.30 + b), (.36, 2.1, .94))
    return u
def s08b(): return tarik_baju(False)
def s08c(): return tarik_baju(True)
# ---------- s09
def malam_k(kamar=.38, **a): malam_r(); return Rumah(tamu=.25, kamar=kamar, isi_=False, **a)
def s09b():
    R = malam_k(.55); kaca(); p = bapak((2.52, .50, 0), 0); isi((2.0, 1.1, 1.8), (2.55, .1, 1.35), 5, KN, .4); isi((3.3, .9, 1.7), (2.55, .1, 1.35), 4.5, BR, .4); isi((2.55, -.9, 1.7), (2.55, 0, 1.4), 5, BU, .5); c = Cam(50)
    def u(t, d): q = ease((t - .15) / max(1.2, d - 1.2)); g = .105 * (1 - q); R.sibak(g, g); tegak(p, t * .2); bpy.context.view_layer.update(); r = .004 * sin(t * 23) * (q > .95); [(p.letak(k, (2.548 + s_ * (g + .020 + r), .158, 1.36 - .05 * (k == 'r')), (-s_ * .25, -.55, .75), (-s_ * .55, -.75, -.1), siku=(s_ * .9, .5, -.7)), p.jari(k, 42, 36)) for k, s_ in (('l', 1), ('r', -1))]; p.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((2.93 - .04 * e + a, .98, 1.62 + b), (2.53, .10, 1.36))
    return u
def s09a():
    R = malam_k(.55, tanpa=('kanan',)); kaca(); p = bapak((2.52, .52, 0), 0); isi((3.3, .5, 1.8), (2.55, .45, 1.45), 4.5, KN, .4); isi((3.4, 1.4, 1.7), (2.55, .45, 1.45), 3.5, BR, .4); c = Cam(50)
    def u(t, d): R.sibak(.13, .13); tegak(p, t * .3); q = ease((t - .3) / .7); p.kepala(x=2 + 9 * q, z=4 + 10 * q, y=0); p.r.rotation_euler.z = .10; bpy.context.view_layer.update(); [(p.letak(k, (2.548 + s_ * .152, .158, 1.36), (-s_ * .25, -.55, .75), (-s_ * .55, -.75, -.1), siku=(s_ * .9, .5, -.7)), p.jari(k, 42, 36)) for k, s_ in (('l', 1), ('r', -1))]; p.ekspresi(sedih=.4, takut=.45, kedip=kd(t)); p.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((3.98 - .08 * e + a, .30, 1.52 + b), (2.62, .38, 1.38))
    return u
# ---------- s10
def ranjang(kb=.24, kain=True, **a):
    R = malam_k(kb, **a); n = laras2((2.26, 1.72, 0)); m = dimas((XB, 1.95, 0)); rebah(n, 2.26, 1.72, 0); rebah(m, 2.74, 1.95, -38); S = Kain([n, m], 1.84, 3.30, .84, 1.96) if kain else None
    return R, n, m, S
def s10a():
    R, n, m, S = ranjang(tanpa=('plafon',)); isi((2.0, 1.4, 1.7), (2.4, 2.2, .3), 6, BR, .5); isi((3.0, 1.9, 1.8), (2.5, 2.2, .3), 3.4, KN, .5); c = Cam(43); P = Vector((2.52, 2.16, .405))
    def u(t, d):
        rebah(n, 2.26, 1.72, 0); rebah(m, 2.74, 1.95, -38); n.putar('spine_03', -1.2 * sin(t * 1.5)); n.letak('l', (2.17, 2.06, .425), (-.85, .25, .05), (0, .1, -1), siku=(.7, -.4, -.6)); n.rileks('l', .8); n.letak('r', P, (.93, .30, -.18), (0, .1, -1), siku=(-.5, -.8, .2)); n.rileks('r', .8); bpy.context.view_layer.update(); w = titik(n, 'hand_r', False).lerp(titik(n, 'lowerarm_r', False), .22); m.letak('l', w + Vector((.030, .030, .047)), (-.55, -.80, -.10), (.05, -.05, -1), siku=(.7, .4, .3)); m.jari('l', 40 + 5 * ease((t - .6) / .4), 34); q = ease((t - .9) / .5); n.kepala(x=6, z=4); lirik(n, .0012 * q, 0); n.ekspresi(takut=.55, kedip=1 if .55 < t < .68 else 0); n.rambut(t, 0); m.kepala(z=-26, x=4); m.ekspresi(kedip=1); m.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((2.45 + a, 2.02, 1.98 - .10 * e + b), (2.45, 2.17, .3))
    return u
TJ = lambda a, b, n: [Vector(a).lerp(Vector(b), i / n) for i in range(n + 1)]
def s10b():
    H = Halaman(gerbang=1.40, kabut=1.2, tamu=.25, kamar=.2); p = Ibu_((-1.04, -6.75, 0), pi); light('AREA', (-2.6, -2.6, 4.2), 120, (.70, .82, 1), 1.0, target=(-1.04, -5.7, 1.0), gl=False); c = Cam(40); mt = [.55, 1.50, 2.45, 3.4]
    def u(t, d): p.update(t, mt, (-1.04, -6.85, 0), (-1.04, -4.75, 0)); H.update(t); e = ease(t / d); c.at((.72 - .06 * e, -1.75 - .10 * e, 1.42), (-.90, -5.7, .98))
    return u
# ---------- s11
def s11a():
    H = Halaman(tamu=.4, kamar=.2, kabut=.6); p = Ibu_((-1.0, -1.2, 0), pi); isi((-2.3, -2.6, 1.5), (-1.0, -1.2, .2), 10, (.76, .86, 1), .5); isi((.4, -1.9, .9), (-1.0, -1.2, .2), 6, BU, .5); isi((-1.6, -.4, 1.4), (-1.0, -1.1, .1), 3, KN, .4); mt = [.60, 1.75, 2.9]; A, Z = Vector((-1.0, -1.95, 0)), Vector((-1.0, -.62, 0)); ps = [A.lerp(Z, (i + 1) / 3) for i in range(3)]; D_ = [Debu(q) for q in ps[:1]]; c = Cam(46)
    def u(t, d): p.update(t, mt, A, Z); [g.update(t - m) for g, m in zip(D_, mt)]; H.update(t); e = ease(t / d); b = .008 * sum(math.exp(-(t - m) * 9) * sin((t - m) * 40) for m in mt if t > m); c.at((-2.42 + .06 * e, -1.98 + .10 * e, .30 + b), (-1.0, -1.28, .27 + b))
    return u
def s11b():
    malam_r(); R = Rumah(tamu=.42, kamar=0, kasur=False); foto_meja(-1.76, 2.50); P = Vector((-1.50, 2.62, MJ)); lathe('gelas_a', lambda S, T: np.stack([P.x + (.030 + .006 * S) * np.cos(T), P.y + (.030 + .006 * S) * np.sin(T), P.z + .002 + .115 * S], -1).reshape(-1, 3), 48, 6, mat('kaca_g2', (.40, .47, .49), .04, coat=1, alpha=.20), None, .0026); U, V = 48, 16; F = [(i * U + j, i * U + (j + 1) % U, (i + 1) * U + (j + 1) % U, (i + 1) * U + j) for i in range(V - 1) for j in range(U)]; rr = np.linspace(.0005, .0325, V); th = np.linspace(0, 2 * pi, U, endpoint=False); RR, TH = np.meshgrid(rr, th, indexing='ij'); am = mat('air_g', (.085, .140, .155), .02, coat=1); air = mesh('air_gelas', np.zeros((U * V, 3)), F, am); lathe('air_badan', lambda S, T: np.stack([P.x + (.0275 + .004 * S) * np.cos(T), P.y + (.0275 + .004 * S) * np.sin(T), P.z + .006 + .074 * S], -1).reshape(-1, 3), 40, 4, mat('air_b', (.090, .150, .165), .05, alpha=.42), None, 0); isi((-2.4, 2.0, 1.2), tuple(P), 7, KN, .4); isi((-.7, 3.4, 1.0), tuple(P), 7, BR, .4); c = Cam(54); mt = [max(.12, W('s11b', 'gelas', .2) - .05), W('s11b', 'gelas', .2) + 1.10, W('s11b', 'gelas', .2) + 2.2]
    def u(t, d):
        z = sum(math.exp(-(t - m) * 2.6) * np.sin(RR * 620 - (t - m) * 34) * .0024 * min(1, (t - m) * 12) for m in mt if t > m) if any(t > m for m in mt) else 0 * RR; g = sum(math.exp(-(t - m) * 7) * sin((t - m) * 60) for m in mt if t > m); Q = np.stack([P.x + RR * np.cos(TH), P.y + RR * np.sin(TH), P.z + .080 + z], -1); air.data.vertices.foreach_set('co', Q.astype(np.float32).ravel()); air.data.update(); e = ease(t / d); c.at((-1.45 + .03 * e, 3.04 - .07 * e, .78 + .0016 * g), (-1.525, 2.62, .455 + .0016 * g))
    return u
# ---------- s12
KT = (.18, .72, 1.26)      # detik tiga ketukan sejak kata "diketuk" selesai (efek.py memakai angka yang sama)
def guncang(t, m0, a=1): return a * sum(math.exp(-(t - m0 - k) * 11) * cos((t - m0 - k) * 62) for k in KT if t > m0 + k)
def tamu_malam(k=.45, **a): malam_r(); return Rumah(tamu=k, kamar=.15, isi_=False, kasur=False, **a)
def s12a():
    R = tamu_malam(.55, tanpa=('belakang_t',)); kursi(-1.9, 1.6, -.5); p = bapak((-.98, 1.55, 0), 0); isi((.2, 3.7, 2.1), (-1, 1.6, 1.1), 15, BR, .8); isi((-2.4, 2.8, 1.9), (-1, 1.4, 1.1), 9, KN, .6); c = Cam(37)
    def u(t, d): tegak(p, t * .4); p.putar('spine_02', 4); p.kepala(x=3, y=5 * ease((t - .4) / .6)); q = ease((t - .5) / .7); [p.jari(k, 20 + 34 * q, 20 + 16 * q) for k in 'lr']; p.rambut(t, 0); a, b = shake(t, .005); e = ease(t / d); c.at((-.45 - .05 * e + a, 4.55 - .28 * e, 1.52 + b), (-.98, 1.0, 1.10))
    return u
def s12b():
    R = tamu_malam(.5, tanpa=('kiri', 'sekat')); isi((-1.35, .8, 1.8), (-.7, 0, 1.25), 6, KN, .35); isi((-.1, .9, 1.4), (-.7, 0, 1.25), 5, BR, .35); c = Cam(44)
    def u(t, d): g = guncang(t, 0); R.p.rotation_euler.z = .010 * abs(g); [(b.location.__setattr__('z', .0035 * g * q), b.location.__setattr__('x', .030 + .003 * g)) for b, q in zip(R.gr, (1, -1))]; e = ease(t / d); c.at((-1.24 + .06 * e, .78 - .04 * e, 1.40 + .003 * g), (-.70, .02, 1.27 + .002 * g))
    return u
def s12c():
    R = tamu_malam(.5); p = bapak((-.98, 1.10, 0), 0); muka(p, 7, (-.6, -.6, .3), KN); isi((-.1, .5, 1.5), (-1, 1.1, 1.5), 5, BR, .5); c = Cam(62)
    def u(t, d): tegak(p, t * .4); q = ease((t - .3) / .8); p.putar('spine_03', -3 * max(0, sin(t * 5))); p.kepala(x=5 + 8 * q, z=5); p.ekspresi(takut=.65, sedih=.45, kedip=.75 * q); p.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); muka_k(c, p, 0, -44, 1.46 - .10 * e, .02 + b, .055, (a, 0))
    return u
# ---------- s13
def s13a():
    malam_r(); R = Rumah(tamu=.75, kamar=.24, isi_=False); n = laras2((*LK, .16), 0); m = dimas((XB, 1.95, 0)); rebah(m, XB, 1.95, -20); S = Kain([m], 2.44, 3.30, .84, 2.08); isi((3.2, 2.7, 1.9), (2.1, 1.6, .8), 18, BR, .6); isi((.2, 2.1, 1.7), (2.1, 1.6, .8), 7, KN, .5); c = Cam(37)
    def u(t, d): rebah(m, XB, 1.95, -20); m.kepala(z=-30); m.ekspresi(kedip=1); m.rambut(t, 0); duduk_k(n, t, XA, 1.72, -.95); q = ease((t - .3) / .7); n.putar('spine_02', 4 * q); n.kepala(x=4, z=-14 * q, y=13 * q); [lutut_tangan(n, k) for k in 'lr']; n.ekspresi(takut=.5, sedih=.3); n.rambut(t, .05); a, b = shake(t, .004); e = ease(t / d); c.at((3.18 - .08 * e + a, 1.42 + .02 * e, 1.28 + b), (1.75, 1.86, .76))
    return u
def s13b():
    R = tamu_malam(.42); p = bapak((-.90, .30, 0), .12); muka(p, 7, (-.75, .35, .25), KN); isi((-2.2, 1.6, 1.6), (-.95, .2, 1.3), 6, BR, .6); c = Cam(47)
    def u(t, d):
        tegak(p, t * .3); s = .5 + .5 * sin(t * 5.4); p.r.location.y = .42; p.putar('spine_01', 9); p.putar('spine_02', 8 + 1.5 * s); p.putar('spine_03', 5); p.kepala(x=11, z=-9); bpy.context.view_layer.update(); p.letak('l', (-.72, .020, 1.40), (-.15, 0, 1), (0, -1, 0), siku=(.9, .4, -.5)); p.rileks('l', .3); p.letak('r', (-1.16, .020, 1.06), (.15, 0, 1), (0, -1, 0), siku=(-.9, .4, -.5)); p.rileks('r', .3); ucap_tokoh(p, 'BAPAK', 's13b', t, sedih=.95, takut=.3); p.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); h = titik(p, 'head', False); c.at((h.x - 1.42 + .10 * e + a, h.y + .62, h.z - .02 + b), (h.x + .06, h.y - .02, h.z - .03))
    return u
def s13c():
    R = tamu_malam(.42, tanpa=('kiri', 'sekat')); p = bapak((-.90, .42, 0), .12); isi((-1.7, .8, 1.9), (-.9, 0, 1.3), 7, KN, .4); isi((-.1, .9, 1.7), (-.9, 0, 1.3), 5, BR, .4); c = Cam(58)
    def u(t, d):
        tegak(p, t * .3); p.r.location.y = .42; q = ease((t - .25) / 1.5); p.putar('spine_01', 9); p.putar('spine_02', 8); p.putar('spine_03', 5); p.kepala(x=11, z=-9); bpy.context.view_layer.update(); p.letak('l', (-.72, .022, 1.44 - .17 * q), (-.15, 0, 1), (0, -1, 0), siku=(.9, .4, -.5)); p.jari('l', 4 + 44 * ease((t - .5) / .9) + 2 * sin(t * 31), 8 + 22 * q); p.letak('r', (-1.16, .022, 1.06), (.15, 0, 1), (0, -1, 0), siku=(-.9, .4, -.5)); p.rileks('r', .3); p.ekspresi(sedih=1, kedip=1); p.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-.10 - .04 * e + a, .92, 1.55 + b), (-.735, .06, 1.37 - .08 * e))
    return u
# ---------- s14
def s14a():
    H = Halaman(tamu=.55, kamar=.35, kabut=.8); p = Ibu_((-1.0, -.75, 0), pi); light('AREA', (-.8, -5.4, 3.6), 95, (.70, .82, 1), 1.0, target=(0, -.9, .9), gl=False); c = Cam(38); mt = [1.05, 1.80, 2.55, 3.3]
    def u(t, d): r = ease((t - .15) / .5); p.r.rotation_euler.z = pi - 1.45 * r; p.update(t, mt, (-1.0, -.95, 0), (1.5, -1.0, 0)); H.update(t); e = ease(t / d); c.at((-.25 + .95 * e, -5.55 + .10 * e, 1.40), (-.65 + 1.55 * e, -.95, 1.02))
    return u
def s14b():
    R = malam_k(.22); n = laras2((XA, 1.72, .16)); isi((1.3, 2.75, 1.9), (2.2, 1.9, .8), 11, BR, .5); isi((3.6, 1.6, 1.9), (2.3, 1.9, .7), 4, KN, .5); light('AREA', (2.55, 1.9, 2.0), 3.6, BR, .6, target=(2.55, .1, 1.4), gl=False); c = Cam(37)
    def u(t, d): duduk_k(n, t, XA, 1.72, -.55 + .60 * ease((t - .5) / 1.3)); q = ease((t - .35) / 1.5); n.kepala(x=1, z=-46 + 62 * q); [lutut_tangan(n, k) for k in 'lr']; n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((2.66 + .05 * e + a, 2.92, 1.22 + b), (2.16, 1.0, .92))
    return u
# ---------- s15
def bayangan(kb=.12, celah=(0, 0), kuat=1.0, **a):
    """Bayangan pocong di gorden: lampu kecil kebiruan di halaman, tepat di belakang pocong."""
    R = malam_k(kb, celah=celah, **a); q_ = kaca(); [o.__setattr__('hide_render', True) for o in q_.parent.children_recursive]; tembus(bpy.data.materials['gorden_d'], .78); q = next(x for x in bpy.data.materials['gorden_d'].node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); q.inputs['Emission Strength'].default_value = .02; light('AREA', (2.35, -5.2, 1.75), 900 * kuat, (.72, .84, 1), .16, target=(2.5, 0, 1.4), gl=False); return R
def s15a():
    R = bayangan(); p = Ibu_((2.47, -.42, 0), pi); isi((1.5, 2.6, 1.9), (2.6, 1.0, .6), 6.5, BR, .6); c = Cam(33); n = laras2((XA, 1.72, .16)); m = dimas((XB, 1.95, 0)); rebah(m, XB, 1.95, -20); S = Kain([m], 2.44, 3.30, .84, 2.08); mt = [.32]
    def u(t, d): p.update(t, mt, (2.05, -.42, 0), (2.47, -.42, 0)); rebah(m, XB, 1.95, -20); m.kepala(z=-30); m.rambut(t, 0); duduk_k(n, t, XA, 1.72, .12); n.kepala(x=0, z=8); [lutut_tangan(n, k) for k in 'lr']; n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((2.72 - .04 * e + a, 3.0, 1.35 + b), (2.50, .4, 1.06))
    return u
def s15b():
    R = bayangan(tanpa=('kanan',)); p = Ibu_((2.47, -.42, 0), pi); n = laras2((XA, 1.62, .16)); isi((3.3, .55, 1.7), (2.2, 1.5, 1.1), 11, (.66, .80, 1), .5); isi((1.3, 2.5, 1.8), (2.2, 1.5, 1.0), 6, KN, .5); c = Cam(30); [o.__setattr__('hide_render', True) for o in bpy.context.scene.objects if o.name.startswith(('lemari', 'pintu_l')) or (o.type == 'MESH' and abs(o.location.x - 3.505) < .01 and o.location.y > 2)]
    def u(t, d): p.update(t); q = ease((t - .25) / 1.9); gerak(n, 'laytoidle', 0, _f=46 * (.42 + .58 * q), ke=('sit-ground-idle', t, 1 - ease((t - .15) / .7)) if t < 1.3 else ('idle-subtle', t, ease((t - 1.35) / .75))); n.r.rotation_euler = (0, 0, .15); n.r.location.x, n.r.location.y = XA, 1.55; n.kepala(x=-3, z=6); n.ekspresi(takut=.65, kaget=.2, kedip=kd(t)); n.rambut(t, .1); a, b = shake(t, .004); e = ease(t / d); c.at((4.42 - .06 * e + a, 2.80 - .06 * e, 1.38 + b), (2.42, 1.00, .98 + .10 * q))
    return u
# ---------- s16
def _lama16():
    p = os.path.join(B, 'ibupulang2', 'rencana.json'); return json.load(open(p)).get('lama_diketuk', .38) if os.path.exists(p) else .38
LAMA16 = _lama16()
def s16a():
    R = bayangan(.14, kuat=1.0); p = Ibu_((2.47, -.42, 0), pi); isi((3.3, 1.2, 1.8), (2.5, .1, 1.35), 3.5, BR, .5); c = Cam(47)
    def u(t, d):
        p.update(t); g = guncang(t, W('s16a', 'diketuk', .7) + LAMA16); [(x.location.__setattr__('y', .012 * abs(g) * s_), x.rotation_euler.__setattr__('z', .030 * g * s_)) for x, s_ in zip(R.gd, (1, .8))]; e = ease(t / d); c.at((2.92 - .06 * e, 1.36 - .06 * e, 1.44 + .002 * g), (2.50, .10, 1.38))
    return u
def s16b():
    R = bayangan(.16); p = Ibu_((2.47, -.42, 0), pi); n = laras2((2.36, .55, 0), .1); isi((3.1, 1.3, 1.8), (2.5, .3, 1.25), 6, BR, .4); isi((1.6, 1.2, 1.7), (2.5, .3, 1.25), 3.5, KN, .4); c = Cam(46)
    def u(t, d): p.update(t); tegak(n, t * .3); n.kepala(x=3); q = ease((t - .15) / .7) - .35 * ease((t - 1.0) / .4) + .35 * ease((t - 1.7) / .7); bpy.context.view_layer.update(); b0 = n.ambil('r'); n.letak('r', Vector((2.44, .36, 1.17)).lerp(Vector((2.52, .185, 1.27)), q) + Vector((0, .0022 * sin(t * 33), 0)), (.12, -.62, .72), (.15, -.72, -.5), siku=(-.8, .5, -.8)); n.rileks('r', .7); n.rambut(t, 0); a, b = shake(t, .004); e = ease(t / d); c.at((1.58 + .05 * e + a, .84, 1.46 + b), (2.50, .22, 1.24))
    return u
def s16c():
    R = malam_k(.16); kaca(); suasana(.012, (.0105, .0195, .0290), (.0130, .0230, .0400)); n = laras2((2.53, .47, 0), -.05); g_ = isi((2.30, -.95, 1.95), (2.53, .42, 1.36), 0, (.68, .82, 1), .30); g2 = isi((3.0, -1.3, 1.2), (2.53, .42, 1.36), 0, (.74, .85, 1), .3); isi((3.1, 1.2, 1.7), (2.5, .5, 1.35), 3, KN, .4); c = Cam(58)
    def u(t, d): q = ease((t - .30) / 1.0); R.sibak(.02 + .075 * q, .02 + .135 * q); g_.data.energy = 3 + 17 * q; g2.data.energy = 1 + 4 * q; tegak(n, t * .3); n.kepala(x=-3 + 4 * q, z=-20 + 4 * q); lirik(n, -.0010, 0); bpy.context.view_layer.update(); n.letak('r', (2.455 - .055 * q, .165, 1.14), (.05, -.45, .88), (.25, -.85, -.2), siku=(-.7, .5, -1)); n.jari('r', 34, 30); n.ekspresi(takut=.5, kaget=.25 * q, kedip=1 if .70 < t < .82 else 0); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(n, 'head', False); c.at((2.72 - .02 * e + a, -1.12 + .08 * e, .98 + b), (h.x + .01, h.y, h.z + .045))
    return u
# ---------- s17-s18 wajah di kaca
XK, YK = 2.47, -.262      # letak pocong waktu wajahnya menempel di kaca
def di_kaca(kb=.14, celah=(.26, .17), kuat=1.0, **a):
    R = malam_k(kb, celah=celah, **a); q = kaca(); suasana(.012, (.0105, .0195, .0290), (.0130, .0230, .0400)); p = IbuW((XK, YK, 0), pi); isi((2.15, .75, 1.95), (XK, -.1, 1.37), 4.6 * kuat, (.74, .86, 1), .22); isi((2.95, .55, 1.15), (XK, -.1, 1.37), .7 * kuat, (.80, .88, 1), .30); light('AREA', (1.4, -1.5, 2.3), 12 * kuat, BU, .5, target=(XK, YK, 1.5), gl=False); return R, p, q
def s17a():
    R, p, _ = di_kaca(); c = Cam(76); tn = max(.14, W('s17a', 'nempel', .55) - .02)
    def u(t, d): q = ease((t - tn + .16) / .16); g = math.exp(-max(0, t - tn) * 8) * sin(max(0, t - tn) * 50) if t > tn else 0; p.update(t * .3); p.r.location = (XK, YK - .34 * (1 - q), 0); p.r.rotation_euler.x = -.045 * q; p.lirik(-.0002, 0); e = ease(t / d); c.at((2.24 + .03 * e, .92 - .10 * e, 1.43 + .003 * g), (XK, -.06, 1.385))
    return u
def tutup_rendah(n):
    H = n.m; z = H['mz']; H['mz'] = z - .024 * H['hS']; tutup_mulut_t(n, 'r'); H['mz'] = z
def s17b():
    R = malam_k(.14, celah=(.16, .13)); kaca(); n = laras2((2.44, .50, 0), .05); isi((2.72, -.55, 1.6), (2.47, .42, 1.36), 12, (.68, .82, 1), .28); isi((3.2, 1.2, 1.6), (2.44, .45, 1.3), 3, KN, .4); c = Cam(56)
    am = mat('air_mata', (.75, .82, .86), .05, coat=1, alpha=.45); e_ = empty('tangis'); e_['tempel'] = 1; H = n.m; T_ = [ball((q * .033 * H['hS'] / .926, H['cy'] - H['b'] - .001, H['ez'] - .030), (.0022, .0020, .0040), am, e_, 3) for q in (-1, 1)]
    def u(t, d): tegak(n, t * .3); q = ease((t - .1) / .6); n.kepala(x=1); bpy.context.view_layer.update(); b0 = n.ambil('r'); tutup_rendah(n); n.pasang_pose('r', b0, n.ambil('r'), .55 + .45 * q); n.putar('spine_03', -2 * max(0, sin(t * 5.5))); n.ekspresi(sedih=.95, takut=.35, kedip=1 if 1.5 < t < 1.62 else 0); tempel(n, 'head', e_); [o.location.__setattr__('z', -.018 * ease((t - .4 - .5 * i) / 1.6)) for i, o in enumerate(T_)]; n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); h = titik(n, 'head', False); c.at((h.x + .86 - .04 * e + a, .16, h.z + .05 + b), (h.x + .02, h.y - .06, h.z + .02))
    return u
def s17c():
    malam_r(); R = Rumah(tamu=.30, kamar=0, tanpa=('belakang_t',), kasur=False); foto_meja(); u_ = lilin(-1.42, 2.66, MJ); isi((-1.5, 3.7, 1.3), (-1.6, 2.6, .5), 3.4, BR, .5); c = Cam(74)
    def u(t, d): u_(t); e = ease(t / d); c.at((-1.56, 3.62 - .22 * e, .62), (-1.595, 2.62, .515))
    return u
def s18a():
    R, p, _ = di_kaca(); n = laras2((2.30, .78, 0), 0); c = Cam(84)
    def u(t, d): p.update(t * .3); p.r.rotation_euler.x = -.045; q = ease((t - .75) / .9); p.lirik(-.0005 + .0042 * q, -.0012 * q); tegak(n, t * .2); n.rambut(t, 0); e = ease(t / d); c.at((2.68 - .02 * e, .98 - .08 * e, 1.44), (XK + .01, -.06, 1.405))
    return u
def s18b():
    R = malam_k(.24, tanpa=('depan_k',)); n = laras2((2.20, .62, 0), 0); m = dimas((2.98, 1.52, .16), 0); isi((2.5, -.5, 1.8), (2.5, 1.2, 1.1), 10, (.62, .78, 1), .7); isi((3.6, .3, 1.7), (2.95, 1.5, 1.0), 8, (.66, .80, 1), .5); isi((1.5, 2.6, 2.0), (2.4, 1.4, 1.0), 5, KN, .5); c = Cam(34)
    def u(t, d): q = ease((t - .25) / .7); tegak(n, t * .3); n.r.rotation_euler.z = -.20 + 1.10 * q; n.putar('spine_03', 0, 0, 14 * q); n.kepala(x=4 * q, z=-10 + 68 * q); n.ekspresi(takut=.7, kaget=.4 * q, kedip=1 if .35 < t < .45 else 0); n.rambut(t, .15 * q); tegak(m, t * .15); m.kepala(x=-3, z=-15); lirik(m, -.0012, 0); m.ekspresi(kedip=0); m.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((3.02 - .10 * e + a, -1.30 + .22 * e, 1.42 + b), (2.52, 1.2, 1.02))
    return u
def s18c():
    R = malam_k(.24, tanpa=('kanan', 'depan_k')); n = laras2((2.30, .58, 0), .1); m = dimas((2.625, .68, 0), -.38); isi((2.9, -.35, 1.3), (2.55, .8, .95), 7, (.66, .80, 1), .4); isi((3.3, 1.3, 1.4), (2.5, .85, .95), 3.6, KN, .4); c = Cam(66)
    def u(t, d): tegak(n, t * .2); n.kepala(x=6); n.rambut(t, 0); tegak(m, t * .2); q = ease((t + .1) / .5); m.putar('spine_02', 4 * q); m.kepala(x=-10, z=-8 * q); bpy.context.view_layer.update(); ucap_tokoh(m, 'DIMAS BISIK', 's18c', t); m.rambut(t, 0); h = titik(m, 'head', False); a, b = shake(t, .003); e = ease(t / d); c.at((h.x + .80 + a, h.y - .92 + .06 * e, h.z + .03 + b), (h.x - .055, h.y - .01, h.z - .005))
    return u
# ---------- s19 pilihan (gambar diam)
def s19a():
    R = tamu_malam(.55); p = bapak((-1.0, .34, 0), pi); isi((-2.0, 1.7, 1.8), (-1.0, .4, .7), 11, KN, .6); isi((.1, 1.6, 1.6), (-1.0, .4, .7), 7, BR, .6); c = Cam(43)
    def u(t, d): gerak(p, 'sit-ground-idle', t); p.r.rotation_euler = (0, 0, pi); p.r.location.x, p.r.location.y = -1.0, .36; p.putar('spine_02', -4); p.kepala(x=12, z=14); bpy.context.view_layer.update(); [lutut_tangan(p, k) for k in 'lr']; p.ekspresi(sedih=.9, takut=.4, kedip=.35); p.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((-1.42 + .05 * e + a, 2.30 - .08 * e, 1.12 + b), (-1.0, .3, .66))
    return u
def s19b():
    R, p, q = di_kaca(.16, (.28, .30)); n = laras2((2.80, .50, 0), .0); isi((3.3, .9, 1.6), (2.75, 0, 1.2), 3, KN, .4); c = Cam(42)
    def u(t, d): p.update(t * .3); p.r.rotation_euler.x = -.045; p.lirik(.0030, -.0008); g = ease((t - .5) / .8); q.rotation_euler.y = .35 * g; tegak(n, t * .2); bpy.context.view_layer.update(); n.letak('r', (2.752, .068, 1.150), (.15, -.72, .55), (-.1, -.62, -.78), siku=(-.3, .6, -1)); n.jari('r', 46, 40); n.rambut(t, 0); a, b = shake(t, .003); e = ease(t / d); c.at((2.585 + .02 * e + a, 1.06 - .05 * e, 1.40 + b), (2.590, -.05, 1.315))
    return u
# ---------- sampul
def s90c():
    R, p, _ = di_kaca(.30, (.30, .20), .85); n = laras2((2.74, .60, 0), -.10); isi((3.5, 1.6, 1.9), (2.8, .6, 1.3), 6, KN, .5); isi((1.7, 1.5, 1.8), (2.6, .3, 1.3), 5, BR, .5); c = Cam(47)
    def u(t, d): p.update(1.1); p.r.rotation_euler.x = -.045; p.lirik(.0032, -.0010); tegak(n, 0); n.kepala(z=10); bpy.context.view_layer.update(); n.letak('l', (2.80, .165, 1.16), (-.30, -.4, .85), (.3, -1, 0), siku=(.8, .5, -.8)); n.jari('l', 32, 28); n.rambut(0, 0); c.at((2.60, 1.74, 1.50), (2.565, 0, 1.385))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
