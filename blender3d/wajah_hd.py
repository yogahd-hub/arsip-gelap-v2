"""Wajah HD: peta kulit wajah dilukis dari bentuk wajah itu sendiri (bibir, kelopak, lipatan, kemerahan, bintik, pori), mata, bulu mata, dan rambut halus.
Tokoh harus dibuat dengan "hd": 1 di tokoh.json.   pakai:  f = wajah_hd(n);  tiap frame sesudah n.rambut(): f()"""
import bpy, math, os, hashlib, cv2, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from kit import mat, link
from tekstur import derau, s_, kabur, C as FOLDER, peta
from hd import _p, _gbr, alis, tekstur
W_, H_ = 2048, 2048; SUD = math.radians(112)
def _srgb(c): c = np.clip(np.asarray(c, np.float32), 0, 1); return np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)
def _kerat(P, h): a = np.arctan2(P[:, 0], -(P[:, 1] - h['cy'])); return np.stack([(a / SUD + 1) / 2, (P[:, 2] - h['leh'] - .01) / (h['top'] + .012 - h['leh'] - .01)], 1)
def _baca(o):
    """Jala kulit yang dihaluskan dalam pose dasar, tanpa rangka."""
    A = [(q, q.show_viewport) for q in o.modifiers]; lv = {q: q.levels for q in o.modifiers if q.type == 'SUBSURF'}
    for q, _ in A: q.show_viewport = q.type == 'SUBSURF'
    for q in lv: q.levels = 2
    bpy.context.view_layer.update(); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = e.to_mesh(); m.calc_loop_triangles(); k = len(m.vertices); V = np.empty(k * 3, np.float32); m.vertices.foreach_get('co', V); N = np.empty(k * 3, np.float32); m.vertices.foreach_get('normal', N); T = np.empty(len(m.loop_triangles) * 3, np.int32); m.loop_triangles.foreach_get('vertices', T); at = {}
    for n in ('bibir', 'kelopak'): w = np.empty(k, np.float32); m.attributes[n].data.foreach_get('value', w); at[n] = w
    c = np.empty(k * 4, np.float32); m.color_attributes['col'].data.foreach_get('color', c); at['col'] = c.reshape(-1, 4)[:, :3].mean(1); e.to_mesh_clear()
    for q, v in A: q.show_viewport = v
    for q, v in lv.items(): q.levels = v
    return V.reshape(-1, 3), N.reshape(-1, 3), T.reshape(-1, 3), at
def _raster(V, N, T, X, h):
    uv = _kerat(V, h); U = np.stack([uv[:, 0] * W_, (1 - uv[:, 1]) * H_], 1); rad = np.hypot(V[:, 0], V[:, 1] - h['cy']); t = U[T]; ok = (np.ptp(t[..., 0], 1) < 300) & (t[..., 1].max(1) > 0) & (t[..., 1].min(1) < H_) & (t[..., 0].max(1) > 0) & (t[..., 0].min(1) < W_); T, t = T[ok], t[ok]; D = np.full((H_, W_), -1, np.float32); O = np.zeros((H_, W_, X.shape[1]), np.float32)
    for q, p in zip(T, t):
        x0, y0 = np.maximum(np.floor(p.min(0)).astype(int), 0); x1, y1 = min(int(p[:, 0].max()) + 2, W_), min(int(p[:, 1].max()) + 2, H_)
        if x1 <= x0 or y1 <= y0: continue
        ax, ay = p[1] - p[0]; bx, by = p[2] - p[0]; d = ax * by - bx * ay
        if abs(d) < 1e-6: continue
        gx, gy = np.meshgrid(np.arange(x0, x1) + .5 - p[0, 0], np.arange(y0, y1) + .5 - p[0, 1]); b = (gx * by - bx * gy) / d; c = (ax * gy - gx * ay) / d; a = 1 - b - c; m = (a > -.02) & (b > -.02) & (c > -.02)
        if not m.any(): continue
        r = a * rad[q[0]] + b * rad[q[1]] + c * rad[q[2]]; S = D[y0:y1, x0:x1]; m &= r > S; S[m] = r[m]; O[y0:y1, x0:x1][m] = a[m, None] * X[q[0]] + b[m, None] * X[q[1]] + c[m, None] * X[q[2]]
    return D, O
def _lukis(n, bintik, merah, bibir, seed):
    h, s = n.m, n.m['hS']; V, N, T, at = _baca(n.o['kulit']); K = V[:, 2] > h['leh'] - .03; g = np.random.default_rng(seed); bv = BVHTree.FromPolygons(V.tolist(), T.tolist()); AO = np.ones(len(V), np.float32); R = g.normal(0, 1, (22, 3)); R /= np.linalg.norm(R, axis=1)[:, None]
    for i in np.nonzero(K & (V[:, 1] < h['cy'] + .02))[0]:
        p, nm = Vector(V[i]), Vector(N[i]); o = p + nm * .0006; a = 0
        for r in R: d = Vector(r) + nm * 1.05; q = bv.ray_cast(o, d.normalized(), .022 * s); a += 0 if q[0] is None else 1 - q[3] / (.022 * s)
        AO[i] = 1 - a / len(R)
    D, O = _raster(V, N, T, np.concatenate([V, N, AO[:, None], at['bibir'][:, None], at['kelopak'][:, None], at['col'][:, None]], 1), h); ada = D > 0; P, Nn, ao, lb, kl, cl = O[..., :3], O[..., 3:6], O[..., 6], O[..., 7], O[..., 8], O[..., 9]; ao = np.where(ada, ao, 1); ao = cv2.GaussianBlur(ao, (0, 0), 2.5); mm = H_ / ((h['top'] + .012 - h['leh'] - .01) * 1000)   # piksel per milimeter
    x, y, z = P[..., 0] / s, P[..., 1], (P[..., 2] - h['ez']) / s; ax = np.abs(x); mz = (h['mz'] - h['ez']) / s; yy = np.nonzero(~ada[int(H_ * .60):int(H_ * .88), W_ // 2 - 20:W_ // 2 + 20].all(1))[0]; mz = ((1 - (yy.mean() + H_ * .60) / H_) * (h['top'] + .012 - h['leh'] - .01) + h['leh'] + .01 - h['ez']) / s if len(yy) else mz; tg = z[ada & (lb > .5)]; at_, bw_ = (np.percentile(tg, 99) - mz) * .50, (mz - np.percentile(tg, 1)) * .53; lbr = np.percentile(ax[ada & (lb > .5)], 99) * .93; G = lambda a, b, c, d: np.exp(-((ax - a) / c) ** 2 - ((z - b) / d) ** 2)
    n1, n2, n3, n4 = derau(seed, 1.7, lo=2), derau(seed + 1, 1.2, lo=14), derau(seed + 2, .5, lo=70), derau(seed + 3, .1, lo=230); kul = _srgb(np.array(h['kulit'])) * 255; c = np.tile(kul.astype(np.float32), (H_, W_, 1)); kali = lambda c, w, t: c * (1 + w[..., None] * (np.array(t, np.float32) - 1))
    # rona: dahi lebih kuning, pipi/hidung/dagu/telinga lebih merah, sekitar mulut dan mata lebih gelap dan dingin
    c = kali(c, s_(z, .025, .06) * .8, (1.02, 1.0, .93)); w = np.clip(.62 * G(.044, -.040, .022, .020) + .50 * G(0, -.042, .016, .014) + .35 * G(0, mz - .030, .018, .012) + .45 * s_(ax, .058, .078) * np.exp(-((z + .012) / .028) ** 2), 0, 1) * merah * (.65 + .7 * n2); c = kali(c, w, (1.02, .84, .80)); c = kali(c, np.clip(.8 * G(.030, -.016, .017, .0075) + .55 * G(.018, .000, .007, .012), 0, 1), (.86, .77, .79)); c = kali(c, G(0, mz, .034, .020) * .45, (.93, .90, .88)); c = kali(c, np.clip(1.0 * G(.0305, .0035, .0175, .0085), 0, 1) * .60, (.86, .75, .72))
    c *= (1 + .16 * (n1 - .5) + .16 * (n2 - .5) + .10 * (n3 - .5))[..., None]; c = kali(c, s_(n2, .52, .72) * .35, (1.02, .93, .90)); c = kali(c, s_(n1, .55, .75) * .35, (.95, .95, .88))
    tp = np.sqrt(np.clip(1 - (ax / lbr) ** 2, 0, 1)); atl = mz + at_ * tp ** 1.1 * (1 - .16 * np.exp(-(ax / .0045) ** 2) + .05 * np.exp(-((ax - .008) / .006) ** 2)) + (n2 - .5) * .0016; bwl = mz - bw_ * tp ** .8 - (n2 - .5) * .0016; lip = s_(atl - z, -.0006, .0013) * s_(z - bwl, -.0010, .0022) * (ax < lbr) * (lb > .02); lip = cv2.GaussianBlur(np.where(ada, lip, 1 * (np.abs(z - mz) < .02)).astype(np.float32), (0, 0), .35 * mm); lz = z - mz; kr = derau(seed + 7, .9, .10, 1.0, lo=24); ink = _srgb(np.array(h['kulit']) * np.array(bibir)) * 255; dl = np.clip(1 - ao, 0, 1); lc = ink * (.88 + .26 * kr + .10 * (n3 - .5))[..., None]; lc = kali(lc, np.exp(-((lz + .0075) / .0035) ** 2) * .5, (1.12, 1.10, 1.08)); lc = kali(lc, s_(ax, .012, .024) * .45, (.86, .80, .80)); c = c * (1 - .88 * lip[..., None]) + lc * .88 * lip[..., None]
    c = kali(c, s_(1 - ao, .30, .85), (.52, .33, .28)); c = kali(c, s_(1 - ao, .12, .45) * .35, (.90, .78, .74))
    # bintik matahari, tahi lalat
    q = np.zeros((H_, W_), np.float32)
    for i in range(int(520 * bintik)):
        a_, z_ = g.normal(0, .034), g.normal(-.030, .017); px = int((math.atan2(a_ * s, .085 * s) / SUD + 1) / 2 * W_); pz = int((1 - (h['ez'] + z_ * s - h['leh'] - .01) / (h['top'] + .012 - h['leh'] - .01)) * H_); r = g.uniform(.25, .75) * mm; cv2.circle(q, (px, pz), max(1, int(r)), float(g.uniform(.15, .55)), -1, cv2.LINE_AA)
    q = cv2.GaussianBlur(q, (0, 0), .32 * mm) * (1 - lip) * (1 - np.clip(1.3 * G(.0305, .002, .017, .010), 0, 1)); c = kali(c, np.clip(q, 0, 1), (.62, .46, .38)); mo = np.zeros_like(q)
    for a_, z_, r in ((.030 * g.choice([-1, 1]), mz + g.uniform(-.012, .022), .75), (g.uniform(-.05, .05), g.uniform(-.055, -.02), .5), (g.uniform(-.04, .04), g.uniform(.03, .055), .42)): cv2.circle(mo, (int((math.atan2(a_ * s, .085 * s) / SUD + 1) / 2 * W_), int((1 - (h['ez'] + z_ * s - h['leh'] - .01) / (h['top'] + .012 - h['leh'] - .01)) * H_)), int(r * mm), 1., -1, cv2.LINE_AA)
    c = kali(c, cv2.GaussianBlur(mo, (0, 0), .25 * mm) * .85, (.28, .18, .15))
    # garis bulu mata: gelap halus tepat di tepi kelopak
    L = np.array([v.co[:] for v in n.o['bulumata'].data.vertices]); Lu = _kerat(L, h); gm = np.zeros_like(q); [cv2.circle(gm, (int(a * W_), int((1 - b) * H_)), int(.8 * mm), 1., -1) for a, b in Lu]; c = kali(c, np.clip(cv2.GaussianBlur(gm, (0, 0), .8 * mm), 0, 1) * .55, (.40, .30, .28))
    akar = s_(z, .050, .062) * s_(1 - cl, .15, .5); c = c * (1 - .9 * akar[..., None]) + _srgb(np.array(h['rambut']) * 1.5) * 255 * .9 * akar[..., None]
    # relief: pori (rapat di hidung dan pipi), kerut bibir, garis halus
    pr = np.clip(.45 + .9 * G(0, -.040, .02, .018) + .6 * G(.036, -.035, .02, .018), 0, 1.2) * (1 - lip); hh = .5 - .34 * pr * s_(n4, .56, .80) + .16 * (n3 - .5) + .10 * (derau(seed + 9, .8, .5, 1, lo=60) - .5) - .30 * lip * s_(kr, .52, .70); kas = np.clip(.50 + .10 * (n2 - .5) - .13 * (G(0, -.02, .013, .03) + G(0, .045, .035, .016)) + .05 * (n4 - .5) - .16 * lip - .06 * G(.0305, .004, .017, .008), .2, .8)
    luar = ~ada; tepi = cv2.GaussianBlur(ada.astype(np.float32), (0, 0), 3); c[luar] = kul; Y = np.mgrid[0:H_, 0:W_][0] / H_; f = (s_(1 - Y, .0, .10) * s_(np.minimum(np.arange(W_), W_ - 1 - np.arange(W_))[None] / W_, .0, .07)); c = kul * (1 - f[..., None]) + c * f[..., None]; return np.clip(c, 0, 255), hh, kas
def kulit_wajah(n, bintik=1.0, merah=1.0, bibir=(.80, .47, .47), seed=5, foto=None):
    """foto = gambar kulit MakeHuman (UV asli) untuk menggantikan lukisan ini."""
    o = n.o['kulit']; h = n.m; me = o.data; assert 'bibir' in me.attributes, f'{n.n} belum HD: tambahkan "hd": 1 di tokoh.json lalu buat_tokoh.py'; V = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); m = o.data.materials[0]; p = _p(m); nt = m.node_tree; N, L = nt.nodes, nt.links; q = p.inputs['Base Color']
    if not foto:
        kunci = f'{FOLDER}/wajah_{n.n}_' + hashlib.md5(V.tobytes() + str((bintik, merah, bibir, seed, h['kulit'], 6)).encode()).hexdigest()[:10]
        if not os.path.exists(kunci + '_k.png'): os.makedirs(FOLDER, exist_ok=True); c, hh, k = _lukis(n, bintik, merah, bibir, seed); cv2.imwrite(kunci + '_w.png', c.astype(np.uint8)[..., ::-1]); cv2.imwrite(kunci + '_t.png', (np.clip(hh, 0, 1) * 65535).astype(np.uint16)); cv2.imwrite(kunci + '_k.png', (k * 255).astype(np.uint8))
        u = me.uv_layers.new(name='muka'); I = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', I); u.data.foreach_set('uv', _kerat(V, h)[I].astype(np.float32).ravel())
    for l in list(q.links): L.remove(l)
    tekstur(m, 'kulit', uk=.30, timbul=.0002, kasar=(.44, .56), orco=tuple(o.dimensions)); dasar = q.links[0].from_node; g = N.new('ShaderNodeMix'); g.data_type = 'RGBA'; g.blend_type = 'MULTIPLY'; g.inputs[0].default_value = 1; k = 1.72; g.clamp_result = False; sc = N.new('ShaderNodeVectorMath'); sc.operation = 'SCALE'; sc.inputs['Scale'].default_value = k; L.new(dasar.outputs[0], sc.inputs[0]); L.new(sc.outputs[0], g.inputs[6]); g.inputs[7].default_value = (*h['kulit'], 1); um = N.new('ShaderNodeUVMap'); um.uv_map = 'mh' if foto else 'muka'; T = []
    for f, w in (((foto, 1),) if foto else ((kunci + '_w.png', 1), (kunci + '_t.png', 0), (kunci + '_k.png', 0))): t = N.new('ShaderNodeTexImage'); t.image = _gbr(f, w); t.interpolation = 'Cubic'; t.extension = 'EXTEND'; L.new(um.outputs[0], t.inputs[0]); T.append(t)
    if foto: L.new(T[0].outputs[0], q)
    else:
        kp = np.clip((V[:, 2] - h['leh'] - .012) / .03, 0, 1) * np.clip((math.radians(104) - np.abs(np.arctan2(V[:, 0], -(V[:, 1] - h['cy'])))) / .15, 0, 1); a = me.attributes.new('wm', 'FLOAT', 'POINT'); a.data.foreach_set('value', kp.astype(np.float32)); at = N.new('ShaderNodeAttribute'); at.attribute_name = 'wm'; x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(at.outputs['Fac'], x.inputs[0]); L.new(g.outputs[2], x.inputs[6]); L.new(T[0].outputs[0], x.inputs[7])
        ac = N.new('ShaderNodeAttribute'); ac.attribute_name = 'col'; kc = N.new('ShaderNodeMix'); kc.data_type = 'RGBA'; kc.blend_type = 'MULTIPLY'; iv = N.new('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1; L.new(at.outputs['Fac'], iv.inputs[1]); L.new(iv.outputs[0], kc.inputs[0]); L.new(x.outputs[2], kc.inputs[6]); L.new(ac.outputs[0], kc.inputs[7]); L.new(kc.outputs[2], q)
        b = N.new('ShaderNodeBump'); b.inputs['Distance'].default_value = .00055; L.new(T[1].outputs[0], b.inputs['Height']); L.new(at.outputs['Fac'], b.inputs['Strength']); L.new(p.inputs['Normal'].links[0].from_socket, b.inputs['Normal']); L.new(b.outputs[0], p.inputs['Normal']); r = N.new('ShaderNodeMix'); L.new(at.outputs['Fac'], r.inputs[0]); L.new(p.inputs['Roughness'].links[0].from_socket, r.inputs[2]); L.new(T[2].outputs[0], r.inputs[3]); L.new(r.outputs[0], p.inputs['Roughness'])
    for a, v in (('Subsurface Weight', .30), ('Subsurface Scale', 1.0), ('Coat Weight', .06), ('Coat Roughness', .28), ('Specular IOR Level', .42)): p.inputs[a].default_value = v
    p.inputs['Subsurface Radius'].default_value = (.0050, .0024, .0014); [setattr(q_, 'render_levels', 2) for q_ in o.modifiers if q_.type == 'SUBSURF']
def mata_hd(n, iris=(.085, .036, .014), besar=.93):
    """Bola mata: iris berserat dengan tepi gelap, pupil, putih mata tidak rata, pantulan basah."""
    o = n.o['mata']; s = n.m['hS']; V = np.array([v.co[:] for v in o.data.vertices]); I = np.array([v.co[:] for v in n.o['iris'].data.vertices]); E = np.zeros((len(V), 3), np.float32)
    for q in (-1, 1): k = V[:, 0] * q > 0; ci = I[I[:, 0] * q > 0]; c = np.array([ci[:, 0].mean(), 0, (ci[:, 2].min() + ci[:, 2].max()) / 2]); E[k] = (V[k] - c) / (.0060 * s * besar); E[k, 1] = np.where(V[k, 1] < V[k, 1].min() + .5 * np.ptp(V[k, 1]), 0, 9)
    a = o.data.attributes.new('em', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', E.ravel()); [setattr(n.o[k], 'hide_render', True) for k in ('iris', 'pupil')]; [setattr(q, 'render_levels', 3) for q in o.modifiers if q.type == 'SUBSURF']; m = o.data.materials[0]; nt = m.node_tree; N, L = nt.nodes, nt.links; p = _p(m); at = N.new('ShaderNodeAttribute'); at.attribute_name = 'em'; ln = N.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L.new(at.outputs['Vector'], ln.inputs[0]); nm = N.new('ShaderNodeVectorMath'); nm.operation = 'NORMALIZE'; L.new(at.outputs['Vector'], nm.inputs[0]); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 9; nz.inputs['Detail'].default_value = 3; L.new(nm.outputs[0], nz.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); e = r.color_ramp; e.elements[0].position = 0; e.elements[0].color = (.001, .001, .001, 1); e.elements[1].position = 1; e.elements[1].color = (.50, .44, .39, 1); W = (.62, .575, .53)
    for ps, c in ((.200, (.001, .001, .001)), (.225, tuple(v * .8 for v in iris)), (.32, tuple(v * 1.9 for v in iris)), (.44, tuple(v * 1.1 for v in iris)), (.485, (.008, .005, .004)), (.515, (.05, .04, .035)), (.56, tuple(v * .82 for v in W)), (.70, W)): q = e.elements.new(ps); q.color = (*c, 1)
    md = N.new('ShaderNodeMath'); md.operation = 'MULTIPLY'; md.inputs[1].default_value = .5; L.new(ln.outputs['Value'], md.inputs[0]); L.new(md.outputs[0], r.inputs[0]); mr = N.new('ShaderNodeMapRange'); mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = .3, .7, .55, 1.35; L.new(nz.outputs[0], mr.inputs[0]); sc = N.new('ShaderNodeVectorMath'); sc.operation = 'SCALE'; L.new(r.outputs[0], sc.inputs[0]); lt = N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = .5; L.new(md.outputs[0], lt.inputs[0]); mx = N.new('ShaderNodeMix'); mx.inputs[2].default_value = 1; L.new(lt.outputs[0], mx.inputs[0]); L.new(mr.outputs[0], mx.inputs[3]); L.new(mx.outputs[0], sc.inputs['Scale']); L.new(sc.outputs[0], p.inputs['Base Color'])
    for a, v in (('Roughness', .22), ('Coat Weight', 1), ('Coat Roughness', .02), ('Subsurface Weight', .1)): p.inputs[a].default_value = v
def _ikat(n, o, R, D, r0, m, nama):
    """Helai yang akarnya menempel di permukaan objek o (ikut rangka dan ekspresi)."""
    me = o.data; V = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); d = ((R[:, None] - V[None]) ** 2).sum(-1); I = np.argsort(d, 1)[:, :3]; B = 1 / (np.take_along_axis(d, I, 1) ** .5 + 1e-5); B /= B.sum(1)[:, None]; of = R - (V[I] * B[..., None]).sum(1); K = D.shape[1]; hc = bpy.data.hair_curves.new(nama); hc.add_curves([K] * len(R)); link(bpy.data.objects.new(f'{n.n}.helai_{nama}', hc), None, m); hc.attributes.new('radius', 'FLOAT', 'POINT').data.foreach_set('value', np.tile(r0, len(R)).astype(np.float32))
    def f():
        e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); q = e.to_mesh(); W = np.empty(len(q.vertices) * 3, np.float32); q.vertices.foreach_get('co', W); W = W.reshape(-1, 3); e.to_mesh_clear(); M = np.array(o.matrix_world); b = n.r.pose.bones['head']; H = np.array((n.r.matrix_world @ b.matrix @ b.bone.matrix_local.inverted()).to_3x3()); P = (W[I] * B[..., None]).sum(1) @ M[:3, :3].T + M[:3, 3] + of @ H.T; hc.attributes['position'].data.foreach_set('vector', (P[:, None] + D @ H.T).astype(np.float32).ravel()); hc.update_tag()
    return f
def bulu_mata(n, panjang=.0085, lentik=1.0):
    o = n.o['bulumata']; o.hide_render = True; V = np.array([v.co[:] for v in o.data.vertices]); s = n.m['hS']; g = np.random.default_rng(6); R, D = [], []; K = 6; u = np.linspace(0, 1, K)
    for q in (-1, 1):
        P = V[V[:, 0] * q > 0]; zc = (P[:, 2].max() + P[:, 2].min()) / 2; x0, x1 = np.abs(P[:, 0]).min(), np.abs(P[:, 0]).max()
        for atas, N_, pj in ((1, 130, .92), (-1, 60, .36)):
            for _ in range(N_):
                w = g.random(); x = x0 + (x1 - x0) * (.06 + .90 * w); d = np.abs(np.abs(P[:, 0]) - x); k = (d < .0035 * s) & ((P[:, 2] - zc) * atas > -.002 * s)
                if not k.any(): continue
                C = P[k]; j = C[np.argsort(C[:, 1])[::-1][:max(1, len(C) // 3)]].mean(0); r = np.array([q * x, j[1], j[2]]); l = panjang * s * pj * (.55 + .6 * math.sin(min(1, w * 1.15) * math.pi * .75)) * g.uniform(.75, 1.1); a = (w - .42) * 1.5 + g.normal(0, .10); d_ = np.stack([q * u * a * .75, -u * (1.0 - .25 * u), atas * lentik * (u * .10 + .85 * u ** 2)], 1); R.append(r); D.append(d_ * l)
    return _ikat(n, o, np.array(R), np.array(D), np.array([.00010, .000095, .00008, .00006, .00004, .00001]) * s, mat(n.n + '_lash', (.006, .004, .004), .5), 'bulu')
def rambut_halus(n, lapis=3, tebal=.62, warna2=None):
    """Helai lebih banyak dan lebih tipis supaya rambut jatuh seperti lembaran halus dan mengilap."""
    g = np.random.default_rng(8)
    for h in n.hr:
        if h['j'] != 'kepala': continue
        X, N = h['X'], h['N']; k = len(X); j = lambda a, z: np.concatenate([a] + [a + g.normal(0, z, a.shape) for _ in range(lapis - 1)]); h['X'] = j(X, .0011); h['N'] = np.concatenate([N] * lapis); h['e'] = np.concatenate([h['e']] * lapis) * .8 + g.normal(0, .55, (k * lapis, 3)); h['l'] = j(h['l'], .035); h['ph'] = np.concatenate([h['ph']] * lapis)
        if h.get('cl') is not None and 'cl' in h: h['cl'] = np.concatenate([h['cl']] * lapis)
        K = h['K']; ob = h['ob']; m = ob.data.materials[0]; hc = bpy.data.hair_curves.new('rambut'); hc.add_curves([K] * (k * lapis)); hc.materials.append(m); hc.attributes.new('radius', 'FLOAT', 'POINT').data.foreach_set('value', (np.tile(np.linspace(1, .30, K) ** .6, k * lapis) * .00055 * tebal).astype(np.float32)); ob.data = hc; p = _p(m); [setattr(p.inputs[a], 'default_value', v) for a, v in (('Roughness', .38), ('Coat Weight', .75), ('Coat Roughness', .26), ('Specular IOR Level', .8))]
def wajah_hd(n, bintik=1.0, merah=1.0, bibir=(.80, .47, .47), iris=(.085, .036, .014), alis_tebal=.72, seed=5, foto=None):
    kulit_wajah(n, bintik, merah, bibir, seed, foto); mata_hd(n, iris); rambut_halus(n); L = [alis(n, (.022, .013, .009), tebal=alis_tebal, banyak=430, naik=-.0015), bulu_mata(n)]; n.rambut(0); return lambda: [f() for f in L]
